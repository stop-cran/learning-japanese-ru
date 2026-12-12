"""W41 operation, vocabulary, owner-byte and adoption boundaries."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/translation-batches/w41-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}


def invoke(test, name, *args):
    test.assertTrue(name in CHECK, f"W41 {name} behavior has not been implemented")
    return CHECK[name](*args)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def cue_fixture():
    source = {"exercises": [
        {"id": "form", "translation": "Use the basic たら form of 読む (よむ).",
         "options": [{"label": "読んだら"}, {"label": "読まなかったら"}]},
        {"id": "time", "translation": "Choose the dictionary or た form of 行く (いく) before なら.",
         "options": [{"label": "行く"}, {"label": "行った"}]},
        {"id": "polarity", "translation": "Complete a condition after 会員; do not repeat 会員. Use なら/場合.",
         "options": [{"label": "なら"}, {"label": "でなければ"}]},
        {"id": "transfer", "translation": "Restate the timing. Choose 着いたら / 着かなかったら.",
         "options": [{"label": "着いたら"}, {"label": "着かなかったら"}]},
    ]}
    russian = deepcopy(source)
    for row, cue in zip(russian["exercises"], (
        "Образуйте простую форму たら от 読む (よむ).",
        "Выберите словарную форму или форму た глагола 行く (いく) перед なら.",
        "Образуйте условие после 会員; не повторяйте 会員. Используйте なら/場合.",
        "Выберите фрагмент: 着いたら / 着かなかったら.",
    )):
        row["translation"] = cue
    return source, russian


def provenance_fixture():
    head, tree = "a" * 40, "b" * 40
    report_path = "docs/translation-batches/w41-learner-review-001.md"
    registry_path = "docs/translation-batches/w41-reviewer-cues-001.json"
    proposal_path = "docs/translation-batches/w41-vocabulary-proposal-001.json"
    registry = {"reviewedRevision": head, "sets": {"grammar/conditionals-core.json": [
        {"exerciseIds": ["one"], "cueSha256": sha256("Образуйте.".encode()).hexdigest()}]}}
    registry_raw = encoded(registry)
    proposal = b'{"reviewer":"independent","exercises":[]}\n'
    artifacts = {report_path: b"bounded learner acceptance\n", registry_path: registry_raw, proposal_path: proposal}
    receipt = {
        "status": "accepted-for-qualified-source-progress", "sourceCommit": CHECK["SOURCE"],
        "cueReview": CHECK["CUES"], "reviewedRevision": head, "reviewedTree": tree,
        "reviewEvidence": [report_path], "controllerResolution": report_path,
        "proposal": {"path": proposal_path, "rawBytes": len(proposal), "rawSha256": sha256(proposal).hexdigest()},
    }
    cue_review = {
        "reviewer": "independent", "reviewedRevision": head,
        "reviewEvidence": [report_path, registry_path],
        "derivedFrom": {"path": registry_path, "rawSha256": sha256(registry_raw).hexdigest()},
        "sets": deepcopy(registry["sets"]),
    }
    russian = {"grammar/conditionals-core.json": b"reviewed learner bytes\n"}
    reviewed = {"revision": head, "tree": tree, "ancestor": True, "files": deepcopy(russian)}
    pin = {"revision": head, "tree": tree, "cueRegistrySha256": sha256(registry_raw).hexdigest(),
           "proposalSha256": sha256(proposal).hexdigest()}
    return receipt, cue_review, artifacts, reviewed, russian, pin


class W41Cues(unittest.TestCase):
    def test_formation_does_not_require_assembled_answers_but_selection_stays_selection(self):
        source, russian = cue_fixture()
        self.assertEqual(invoke(self, "cue_problems", "grammar/conditionals-core.json", source, russian), [])
        for index, old, new in [
            (0, "Образуйте", "Выберите"), (1, "Выберите", "Образуйте"),
            (2, "Образуйте", "Выберите"), (3, "Выберите", "Образуйте"),
            (0, "(よむ)", ""), (3, "着いたら / 着かなかったら", "着かなかったら / 着いたら"),
        ]:
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(index=index, old=old):
                self.assertTrue(invoke(self, "cue_problems", "grammar/conditionals-core.json", source, changed))

    def test_unregistered_operation_and_added_assembled_form_are_rejected(self):
        source, russian = cue_fixture()
        source["exercises"][0]["translation"] = "Invent a task using 読む."
        self.assertTrue(invoke(self, "cue_problems", "grammar/conditionals-core.json", source, russian))
        source, russian = cue_fixture()
        russian["exercises"][0]["translation"] += " Ответ: 読んだら."
        self.assertTrue(invoke(self, "cue_problems", "grammar/conditionals-core.json", source, russian))

    def test_final_registry_binds_actual_membership_and_decoded_cue_bytes(self):
        _, russian = cue_fixture()
        registry = [{"exerciseIds": [e["id"]], "cueSha256": sha256(e["translation"].encode()).hexdigest()}
                    for e in russian["exercises"]]
        self.assertEqual(invoke(self, "accepted_cue_errors", russian, registry), [])
        for mutate in [
            lambda r: r.pop(),
            lambda r: r[0].update(cueSha256="stale"),
            lambda r: r[0]["exerciseIds"].append("form"),
            lambda r: r[1]["exerciseIds"].append("form"),
        ]:
            changed = deepcopy(registry)
            mutate(changed)
            self.assertTrue(invoke(self, "accepted_cue_errors", russian, changed))
        russian["exercises"][0]["translation"] += " Новая подсказка."
        self.assertTrue(invoke(self, "accepted_cue_errors", russian, registry))


class W41Projection(unittest.TestCase):
    def test_only_learner_text_may_change_and_extra_answer_branches_cannot_appear(self):
        source = {"title": "Lesson", "exercises": [
            {"id": "one", "prompt": "本を____。", "translation": "Use", "answer": "a",
             "acceptedAnswers": ["読む", "よむ"],
             "options": [{"id": "a", "label": "読む", "rationale": "Yes"},
                         {"id": "b", "label": "読んだ", "rationale": "No"}]}],
             "foundationRequirements": {"requires": {"g": []}}}
        russian = deepcopy(source)
        russian["title"] = "Урок"
        russian["exercises"][0]["translation"] = "Образуйте"
        for o in russian["exercises"][0]["options"]:
            o["rationale"] = "Объяснение"
        self.assertEqual(invoke(self, "projection_errors", source, russian), [])
        for mutate in [
            lambda r: r["exercises"][0]["acceptedAnswers"].pop(),
            lambda r: r["exercises"][0]["options"].reverse(),
            lambda r: r["exercises"][0].update(additionalCorrectOptions=[{"label": "読む", "rationale": "Да"}]),
            lambda r: r["foundationRequirements"]["requires"]["g"].append("new-gate"),
            lambda r: r["exercises"][0].update(prompt="本は____。"),
        ]:
            changed = deepcopy(russian)
            mutate(changed)
            self.assertTrue(invoke(self, "projection_errors", source, changed))

    def test_card_button_omission_preserves_local_support_and_requires_exact_source_span(self):
        span = {"start": 0, "end": 1, "text": "本", "reading": "ほん",
                "headword": "本", "gloss": "book", "word": "本"}
        source = {"exercises": [{"id": "x", "vocabulary": {"spans": [span]}}],
                  "introductionGroups": []}
        change = {"exerciseId": "x", "span": span, "finding": "F1", "reason": "card discloses blank"}
        adjusted, errors = invoke(self, "adjusted_source", "grammar/conditionals-core.json",
                                  source, [], [change], set())
        self.assertEqual(errors, [])
        self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"],
                         [{k: v for k, v in span.items() if k != "word"}])
        self.assertEqual(source["exercises"][0]["vocabulary"]["spans"], [span])
        for changes in [
            [{**change, "span": {**span, "end": 2}}],
            [{**change, "finding": ""}],
            [change, change],
        ]:
            self.assertTrue(invoke(self, "adjusted_source", "grammar/conditionals-core.json",
                                   source, [], changes, set())[1])

    def test_whole_span_exception_and_next_availability_are_not_silent_fallbacks(self):
        span = {"start": 0, "end": 2, "text": "毎朝", "reading": "まいあさ", "headword": "毎朝", "gloss": "every morning"}
        source = {"exercises": [{"id": "x", "vocabulary": {"spans": [span]}}],
                  "introductionGroups": [{"id": "a", "next": [{"groupId": "b", "importance": 2, "reason": "Next"}]}]}
        change = {"exerciseId": "x", "op": "remove", "span": span, "finding": "F1", "reason": "evidence"}
        adjusted, errors = invoke(self, "adjusted_source", "grammar/conditionals-core.json",
                                  source, [change], [], {"b"})
        self.assertEqual(errors, [])
        self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"], [])
        self.assertEqual(adjusted["introductionGroups"], source["introductionGroups"])
        self.assertTrue(invoke(self, "adjusted_source", "grammar/conditionals-core.json",
                               source, [], [], set())[1])
        self.assertTrue(invoke(self, "adjusted_source", "grammar/conditionals-core.json",
                               source, [{**change, "span": {**span, "start": 1}}], [], {"b"})[1])
        self.assertTrue(invoke(self, "exception_errors", {"grammar/conditionals-core.json": [change]}, {}, False))
        self.assertTrue(invoke(self, "exception_errors", {}, {"grammar/conditionals-core.json": [change]}, False))
        self.assertEqual(invoke(self, "exception_errors", {}, {}, False), [])

    def test_reviewed_word_omissions_require_exact_occurrences_and_keep_neighboring_links(self):
        core, contexts = "grammar/conditionals-core.json", "grammar/conditionals-contexts.json"
        words = {
            core: [
                {"exerciseId": "cond-form-baai-rain", "span": {
                    "start": 11, "end": 16, "text": "中止します", "word": "中止"}},
                {"exerciseId": "cond-premise-future-visit", "span": {
                    "start": 10, "end": 12, "text": "予定", "word": "予定"}},
            ],
            contexts: [
                {"exerciseId": "cond2-device-press", "span": {
                    "start": 7, "end": 10, "text": "ボタン", "word": "ボタン"}},
                {"exerciseId": "cond2-device-press", "span": {
                    "start": 22, "end": 25, "text": "ボタン", "word": "ボタン"}},
                {"exerciseId": "cond2-trigger-arrival", "span": {
                    "start": 3, "end": 5, "text": "到着", "word": "到着"}},
                {"exerciseId": "cond2-device-not-press", "span": {
                    "start": 20, "end": 23, "text": "ボタン", "word": "ボタン"}},
            ],
        }
        self.assertEqual(invoke(self, "exception_errors", {}, words, True), [])
        for mutate in [
            lambda w: w[core][1].update(exerciseId="cond-positive-time"),
            lambda w: w[contexts][0]["span"].update(end=11),
            lambda w: w[contexts].pop(),
            lambda w: w[core].append(deepcopy(w[core][0])),
        ]:
            changed = deepcopy(words)
            mutate(changed)
            self.assertTrue(invoke(self, "exception_errors", {}, changed, True))


class W41Navigation(unittest.TestCase):
    def test_article_keeps_ordered_links_and_visible_japanese_after_exact_omissions(self):
        source = ("# Lesson\r\n読む\r\n[場合](../words/場合.md)\r\n"
                  "[order](japanese-actions-states-and-time.md#とき-and-relative-event-order)\r\n"
                  "[later](absent.md)\r\n[Source](https://example.com/)\r\n")
        russian = ("# Урок\n読む\n[場合](../words/場合.md)\n"
                   "[порядок](japanese-actions-states-and-time.md)\n"
                   "Позже.\n[Источник](https://example.com/)\n")
        present = {"words/場合.md", "articles/japanese-actions-states-and-time.md"}
        self.assertEqual(invoke(self, "article_errors", source, russian, {"absent.md": 1}, present), [])
        for old, new in [
            ("読む", "読んだ"), ("# Урок", "## Урок"),
            ("https://example.com/", "https://wrong.example/"),
            ("japanese-actions-states-and-time.md)", "japanese-actions-states-and-time.md#other)"),
        ]:
            self.assertTrue(invoke(self, "article_errors", source, russian.replace(old, new),
                                   {"absent.md": 1}, present))
        self.assertTrue(invoke(self, "article_errors", source, russian, {"absent.md": 1},
                               present | {"articles/absent.md"}))

    def test_owner_wrapping_cannot_rewrite_other_words_or_line_endings(self):
        path = "words/場合.md"
        base = "Сопоставляйте с условными конструкциями たら, ば, なら и と.\n".encode()
        final = "Сопоставляйте с [условными конструкциями たら, ば, なら и と](../articles/japanese-conditionals.md).\n".encode()
        self.assertEqual(invoke(self, "owner_errors", path, b"", base, final), [])
        for changed in [final.replace("Сопоставляйте".encode(), "Сравните".encode()), final.replace(b"\n", b"\r\n")]:
            self.assertTrue(invoke(self, "owner_errors", path, b"", base, changed))

    def test_next_restoration_uses_source_order_importance_and_only_translates_new_reason(self):
        path = "grammar/time-linking.json"
        owner = "time-linking-concession-messages"
        target = "conditionals-contexts-timing"
        source = {"introductionGroups": [{"id": owner, "next": [
            {"groupId": target, "importance": 2, "reason": "Reuse"},
            {"groupId": "noni-contrasts-forms", "importance": 2, "reason": "Later"}]}],
                  "exercises": []}
        base = {"introductionGroups": [{"id": owner, "next": []}], "exercises": []}
        final = deepcopy(base)
        final["introductionGroups"][0]["next"] = [{"groupId": target, "importance": 2, "reason": "Сопоставьте события."}]
        self.assertEqual(invoke(self, "owner_errors", path, encoded(source), encoded(base), encoded(final)), [])
        for mutate in [
            lambda x: x["introductionGroups"][0]["next"][0].update(importance=1),
            lambda x: x["introductionGroups"][0]["next"][0].update(reason="Reuse"),
            lambda x: x["exercises"].append({"id": "new"}),
        ]:
            changed = deepcopy(final)
            mutate(changed)
            self.assertTrue(invoke(self, "owner_errors", path, encoded(source), encoded(base), encoded(changed)))
        self.assertTrue(invoke(self, "owner_errors", path, encoded(source), encoded(base),
                               json.dumps(final, ensure_ascii=False).encode()))


class W41Adoption(unittest.TestCase):
    def test_runtime_scope_rejects_w40_paths_and_historical_checker_edits(self):
        good = ["grammar/conditionals-core.json", "grammar/conditionals-contexts.json",
                "articles/japanese-conditionals.md", "articles/about-targets-and-perspectives.md",
                "articles/japanese-listing-and-examples.md", "words/場合.md", "grammar/time-linking.json",
                "docs/translation-batches/w41-cue-review.json", "tools/test_w41_closure.py"]
        bad = ["kanji/井.md", "words/砕く.md", "grammar/n5-actions-time.json",
               "docs/translation-batches/w39-closure-check.py"]
        self.assertEqual(invoke(self, "outside_scope", good + bad), sorted(bad))

    def test_tracking_preserves_old_word_source_and_history_but_appends_only_three_objects(self):
        self.assertIn("ledger_errors", CHECK, "W41 ledger guard has not been implemented")
        source, russian = b"source\r\n", "текст\n".encode()
        fields = {"coverage": "complete", "reviewStatus": "accepted", "sourceCommit": CHECK["SOURCE"],
                  "sourceRawSha256": sha256(source).hexdigest(),
                  "sourceSha256": sha256(b"source\n").hexdigest()}
        old = {"checkpoint": None, "records": [{"path": "words/本.md", "reviewStatus": "accepted"}]}
        for path in CHECK["OWNERS"]:
            old["records"].append({**fields, "path": path, "adaptations": ["old"], "reviewEvidence": ["old"],
                                   "omittedOptionalLinks": ["keep.md"] if path.startswith("articles/") else []})
        old["records"][-2]["sourceCommit"] = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
        new = deepcopy(old)
        for row in new["records"][1:]:
            row["adaptations"].append("W41 restoration")
            row["reviewEvidence"].append(CHECK["ACCEPTED"])
        for path in CHECK["NEW"]:
            new["records"].append({**fields, "path": path, "adaptations": ["W41"],
                                   "reviewEvidence": [CHECK["ACCEPTED"]], "omittedOptionalLinks": []})
        inputs = {}
        for row in new["records"][1:]:
            row.update(ruRawSha256=sha256(russian).hexdigest(), ruGitRawSha256=sha256(russian).hexdigest(),
                       ruSha256=sha256(russian).hexdigest())
            inputs[row["path"]] = (source, russian, row["omittedOptionalLinks"])
        self.assertEqual(CHECK["ledger_errors"](old, new, inputs), [])
        word_index = next(i for i, r in enumerate(new["records"]) if r["path"] == "words/場合.md")
        for mutate in [
            lambda r: r.update(checkpoint="approved"),
            lambda r: r["records"][0].update(reviewStatus="pending"),
            lambda r: r["records"].reverse(),
            lambda r: r["records"][word_index].update(sourceCommit=CHECK["SOURCE"]),
            lambda r: r["records"][1].update(reviewEvidence=[CHECK["ACCEPTED"]]),
            lambda r: r["records"][-1].update(sourceRawSha256=sha256(b"source\n").hexdigest()),
            lambda r: r["records"][-1].update(ruRawSha256="stale"),
        ]:
            changed = deepcopy(new)
            mutate(changed)
            self.assertTrue(CHECK["ledger_errors"](old, changed, inputs))

    def test_acceptance_must_bind_every_runtime_file_not_just_tracking_evidence_names(self):
        records = {"grammar/conditionals-core.json": {"ruRawSha256": "actual"},
                   "words/場合.md": {"ruRawSha256": "wrapper"}}
        receipt = {"records": deepcopy(records)}
        self.assertEqual(invoke(self, "acceptance_errors", receipt, records), [])
        receipt["records"]["words/場合.md"]["ruRawSha256"] = "old"
        self.assertTrue(invoke(self, "acceptance_errors", receipt, records))
        receipt["records"].pop("words/場合.md")
        self.assertTrue(invoke(self, "acceptance_errors", receipt, records))

    def test_acceptance_binds_raw_lf_source_and_owner_baseline_domains(self):
        records = {"words/場合.md": {
            "sourceCommit": "old-source", "sourceRawSha256": sha256(b"source\r\n").hexdigest(),
            "sourceSha256": sha256(b"source\n").hexdigest(),
            "ruRawSha256": sha256(b"new\n").hexdigest(), "ruGitRawSha256": sha256(b"new\n").hexdigest(),
            "ruSha256": sha256(b"new\n").hexdigest(), "baseReviewedRawSha256": sha256(b"old\n").hexdigest(),
            "omittedOptionalLinks": [],
        }}
        receipt = {"records": deepcopy(records)}
        self.assertEqual(invoke(self, "acceptance_errors", receipt, records), [])
        for key, value in [
            ("sourceCommit", "new-source"), ("sourceRawSha256", sha256(b"source\n").hexdigest()),
            ("ruGitRawSha256", "stale"), ("baseReviewedRawSha256", "wrong-owner"),
            ("omittedOptionalLinks", ["invented.md"]),
        ]:
            changed = deepcopy(receipt)
            changed["records"]["words/場合.md"][key] = value
            with self.subTest(key=key):
                self.assertTrue(invoke(self, "acceptance_errors", changed, records))

    def test_acceptance_origin_rejects_rewritten_receipts_and_unreadable_or_missing_evidence(self):
        args = provenance_fixture()
        self.assertEqual(invoke(self, "provenance_errors", *args), [])
        for mutate in [
            lambda a: a[0].update(status="pending"),
            lambda a: a[0].update(reviewedRevision="c" * 40),
            lambda a: a[0].update(reviewedTree="c" * 40),
            lambda a: a[0].update(reviewEvidence=[]),
            lambda a: a[0]["proposal"].update(rawBytes=1),
            lambda a: a[0]["proposal"].update(rawSha256="rewritten"),
            lambda a: a[2].clear(),
            lambda a: a[3].update(ancestor=False),
            lambda a: a[3].update(revision="c" * 40),
            lambda a: a[3].update(files={}),
            lambda a: a[4].update({"grammar/conditionals-core.json": b"changed after review\n"}),
            lambda a: a.__setitem__(5, None),
        ]:
            changed = list(deepcopy(args))
            mutate(changed)
            self.assertTrue(invoke(self, "provenance_errors", *changed))

    def test_cue_registry_cannot_be_replaced_by_self_consistent_new_hashes(self):
        args = provenance_fixture()
        for mutate in [
            lambda a: a[1].update(reviewedRevision="c" * 40),
            lambda a: a[1].update(reviewer=""),
            lambda a: a[1].update(reviewEvidence=[]),
            lambda a: a[1]["sets"].clear(),
            lambda a: a[1]["derivedFrom"].update(rawSha256="changed"),
        ]:
            changed = list(deepcopy(args))
            mutate(changed)
            self.assertTrue(invoke(self, "provenance_errors", *changed))
        changed = list(deepcopy(args))
        raw = encoded({"reviewedRevision": args[0]["reviewedRevision"], "sets": {"different": []}})
        registry_path = changed[1]["derivedFrom"]["path"]
        changed[2][registry_path] = raw
        changed[1]["derivedFrom"]["rawSha256"] = sha256(raw).hexdigest()
        changed[1]["sets"] = {"different": []}
        self.assertTrue(invoke(self, "provenance_errors", *changed))

    def test_proposal_cannot_be_replaced_by_self_consistent_receipt_hashes(self):
        args = provenance_fixture()
        self.assertEqual(invoke(self, "provenance_errors", *args), [])
        changed = list(deepcopy(args))
        raw = b'{"reviewer":"replacement","exercises":[]}\n'
        proposal = changed[0]["proposal"]
        changed[2][proposal["path"]] = raw
        proposal.update(rawBytes=len(raw), rawSha256=sha256(raw).hexdigest())
        self.assertTrue(invoke(self, "provenance_errors", *changed))


if __name__ == "__main__":
    unittest.main()
