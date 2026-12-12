"""W38 mutation controls use synthetic data, not an English checkout."""
from copy import deepcopy
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w38-closure-check.py"
PATH = "words/騒ぐ.md"


def word(body, guards="[音, 声]"):
    return ("---\nword: 騒ぐ\ntitle: шуметь\nreading: さわぐ\nkanji: [騒]\n"
            f"tags: [jlpt-n3, verb]\nquiz_exclusions: {guards}\n---\n{body}").encode()


class W38Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "W38 checker must implement the approved control contract")
        self.proof = runpy.run_path(str(SCRIPT))

    def test_restoration_keeps_metadata_order_russian_excess_and_lf(self):
        accepted = word("騒ぐ。\n")
        target = word("[騒](../kanji/騒.md)ぐ。\n").replace(b"\n", b"\r\n")
        base = word("騒ぐ。 [音](音.md)\n")
        good = word("[騒](../kanji/騒.md)ぐ。 [音](音.md)\n")
        present = {PATH, "kanji/騒.md", "words/音.md", "words/声.md"}
        check = lambda data: self.proof["check_existing"](
            PATH, accepted, target, base, data, present)[0]
        self.assertEqual(check(good), [])
        for bad in (base, good.replace(b"\n", b"\r\n"),
                    good.replace("[音](音.md)".encode(), "音".encode()),
                    good.replace("[音, 声]".encode(), "[声, 音]".encode()),
                    good.replace(b"[jlpt-n3, verb]", b"[verb, jlpt-n3]")):
            self.assertTrue(check(bad))

    def test_new_kanji_localizes_only_title_and_preserves_every_guard(self):
        target = ("---\nkanji: 騒\ntitle: noise\ntags: [jlpt-n1]\n"
                  "distractors: [験, 駐, 掃]\nquiz_exclusions: [乱, 叫]\n---\n"
                  "騒。 [験](験.md) 潮。\n").encode()
        good = target.replace(b"title: noise", "title: шум; переполох".encode())
        present = {"kanji/騒.md", "kanji/験.md", "kanji/駐.md", "kanji/掃.md", "kanji/乱.md", "kanji/叫.md"}
        check = lambda data: self.proof["check_new"]("kanji/騒.md", target, data, present)[0]
        self.assertEqual(check(good), [])
        self.assertTrue(check(target))
        self.assertTrue(check(good.replace("шум; переполох".encode(), "шум; noise".encode())))
        self.assertTrue(check(good.replace("[乱, 叫]".encode(), "[乱]".encode())))
        self.assertTrue(check(good.replace("潮。".encode(), b"")))
        for missing in ("kanji/駐.md", "kanji/乱.md"):
            with self.subTest(missing=missing):
                errors = self.proof["check_new"](
                    "kanji/騒.md", target, good, present - {missing})[0]
                self.assertTrue(any("without present target" in error for error in errors))

    def test_new_presence_claim_rejected_but_old_pointer_preserved(self):
        base = word("См. японскую ономатопею\nи слова о движении.\n")
        good = base + "ひやひや связано с тревогой.\n".encode()
        check = self.proof["check_presence"]
        self.assertEqual(check("words/ひんやり.md", base, good), [])
        bad = base + "В его карточке описана тревога.\n".encode()
        self.assertTrue(check("words/ひんやり.md", base, bad))
        self.assertTrue(check("words/ひんやり.md", base, good.replace("и слова о движении.".encode(), b"changed")))
        original = word("Карточки для 騒 пока нет. Эта ассоциация — не утверждение об историческом происхождении слова.\n")
        adapted = original.replace("Карточки для 騒 пока нет. ".encode(), b"")
        self.assertEqual(check("words/物騒.md", original, adapted), [])
        self.assertTrue(check("words/物騒.md", original, original))
        self.assertTrue(check("words/物騒.md", original, word("Другой текст.\n")))

    def test_new_card_cannot_bypass_presence_wording_alarm(self):
        target = "---\nkanji: 騒\ntitle: noise\n---\n騒。\n".encode()
        candidate = target.replace(b"title: noise", "title: шум".encode())
        check = lambda data: self.proof["check_new"](
            "kanji/騒.md", target, data, {"kanji/騒.md"})[0]
        self.assertEqual(check(candidate), [])
        self.assertTrue(check(candidate + b"its card focuses on noise.\n"))
        self.assertTrue(check(candidate + "В его карточке описан шум.\n".encode()))

    def test_stroke_requires_raw_identity_not_normalized_equality(self):
        check = self.proof["check_stroke"]
        data = b'{"strokes":[]}\n'
        self.assertEqual(check(data, data), [])
        self.assertTrue(check(data, data.replace(b"\n", b"\r\n")))

    def test_source_disposition_cannot_skip_hunks_or_presence_adaptation(self):
        hunks = [{"op": "insert", "acceptedRange": [4, 4], "targetRange": [4, 6]}]
        good = {"disposition": "Reconciled source delta", "sourceHunks": [
            {**hunks[0], "reason": "Retained terms and removed unavailable navigation"}],
            "presenceDisposition": "Describes the sense without claiming a card is present"}
        check = lambda row: self.proof["check_disposition"](PATH, hunks, row, True)
        self.assertEqual(check(good), [])
        self.assertTrue(check(good | {"sourceHunks": []}))
        self.assertTrue(check(good | {"presenceDisposition": ""}))

    def test_ledger_preserves_history_and_unrelated_rows_and_appends_new_records(self):
        hashes = {k: "new-hash" for k in ("sourceRawSha256", "sourceSha256", "ruRawSha256", "ruSha256")}
        row = hashes | {"omittedOptionalLinks": ["潮.md"], "omittedQuizExclusions": [], "omittedQuizReadings": {}}
        old = {"path": PATH, "coverage": "complete", "reviewStatus": "accepted",
               "reviewEvidence": ["old-review"], "adaptations": ["old-adaptation"],
               "omittedOptionalLinks": ["old.md"]}
        untouched = {"path": "words/音.md", "sourceCommit": "old"}
        new_path = "strokes/騒.json"
        receipt = {"reviewEvidence": [self.proof["RECEIPT"]],
                   "records": {PATH: {"adaptations": ["W38: reconciliation"]},
                               new_path: {"adaptations": ["W38: raw byte copy"]}}}
        rows = {PATH: row, new_path: hashes | {
            "omittedOptionalLinks": [], "omittedQuizExclusions": [], "omittedQuizReadings": {}}}
        base = {"schemaVersion": 1, "records": [old, untouched]}
        current = self.proof["expected_ledger"](base, rows, receipt)
        check = lambda value: self.proof["check_ledger"](base, value, rows, receipt)
        self.assertEqual(check(current), [])
        self.assertEqual(current["records"][0]["adaptations"], ["old-adaptation", "W38: reconciliation"])
        self.assertEqual(current["records"][0]["reviewEvidence"],
                         ["old-review", self.proof["RECEIPT"]])
        self.assertEqual(current["records"][-1]["path"], new_path)
        bad = deepcopy(current)
        bad["records"][0]["omittedOptionalLinks"] = ["old.md"]
        self.assertTrue(check(bad))
        bad = deepcopy(current)
        bad["records"][1]["sourceCommit"] = "new"
        self.assertTrue(check(bad))
        self.assertTrue(check(current | {"records": list(reversed(current["records"]))}))
        bad_receipt = deepcopy(receipt)
        bad_receipt["records"][PATH]["adaptations"] = ["Unqualified reconciliation"]
        bad_current = self.proof["expected_ledger"](base, rows, bad_receipt)
        self.assertIn(f"{PATH}: W38 adaptation record missing",
                      self.proof["check_ledger"](base, bad_current, rows, bad_receipt))

    def test_acceptance_binds_all_paths_identity_revision_and_hashes(self):
        row = {k: "hash" for k in self.proof["HASHES"]}
        acceptance = {"acceptedRevision": "a" * 40, "reviewerSessionId": "native-reviewer",
                      "reviewedPaths": [PATH], "verdict": "accepted-qualified"}
        receipt = {"sourceCommit": self.proof["SOURCE"], "publishedBaseline": self.proof["BASE"],
                   "acceptanceRevision": "a" * 40, "reviewerSessionId": "native-reviewer",
                   "reviewEvidence": [self.proof["RECEIPT"]], "records": {PATH: row}}
        check = lambda value: self.proof["check_acceptance"](receipt, {PATH: row}, value)
        self.assertEqual(check(acceptance), [])
        self.assertTrue(check(acceptance | {"acceptedRevision": "b" * 40}))
        self.assertTrue(check(acceptance | {"reviewedPaths": []}))
        self.assertTrue(check(acceptance | {"reviewerSessionId": "someone-else"}))
        self.assertTrue(check(acceptance | {"verdict": "rejected"}))
        for key, error in (("sourceCommit", "receipt source/base differs"),
                           ("publishedBaseline", "receipt source/base differs"),
                           ("reviewEvidence", "receipt does not cite itself"),
                           ("records", "receipt runtime scope differs")):
            with self.subTest(field=key):
                bad = deepcopy(receipt)
                bad.pop(key)
                self.assertIn(error, self.proof["check_acceptance"](bad, {PATH: row}, acceptance))
        for key in self.proof["HASHES"]:
            with self.subTest(hash=key):
                bad = deepcopy(receipt)
                bad["records"][PATH][key] = "different-hash"
                self.assertIn(f"{PATH}: acceptance receipt hashes differ",
                              self.proof["check_acceptance"](bad, {PATH: row}, acceptance))
        stroke = "strokes/騒.json"
        rows = {PATH: row, stroke: row.copy()}
        receipt["records"][stroke] = row.copy()
        acceptance["verifiedAssets"] = {stroke: "hash"}
        self.assertEqual(self.proof["check_acceptance"](receipt, rows, acceptance), [])
        for assets in ({}, {stroke: "different-hash"}):
            self.assertIn(f"{stroke}: reviewer mechanical asset identity missing",
                          self.proof["check_acceptance"](
                              receipt, rows, acceptance | {"verifiedAssets": assets}))

    def test_audit_rejects_replaced_intake_before_source_reads(self):
        revision = "a" * 40
        responses = {
            ("rev-parse", "--verify", revision + "^{commit}"): revision.encode(),
            ("cat-file", "blob", f"{revision}:{self.proof['INTAKE']}"): b"{}\n",
        }
        audit = self.proof["audit"]
        with patch.dict(audit.__globals__, git=lambda *args: responses[args]):
            with self.assertRaisesRegex(ValueError, "candidate intake differs"):
                audit(revision)

    def test_scope_check_covers_media_not_in_the_legacy_tree_reader(self):
        self.assertTrue("check_changed_paths" in self.proof, "whole-tree scope control is missing")
        check = self.proof["check_changed_paths"]
        self.assertEqual(check({PATH, "docs/translation-batches/w38-author-decisions.json"}), [])
        for path in ("task-audio/example.mp3", "words/音.md",
                     "docs/translation-batches/w36-intake.py", "articles/ki-expressions.md"):
            self.assertTrue(check({PATH, path}))


if __name__ == "__main__":
    unittest.main()
