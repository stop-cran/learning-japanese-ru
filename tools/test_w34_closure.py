"""Mutation controls for the W34 whole-card reconciliation proof (synthetic objects; CI lacks the English history)."""

from contextlib import redirect_stdout
import io
import json
import runpy
from tempfile import TemporaryDirectory
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w34-closure-check.py"
P = "kanji/子.md"


def card(meta, body):
    return ("---\n" + meta + "---\n" + body).encode()


class W34Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "the W34 closure proof is missing")
        self.proof = runpy.run_path(str(SCRIPT))
        self.rules = self.proof["RULES"]
        self.present = dict.fromkeys(f"kanji/{k}.md" for k in "子小字女")
        self.present["words/王子.md"] = None
        self.accepted = card("kanji: 子\ntitle: child\ndistractors: [小, 字]\n", "Old [女](女.md) text.\n")
        self.target = card("kanji: 子\ntitle: child; ending\ndistractors: [小, 字]\n",
                           "Old [女](女.md) text.\n[王子](../words/王子.md) おうじ; [胞子](../words/胞子.md).\n")
        self.base = card("kanji: 子\ntitle: ребёнок\ndistractors: [小, 字]\n", "Старый [女](女.md) текст.\n")
        self.good = self.base.decode() + "[王子](../words/王子.md) おうじ — принц; 胞子 — спора.\n"

    def check(self, text, decision=None):
        return self.proof["check_card"](P, self.accepted, self.target, self.base, text.encode(),
                                        self.present, decision or {})

    def test_link_rule_keeps_russian_excess_without_double_counting_target_growth(self):
        def body(*links):
            return card("title: x\n", " ".join(f"[{d}](../words/{d}.md)" for d in links) + "\n")
        present = {f"words/{w}.md" for w in ("道路", "入る", "値段", "道", "用途")}
        rows = self.rules["expected_links"](
            "kanji/路.md", body("道路", "道路", "値段", "胞子"),
            body("道路", "道路", "入る", "道", "胞子"),
            body("道路", "道路", "道路", "入る", "入る", "値段"), present)
        self.assertEqual({d: v["expected"] for d, v in rows.items()},
                         {"words/道路.md": 3, "words/入る.md": 2, "words/値段.md": 0, "words/道.md": 1,
                          "words/胞子.md": 0})

    def test_metadata_merge_keeps_russian_titles_guards_and_unchanged_adaptations(self):
        merge = self.rules["expected_metadata"]
        result, conflicts = merge(
            {"title": "road", "distractors": ["小", "大"], "quiz_exclusions": ["甲", "乙"], "jlpt": 3},
            {"title": "road; way", "distractors": ["小", "大"], "quiz_exclusions": ["甲", "丙"], "jlpt": 2},
            {"title": "дорога", "distractors": ["字", "大"], "quiz_exclusions": ["甲", "乙", "丁"], "jlpt": 4})
        self.assertEqual(result, {"title": "дорога", "distractors": ["字", "大"],
                                  "quiz_exclusions": ["甲", "丙", "丁"], "jlpt": 4})
        self.assertEqual(conflicts, ["jlpt"])
        self.assertEqual(merge({"distractors": ["値", "借"]}, {"distractors": ["休", "何"]},
                               {"distractors": ["値", "借"]})[0], {"distractors": ["休", "何"]})

    def test_card_requires_restorations_japanese_runs_and_reasoned_overrides(self):
        errors, row = self.check(self.good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedOptionalLinks"], ["../words/胞子.md"])
        for bad, reason in ((self.good.replace("[王子](../words/王子.md)", "王子"), "link counts"),
                            (self.good.replace("胞子", "спора"), "Japanese runs"),
                            (self.good.replace("胞子", "[胞子](../words/胞子.md)"), "broken"),
                            (self.good.replace("ребёнок", "дитя"), "metadata"),
                            (self.good.replace("[小, 字]", "[字, 小]"), "metadata"),
                            (self.good.replace("\n", "\r\n"), "LF")):
            with self.subTest(reason=reason):
                self.assertTrue(any(reason in e for e in self.check(bad)[0]))
        retitled = self.good.replace("ребёнок", "дитя")
        decision = {"metadata": {"title": {"value": "дитя", "reason": "reviewed meaning change"}}}
        self.assertEqual(self.check(retitled, decision)[0], [])
        decision["metadata"]["title"]["reason"] = " "
        self.assertTrue(any("reason" in e for e in self.check(retitled, decision)[0]))
        unlinked = self.good.replace("[王子](../words/王子.md)", "王子")
        self.assertEqual(self.check(unlinked, {"links": {"words/王子.md": {
            "count": 0, "reason": "reviewed exception"}}})[0], [])

    def test_ledger_binds_target_hashes_and_the_reviewed_receipt_history(self):
        receipt_path = self.proof["RECEIPT"]
        prev = {"path": P, "sourceCommit": "old", "sourceSha256": "a", "sourceRawSha256": "a",
                "ruSha256": "r", "ruRawSha256": "r", "ruGitRawSha256": "r", "coverage": "complete",
                "reviewStatus": "accepted", "reviewEvidence": ["old"], "adaptations": ["old note"],
                "omittedOptionalLinks": []}
        row = {"sourceRawSha256": "traw", "sourceSha256": "t", "ruRawSha256": "c", "ruSha256": "c",
               "omittedOptionalLinks": ["../words/胞子.md"], "omittedQuizExclusions": [],
               "omittedQuizReadings": {}}
        receipt = {"reviewEvidence": [receipt_path], "records": {P: {"adaptations": ["W34: whole card"]}}}
        rec = {k: v for k, v in prev.items() if k != "omittedOptionalLinks"} | {
            "sourceCommit": self.proof["SOURCE"], "sourceSha256": "t", "sourceRawSha256": "traw",
            "ruSha256": "c", "ruRawSha256": "c", "ruGitRawSha256": "c",
            "omittedOptionalLinks": ["../words/胞子.md"], "reviewEvidence": ["old", receipt_path],
            "adaptations": ["old note", "W34: whole card"]}
        other = {"path": "kanji/女.md", "sourceCommit": "old"}

        def verify(record, outside=other, bound=receipt):
            return self.proof["check_ledger"]({P: prev, other["path"]: other},
                                              {P: record, other["path"]: outside}, {P: row}, bound)
        self.assertEqual(verify(rec), [])
        for mutation in ({"omittedOptionalLinks": []}, {"reviewEvidence": [receipt_path]},
                         {"adaptations": ["old note", "W34: other"]}, {"ruGitRawSha256": "r"},
                         {"coverage": "partial"}, {"sourceCommit": "old"}):
            with self.subTest(mutation=mutation):
                self.assertTrue(verify(rec | mutation))
        self.assertTrue(verify(rec, outside=other | {"sourceCommit": self.proof["SOURCE"]}))
        self.assertTrue(verify(rec, bound=None))
        unrelated = {"reviewEvidence": [receipt_path], "records": {P: {"adaptations": ["Other: note"]}}}
        self.assertTrue(verify(rec | {"adaptations": ["old note", "Other: note"]}, bound=unrelated))

    def test_cli_keeps_ascii_console_and_utf8_report_on_cp1252(self):
        main = self.proof["main"]
        for errors in ([], [f"{P}: link counts differ; проверка 胞子"]):
            with self.subTest(errors=errors), TemporaryDirectory() as tmp:
                report = {"revision": "candidate", "base": "base", "source": "source",
                          "decisionsRevision": "reviewed", "receipt": True,
                          "records": {P: {"changed": True, "overrides": []},
                                      "words/王子.md": {"changed": False, "overrides": ["links"]}},
                          "verifiedLedger": not errors, "errors": errors}
                saved = Path(tmp) / "report.json"
                argv = [str(SCRIPT), "--revision", "candidate", "--decisions-revision", "reviewed",
                        "--ledger", "--output", str(saved)]
                with io.TextIOWrapper(io.BytesIO(), encoding="cp1252", errors="strict",
                                      newline="\n", write_through=True) as output:
                    with patch.dict(main.__globals__, audit=lambda *args: report), patch("sys.argv", argv), \
                            redirect_stdout(output), self.assertRaises(SystemExit) as raised:
                        main()
                    console = json.loads(output.buffer.getvalue().decode("ascii"))
                self.assertEqual(raised.exception.code, 1 if errors else 0)
                self.assertEqual((console["cards"], console["changed"], console["overridden"],
                                  console["errors"]), (2, 1, 1, errors))
                self.assertEqual(json.loads(saved.read_text(encoding="utf-8")), report)


if __name__ == "__main__":
    unittest.main()
