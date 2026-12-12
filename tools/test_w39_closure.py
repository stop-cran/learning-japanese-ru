"""W39 paired-set availability, operation-specific cues and exact adoption guards."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/translation-batches/w39-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}


def invoke(test, name, *args):
    test.assertIn(name, CHECK, f"W39 {name} behavior has not been implemented")
    return CHECK[name](*args)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def cue_fixture():
    source = {"exercises": [
        {"id": "formation", "relationship": "sequence", "translation": "Use 洗う（あらう） and てから.",
         "answer": "then", "options": [{"label": "洗ってから"}, {"label": "洗う前に"}]},
        {"id": "reading", "relationship": "aspect", "translation": "Reading now. Interpret 進行（しんこう） or 状態（じょうたい）.",
         "answer": "ongoing", "options": [{"label": "進行"}, {"label": "状態"}]},
        {"id": "window", "relationship": "aspect", "translation": "Already open. Interpret 進行（しんこう） or 状態（じょうたい）.",
         "answer": "result", "options": [{"label": "進行"}, {"label": "状態"}]},
    ]}
    russian = deepcopy(source)
    russian["exercises"][0]["translation"] = "Образуйте выражение: 洗う（あらう） и てから."
    for e in russian["exercises"][1:]:
        e["translation"] = "Определите значение: 進行（しんこう） или 状態（じょうたい）."
    return source, russian


class W39Next(unittest.TestCase):
    def test_pair_and_existing_targets_are_kept_but_registered_absent_target_is_removed(self):
        path = "grammar/time-linking.json"
        source = {"exercises": [], "introductionGroups": [
            {"id": "time-linking-overlap", "next": [
                {"groupId": "n5-actions-time-aspect", "importance": 2, "reason": "Reuse."},
                {"groupId": "n4-existing-intervals", "importance": 2, "reason": "Later."}]},
            {"id": "time-linking-te-cause", "next": [
                {"groupId": "n5-foundation-connections-linking", "importance": 2, "reason": "Reuse."},
                {"groupId": "time-linking-te-means", "importance": 2, "reason": "Continue."}]},
        ]}
        available = {"n5-actions-time-aspect", "n5-foundation-connections-linking", "time-linking-te-means"}
        expected = deepcopy(source)
        expected["introductionGroups"][0]["next"].pop()
        adjusted, errors = invoke(self, "adjusted_source", path, source, [], available)
        self.assertEqual(errors, [])
        self.assertEqual(adjusted, expected)
        self.assertEqual(len(source["introductionGroups"][0]["next"]), 2)
        for known in [available - {"n5-actions-time-aspect"}, available | {"n4-existing-intervals"}]:
            with self.subTest(known=known):
                self.assertTrue(invoke(self, "adjusted_source", path, source, [], known)[1])

    def test_unregistered_external_target_is_not_silently_omitted(self):
        source = {"exercises": [], "introductionGroups": [
            {"id": "time-linking-deadlines", "next": [
                {"groupId": "unknown", "importance": 1, "reason": "Later."}]}]}
        adjusted, errors = invoke(self, "adjusted_source", "grammar/time-linking.json", source, [], set())
        self.assertTrue(errors)
        self.assertEqual(adjusted, source)


class W39Cues(unittest.TestCase):
    def test_formation_does_not_print_assembled_answers_and_n5_scenes_can_share_neutral_cue(self):
        self.assertEqual(invoke(self, "cue_problems", "grammar/n5-actions-time.json", *cue_fixture()), [])

    def test_operation_reading_and_candidate_order_are_protected(self):
        source, russian = cue_fixture()
        for index, old, new in [
            (0, "Образуйте", "Определите"), (1, "Определите", "Образуйте"),
            (0, "（あらう）", ""), (1, "進行（しんこう） или 状態（じょうたい）", "状態（じょうたい） или 進行（しんこう）"),
        ]:
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(index=index, old=old):
                self.assertTrue(invoke(self, "cue_problems", "grammar/n5-actions-time.json", source, changed))

    def test_time_linking_preserves_full_source_partition_membership(self):
        source, russian = cue_fixture()
        for data in (source, russian):
            data["exercises"][0]["relationship"] = "overlap"
        source["exercises"][2]["translation"] = source["exercises"][1]["translation"]
        self.assertEqual(invoke(self, "cue_problems", "grammar/time-linking.json", source, russian), [])
        russian["exercises"][1]["translation"] += " Дополнение."
        self.assertTrue(invoke(self, "cue_problems", "grammar/time-linking.json", source, russian))

    def test_only_registered_n5_cues_drop_the_exact_form_mapping_kept_answer_side(self):
        source, russian = cue_fixture()
        experience = {"id": "n5-time-experience-kyoto", "relationship": "experience", "answer": "experience",
                      "translation": "Identify: 経験 (けいけん: たことがある, experience) or 出来事 (できごと, event).",
                      "explanation": "たことがある frames experience.",
                      "options": [{"label": "経験"}, {"label": "出来事"}]}
        source["exercises"].append(experience)
        russian["exercises"].append({**experience,
                                     "translation": "Определите: 経験 (けいけん — опыт) или 出来事 (できごと — событие).",
                                     "explanation": "Ответ. たことがある представляет опыт."})
        path = "grammar/n5-actions-time.json"
        self.assertEqual(invoke(self, "cue_problems", path, source, russian), [])
        for field, old, new in [
            ("translation", "(けいけん — опыт)", "(けいけん: たことがある — опыт)"),
            ("translation", " или 出来事 (できごと — событие)", ""),
            ("explanation", "たことがある", "эта форма"),
        ]:
            changed = deepcopy(russian)
            changed["exercises"][-1][field] = changed["exercises"][-1][field].replace(old, new)
            with self.subTest(field=field, old=old):
                self.assertTrue(invoke(self, "cue_problems", path, source, changed))
        alone = {"exercises": [source["exercises"][-1]]}, {"exercises": [russian["exercises"][-1]]}
        self.assertEqual(invoke(self, "cue_problems", path, *alone), [])
        for other_path, identity in [("grammar/time-linking.json", experience["id"]),
                                     (path, "n5-time-experience-elsewhere")]:
            moved_source, moved = deepcopy(alone)
            moved_source["exercises"][0]["id"] = moved["exercises"][0]["id"] = identity
            with self.subTest(other_path=other_path, identity=identity):
                self.assertTrue(invoke(self, "cue_problems", other_path, moved_source, moved))

    def test_reviewed_registry_rejects_new_singleton_hash_change_duplicate_or_missing_member(self):
        _, russian = cue_fixture()
        registry = [
            {"exerciseIds": ["formation"], "cueSha256": sha256(russian["exercises"][0]["translation"].encode()).hexdigest()},
            {"exerciseIds": ["reading", "window"], "cueSha256": sha256(russian["exercises"][1]["translation"].encode()).hexdigest()},
        ]
        self.assertEqual(invoke(self, "accepted_cue_errors", russian, registry), [])
        altered = deepcopy(russian)
        altered["exercises"][1]["translation"] += " Подсказка."
        self.assertTrue(invoke(self, "accepted_cue_errors", altered, registry))
        for mutate in [
            lambda r: r[0].update(cueSha256="bad"),
            lambda r: r[1]["exerciseIds"].pop(),
            lambda r: r[1]["exerciseIds"].append("formation"),
        ]:
            changed = deepcopy(registry)
            mutate(changed)
            with self.subTest(mutate=mutate):
                self.assertTrue(invoke(self, "accepted_cue_errors", russian, changed))


class W39Article(unittest.TestCase):
    def test_exact_anchor_substitutions_and_omissions_keep_ordered_other_links(self):
        source = ("# Lesson\r\n読む\r\n"
                  "[base](japanese-verb-foundations.md)\r\n"
                  "[te](japanese-listing-and-examples.md#て-くて-and-で-connecting-is-not-always-listing-examples)\r\n"
                  "[later](absent.md#part)\r\n[Source](https://example.com/)\r\n")
        russian = ("# Урок\n読む\n[основы](japanese-verb-foundations.md)\n"
                   "[соединение](japanese-listing-and-examples.md)\nПозже.\n[Источник](https://example.com/)\n")
        args = ({"absent.md#part": 1}, {"articles/japanese-verb-foundations.md", "articles/japanese-listing-and-examples.md"})
        self.assertEqual(invoke(self, "article_errors", source, russian, *args), [])
        for old, new in [
            ("japanese-verb-foundations.md", "other.md"), ("https://example.com/", "https://elsewhere.com/"),
            ("読む", "書く"), ("# Урок", "## Урок"),
            ("japanese-listing-and-examples.md)", "japanese-listing-and-examples.md#other)"),
        ]:
            with self.subTest(old=old):
                self.assertTrue(invoke(self, "article_errors", source, russian.replace(old, new), *args))
        self.assertTrue(invoke(self, "article_errors", source, russian, args[0], args[1] | {"articles/absent.md"}))


class W39Projection(unittest.TestCase):
    def test_nonlearner_projection_protects_prerequisites_and_grading_but_accepts_russian_text(self):
        source = {"title": "English", "foundationRequirements": {"requires": {"g": ["parent"]}},
                  "exercises": [{"id": "one", "translation": "Interpret", "answer": "a",
                                 "acceptedAnswers": ["あ"], "prompt": "____",
                                 "options": [{"label": "あ", "rationale": "Yes"}]}]}
        russian = deepcopy(source)
        russian["title"] = "Русский"
        russian["exercises"][0].update(translation="Определите")
        russian["exercises"][0]["options"][0]["rationale"] = "Верно"
        self.assertEqual(invoke(self, "projection_errors", source, russian), [])
        for mutate in [
            lambda r: r["foundationRequirements"]["requires"]["g"].clear(),
            lambda r: r["exercises"][0].update(answer="b"),
            lambda r: r["exercises"][0]["acceptedAnswers"].append("い"),
            lambda r: r["exercises"][0]["options"][0].update(label="い"),
        ]:
            changed = deepcopy(russian)
            mutate(changed)
            with self.subTest(mutate=mutate):
                self.assertTrue(invoke(self, "projection_errors", source, changed))

    def test_span_exception_must_name_exact_source_object_and_review_finding(self):
        span = {"start": 0, "end": 1, "text": "本", "reading": "ほん", "headword": "本", "gloss": "book"}
        source = {"exercises": [{"id": "x", "vocabulary": {"spans": [span]}}], "introductionGroups": []}
        change = {"exerciseId": "x", "op": "remove", "span": span, "reason": "answer-bearing", "finding": "F1"}
        adjusted, errors = invoke(self, "adjusted_source", "grammar/n5-actions-time.json", source, [change], set())
        self.assertEqual(errors, [])
        self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"], [])
        for c in [{**change, "finding": ""}, {**change, "span": {**span, "end": 2}}]:
            self.assertTrue(invoke(self, "adjusted_source", "grammar/n5-actions-time.json", source, [c], set())[1])

    def test_only_the_two_reviewed_recurrence_spans_may_be_removed_and_final_set_is_exact(self):
        path = "grammar/n5-actions-time.json"

        def change(identity, text, start=1):
            return {"exerciseId": identity, "op": "remove", "reason": "answer-bearing", "finding": "F01",
                    "span": {"start": start, "end": start + 2, "text": text, "reading": "-",
                             "headword": text, "gloss": "x"}}
        exact = {path: [change("n5-time-running-habit", "毎朝"), change("n5-time-teaching-habit", "毎週")]}
        self.assertEqual(invoke(self, "span_change_errors", exact, True), [])
        self.assertEqual(invoke(self, "span_change_errors", {}, False), [])
        self.assertEqual(invoke(self, "span_change_errors", {path: exact[path][:1]}, False), [])
        for changes, final in [
            ({}, True),
            ({path: exact[path][:1]}, True),
            ({path: exact[path] + [change("n5-time-running-habit", "公園", 4)]}, False),
            ({**exact, "grammar/time-linking.json": [
                change("time-linking-temperature-walking-alternatives", "毎朝", 8)]}, False),
            ({path: [{**exact[path][0], "op": "add"}, exact[path][1]]}, True),
            ({path: exact[path] + exact[path][:1]}, True),
        ]:
            with self.subTest(changes=changes, final=final):
                self.assertTrue(invoke(self, "span_change_errors", changes, final))


class W39Scope(unittest.TestCase):
    def test_no_cards_other_grammar_or_historical_checker_edits(self):
        allowed = ["grammar/time-linking.json", "grammar/n5-actions-time.json",
                   "articles/japanese-actions-states-and-time.md", "grammar/n5-verb-foundations.json",
                   "grammar/result-topic-connectives.json", "articles/japanese-verb-foundations.md",
                   "articles/sentence-composition-and-text-grammar.md",
                   "docs/translation-batches/w39-cue-review.json", "tools/test_w39_closure.py"]
        other = ["words/気.md", "strokes/騒.json", "grammar/conditionals-core.json",
                 "docs/translation-batches/w37-closure-check.py", "curriculum/grammar.json"]
        self.assertEqual(invoke(self, "outside_scope", allowed + other), sorted(other))


class W39Ledger(unittest.TestCase):
    def test_only_three_new_rows_and_four_rebindings_preserve_history_and_hash_domains(self):
        self.assertIn("ledger_errors", CHECK, "W39 ledger guard has not been implemented")
        source, russian = b"source\r\n", "текст\n".encode()
        fields = {"coverage": "complete", "reviewStatus": "accepted", "sourceCommit": CHECK["SOURCE"],
                  "sourceRawSha256": sha256(source).hexdigest(),
                  "sourceSha256": sha256(b"source\n").hexdigest()}
        old = {"checkpoint": None, "records": [{"path": "words/本.md", "reviewStatus": "accepted"}]}
        for path in CHECK["OWNERS"]:
            old["records"].append({**fields, "path": path, "adaptations": ["old"], "reviewEvidence": ["old"],
                                   "omittedOptionalLinks": ["keep.md"] if path.endswith(".md") else []})
        new = deepcopy(old)
        for row in new["records"][1:]:
            row["adaptations"].append("W39 restoration")
            row["reviewEvidence"].append(CHECK["ACCEPTED"])
        for path in CHECK["NEW"]:
            new["records"].append({**fields, "path": path, "adaptations": ["W39"], "reviewEvidence": [CHECK["ACCEPTED"]],
                                   "omittedOptionalLinks": ["later.md"] if path.endswith(".md") else []})
        inputs = {}
        for row in new["records"][1:]:
            row.update(ruRawSha256=sha256(russian).hexdigest(), ruGitRawSha256=sha256(russian).hexdigest(),
                       ruSha256=sha256(russian).hexdigest())
            inputs[row["path"]] = (source, russian, row["omittedOptionalLinks"])
        self.assertEqual(CHECK["ledger_errors"](old, new, inputs), [])
        for mutate in [
            lambda x: x.update(checkpoint="approved"),
            lambda x: x["records"][0].update(reviewStatus="pending"),
            lambda x: x["records"].reverse(),
            lambda x: x["records"][1].update(sourceCommit="changed"),
            lambda x: x["records"][2].update(reviewEvidence=[CHECK["ACCEPTED"]]),
            lambda x: x["records"][-1].update(sourceRawSha256=sha256(b"source\n").hexdigest()),
            lambda x: x["records"][-1].update(ruRawSha256="bad"),
        ]:
            changed = deepcopy(new)
            mutate(changed)
            with self.subTest(mutate=mutate):
                self.assertTrue(CHECK["ledger_errors"](old, changed, inputs))


REV, REVIEWED, TREE, PUB = "c" * 40, "a" * 40, "e" * 40, "b" * 40


def acceptance_fixture():
    def digest(data):
        return sha256(data).hexdigest()
    paths = (*CHECK["NEW"], *CHECK["OWNERS"])
    source = {p: (f'{{"source": "{p}"}}' if p.endswith(".json") else f"source {p}").encode() + b"\r\n" for p in paths}
    russian = {p: (f'{{"русский": "{p}"}}' if p.endswith(".json") else f"русский {p}").encode() + b"\n" for p in paths}
    prior = {p: f"прежний {p}\n".encode() for p in CHECK["OWNERS"]}
    omissions = {p: [] for p in paths}
    omissions[CHECK["ARTICLE"]] = sorted({url.split("#", 1)[0] for url in CHECK["OMITTED_ARTICLES"]})
    for p in CHECK["RESTORED_ARTICLES"]:
        omissions[p] = ["keep.md"]
    files = {name: f"docs/translation-batches/w39-fixture-{name}" for name in
             ("report.md", "registry.json", "proposal.json", "resolution.json", "provenance.json")}
    sets = {p: [{"exerciseIds": [p], "cueSha256": "0" * 64}] for p in CHECK["SETS"]}
    registry = encoded({"reviewer": "reviewer", "reviewEvidence": ["report.md"], "sets": sets})
    proposal = b'{"exercises": []}\n'
    cue_review = {"reviewer": "reviewer", "reviewedRevision": REVIEWED,
                  "reviewEvidence": [files["report.md"], files["registry.json"]],
                  "derivedFrom": {"path": files["registry.json"], "rawSha256": digest(registry)}, "sets": sets}
    records = {}
    for p in paths:
        records[p] = {"sourceCommit": CHECK["SOURCE"], "sourceRawSha256": digest(source[p]),
                      "sourceSha256": digest(source[p].replace(b"\r\n", b"\n")), "ruRawSha256": digest(russian[p]),
                      "ruGitRawSha256": digest(russian[p]), "ruSha256": digest(russian[p]),
                      "baseReviewedRawSha256": digest(prior[p]) if p in prior else None}
        if omissions[p]:
            records[p]["omittedOptionalLinks"] = omissions[p]
    accepted = {"status": "accepted-for-qualified-source-progress", "sourceCommit": CHECK["SOURCE"],
                "intakeBaseline": CHECK["BASE"], "cueReview": CHECK["CUES"], "reviewedRevision": REVIEWED,
                "reviewedTree": TREE, "controllerResolution": files["resolution.json"],
                "proposal": {"path": files["proposal.json"], "rawBytes": len(proposal), "rawSha256": digest(proposal)},
                "reviewEvidence": [files["provenance.json"]], "records": records}
    objects = {
        ("rev-parse", "--verify", REVIEWED + "^{commit}"): (REVIEWED + "\n").encode(),
        ("rev-parse", "--verify", REVIEWED + "^{tree}"): (TREE + "\n").encode(),
        ("merge-base", REVIEWED, REV): (REVIEWED + "\n").encode(),
        ("show", f"{REV}:{files['registry.json']}"): registry,
        ("show", f"{REV}:{files['proposal.json']}"): proposal,
        **{("show", f"{REVIEWED}:{p}"): russian[p] for p in paths},
    }
    present = {CHECK["ACCEPTED"], CHECK["CUES"], *files.values(), *paths}
    return {"accepted": accepted, "cue_review": cue_review, "objects": objects, "present": present,
            "source": source, "russian": russian, "prior": prior, "omissions": omissions,
            "anchors": {"REVIEWED_HEAD": (REVIEWED, TREE), "CUE_REGISTRY_SHA256": digest(registry)}}


def rehash(fixture, path, data):
    fixture["russian"][path] = data
    fixture["accepted"]["records"][path].update(
        ruRawSha256=sha256(data).hexdigest(), ruGitRawSha256=sha256(data).hexdigest(), ruSha256=sha256(data).hexdigest())


def coherent_other_revision(fixture):
    fixture["accepted"].update(reviewedRevision=PUB, reviewedTree="d" * 40)
    fixture["cue_review"]["reviewedRevision"] = PUB
    fixture["objects"].update({
        ("rev-parse", "--verify", PUB + "^{commit}"): (PUB + "\n").encode(),
        ("rev-parse", "--verify", PUB + "^{tree}"): ("d" * 40 + "\n").encode(),
        ("merge-base", PUB, REV): (PUB + "\n").encode(),
        **{("show", f"{PUB}:{p}"): data for p, data in fixture["russian"].items()}})


def coherent_registry(fixture):
    sets = fixture["cue_review"]["sets"]
    sets[CHECK["SETS"][0]][0]["cueSha256"] = "1" * 64
    registry = encoded({"reviewer": "reviewer", "reviewEvidence": ["report.md"], "sets": sets})
    fixture["objects"][("show", f"{REV}:{fixture['cue_review']['derivedFrom']['path']}")] = registry
    fixture["cue_review"]["derivedFrom"]["rawSha256"] = sha256(registry).hexdigest()


def run_acceptance(test, fixture):
    objects = {**fixture["objects"], ("show", f"{REV}:{CHECK['ACCEPTED']}"): encoded(fixture["accepted"])}
    function = CHECK.get("acceptance_errors")
    test.assertIsNotNone(function, "W39 acceptance binding has not been implemented")
    with patch.dict(function.__globals__, {**fixture["anchors"], "git": lambda *args: objects[args]}):
        return function(REV, fixture["present"], fixture["source"], fixture["russian"], fixture["prior"],
                        fixture["omissions"], fixture["cue_review"])


class W39Acceptance(unittest.TestCase):
    def test_acceptance_and_cue_provenance_are_bound_to_actual_objects(self):
        self.assertEqual(run_acceptance(self, acceptance_fixture()), [])
        new, owner = CHECK["NEW"][0], CHECK["OWNERS"][0]

        def drop(key):
            return lambda f: f["objects"].pop(key)
        for name, mutate in [
            ("acceptance absent", lambda f: f["present"].discard(CHECK["ACCEPTED"])),
            ("learner hash", lambda f: f["accepted"]["records"][new].update(ruRawSha256="0" * 64)),
            ("LF hash", lambda f: f["accepted"]["records"][new].update(ruSha256="0" * 64)),
            ("source hash", lambda f: f["accepted"]["records"][owner].update(sourceRawSha256="0" * 64)),
            ("source commit", lambda f: f["accepted"].update(sourceCommit=CHECK["BASE"])),
            ("base review hash", lambda f: f["accepted"]["records"][owner].update(baseReviewedRawSha256=None)),
            ("missing record", lambda f: f["accepted"]["records"].pop(owner)),
            ("omissions", lambda f: f["omissions"].update({new: []})),
            ("status", lambda f: f["accepted"].update(status="draft")),
            ("tree", lambda f: f["accepted"].update(reviewedTree="f" * 40)),
            ("unreadable revision", drop(("rev-parse", "--verify", REVIEWED + "^{commit}"))),
            ("not ancestor", lambda f: f["objects"].update({("merge-base", REVIEWED, REV): (PUB + "\n").encode()})),
            ("reviewed bytes", lambda f: f["objects"].update({("show", f"{REVIEWED}:{new}"): b"other\n"})),
            ("evidence absent", lambda f: f["accepted"]["reviewEvidence"].append("docs/translation-batches/w39-gone.md")),
            ("resolution absent", lambda f: f["present"].discard(f["accepted"]["controllerResolution"])),
            ("proposal hash", lambda f: f["accepted"]["proposal"].update(rawSha256="0" * 64)),
            ("cue revision", lambda f: f["cue_review"].update(reviewedRevision=PUB)),
            ("cue evidence absent", lambda f: f["present"].discard(f["cue_review"]["reviewEvidence"][0])),
            ("derived hash", lambda f: f["cue_review"]["derivedFrom"].update(rawSha256="0" * 64)),
            ("derived not evidence", lambda f: f["cue_review"]["reviewEvidence"].pop()),
            ("derived sets", lambda f: f["cue_review"]["sets"][CHECK["SETS"][0]][0].update(cueSha256="1" * 64)),
            ("missing cue review", lambda f: f.update(cue_review=None)),
            ("coherent unreviewed learner bytes", lambda f: rehash(f, new, "непроверенный текст\n".encode())),
            ("coherent other reviewed revision", coherent_other_revision),
            ("coherent rewritten reviewer registry", coherent_registry),
        ]:
            fixture = acceptance_fixture()
            mutate(fixture)
            with self.subTest(name=name):
                self.assertTrue(run_acceptance(self, fixture))

    def test_snapshot_ledger_is_not_verified_without_the_bound_acceptance_record(self):
        snapshot = CHECK["snapshot"]
        old_tracking = {"records": [{"path": p, "omittedOptionalLinks": ["keep.md", "japanese-actions-states-and-time.md"]}
                                    for p in CHECK["RESTORED_ARTICLES"]]}

        def objects(fixture, accepted_present=True):
            listed = fixture["present"] if accepted_present else fixture["present"] - {CHECK["ACCEPTED"]}
            result = {
                **fixture["objects"],
                ("rev-parse", "--verify", "HEAD^{commit}"): (REV + "\n").encode(),
                ("ls-tree", "-r", "--name-only", "-z", REV): "\0".join(sorted(listed)).encode(),
                ("show", f"{REV}:{CHECK['SCOPE']}"): encoded({"publicationBaselineCommit": PUB}),
                ("rev-parse", "--verify", PUB + "^{commit}"): (PUB + "\n").encode(),
                ("merge-base", CHECK["BASE"], PUB): (CHECK["BASE"] + "\n").encode(),
                ("merge-base", PUB, REV): (PUB + "\n").encode(),
                ("ls-tree", "-r", "--name-only", "-z", PUB): b"",
                ("diff", "--name-only", "-z", CHECK["BASE"], PUB): b"",
                ("diff", "--no-renames", "--name-only", "-z", PUB, REV): b"",
                ("show", f"{REV}:{CHECK['CUES']}"): encoded(fixture["cue_review"]),
                ("show", f"{PUB}:{CHECK['TRACKING']}"): encoded(old_tracking),
                ("show", f"{REV}:{CHECK['TRACKING']}"): encoded(old_tracking),
                ("show", f"{REV}:{CHECK['ACCEPTED']}"): encoded(fixture["accepted"]),
            }
            for p in fixture["source"]:
                result[("show", f"{CHECK['SOURCE']}:{p}")] = fixture["source"][p]
                result[("show", f"{REV}:{p}")] = fixture["russian"][p]
            for p, data in fixture["prior"].items():
                result[("show", f"{CHECK['BASE']}:{p}")] = result[("show", f"{PUB}:{p}")] = data
            return result
        stubs = {"check_set": lambda *args: ({}, []), "article_errors": lambda *args: [],
                 "span_change_errors": lambda *args: [], "ledger_errors": lambda *args: [],
                 "COMMON": {"groups_at": lambda *args: set()},
                 "REUSE": {"restored_article_errors": lambda *args: [], "restored_set_bytes_errors": lambda *args: []}}
        changed, coherent, registry = acceptance_fixture(), acceptance_fixture(), acceptance_fixture()
        changed["accepted"]["records"][CHECK["NEW"][0]]["ruRawSha256"] = "0" * 64
        rehash(coherent, CHECK["NEW"][0], "непроверенный текст\n".encode())
        coherent_registry(registry)
        bound = acceptance_fixture()
        for name, fixture, accepted_present, verified in [
            ("bound", bound, True, True), ("absent", bound, False, False), ("changed hash", changed, True, False),
            ("coherent unreviewed learner bytes", coherent, True, False),
            ("coherent rewritten reviewer registry", registry, True, False),
        ]:
            table = objects(fixture, accepted_present)
            with self.subTest(name=name), patch.dict(snapshot.__globals__, {
                    **stubs, **bound["anchors"], "git": lambda *args: table[args]}):
                report = snapshot("HEAD", ledger=True)
                self.assertIs(report["verifiedLedger"], verified, report["errors"])
                self.assertEqual(not report["errors"], verified)

if __name__ == "__main__":
    unittest.main()
