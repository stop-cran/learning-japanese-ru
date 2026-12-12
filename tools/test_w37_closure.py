"""W37 guards for full-cue ordering, operation types and six-file closure."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/translation-batches/w37-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}


def invoke(test, name, *args):
    test.assertIn(name, CHECK, f"W37 {name} behavior has not been implemented")
    return CHECK[name](*args)


def cue_fixture():
    source, russian = {"exercises": []}, {"exercises": []}
    for prefix, english, translated, labels in [
        ("correction",
         "Interpretation task: type the label. 否定 (ひてい) = rejection; 言い換え (いいかえ) = reformulation.",
         "Определите функцию выражения. 否定 (ひてい) — отрицание; 言い換え (いいかえ) — переформулировка.",
         ["否定", "言い換え"]),
        ("rather",
         "Interpretation task: type the label. 逆 (ぎゃく) = contrary outcome; 比較 (ひかく) = preference.",
         "Определите функцию наречия. 逆 (ぎゃく) — обратный результат; 比較 (ひかく) — предпочтение.",
         ["逆", "比較"]),
        ("both",
         "Insert only 一方で or 代わりに. 一方 and いっぽう are also accepted for 一方で; 替わりに for 代わりに.",
         "Вставьте только 一方で или 代わりに. 一方 и いっぽう также принимаются для 一方で; 替わりに — для 代わりに.",
         ["一方で", "代わりに"]),
        ("qualify",
         "Insert only もっとも or それに. 尤も is also accepted for もっとも.",
         "Вставьте только もっとも или それに. 尤も также принимается для もっとも.",
         ["もっとも", "それに"]),
    ]:
        for index in range(2):
            exercise = {"id": f"{prefix}-{index}", "answer": str(index), "translation": english,
                        "options": [{"id": str(i), "label": label} for i, label in enumerate(labels)]}
            source["exercises"].append(exercise)
            russian["exercises"].append({**deepcopy(exercise), "translation": translated})
    return source, russian


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def restoration_fixture():
    base = {"id": "old", "exercises": [{"id": "untouched", "explanation": "Сохраните."}],
            "introductionGroups": [{"id": "g1", "label": "Группа", "next": [
                {"groupId": "g2", "importance": 2, "reason": "Продолжите."}]}]}
    source = deepcopy(base)
    source["introductionGroups"][0]["next"].append(
        {"groupId": "new", "importance": 1, "reason": "Revisit the contrast."})
    final = deepcopy(base)
    final["introductionGroups"][0]["next"].append(
        {"groupId": "new", "importance": 1, "reason": "Повторите противопоставление."})
    return source, base, final


class W37Cues(unittest.TestCase):
    def problems(self, source, russian):
        return invoke(self, "cue_problems", source, russian)[0]

    def test_interpretation_and_insertion_keep_four_full_cue_partitions(self):
        self.assertEqual(self.problems(*cue_fixture()), [])

    def test_label_definitions_after_first_sentence_cannot_be_reordered(self):
        source, russian = cue_fixture()
        for exercise in russian["exercises"][:2]:
            exercise["translation"] = (
                "Определите функцию выражения. 言い換え (いいかえ) — переформулировка; 否定 (ひてい) — отрицание.")
        self.assertTrue(self.problems(source, russian))

    def test_readings_and_accepted_variants_cannot_be_removed(self):
        source, russian = cue_fixture()
        for start, token in [(0, "(ひてい)"), (4, "替わりに"), (6, "尤も")]:
            altered = deepcopy(russian)
            for exercise in altered["exercises"][start:start + 2]:
                exercise["translation"] = exercise["translation"].replace(token, "")
            with self.subTest(token=token):
                self.assertTrue(self.problems(source, altered))

    def test_cue_cannot_switch_between_interpreting_and_inserting(self):
        source, russian = cue_fixture()
        for start, old, new in [(0, "Определите функцию", "Вставьте только"),
                                (4, "Вставьте только", "Определите функцию")]:
            altered = deepcopy(russian)
            for exercise in altered["exercises"][start:start + 2]:
                exercise["translation"] = exercise["translation"].replace(old, new)
            with self.subTest(start=start):
                self.assertTrue(self.problems(source, altered))

    def test_item_specific_cue_and_single_key_partition_are_rejected(self):
        source, russian = cue_fixture()
        altered = deepcopy(russian)
        altered["exercises"][0]["translation"] += " Учтите результат."
        self.assertTrue(self.problems(source, altered))
        for data in (source, russian):
            data["exercises"][1]["answer"] = "0"
        self.assertTrue(self.problems(source, russian))
        source, russian = cue_fixture()
        for data in (source, russian):
            data["exercises"].pop()
        self.assertTrue(self.problems(source, russian))


class W37Restorations(unittest.TestCase):
    def test_next_restoration_preserves_source_position_importance_and_other_bytes(self):
        source, base, final = restoration_fixture()
        check = lambda value: invoke(self, "restored_set_bytes_errors",
                                     source, encoded(base), encoded(value), {"g1": "new"})
        self.assertEqual(check(final), [])
        for edit in [
            lambda value: value["exercises"][0].update(explanation="Изменено."),
            lambda value: value["introductionGroups"][0]["next"].reverse(),
            lambda value: value["introductionGroups"][0]["next"][-1].update(importance=2),
            lambda value: value["introductionGroups"][0]["next"][-1].update(reason="Revisit."),
            lambda value: value["introductionGroups"][0]["next"].pop(),
        ]:
            changed = deepcopy(final)
            edit(changed)
            with self.subTest(edit=edit):
                self.assertTrue(check(changed))

    def test_reserialization_or_reordering_keys_cannot_change_accepted_owner_bytes(self):
        source, base, final = restoration_fixture()
        for raw in [(json.dumps(final, ensure_ascii=False, indent=1) + "\n").encode(),
                    encoded(final).replace(b'"id": "old",', b'"id":  "old",'),
                    (json.dumps(final, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()]:
            with self.subTest(raw=raw[:50]):
                self.assertTrue(invoke(self, "restored_set_bytes_errors",
                                       source, encoded(base), raw, {"g1": "new"}))

    def test_all_three_article_owners_allow_only_their_exact_phrase_wrapping(self):
        for label in ["Связующие выражения поправки и противопоставления",
                      "Поправка к сказанному и противопоставление"]:
            base = f"# Урок\nТема «{label}».\n"
            final = base.replace(label, f"[{label}](correction-and-contrast-connectives.md)")
            args = (label, "correction-and-contrast-connectives.md", 1)
            self.assertEqual(invoke(self, "restored_article_errors", base, final, *args), [])
            self.assertTrue(invoke(self, "restored_article_errors", base, final + "Другая правка.\n", *args))


class W37Ledger(unittest.TestCase):
    def test_four_existing_rows_are_rebound_and_only_two_new_rows_are_appended(self):
        self.assertIn("ledger_errors", CHECK, "W37 ledger guard has not been implemented")
        article, grammar = CHECK["ARTICLE"], CHECK["SET"]
        owners = [*CHECK["RESTORED_ARTICLES"], CHECK["OLD_SET"]]
        accepted, source = CHECK["ACCEPTED"], CHECK["SOURCE"]
        raw_source, raw_russian = b"source\r\n", "русский\n".encode()
        fields = {"coverage": "complete", "reviewStatus": "accepted", "sourceCommit": source,
                  "sourceRawSha256": sha256(raw_source).hexdigest(),
                  "sourceSha256": sha256(b"source\n").hexdigest()}
        old = {"checkpoint": None, "records": [{"path": "words/本.md", "reviewStatus": "accepted"}]}
        for path in owners:
            old["records"].append({**fields, "path": path, "adaptations": ["old"],
                "reviewEvidence": ["old"], "ruRawSha256": "old",
                **({"omittedOptionalLinks": ["correction-and-contrast-connectives.md", "keep.md"]}
                   if path in CHECK["RESTORED_ARTICLES"] else {})})
        new = deepcopy(old)
        for row in new["records"][1:]:
            row["adaptations"].append("W37 restoration")
            row["reviewEvidence"].append(accepted)
            if row["path"] in CHECK["RESTORED_ARTICLES"]:
                row["omittedOptionalLinks"] = ["keep.md"]
        for path in (article, grammar):
            new["records"].append({**fields, "path": path, "adaptations": ["W37"], "reviewEvidence": [accepted]})
        new["records"][-2]["omittedOptionalLinks"] = ["absent.md"]
        for row in new["records"][1:]:
            row.update(ruRawSha256=sha256(raw_russian).hexdigest(),
                       ruGitRawSha256=sha256(raw_russian).hexdigest(), ruSha256=sha256(raw_russian).hexdigest())
        omissions = {**{p: ["keep.md"] for p in CHECK["RESTORED_ARTICLES"]},
                     CHECK["OLD_SET"]: [], article: ["absent.md"], grammar: []}
        inputs = {p: (raw_source, raw_russian, omitted) for p, omitted in omissions.items()}
        self.assertEqual(CHECK["ledger_errors"](old, new, inputs), [])
        for edit in [
            lambda value: value.update(checkpoint="approved"),
            lambda value: value["records"][0].update(reviewStatus="pending"),
            lambda value: value["records"].reverse(),
            lambda value: value["records"][3].update(reviewEvidence=[accepted]),
            lambda value: value["records"][2].update(omittedOptionalLinks=[]),
            lambda value: value["records"][4].update(sourceCommit="changed"),
            lambda value: value["records"][-1].update(ruRawSha256="wrong"),
        ]:
            changed = deepcopy(new)
            edit(changed)
            with self.subTest(edit=edit):
                self.assertTrue(CHECK["ledger_errors"](old, changed, inputs))


class W37Scope(unittest.TestCase):
    def test_scope_excludes_other_units_and_historical_receipts(self):
        allowed = ["grammar/correction-contrast-connectives.json",
                   "articles/correction-and-contrast-connectives.md",
                   "grammar/connected-text-grammar-intermediate.json",
                   "articles/comparison-and-role-relations.md", "articles/result-and-topic-connectives.md",
                   "articles/sentence-composition-and-text-grammar.md",
                   "docs/translation-batches/w37-controls.json", "tools/test_w37_closure.py", "manifest.json"]
        other = ["grammar/conversation-connectors.json", "docs/translation-batches/w35-grammar-scope.json",
                 "docs/translation-batches/w37-cache.pyc", "curriculum/grammar.json"]
        self.assertEqual(invoke(self, "outside_scope", allowed + other), sorted(other))

    def test_absent_learner_files_cannot_claim_ledger_acceptance(self):
        self.assertIn("snapshot", CHECK, "W37 immutable snapshot check has not been implemented")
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
        self.assertEqual(len(result["errors"]), 6)
        self.assertTrue(all("missing learner file" in error for error in result["errors"]))


if __name__ == "__main__":
    unittest.main()
