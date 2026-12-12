"""W35 closure behavior, including comma/or cues and bounded inbound restorations."""

from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
CHECK = runpy.run_path(str(ROOT / "docs/translation-batches/w35-closure-check.py"))


def cues():
    source, russian = {"exercises": []}, {"exercises": []}
    for prefix, english, translated, labels in [
        ("result", "Insert only すると, その結果 or そこで.",
         "Вставьте только すると, その結果 или そこで.", ["すると", "その結果", "そこで"]),
        ("restate", "Insert only つまり, すなわち or あるいは. 即ち is also accepted for すなわち, and 或いは for あるいは.",
         "Вставьте только つまり, すなわち или あるいは. Для すなわち также принимается 即ち, а для あるいは — 或いは.",
         ["つまり", "すなわち", "あるいは"]),
    ]:
        for index in range(2):
            exercise = {"id": f"{prefix}-{index}", "answer": str(index), "translation": english,
                        "options": [{"id": str(i), "label": label} for i, label in enumerate(labels)]}
            source["exercises"].append(exercise)
            russian["exercises"].append({**deepcopy(exercise), "translation": translated})
    return source, russian


def problems(source, russian):
    function = CHECK["cue_problems"]
    with patch.dict(function.__globals__, SINGLETON_CUES=frozenset()):
        return function(source, russian)[0]


def invoke(test, name, *args):
    test.assertTrue(name in CHECK, f"W35 {name} behavior has not been implemented")
    return CHECK[name](*args)


def restoration_fixture():
    base = {"id": "old", "exercises": [{"id": "untouched", "explanation": "Сохраните."}],
            "introductionGroups": [{"id": "g1", "label": "Группа", "next": [
                {"groupId": "g2", "importance": 1, "reason": "Продолжите."}]}]}
    source = deepcopy(base)
    source["introductionGroups"][0]["next"].append(
        {"groupId": "new", "importance": 1, "reason": "Try the next lesson."})
    final = deepcopy(base)
    final["introductionGroups"][0]["next"].append(
        {"groupId": "new", "importance": 1, "reason": "Перейдите к следующему уроку."})
    return source, base, final


def set_fixture():
    source, russian = cues()
    for data, title, label, reason in [
        (source, "Connectives", "Group", "Continue."),
        (russian, "Связки", "Группа", "Продолжите."),
    ]:
        data.update(id="set", title=title, constructions=[], relationships=[],
                    introductionGroups=[{"id": "g", "label": label, "next": [
                        {"groupId": "g", "importance": 1, "reason": reason},
                        {"groupId": "absent", "importance": 2, "reason": reason}]}])
        for exercise in data["exercises"]:
            exercise.update(prompt="窓が____。", vocabulary={
                "schemaVersion": 1, "promptSha256": sha256("窓が____。".encode()).hexdigest(),
                "spans": [{"start": 0, "end": 1, "text": "窓", "reading": "まど", "headword": "窓",
                           "gloss": "window" if data is source else "окно"}]},
                evidence="Evidence." if data is source else "Свидетельство.",
                explanation="Explanation." if data is source else "Объяснение.")
            for option in exercise["options"]:
                option["rationale"] = "Compare." if data is source else "Сравните."
    russian["introductionGroups"][0]["next"].pop()
    for data, rationale in [(source, "Also fits."), (russian, "Тоже подходит.")]:
        data["exercises"][0]["additionalCorrectOptions"] = [
            {"id": "also", "label": "その結果", "rationale": rationale}]
    return source, russian


class W35Projection(unittest.TestCase):
    def run_set(self, source, russian, changes=(), available=frozenset({"g"})):
        self.assertTrue("check_set" in CHECK, "W35 set projection has not been implemented")
        function = CHECK["check_set"]
        with patch.dict(function.__globals__, DROPPED_NEXT={"g": [("absent", "grammar/absent.json")]}):
            return function(source, russian, list(changes), set(available))[1]

    def test_source_projection_preserves_alternatives_and_only_drops_registered_next(self):
        source, russian = set_fixture()
        self.assertEqual(self.run_set(source, russian), [])
        for edit in [
            lambda value: value["exercises"][0]["additionalCorrectOptions"][0].update(label="そこで"),
            lambda value: value["exercises"][0]["additionalCorrectOptions"][0].update(rationale="Also fits."),
            lambda value: value["exercises"][0].update(prompt="違う。"),
            lambda value: value["introductionGroups"][0]["next"].clear(),
        ]:
            changed = deepcopy(russian)
            edit(changed)
            with self.subTest(edit=edit):
                self.assertTrue(self.run_set(source, changed))
        self.assertTrue(self.run_set(source, russian, available={"g", "absent"}))

    def test_exact_span_omission_requires_source_object_and_review_finding(self):
        source, russian = set_fixture()
        span = source["exercises"][0]["vocabulary"]["spans"][0]
        russian["exercises"][0]["vocabulary"]["spans"].clear()
        self.assertTrue(self.run_set(source, russian))
        change = {"exerciseId": "result-0", "op": "remove", "span": span,
                  "reason": "answer-bearing", "finding": "F1"}
        self.assertEqual(self.run_set(source, russian, [change]), [])
        for bad in [dict(change, finding=""), dict(change, span=dict(span, reading="まどまど"))]:
            self.assertTrue(self.run_set(source, russian, [bad]))


class W35Restorations(unittest.TestCase):
    def test_only_registered_next_entries_and_their_russian_reasons_may_be_restored(self):
        source, base, final = restoration_fixture()
        self.assertEqual(invoke(self, "restored_set_errors", source, base, final, {"g1": "new"}), [])
        for edit in [
            lambda value: value["exercises"][0].update(explanation="Изменено."),
            lambda value: value["introductionGroups"][0]["next"].reverse(),
            lambda value: value["introductionGroups"][0]["next"][-1].update(importance=2),
            lambda value: value["introductionGroups"][0]["next"][-1].update(reason="Try it."),
            lambda value: value["introductionGroups"][0]["next"].pop(),
        ]:
            changed = deepcopy(final)
            edit(changed)
            with self.subTest(edit=edit):
                self.assertTrue(invoke(self, "restored_set_errors", source, base, changed, {"g1": "new"}))

    def test_article_link_restoration_preserves_all_other_bytes(self):
        base = "# Урок\nТема «Название».\nСм. «Название».\n"
        final = "# Урок\nТема «[Название](new.md)».\nСм. «[Название](new.md)».\n"
        self.assertEqual(invoke(self, "restored_article_errors", base, final, "Название", "new.md", 2), [])
        for changed in [base, final.replace("См.", "Смотрите"), final.replace("new.md", "wrong.md", 1),
                        final + "Другая правка.\n"]:
            self.assertTrue(invoke(self, "restored_article_errors", base, changed, "Название", "new.md", 2))

    def test_new_article_preserves_japanese_and_only_omits_registered_destinations(self):
        source = "# Lesson\n## One\nすると。\n[A](a.md) [B](b.md) [B](b.md) [S](https://example.org)\n"
        russian = "# Урок\n## Раздел\nすると。\n[А](a.md) Б Б [Источник](https://example.org)\n"
        self.assertEqual(invoke(self, "article_errors", source, russian, {"b.md": 2}, {"articles/a.md"}), [])
        for changed in [russian.replace("すると", "そこで"), russian.replace("## Раздел\n", ""),
                        russian.replace("[А](a.md)", "А"), russian + "[Б](b.md)\n"]:
            self.assertTrue(invoke(self, "article_errors", source, changed, {"b.md": 2}, {"articles/a.md"}))
        self.assertTrue(invoke(self, "article_errors", source, russian, {"b.md": 1}, {"articles/a.md"}))
        self.assertTrue(invoke(self, "article_errors", source, russian, {"b.md": 2},
                               {"articles/a.md", "articles/b.md"}))

    def test_scope_does_not_allow_other_learner_files_or_historical_receipts(self):
        allowed = ["grammar/result-topic-connectives.json", "articles/result-and-topic-connectives.md",
                   "grammar/connected-text-grammar-intermediate.json",
                   "articles/sentence-composition-and-text-grammar.md",
                   "docs/translation-batches/w35-controls.json", "tools/test_w35_closure.py", "manifest.json"]
        other = ["grammar/conversation-connectors.json", "docs/translation-batches/w33-grammar-scope.json",
                 "docs/translation-batches/w35-cache.pyc", "curriculum/grammar.json"]
        self.assertEqual(invoke(self, "outside_scope", allowed + other), sorted(other))


class W35Ledger(unittest.TestCase):
    def test_two_new_records_and_two_bounded_existing_updates_preserve_history(self):
        article, grammar = CHECK["ARTICLE"], CHECK["SET"]
        old_article, old_set = CHECK["OLD_ARTICLE"], CHECK["OLD_SET"]
        accepted, source = CHECK["ACCEPTED"], CHECK["SOURCE"]
        raw_source, raw_russian = b"source\r\n", "русский\n".encode()
        source_raw = sha256(raw_source).hexdigest()
        source_normalized = sha256(b"source\n").hexdigest()
        ru_hash = sha256(raw_russian).hexdigest()
        fields = {"coverage": "complete", "reviewStatus": "accepted", "sourceCommit": source,
                  "sourceRawSha256": source_raw, "sourceSha256": source_normalized}
        old = {"checkpoint": None, "records": [
            {"path": "words/本.md", "reviewStatus": "accepted"},
            {**fields, "path": old_article, "adaptations": ["W31"], "reviewEvidence": ["w31"],
             "omittedOptionalLinks": ["result-and-topic-connectives.md", "keep.md"], "ruRawSha256": "old"},
            {**fields, "path": old_set, "adaptations": ["W33"], "reviewEvidence": ["w33"], "ruRawSha256": "old"}]}
        new = deepcopy(old)
        for row in new["records"][1:]:
            row["adaptations"].append("W35 restoration")
            row["reviewEvidence"].append(accepted)
        new["records"][1]["omittedOptionalLinks"] = ["keep.md"]
        for path in (article, grammar):
            new["records"].append({**fields, "path": path, "adaptations": ["W35"],
                                   "reviewEvidence": [accepted]})
        new["records"][-2]["omittedOptionalLinks"] = ["absent.md"]
        for row in new["records"][1:]:
            row.update(ruRawSha256=ru_hash, ruGitRawSha256=ru_hash, ruSha256=ru_hash)
        inputs = {path: (raw_source, raw_russian, omitted) for path, omitted in [
            (old_article, ["keep.md"]), (old_set, []), (article, ["absent.md"]), (grammar, [])]}
        self.assertEqual(invoke(self, "ledger_errors", old, new, inputs), [])
        for edit in [
            lambda value: value.update(checkpoint="approved"),
            lambda value: value["records"][0].update(reviewStatus="pending"),
            lambda value: value["records"].reverse(),
            lambda value: value["records"][1].update(reviewEvidence=[accepted]),
            lambda value: value["records"][1].update(omittedOptionalLinks=[]),
            lambda value: value["records"][2].update(sourceCommit="changed"),
            lambda value: value["records"][-1].update(ruRawSha256="wrong"),
            lambda value: value["records"][-2].update(sourceSha256=source_raw),
        ]:
            changed = deepcopy(new)
            edit(changed)
            with self.subTest(edit=edit):
                self.assertTrue(invoke(self, "ledger_errors", old, changed, inputs))


class W35Snapshot(unittest.TestCase):
    def test_missing_learner_files_cannot_produce_accepted_ledger_result(self):
        self.assertTrue("snapshot" in CHECK, "W35 immutable snapshot check has not been implemented")
        function = CHECK["snapshot"]

        def empty_tree(*args):
            if args[0] == "rev-parse":
                return b"candidate\n"
            if args[0] == "ls-tree":
                return b""
            self.fail(f"Unexpected read of a missing learner file: {args}")

        with patch.dict(function.__globals__, git=empty_tree):
            result = function("candidate", True)
        self.assertFalse(result["verifiedLedger"])
        self.assertEqual(len(result["errors"]), 4)
        self.assertTrue(all("missing learner file" in error for error in result["errors"]))


class W35Cues(unittest.TestCase):
    def test_comma_or_cues_keep_partitions_without_forcing_one_suffix_template(self):
        self.assertEqual(problems(*cues()), [])

    def test_candidate_and_accepted_spelling_guidance_cannot_disappear(self):
        source, russian = cues()
        for index, token in [(0, "そこで"), (2, "即ち")]:
            altered = deepcopy(russian)
            for exercise in altered["exercises"][index:index + 2]:
                exercise["translation"] = exercise["translation"].replace(token, "")
            with self.subTest(token=token):
                self.assertTrue(problems(source, altered))

    def test_item_specific_wording_cannot_split_a_repeated_cue(self):
        source, russian = cues()
        russian["exercises"][0]["translation"] += " Учтите результат."
        self.assertTrue(problems(source, russian))

    def test_repeated_cue_requires_two_distinct_keys_and_no_singleton_waiver(self):
        source, russian = cues()
        for data in (source, russian):
            data["exercises"][1]["answer"] = "0"
        self.assertTrue(problems(source, russian))
        source, russian = cues()
        for data in (source, russian):
            data["exercises"].pop()
        self.assertTrue(problems(source, russian))


if __name__ == "__main__":
    unittest.main()
