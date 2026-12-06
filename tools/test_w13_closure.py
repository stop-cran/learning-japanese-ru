"""Exercise the W13 proof on small source/base/candidate blob maps."""

from contextlib import redirect_stdout
from copy import deepcopy
from hashlib import sha256
import io
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w13-closure-check.py"
NEW, OLD, WORD, KEPT, STROKE = "words/新.md", "kanji/古.md", "words/例.md", "words/旧.md", "strokes/古.json"
HELD = "kanji/今.md"


class W13ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.check = runpy.run_path(str(SCRIPT))

    def setUp(self):
        def raw(text):
            return text.encode()
        self.base = {
            OLD: raw("---\nquizOnyomi: [ゴ]\n---\n| コ | онное | 新 |\n| ク | онное | 欠 |\n新 is absent. Keep.\n"),
            WORD: raw("---\ntitle: пример\n---\n新 и старое.\n"), KEPT: raw("---\ntitle: старый\n---\nold\n"),
            HELD: raw("---\nquizOnyomi: [コン, キン]\n---\n| コン | онное | 新 |\n"),
            STROKE: b"strokes\r\n"}
        self.source = {
            NEW: raw("---\r\ntitle: new\r\njlpt: 2\r\nquiz_exclusions: [例]\r\n---\r\n## Meaning\r\n\r\n"
                     "- 新しいです。（あたらしいです。）\r\n- 古いです。\r\n(ふるいです。)\r\n- 高いです。 (たかいです。)\r\n"
                     "\r\n[例](例.md)\r\n"),
            OLD: raw("---\r\nquizOnyomi: [コ, ク, ゴ]\r\n---\r\n| コ | on | [新](../words/新.md) |\r\n"
                     "| ク | on | [欠](../words/欠.md) |\r\n"),
            WORD: raw("---\r\ntitle: example\r\nquiz_exclusions: [無]\r\n---\r\n[新](新.md) and old.\r\n"),
            KEPT: raw("---\r\ntitle: old\r\n---\r\nsource\r\n"), STROKE: b"x",
            HELD: raw("---\r\nquizOnyomi: [コン, キン]\r\n---\r\n| コン | on | [新](../words/新.md) |\r\n")}
        self.current = {**self.base,
            NEW: raw("---\ntitle: новый\njlpt: 2\nquiz_exclusions: [例, 旧]\n---\n## Значение\n\n"
                     "- 新しいです。（あたらしいです。）\n- 古いです。\n(ふるいです。)\n- 高いです。 (たかいです。)\n"
                     "\n[例](例.md)\n"),
            OLD: raw("---\nquizOnyomi: [コ, ゴ]\n---\n| コ | онное | [新](../words/新.md) |\n| ク | онное | 欠 |\n"
                     "新 is present. Keep.\n"),
            WORD: raw("---\ntitle: пример\n---\n[新](新.md) и старое.\n"),
            HELD: raw("---\nquizOnyomi: [コン, キン]\n---\n| コン | онное | [新](../words/新.md) |\n")}
        self.edits = [{"path": OLD, "before": "新 is absent.", "after": "新 is present."}]
        omitted = {NEW: {}, HELD: {}, WORD: {"omittedQuizExclusions": ["無"]},
                   OLD: {"omittedOptionalLinks": ["../words/欠.md"],
                         "omittedQuizReadings": {"quizOnyomi": ["ク"]}}}
        self.base_records = {KEPT: {"path": KEPT, "reviewStatus": "accepted"}, STROKE: {"path": STROKE}}
        self.records = deepcopy(self.base_records)
        for p, fields in omitted.items():
            self.records[p] = {"path": p, "sourceCommit": self.check["SOURCE"], "reviewStatus": "accepted",
                               "coverage": "complete", "ruRawSha256": sha256(self.current[p]).hexdigest(),
                               "sourceRawSha256": sha256(self.source[p]).hexdigest(), **fields}

    def audit(self, current=None, records=None, base_records=None, ru_only=None):
        with patch.dict(self.check["audit"].__globals__,
                        RU_ONLY_EXCLUSIONS={NEW: ["旧"]} if ru_only is None else ru_only):
            return self.check["audit"](self.base, self.source, self.current if current is None else current,
                                       {NEW}, set(), self.edits, records, base_records)

    def errors(self, current=None, records=None, base_records=None, **kw):
        return self.audit(current, records, base_records, **kw)["errors"]

    def changed(self, path, old, new):
        return {**self.current, path: self.current[path].replace(old.encode(), new.encode())}

    def test_valid_fixture_rows(self):
        report = self.audit()
        self.assertEqual([], report["errors"])
        rows = report["records"]
        self.assertEqual({NEW: "author", OLD: "restore", WORD: "wrap", HELD: "wrap"},
                         {p: r["decision"] for p, r in rows.items()})
        self.assertEqual({"quizOnyomi": ["コ", "ゴ"]}, rows[OLD]["restoredFields"])
        self.assertEqual({NEW: 1}, rows[OLD]["addedLinks"])
        self.assertEqual(["旧"], rows[NEW]["ruOnlyExclusions"])
        self.assertEqual(3, rows[NEW]["exampleFragments"])
        self.assertNotIn("restoredFields", rows[HELD])
        self.assertEqual([], self.errors(records=self.records, base_records=self.base_records))

    def test_cohort_lesson_guards(self):
        cases = (("title: новый\n", "title: новый\nimage: x.webp\n", "metadata changed: image"),
                 ("jlpt: 2", "jlpt: 1", "metadata changed: jlpt"),
                 ("[例, 旧]", "[例]", "quiz_exclusions differ"), ("[例, 旧]", "[旧, 例]", "quiz_exclusions differ"),
                 ("[例, 旧]", "[例, 旧, 古]", "quiz_exclusions differ"),
                 ("[例](例.md)", "例", "outgoing link destinations differ"),
                 ("[例](例.md)", "[例](例.md) [x](x.md)", "outgoing link destinations differ"),
                 ("（あたらしいです。）", "（новое）", "example/reading fragments differ"),
                 ("新しいです。", "Новое.", "source Japanese text missing"))
        for old, new, message in cases:
            with self.subTest(old=old, new=new):
                errors = self.errors(self.changed(NEW, old, new))
                self.assertTrue(any(message in e for e in errors), errors)
        self.assertIn(f"{NEW}: missing cohort lesson", self.errors({k: v for k, v in self.current.items() if k != NEW}))
        without_kept = {k: v for k, v in self.current.items() if k != KEPT}
        self.assertIn(f"{NEW}: Russian-only exclusion target absent: 旧", self.errors(without_kept))
        without_word = {k: v for k, v in self.current.items() if k != WORD}
        self.assertIn(f"{NEW}: required source destination absent: words/例.md", self.errors(without_word))

    def test_example_fragments_must_match_text_separator_and_order(self):
        fragment = f"{NEW}: example/reading fragments differ from source (text, separator or order)"
        cases = (("新しいです。（あたらしいです。）\n- 古いです。\n(ふるいです。)",
                  "古いです。\n(ふるいです。)\n- 新しいです。（あたらしいです。）"),
                 ("古いです。\n(ふるいです。)", "古いです。 (ふるいです。)"),
                 ("です。（あたらしい", "です。 （あたらしい"),
                 ("高いです。 (たかいです。)", "高いです。\n(たかいです。)"))
        for old, new in cases:
            with self.subTest(old=old, new=new):
                self.assertEqual([fragment], self.errors(self.changed(NEW, old, new)))
        moved = self.changed(NEW, "（あたらしいです。）", "（ちがう。）")
        moved[NEW] = moved[NEW].replace("[例](例.md)".encode(), "[例](例.md) （あたらしいです。）".encode())
        self.assertEqual([fragment], self.errors(moved))

    def test_existing_cards_change_only_by_wrappers_restore_and_register(self):
        for path, old, new in ((OLD, "[コ, ゴ]", "[ゴ]"), (OLD, "[コ, ゴ]", "[コ, ク, ゴ]"), (OLD, "[コ, ゴ]", "[コ]"),
                               (OLD, "is present.", "is absent."),
                               (OLD, "Keep.", "Keep!"), (OLD, "| ク | онное | 欠 |", "| ク | онное | [欠](../words/欠.md) |"),
                               (OLD, "新 is present", "[新](../words/新.md) is present"), (OLD, "\n", "\r\n"),
                               (WORD, "[新](新.md)", "新"), (WORD, "старое", "новое"), (WORD, "пример", "образец")):
            with self.subTest(path=path, old=old):
                self.assertTrue(self.errors(self.changed(path, old, new)))
        self.assertIn(f"{WORD}: missing inbound/restoration card",
                      self.errors({k: v for k, v in self.current.items() if k != WORD}))
        for side in (self.source, self.current):
            side[HELD] = side[HELD].replace("[コン, キン]".encode(), "[キン, コン]".encode())
        self.assertEqual([f"{HELD}: unlisted byte change after removing wrappers"], self.errors())
        self.setUp()
        for path, data in ((KEPT, b"changed"), (STROKE, b"strokes\n"), ("words/extra.md", b"x")):
            with self.subTest(unexpected=path):
                self.assertEqual([f"{path}: unexpected runtime change"], self.errors({**self.current, path: data}))

    def test_status_register_must_be_unique_and_on_an_inbound_card(self):
        self.edits[0]["before"] = "absent"
        self.base[OLD] = self.base[OLD].replace(b"Keep.", b"Keep absent.")
        self.assertIn(f"{OLD}: status clause not unique in base", self.errors())
        self.setUp()
        self.edits.append({"path": KEPT, "before": "old", "after": "old"})
        self.assertEqual([f"{KEPT}: status edit outside inbound/restoration cards"], self.errors())
        self.edits[-1]["path"] = NEW
        self.assertEqual([f"{NEW}: status edit outside inbound/restoration cards"], self.errors())

    def test_target_quiz_guard_naming_a_cohort_word_must_be_restored(self):
        self.source[WORD] = self.source[WORD].replace("[無]".encode(), "[新]".encode())
        self.assertEqual([f"{WORD}: unhandled quiz_exclusions restoration for 新"], self.errors())
        self.base[WORD] = self.base[WORD].replace(b"title:", "quiz_exclusions: [新]\ntitle:".encode())
        self.current[WORD] = self.current[WORD].replace(b"title:", "quiz_exclusions: [新]\ntitle:".encode())
        self.assertEqual([], self.errors())

    def test_ledger_fields_hashes_and_untouched_records(self):
        mutations = [(OLD, "omittedOptionalLinks", None), (OLD, "omittedQuizReadings", None),
                     (NEW, "omittedQuizExclusions", ["例"]), (WORD, "omittedQuizExclusions", None),
                     (NEW, "omittedQuizReadings", {"quizOnyomi": ["シン"]}), (WORD, "omittedOptionalLinks", ["新.md"]),
                     (NEW, "ruRawSha256", "0"), (NEW, "sourceRawSha256", "0"), (WORD, "sourceCommit", "0"),
                     (OLD, "reviewStatus", "draft"), (WORD, "coverage", "partial")]
        for path, key, value in mutations:
            records = deepcopy(self.records)
            if value is None:
                del records[path][key]
            else:
                records[path][key] = value
            with self.subTest(path=path, key=key):
                errors = self.errors(records=records, base_records=self.base_records)
                self.assertEqual(1, len(errors), errors)
                self.assertTrue(errors[0].startswith(f"{path}: "))
        records = deepcopy(self.records)
        del records[WORD]
        self.assertIn(f"{WORD}: missing ledger record", self.errors(records=records, base_records=self.base_records))
        for change in ("edit", "add", "remove"):
            records = deepcopy(self.records)
            if change == "edit":
                records[KEPT]["reviewStatus"] = "pending"
                target = KEPT
            elif change == "add":
                target = "words/other.md"
                records[target] = {"path": target}
            else:
                target = STROKE
                del records[target]
            with self.subTest(change=change):
                self.assertEqual([f"{target}: ledger record outside W13 changed"],
                                 self.errors(records=records, base_records=self.base_records))

    def test_exit_status_follows_actual_audit(self):
        for wrong, rc in ((False, 0), (True, 1)):
            current = self.changed(WORD, "старое", "новое") if wrong else self.current
            with redirect_stdout(io.StringIO()):
                actual = self.check["main"]([], loader=lambda *_: self.audit(current))
            self.assertEqual(rc, actual)

    def test_revision_and_ledger_mode_use_committed_register_and_base_ledger(self):
        trees = {self.check["BASE"]: self.base, self.check["SOURCE"]: self.source, "resolved": self.current}
        register = ("show", "resolved:docs/translation-batches/w13-status-edits.json")
        tracking = ("show", "resolved:docs/translation-tracking.json")
        base_tracking = ("show", f"{self.check['BASE']}:docs/translation-tracking.json")

        def ledger(records):
            return json.dumps({"records": list(records.values())}).encode()
        objects = {("rev-parse", "--verify", "candidate^{commit}"): b"resolved\n",
                   register: json.dumps({"edits": self.edits}).encode(),
                   tracking: ledger(self.records), base_tracking: ledger(self.base_records)}

        def invoke(*flags):
            with redirect_stdout(io.StringIO()) as output:
                rc = self.check["main"](["--revision", "candidate", *flags])
            report = json.loads(output.getvalue())
            self.assertEqual("resolved", report.get("revision"))
            return rc, report["verifiedLedger"], report["errors"]

        with patch.dict(self.check["snapshot"].__globals__, COHORT={NEW}, tree=trees.__getitem__,
                        RU_ONLY_EXCLUSIONS={NEW: ["旧"]},
                        STATUS_EDITS_SHA256=sha256(objects[register]).hexdigest()), \
             patch.dict(self.check["W10"], git=lambda *args: objects[args]):
            self.assertEqual((0, False, []), invoke())
            self.assertEqual((0, True, []), invoke("--ledger"))
            self.records[KEPT]["reviewStatus"] = "pending"
            objects[tracking] = ledger(self.records)
            self.assertEqual((1, False, [f"{KEPT}: ledger record outside W13 changed"]), invoke("--ledger"))
            self.assertEqual((0, False, []), invoke())
            objects[register] = json.dumps({"edits": self.edits + [
                {"path": OLD, "before": "Keep.", "after": "Changed."}]}).encode()
            self.assertEqual((1, False, ["status edit register differs from the reviewed bytes"]), invoke())


if __name__ == "__main__":
    unittest.main()
