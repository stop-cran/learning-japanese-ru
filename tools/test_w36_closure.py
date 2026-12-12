"""W36 mutation controls use synthetic data; CI need not contain English Git history."""

from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import runpy
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w36-closure-check.py"
P = "kanji/子.md"
ARTICLE = "articles/numbers-and-counters.md"


def card(body):
    return ("---\nkanji: 子\ntitle: ребёнок\ndistractors: [小, 字]\n---\n" + body).encode()


class W36Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "W36 closure checker is not implemented")
        self.proof = runpy.run_path(str(SCRIPT))
        self.rules = self.proof["RULES"]

    def test_fragment_links_restore_exact_anchor_and_deduplicate_absent_paths(self):
        base = card("子。\n")
        target = card("子。[王子](../words/王子.md#意味) [胞子](../words/胞子.md#a) "
                      "[胞子](../words/胞子.md#b)\n")
        good = card("子。[王子](../words/王子.md#意味) 胞子 胞子\n")
        present = dict.fromkeys([P, "kanji/小.md", "kanji/字.md", "words/王子.md"])
        check = lambda data: self.proof["check_card"](P, base, target, base, data, present, {})
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedOptionalLinks"], ["../words/胞子.md"])
        self.assertTrue(check(good.replace("#意味".encode(), b"#wrong"))[0])
        self.assertTrue(check(good.replace("[王子](../words/王子.md#意味)".encode(), "王子".encode()))[0])

    def test_link_merge_preserves_russian_excess_without_double_counting(self):
        counts = self.rules["expected_links"](
            P, card("[小](小.md) [小](小.md)"), card("[小](小.md) [小](小.md) [小](小.md)"),
            card("[小](小.md) [小](小.md) [小](小.md) [小](小.md)"), {"kanji/小.md"})
        self.assertEqual(counts["kanji/小.md"]["expected"], 4)

    def test_card_requires_reasoned_overrides_and_keeps_legacy_japanese_adaptations(self):
        accepted, base = card("子。適用。\n"), card("子。\n")
        target = card("子。適用。[王子](../words/王子.md)\n")
        present = dict.fromkeys([P, "kanji/小.md", "kanji/字.md", "words/王子.md"])
        good = card("子。王子。\n")
        decision = {"links": {"words/王子.md": {"count": 0, "reason": "bounded reviewed adaptation"}}}
        check = lambda data, choices: self.proof["check_card"](
            P, accepted, target, base, data, present, choices)[0]
        self.assertEqual(check(good, decision), [])
        self.assertTrue(check(good, {}))
        self.assertTrue(check(good.replace("王子".encode(), b""), decision))
        decision["links"]["words/王子.md"]["reason"] = " "
        self.assertTrue(check(good, decision))

    def test_article_without_front_matter_requires_exact_registered_replay(self):
        accepted = b"# Counting\n\nOld.\n"
        target = b"# Counting\n\nOld.\nNew.\n"
        base = "# Счёт\n\nСтарое.\n".encode()
        candidate = base + "Новое.\n".encode()
        register = {
            "baseRawSha256": sha256(base).hexdigest(),
            "sourceRawSha256": sha256(target).hexdigest(),
            "edits": [{"line": 3, "operation": "insert-after", "before": "",
                       "after": "Новое.\n", "reason": "new target paragraph"}],
            "sourceHunks": [{"op": "insert", "acceptedRange": [3, 3], "targetRange": [3, 4],
                             "reason": "translated new target paragraph"}],
        }
        check = lambda data, reg: self.proof["check_article"](
            ARTICLE, accepted, target, base, data, {ARTICLE}, {}, reg)[0]
        self.assertEqual(check(candidate, register), [])
        self.assertTrue(check(candidate + b"unregistered\n", register))
        bad = deepcopy(register)
        bad["sourceHunks"] = []
        self.assertTrue(check(candidate, bad))
        bad = deepcopy(register)
        bad["edits"][0].update(operation="replace-line", before="wrong anchor")
        self.assertTrue(check(candidate, bad))
        self.assertTrue(check(candidate, register | {"baseRawSha256": "wrong"}))

    def counter(self):
        return {
            "schemaVersion": 2, "id": "age", "counter": "歳", "reading": "さい",
            "title": "Age", "level": 5, "group": "everyday", "article": ARTICLE,
            "sources": ["https://example.org/age"],
            "expressions": [{"id": "age-expression-1", "cue": "Age: 1",
                             "written": "一歳", "writtenAnswers": ["一歳", "1歳", "一つ", "1つ"],
                             "reading": "いっさい", "readingAnswers": ["いっさい"],
                             "explanation": "Age counter"}],
        }

    def test_counter_allows_only_exact_learner_paths_not_answer_or_source_changes(self):
        target = self.counter()
        good = deepcopy(target)
        good["title"] = "Возраст"
        good["expressions"][0].update(cue="Возраст: 1 год.", explanation="Счётное слово возраста.")
        check = self.proof["check_counter"]
        self.assertEqual(check(target, good), [])
        for key, value in (("id", "age-expression-2"), ("reading", "ひとつ"),
                           ("writtenAnswers", ["一歳", "1歳"]), ("title", "лишнее поле")):
            bad = deepcopy(good)
            bad["expressions"][0][key] = value
            self.assertTrue(check(target, bad), key)
        self.assertTrue(check(target, good | {"sources": []}))
        self.assertTrue(check(target, good | {"title": "Age"}))
        self.assertTrue(check(target, good | {"level": True}))

    def test_counter_reuses_validator_for_invalid_source_answer_shapes(self):
        for field, value in (("writtenAnswers", ["一歳", "一歳"]),
                             ("writtenAnswers", ["才"]),
                             ("writtenAnswers", ["一歳"] + [str(i) for i in range(16)]),
                             ("readingAnswers", ["いっさい", "イッサイ"]),
                             ("readingAnswers", ["ひとつ"])):
            target = self.counter()
            target["title"] = "Возраст"
            target["expressions"][0].update(cue="Возраст: 1 год.", explanation="Счётное слово возраста.")
            target["expressions"][0][field] = value
            self.assertTrue(self.proof["check_counter"](target, target), field)
        target = self.counter()
        target["title"] = "Возраст"
        target["expressions"][0].update(cue="Возраст: 1 год.", explanation="Счётное слово возраста.")
        target["expressions"].append(deepcopy(target["expressions"][0]))
        errors = self.proof["check_counter"](target, target)
        self.assertTrue(any("duplicate expression ID" in error for error in errors), errors)

    def test_ledger_rejects_null_omissions_order_changes_and_unrelated_changes(self):
        hashes = {k: "new" for k in self.proof["HASHES"]}
        row = hashes | {"omittedOptionalLinks": [], "omittedQuizExclusions": [], "omittedQuizReadings": {}}
        prev = {"path": P, "coverage": "complete", "reviewStatus": "accepted",
                "reviewEvidence": ["old"], "adaptations": ["old"], "omittedOptionalLinks": ["old.md"]}
        other = {"path": "kanji/小.md", "sourceCommit": "old"}
        receipt = {"reviewEvidence": [self.proof["RECEIPT"]],
                   "records": {P: {"adaptations": ["W36: whole object"]}}}
        record = {k: v for k, v in prev.items() if k != "omittedOptionalLinks"} | hashes | {
            "sourceCommit": self.proof["SOURCE"], "ruGitRawSha256": "new",
            "reviewEvidence": ["old", self.proof["RECEIPT"]], "adaptations": ["old", "W36: whole object"]}
        base, current = {"version": 1, "records": [prev, other]}, {"version": 1, "records": [record, other]}
        check = lambda data: self.proof["check_ledger"](base, data, {P: row}, receipt)
        self.assertEqual(check(current), [])
        self.assertTrue(check(current | {"records": [record | {"omittedOptionalLinks": None}, other]}))
        self.assertTrue(check(current | {"records": [other, record]}))
        self.assertTrue(check(current | {"records": [record, other | {"sourceCommit": "new"}]}))

    def test_receipt_requires_independent_acceptance_identity_not_only_matching_bytes(self):
        row = {k: "hash" for k in self.proof["HASHES"]}
        revision = "a" * 40
        acceptance = {"acceptedRevision": revision, "reviewerSessionId": "native-reviewer",
                      "reviewedPaths": [P], "verdict": "accepted-qualified"}
        receipt = {"sourceCommit": self.proof["SOURCE"], "publishedBaseline": self.proof["BASE"],
                   "acceptanceRevision": revision, "reviewerSessionId": "native-reviewer",
                   "reviewEvidence": [self.proof["RECEIPT"]], "records": {P: row}}
        check = lambda bound: self.proof["check_acceptance"](receipt, {P: row}, bound)
        self.assertEqual(check(acceptance), [])
        self.assertTrue(check(acceptance | {"acceptedRevision": "b" * 40}))
        self.assertTrue(check(acceptance | {"reviewerSessionId": "another-reviewer"}))
        self.assertTrue(check(acceptance | {"reviewedPaths": []}))
        self.assertTrue(check(acceptance | {"verdict": "unverified"}))


if __name__ == "__main__":
    unittest.main()
