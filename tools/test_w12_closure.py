"""Exercise the W12 proof on small source/base/candidate blob maps."""

from contextlib import redirect_stdout
from copy import deepcopy
from hashlib import sha256
import io
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w12-closure-check.py"
NEW, OLD, WORD, STROKE = "kanji/新.md", "kanji/古.md", "words/例.md", "strokes/新.json"


class W12ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.check = runpy.run_path(str(SCRIPT))

    def setUp(self):
        def raw(text):
            return text.encode()
        self.base = {
            OLD: raw("---\ndistractors: [古, 代]\nquiz_exclusions: [代]\n---\n新 is absent. Keep.\n"),
            WORD: raw("---\nword: 例\n---\n新\n"), "kanji/代.md": b"replacement"}
        self.source = {
            NEW: raw("---\r\ntitle: new\r\ndistractors: [代, 失]\r\nquiz_exclusions: [古, 失]\r\n"
                     "quizOnyomi: [シン, カ]\r\n---\r\n| シン | on | [例](../words/例.md) |\r\n"
                     "| カ | on | [欠](../words/欠.md) |\r\n"),
            STROKE: b"strokes\r\n", OLD: raw("---\r\ndistractors: [欠, 新]\r\nquiz_exclusions: [新]\r\n"
                                           "---\r\n[新](新.md)\r\n"),
            WORD: raw("---\nword: 例\n---\n[新](../kanji/新.md)\n")}
        self.current = {**self.base, **self.source,
            NEW: raw("---\ntitle: новый\ndistractors: [代, 古]\nquiz_exclusions: [古]\nquizOnyomi: [シン]\n"
                     "---\n| シン | онное | [例](../words/例.md) |\n| カ | онное | 欠 |\n"),
            OLD: raw("---\ndistractors: [古, 新]\nquiz_exclusions: [新, 代]\n---\n[新](新.md) is present. Keep.\n")}
        self.edits = [{"path":OLD, "before":"is absent.", "after":"is present."}]
        self.records = {NEW:{"omittedOptionalLinks":["../words/欠.md"],"omittedQuizExclusions":["失"],
                             "omittedQuizReadings":{"quizOnyomi":["カ"]}}, OLD:{}, WORD:{}, STROKE:{}}

    def errors(self, current=None, records=None):
        report = self.check["audit"](self.base, self.source, self.current if current is None else current,
                                     {NEW}, {WORD}, self.edits, self.records if records is None else records)
        return report["errors"]

    def test_only_permitted_status_fields_and_wrappers_change(self):
        self.assertEqual([], self.errors())
        for a,b in (("Keep.", "Keep!"), ("is present.", "is absent."), ("[新](新.md)", "新"),
                    ("[古, 新]", "[代, 新]"), ("[新, 代]", "[新]"), ("\n", "\r\n")):
            with self.subTest(a=a):
                self.assertTrue(self.errors({**self.current,OLD:self.current[OLD].replace(a.encode(),b.encode())}))

    def test_new_lessons_and_whole_reconciliations_remain_closed(self):
        self.assertEqual([],self.errors())
        for path,reason in ((NEW,"missing cohort lesson"),(STROKE,"missing or not raw-identical"),
                            (OLD,"missing inbound/restoration card"),(WORD,"missing inbound/restoration card")):
            with self.subTest(missing=path):
                self.assertIn(f"{path}: {reason}",self.errors({k:v for k,v in self.current.items() if k!=path}))
        for path,a,b in ((STROKE,b"\r\n",b"\n"), (WORD,"[新](../kanji/新.md)".encode(),"新".encode()),
                         (NEW,b"../words/",b"../wrong/"), (NEW,"[シン]".encode(),b"[]"),
                         (NEW,"| カ".encode(),b"| other"), (NEW,"[古]".encode(),b"[]"),
                         (NEW,"[代, 古]".encode(),"[古, 代]".encode()),(NEW,b"---\n|",b"jlpt: 2\n---\n|")):
            with self.subTest(path=path,old=a):
                self.assertTrue(self.errors({**self.current,path:self.current[path].replace(a,b)}))
        self.assertTrue(self.errors({**self.current,"words/extra.md":b"extra"}))

    def test_each_omission_field_is_checked_in_both_directions(self):
        for key in self.records[NEW]:
            for extra in (False,True):
                records=deepcopy(self.records)
                if extra:records[OLD][key]=records[NEW][key]
                else:del records[NEW][key]
                with self.subTest(key=key,extra=extra):
                    self.assertTrue(self.errors(records=records))
        records=deepcopy(self.records)
        del records[STROKE]
        self.assertEqual([f"{STROKE}: missing ledger record"],self.errors(records=records))

    def test_whole_word_cannot_lose_a_reviewed_quiz_exclusion(self):
        self.base[WORD] = self.base[WORD].replace(b"\n---\n", "\nquiz_exclusions: [招待]\n---\n".encode())
        self.current[WORD] = self.current[WORD].replace(b"\n---\n", "\nquiz_exclusions: [招待]\n---\n".encode())
        self.assertEqual([], self.errors())
        self.current[WORD] = self.current[WORD].replace("quiz_exclusions: [招待]\n".encode(), b"")
        self.assertIn(f"{WORD}: whole-word metadata differs from base", self.errors())

    def test_exit_status_follows_actual_audit(self):
        for wrong,rc in ((False,0),(True,1)):
            if wrong:self.current[STROKE]+=b"x"
            with redirect_stdout(io.StringIO()):
                actual=self.check["main"]([], loader=lambda *_:self.check["audit"](
                    self.base,self.source,self.current,{NEW},{WORD},self.edits,self.records))
            self.assertEqual(rc,actual)

    def test_missing_example_or_nonunique_exception_fails(self):
        example = "\n- 新しいです。（あたらしいです。）\n".encode()
        self.source[WORD] += example
        self.assertTrue(self.errors())
        self.current[WORD] += example
        self.assertFalse(self.errors())
        self.edits[0]["before"] = "already missing"
        self.assertIn(f"{OLD}: status clause not unique in base",self.errors())

    def test_missing_available_link_and_broken_extra_link_are_distinct(self):
        self.source[WORD] += b"\n[more](../kanji/old-extra.md)"
        self.current["kanji/old-extra.md"] = self.base["kanji/old-extra.md"] = b"existing"
        self.assertEqual([f"{WORD}: missing available source destination"],self.errors())
        self.current[WORD] += b"\n[more](../kanji/old-extra.md) [wrong](no-such-word.md)"
        self.assertEqual([f"{WORD}: broken outgoing link"],self.errors())

    def test_revision_and_ledger_mode_distinguish_candidate_and_acceptance_receipts(self):
        trees = {self.check["BASE"]: self.base, self.check["SOURCE"]: self.source, "resolved": self.current}
        tracking = ("show", "resolved:docs/translation-tracking.json")
        register = ("show", "resolved:docs/translation-batches/w12-status-edits.json")
        objects = {
            ("rev-parse", "--verify", "candidate^{commit}"): b"resolved\n",
            register: json.dumps({"edits": self.edits}).encode(),
        }
        def invoke(*flags):
            with redirect_stdout(io.StringIO()) as output:
                rc = self.check["main"](["--revision", "candidate", *flags])
            report = json.loads(output.getvalue())
            self.assertEqual("resolved", report.get("revision"))
            return rc, report["verifiedLedger"], report["errors"]

        with patch.dict(self.check["snapshot"].__globals__, COHORT={NEW}, WHOLE={WORD},
                        STATUS_EDITS_SHA256=sha256(objects[register]).hexdigest()), \
             patch.dict(self.check["W10"], git=lambda *args: objects[args], tree=trees.__getitem__):
            self.assertEqual((0, False, []), invoke())
            def ledger():
                return json.dumps({"records": [dict(path=p, **r) for p, r in self.records.items()]}).encode()
            objects[tracking] = ledger()
            self.assertEqual((0, True, []), invoke("--ledger"))
            del self.records[NEW]["omittedQuizExclusions"]
            objects[tracking] = ledger()
            self.assertEqual((1, False, [f"{NEW}: omittedQuizExclusions differs from expected ['失']"]),
                             invoke("--ledger"))
            self.current[OLD] = self.current[OLD].replace(b"Keep.", b"Changed.")
            objects[register] = json.dumps({"edits": self.edits + [
                {"path": OLD, "before": "Keep.", "after": "Changed."}]}).encode()
            self.assertEqual((1, False, ["status edit register differs from the reviewed bytes"]), invoke())
