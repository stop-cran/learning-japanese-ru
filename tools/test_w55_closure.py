"""Hermetic W55 source, operation, owner and adoption boundaries."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/translation-batches/w55-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
SET = "grammar/tendency-noun-suffixes.json"
ARTICLE = "articles/tendency-and-noun-suffixes.md"
OWNER = "articles/ease-methods-and-descriptive-forms.md"
NEW = (ARTICLE, SET)
RUNTIME = (*NEW, OWNER)
TARGET = "tendency-and-noun-suffixes.md"
ACCEPTED = "docs/translation-batches/w55-grammar-reviewed-source.json"
CUES = "docs/translation-batches/w55-cue-review.json"
PHRASES = ("склонности, состоянии\nи суффиксах, образующих существительные",
           "склонности, состоянии и суффиксах, образующих существительные")
EN_ENDINGS = " Add がち, 気味（ぎみ） or っぽい, plus any ending the slot needs (だ, な, の, に, で, く, くて)."
RU_ENDINGS = " Добавьте がち, 気味（ぎみ） или っぽい и нужное окончание (だ, な, の, に, で, く, くて)."
ATARI_EN = ("What does あたり mean here? Answer 割合（わりあい, a rate per unit） "
            "or 近く（ちかく, approximately; near a time or place）.")
ATARI_RU = ("Определите значение あたり здесь. Ответьте 割合（わりあい, в расчёте на единицу） "
            "или 近く（ちかく, приблизительно; около определённого времени или места）.")


def invoke(test, name, *args):
    test.assertTrue(name in CHECK, f"W55 {name} behavior has not been implemented")
    return CHECK[name](*args)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def cue_rows(rows):
    before = {"exercises": [
        {"id": identity, "relationship": relation, "translation": en,
         "acceptedAnswers": answers, "options": [{"label": value} for value in labels]}
        for identity, relation, en, ru, answers, labels in rows]}
    after = deepcopy(before)
    for item, row in zip(after["exercises"], rows):
        item["translation"] = row[3]
    return before, after


def grammar_fixture():
    source = {
        "schemaVersion": 1, "id": "tendency-noun-suffixes", "title": "Tendency",
        "article": ARTICLE,
        "constructions": [{"id": "gimi", "label": "A slight state"}],
        "relationships": [{"id": "tendency", "label": "State", "constructions": ["gimi"]}],
        "introductionGroups": [{
            "id": "tendency-noun-suffixes-tendency", "label": "State",
            "requires": [], "facets": [{"id": "gimi", "label": "State"}],
            "members": [{"exerciseId": "gimi-weight", "facetId": "gimi", "exampleKey": "weight"}],
            "next": [{"groupId": "tendency-noun-suffixes-tendency", "importance": 1, "reason": "Revisit"}],
        }],
        "exercises": [{
            "id": "gimi-weight", "jlpt": 3, "target": "gimi", "relationship": "tendency",
            "prompt": "私は____。", "translation": "Base: 太る（ふとる, put on weight）." + EN_ENDINGS + " Use the plain past.",
            "evidence": "One weighing", "explanation": "A current slight state", "answer": "gimi",
            "acceptedAnswers": ["太り気味だった", "ふとりぎみだった"],
            "options": [{"id": "gimi", "label": "太り気味だった", "rationale": "A slight state"},
                        {"id": "gachi", "label": "太りがちだった", "rationale": "A tendency"}],
            "vocabulary": {"schemaVersion": 1, "promptSha256": sha256("私は____。".encode()).hexdigest(),
                           "spans": [{"start": 0, "end": 1, "text": "私", "reading": "わたし",
                                      "headword": "私", "gloss": "I"}]},
        }],
    }
    russian = deepcopy(source)
    translations = {"Tendency": "Склонность", "A slight state": "Слабый признак состояния",
                    "State": "Состояние", "Revisit": "Повторите", "One weighing": "Одно взвешивание",
                    "A current slight state": "Слабый признак нынешнего состояния", "A tendency": "Склонность",
                    "I": "я"}

    def localize(value):
        if isinstance(value, dict):
            return {key: localize(item) for key, item in value.items()}
        if isinstance(value, list):
            return [localize(item) for item in value]
        return translations.get(value, value) if isinstance(value, str) else value

    russian = localize(russian)
    russian["exercises"][0]["translation"] = (
        "Образуйте от 太る（ふとる, полнеть）." + RU_ENDINGS + " Используйте простое прошедшее время.")
    return source, russian


class W55Cues(unittest.TestCase):
    def test_formation_keeps_readings_endings_and_plain_past_without_the_answer(self):
        source, russian = grammar_fixture()
        self.assertEqual(invoke(self, "cue_problems", SET, source, russian), [])
        for old, new in [("Образуйте", "Определите"), ("ふとる", "ふとった"),
                         ("くて", "く"), ("прошедшее", "непрошедшее"),
                         ("простое", "вежливое")]:
            altered = deepcopy(russian)
            altered["exercises"][0]["translation"] = altered["exercises"][0]["translation"].replace(old, new)
            with self.subTest(old=old):
                self.assertTrue(invoke(self, "cue_problems", SET, source, altered))
        russian["exercises"][0]["translation"] += " Ответ: 太り気味だった."
        self.assertTrue(invoke(self, "cue_problems", SET, source, russian))

    def test_atari_category_labels_are_allowed_only_for_the_interpretation_operation(self):
        source, russian = cue_rows([
            ("atari-one", "atari-meaning", ATARI_EN, ATARI_RU, ["割合", "わりあい"], ["割合", "近く"]),
            ("atari-two", "atari-meaning", ATARI_EN, ATARI_RU, ["近く", "ちかく"], ["割合", "近く"]),
        ])
        self.assertEqual(invoke(self, "cue_problems", SET, source, russian), [])
        for old, new in [("Определите", "Образуйте"), ("в расчёте на единицу", "около места"),
                         ("приблизительно; около определённого времени или места", "в расчёте на единицу")]:
            altered = deepcopy(russian)
            for item in altered["exercises"]:
                item["translation"] = item["translation"].replace(old, new)
            with self.subTest(old=old):
                self.assertTrue(invoke(self, "cue_problems", SET, source, altered))

    def test_noun_and_fixed_condemnation_operations_retain_their_instruction(self):
        source, russian = cue_rows([
            ("mi-painkiller", "mi-or-sa", "Base: 痛い（いたい, painful）. Make a noun with み or さ.",
             "Образуйте существительное от 痛い（いたい, болезненный） с помощью み или さ.",
             ["痛み", "いたみ"], ["痛み", "痛さ"]),
            ("gatai-unforgivable-act", "difficulty",
             "Base: 許す（ゆるす, forgive）. Complete the fixed phrase used to condemn an act. Add がたい or にくい.",
             "Образуйте от 許す（ゆるす, прощать） устойчивое выражение для осуждения поступка. Добавьте がたい или にくい.",
             ["許しがたい"], ["許しがたい", "許しにくい"]),
        ])
        self.assertEqual(invoke(self, "cue_problems", SET, source, russian), [])
        for index, old, new in ((0, "существительное", "прилагательное"),
                                (1, "для осуждения поступка", "")):
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            self.assertTrue(invoke(self, "cue_problems", SET, source, changed))

    def test_source_cue_partitions_cannot_split_or_merge(self):
        rows = [
            ("one", "atari-meaning", ATARI_EN, ATARI_RU, ["割合"], ["割合", "近く"]),
            ("two", "atari-meaning", ATARI_EN, ATARI_RU, ["近く"], ["割合", "近く"]),
        ]
        source, russian = cue_rows(rows)
        russian["exercises"][1]["translation"] += " Внимательно."
        self.assertTrue(invoke(self, "cue_problems", SET, source, russian))
        source["exercises"][1]["translation"] += " Please."
        russian["exercises"][1]["translation"] = ATARI_RU
        self.assertTrue(invoke(self, "cue_problems", SET, source, russian))


class W55ImmutableScope(unittest.TestCase):
    def test_projection_rejects_changed_japanese_accepted_strings_options_and_next(self):
        source, russian = grammar_fixture()
        available = {"tendency-noun-suffixes-tendency"}
        report, errors = invoke(self, "check_set", SET, source, russian, [], available)
        self.assertEqual(errors, [])
        self.assertEqual(report["acceptedAnswers"], 2)
        for field, replacement in [("prompt", "彼は____。"), ("acceptedAnswers", ["太り気味だった"]),
                                   ("answer", "gachi"), ("options", list(reversed(russian["exercises"][0]["options"])))]:
            changed = deepcopy(russian)
            changed["exercises"][0][field] = replacement
            with self.subTest(field=field):
                self.assertTrue(invoke(self, "check_set", SET, source, changed, [], available)[1])
        changed = deepcopy(russian)
        changed["introductionGroups"][0]["next"] = []
        self.assertTrue(invoke(self, "check_set", SET, source, changed, [], available)[1])
        self.assertTrue(invoke(self, "check_set", SET, source, russian, [], set())[1])

    def test_source_word_links_and_unregistered_span_changes_are_not_allowed(self):
        source, russian = grammar_fixture()
        russian["exercises"][0]["vocabulary"]["spans"][0]["word"] = "私"
        self.assertTrue(invoke(self, "check_set", SET, source, russian, [], {"tendency-noun-suffixes-tendency"})[1])
        change = {"exerciseId": "gimi-weight", "op": "remove",
                  "span": {"start": 0, "end": 1, "text": "私"}}
        self.assertTrue(invoke(self, "span_change_errors", {SET: [change]}, False))
        self.assertTrue(invoke(self, "span_change_errors", {"grammar/other.json": []}, False))
        self.assertTrue(invoke(self, "span_change_errors", {SET: []}, True))

    def test_answer_bearing_removal_is_exact_and_does_not_remove_other_occurrences(self):
        span = {"start": 12, "end": 14, "text": "よく", "reading": "よく",
                "headword": "よく", "gloss": "often"}
        identity = "tendency-noun-suffixes-gachi-sickly-child"
        source = {"exercises": [
            {"id": identity, "vocabulary": {"spans": [deepcopy(span)]}},
            {"id": "retaining-control", "vocabulary": {"spans": [deepcopy(span)]}},
        ]}
        original = deepcopy(source)
        change = {"exerciseId": identity, "op": "remove", "span": deepcopy(span),
                  "reason": "Frequency gives the tested distinction.", "finding": "W55-F1"}
        adjusted, errors = invoke(self, "adjusted_source", SET, source, [change], set())
        self.assertEqual(errors, [])
        self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"], [])
        self.assertEqual(adjusted["exercises"][1]["vocabulary"]["spans"], [span])
        self.assertEqual(source, original)
        self.assertTrue(invoke(self, "span_change_errors", {SET: [change]}, True))
        for field, value in (("exerciseId", "retaining-control"), ("reason", ""), ("finding", "")):
            altered = deepcopy(change)
            altered[field] = value
            with self.subTest(field=field):
                self.assertTrue(invoke(self, "adjusted_source", SET, source, [altered], set())[1])
        for field, value in (("gloss", "часто"), ("reading", "よい"), ("end", 15)):
            altered = deepcopy(change)
            altered["span"][field] = value
            with self.subTest(spanField=field):
                self.assertTrue(invoke(self, "adjusted_source", SET, source, [altered], set())[1])
        self.assertTrue(invoke(self, "adjusted_source", SET, source, [change, change], set())[1])

    def test_added_lexical_hint_requires_the_exact_reviewed_fields_without_a_button(self):
        identity = "tendency-noun-suffixes-gatai-undeniable-fact"
        kept = {"start": 0, "end": 2, "text": "現場", "reading": "げんば",
                "headword": "現場", "gloss": "scene"}
        added = {"start": 16, "end": 18, "text": "いた", "reading": "いた",
                 "headword": "いる", "gloss": "находиться (здесь — прошедшее время)"}
        source = {"exercises": [{"id": identity, "vocabulary": {"spans": [kept]}}]}
        change = {"exerciseId": identity, "op": "add", "span": deepcopy(added),
                  "reason": "Missing lexical presence verb.", "finding": "W55-F3"}
        adjusted, errors = invoke(self, "adjusted_source", SET, source, [change], set())
        self.assertEqual(errors, [])
        self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"], [kept, added])
        for field, value in (("reading", "いった"), ("headword", "行く"), ("gloss", "находилась"),
                             ("word", "いる"), ("start", 15), ("end", 19)):
            altered = deepcopy(change)
            altered["span"][field] = value
            with self.subTest(field=field):
                self.assertTrue(invoke(self, "adjusted_source", SET, source, [altered], set())[1])

    def test_auxiliary_gloss_is_corrected_without_changing_lexical_receipt(self):
        source, russian = grammar_fixture()
        source_template, russian_template = source["exercises"][0], russian["exercises"][0]
        source["exercises"], russian["exercises"] = [], []
        examples = [
            ("tendency-noun-suffixes-gata-blood-type", "____を調べてもらった。", 8, 12,
             "получать (услугу); здесь — прошедшее время"),
            ("tendency-noun-suffixes-mi-painkiller", "歯医者で、____止めの薬をもらった。", 14, 18, "получить"),
        ]
        for identity, prompt, start, end, gloss in examples:
            for data, template, text in ((source, source_template, "receive"), (russian, russian_template, gloss)):
                exercise = deepcopy(template)
                exercise.update(id=identity, prompt=prompt, vocabulary={
                    "schemaVersion": 1, "promptSha256": sha256(prompt.encode()).hexdigest(),
                    "spans": [{"start": start, "end": end, "text": "もらった", "reading": "もらった",
                               "headword": "もらう", "gloss": text}],
                })
                data["exercises"].append(exercise)
        available = {"tendency-noun-suffixes-tendency"}
        self.assertEqual(invoke(self, "check_set", SET, source, russian, [], available)[1], [])
        for index, gloss in ((0, "получить"), (1, examples[0][-1])):
            altered = deepcopy(russian)
            altered["exercises"][index]["vocabulary"]["spans"][0]["gloss"] = gloss
            with self.subTest(index=index):
                self.assertTrue(invoke(self, "check_set", SET, source, altered, [], available)[1])
        altered = deepcopy(russian)
        altered["exercises"][0]["vocabulary"]["spans"] = []
        self.assertTrue(invoke(self, "check_set", SET, source, altered, [], available)[1])

    def test_reviewed_cue_bytes_and_exact_membership_are_bound(self):
        source, russian = grammar_fixture()
        registry = [{"exerciseIds": ["gimi-weight"],
                     "cueSha256": sha256(russian["exercises"][0]["translation"].encode()).hexdigest()}]
        self.assertEqual(invoke(self, "check_set", SET, source, russian, [], {"tendency-noun-suffixes-tendency"}, registry)[1], [])
        registry[0]["exerciseIds"].append("gimi-weight")
        self.assertTrue(invoke(self, "check_set", SET, source, russian, [], {"tendency-noun-suffixes-tendency"}, registry)[1])

    def test_exact_two_wrappers_include_a_multiline_label(self):
        base = ("До " + PHRASES[0] + ".\nПосле " + PHRASES[1] + ".\n").encode()
        source = ("[topic](" + TARGET + "#8-がたい-and-にくい)\n[topic](" +
                  TARGET + "#3-み-and-さ)\n").encode()
        final = base
        for phrase in PHRASES:
            final = final.replace(phrase.encode(), f"[{phrase}]({TARGET})".encode())
        self.assertEqual(invoke(self, "owner_errors", OWNER, source, base, final), [])
        for altered in (
            final.replace(f"[{PHRASES[0]}]({TARGET})".encode(), PHRASES[0].encode()),
            final + f"\n[ещё]({TARGET})\n".encode(),
            final.replace("До ".encode(), "Перед ".encode()),
            final.replace(PHRASES[0].encode(), PHRASES[0].replace("\n", " ").encode()),
        ):
            with self.subTest(altered=altered):
                self.assertTrue(invoke(self, "owner_errors", OWNER, source, base, altered))

    def test_article_keeps_all_ordered_links_except_the_exact_seven_omissions(self):
        omitted = [
            "nouns-from-verbs-and-adjectives.md", "noun-descriptions-and-activities.md",
            "nouns-from-verbs-and-adjectives.md", "occupation-and-role-endings.md",
            "degree-excess-and-addition.md", "change-phases-and-trends.md", "compound-verb-endings.md",
        ]
        source = "# Title\n## Related articles\nがち、気味。\n[Present](ease-methods-and-descriptive-forms.md)\n"
        source += "".join(f"[Topic]({url})\n" for url in omitted)
        source += "[Source](https://bunpro.jp/grammar_points/がち)\n"
        russian = "# Склонность\n## Связанные темы\nがち、気味。\n[Тема](ease-methods-and-descriptive-forms.md)\n"
        russian += "Тема\n" * 7 + "[Источник](https://bunpro.jp/grammar_points/がち)\n"
        self.assertEqual(invoke(self, "article_errors", source, russian, {ARTICLE, OWNER}), [])
        self.assertTrue(invoke(self, "article_errors", source, russian, {ARTICLE, OWNER, "articles/compound-verb-endings.md"}))
        for altered in (russian.replace("気味", "ぎみ"), russian.replace("## Связанные", "### Связанные"),
                        russian.replace("https://bunpro.jp", "https://example.com"),
                        russian + "[Лишнее](nouns-from-verbs-and-adjectives.md)\n"):
            self.assertTrue(invoke(self, "article_errors", source, altered, {ARTICLE, OWNER}))

    def test_fourth_runtime_file_and_non_wave_support_file_are_rejected(self):
        self.assertEqual(invoke(self, "outside_scope", [*RUNTIME, "manifest.json", CUES,
                                                       "tools/test_w55_closure.py"]), [])
        self.assertEqual(invoke(self, "outside_scope", ["words/訳.md", "tools/grammar_vocabulary.py"]),
                         ["tools/grammar_vocabulary.py", "words/訳.md"])


def provenance_fixture():
    reviewer, revision, tree = "independent-reviewer", "a" * 40, "b" * 40
    registry = {"reviewer": reviewer, "reviewedRevision": revision, "reviewedTree": tree, "sets": {SET: []}}
    registry_path = "docs/translation-batches/w55-reviewer-cues-001.json"
    proposal_path = "docs/translation-batches/w55-vocabulary-proposal-001.json"
    evidence = "docs/translation-batches/w55-learner-review-001.md"
    resolution = "docs/translation-batches/w55-controller-resolution-001.json"
    proposal = encoded({"reviewer": reviewer, "exercises": []})
    raw_registry = encoded(registry)
    pin = {"reviewer": reviewer, "revision": revision, "tree": tree,
           "proposalSha256": sha256(proposal).hexdigest(), "cueRegistrySha256": sha256(raw_registry).hexdigest()}
    receipt = {"status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE,
               "cueReview": CUES, "reviewedRevision": revision, "reviewedTree": tree,
               "reviewEvidence": [evidence], "controllerResolution": resolution,
               "proposal": {"path": proposal_path, "rawBytes": len(proposal), "rawSha256": pin["proposalSha256"]}}
    cues = {**registry, "reviewEvidence": [evidence, registry_path],
            "derivedFrom": {"path": registry_path, "rawSha256": pin["cueRegistrySha256"]}}
    files = {p: b"reviewed Russian bytes" for p in RUNTIME}
    reviewed = {"revision": revision, "tree": tree, "ancestor": True, "files": dict(files)}
    artifacts = {evidence: b"review", resolution: b"{}", proposal_path: proposal, registry_path: raw_registry}
    return receipt, cues, artifacts, reviewed, files, pin


class W55Adoption(unittest.TestCase):
    def test_omission_accounting_counts_reading_strings_not_categories(self):
        records = [
            {"omittedOptionalLinks": ["one.md", "two.md"], "omittedQuizExclusions": ["一"],
             "omittedQuizReadings": {"quizKunyomi": ["ひた.す", "ひた.る"]}},
            {"omittedOptionalLinks": ["three.md"], "omittedQuizExclusions": ["二", "三"],
             "omittedQuizReadings": {"quizOnyomi": ["セン"], "quizKunyomi": ["あさ.い"]}},
            {"omittedOptionalLinks": [], "omittedQuizExclusions": [],
             "omittedQuizReadings": {"quizOnyomi": []}},
            {},
        ]
        expected = {"omittedOptionalLinks": [3, 2], "omittedQuizExclusions": [3, 2],
                    "omittedQuizReadings": [4, 2]}
        self.assertEqual(invoke(self, "omission_counts", records), expected)
        self.assertEqual(invoke(self, "omission_counts", []),
                         {key: [0, 0] for key in expected})

    def test_tracking_retains_history_and_only_appends_the_two_new_objects(self):
        old = {"schemaVersion": 1, "records": [
            {"path": "words/既存.md", "reviewStatus": "accepted"},
            {"path": OWNER, "sourceCommit": "old-source", "sourceRawSha256": "old-raw",
             "coverage": "complete", "reviewStatus": "accepted",
             "sourceSha256": "old-lf", "adaptations": ["old adaptation"], "reviewEvidence": ["old review"],
             "omittedOptionalLinks": [TARGET, "another-topic.md"]},
        ]}
        new = deepcopy(old)
        new["records"][1]["adaptations"].append("Two wrappers")
        new["records"][1]["reviewEvidence"].append(ACCEPTED)
        inputs = {}
        for path in RUNTIME:
            source, russian = ("source:" + path).encode(), ("русский:" + path).encode()
            omissions = ["another-topic.md"] if path == OWNER else []
            inputs[path] = (source, russian, omissions)
            row = new["records"][1] if path == OWNER else {"path": path, "reviewEvidence": [ACCEPTED]}
            row.update(coverage="complete", reviewStatus="accepted", ruRawSha256=sha256(russian).hexdigest(),
                       ruGitRawSha256=sha256(russian).hexdigest(), ruSha256=sha256(russian).hexdigest(),
                       omittedOptionalLinks=omissions)
            if path in NEW:
                row.update(sourceCommit=SOURCE, sourceRawSha256=sha256(source).hexdigest(),
                           sourceSha256=sha256(source).hexdigest())
                new["records"].append(row)
        self.assertEqual(invoke(self, "ledger_errors", old, new, inputs), [])
        for index, field, value in ((0, "reviewStatus", "pending"), (1, "sourceCommit", SOURCE),
                                    (1, "reviewEvidence", [ACCEPTED]), (2, "ruRawSha256", "stale")):
            changed = deepcopy(new)
            changed["records"][index][field] = value
            self.assertTrue(invoke(self, "ledger_errors", old, changed, inputs))
        changed = deepcopy(new)
        changed["records"][-2:] = list(reversed(changed["records"][-2:]))
        self.assertTrue(invoke(self, "ledger_errors", old, changed, inputs))

    def test_adoption_requires_independent_pin_and_actual_reviewed_bytes(self):
        args = provenance_fixture()
        self.assertEqual(invoke(self, "provenance_errors", *args), [])
        self.assertTrue(invoke(self, "provenance_errors", *args[:-1], None))
        for field, value in (("tree", "c" * 40), ("revision", "d" * 40), ("ancestor", False)):
            changed = deepcopy(args)
            changed[3][field] = value
            self.assertTrue(invoke(self, "provenance_errors", *changed))
        changed = deepcopy(args)
        changed[4][ARTICLE] = b"unreviewed correction"
        self.assertTrue(invoke(self, "provenance_errors", *changed))

    def test_derived_registry_attribution_is_checked_not_only_copied_into_receipt(self):
        args = provenance_fixture()
        registry_path = args[1]["derivedFrom"]["path"]
        for field, value in (("reviewer", "author"), ("reviewedRevision", "c" * 40), ("reviewedTree", "d" * 40)):
            changed = deepcopy(args)
            registry = json.loads(changed[2][registry_path])
            registry[field] = value
            raw = encoded(registry)
            changed[2][registry_path] = raw
            changed[5]["cueRegistrySha256"] = sha256(raw).hexdigest()
            changed[1]["derivedFrom"]["rawSha256"] = sha256(raw).hexdigest()
            self.assertTrue(invoke(self, "provenance_errors", *changed))

    def test_missing_evidence_or_changed_proposal_cannot_be_adopted(self):
        args = provenance_fixture()
        changed = deepcopy(args)
        del changed[2][changed[0]["reviewEvidence"][0]]
        self.assertTrue(invoke(self, "provenance_errors", *changed))
        changed = deepcopy(args)
        changed[2][changed[0]["proposal"]["path"]] = b"{}"
        self.assertTrue(invoke(self, "provenance_errors", *changed))

    def test_acceptance_must_cover_exactly_the_three_runtime_bindings(self):
        records = {p: {"sourceCommit": SOURCE, "ruRawSha256": sha256(p.encode()).hexdigest()} for p in RUNTIME}
        receipt = {"records": deepcopy(records)}
        self.assertEqual(invoke(self, "acceptance_errors", receipt, records), [])
        receipt["records"][ARTICLE]["ruRawSha256"] = "wrong"
        self.assertTrue(invoke(self, "acceptance_errors", receipt, records))
        receipt = {"records": deepcopy(records)}
        receipt["records"]["words/訳.md"] = {}
        self.assertTrue(invoke(self, "acceptance_errors", receipt, records))


if __name__ == "__main__":
    unittest.main()
