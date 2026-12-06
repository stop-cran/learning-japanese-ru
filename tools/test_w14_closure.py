"""Exercise the W14 proof on small source/base/candidate blob maps."""

from contextlib import redirect_stdout
from copy import deepcopy
from hashlib import sha256
import io
import json
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w14-closure-check.py"
NEW, STROKE = "kanji/新.md", "strokes/新.json"
OLD, FOIL, HELD = "kanji/古.md", "kanji/本.md", "kanji/今.md"
KEPT, END, OLD_STROKE = "kanji/旧.md", "kanji/末.md", "strokes/古.json"
WORD, WHOLE = "words/例.md", "words/全.md"
ROWS = (NEW, STROKE, OLD, FOIL, HELD, WORD, WHOLE)


def h(data):
    return sha256(data).hexdigest()


class W14ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.check = runpy.run_path(str(SCRIPT))

    def setUp(self):
        def raw(text):
            return text.encode()
        self.base = {
            OLD: raw("---\nquiz_exclusions: [末]\n---\n新 и [旧](旧.md).\n"),
            FOIL: raw("---\ndistractors: [旧, 末, 今]\n---\nкнига\n"),
            HELD: raw("---\nquiz_exclusions: [新]\n---\n新 сейчас.\n"),
            KEPT: raw("---\ndistractors: [今, 新]\n---\nстарый\n"),
            END: raw("---\ntitle: конец\n---\nконец\n"),
            WORD: raw("---\ntitle: пример\n---\n新 и старое.\n"),
            WHOLE: raw("---\ntitle: весь\n---\n新 и [古](../kanji/古.md), 欠.\n\n- 全部です。（ぜんぶです。）\n"
                       "- 新しい全集です。\n  あたらしいぜんしゅうです。\nСтарое.\n"),
            OLD_STROKE: b"old\n"}
        self.source = {
            NEW: raw("---\r\ntitle: new\r\njlpt: 2\r\nquizOnyomi: [シン, ジン]\r\nquizKunyomi: [あたら.しい]\r\n"
                     "quiz_exclusions: [古, 無]\r\ndistractors: [今, 欠]\r\n---\r\n## Readings\r\n\r\n"
                     "| シン | on | [全](../words/全.md) |\r\n| ジン | on | [欠](../words/欠.md) |\r\n"
                     "| あたら.しい | kun | 新しい |\r\n\r\nCompare [古](古.md) and [無](無.md).\r\n"),
            STROKE: b"stroke\r\n",
            OLD: raw("---\r\nquiz_exclusions: [新, 無]\r\n---\r\n[新](新.md) and [旧](旧.md).\r\n"),
            FOIL: raw("---\r\ndistractors: [欠, 新, 今]\r\n---\r\nbook\r\n"),
            HELD: raw("---\r\nquiz_exclusions: [新]\r\n---\r\n[新](新.md) now.\r\n"),
            KEPT: raw("---\r\ndistractors: [今, 新]\r\n---\r\nold\r\n"),
            END: raw("---\r\ntitle: end\r\n---\r\nend\r\n"),
            WORD: raw("---\r\ntitle: example\r\nquiz_exclusions: [無]\r\n---\r\n[新](../kanji/新.md) and old.\r\n"),
            WHOLE: raw("---\r\ntitle: all\r\n---\r\n[新](../kanji/新.md) and [古](../kanji/古.md), [欠](../kanji/欠.md)."
                       "\r\n\r\n- 全部です。（ぜんぶです。）\r\n- 新しい全集です。\r\n  あたらしいぜんしゅうです。\r\n")}
        self.current = {**self.base,
            NEW: raw("---\ntitle: новый\njlpt: 2\nquizOnyomi: [シン]\nquizKunyomi: [あたら.しい]\n"
                     "quiz_exclusions: [古, 末]\ndistractors: [今, 旧]\n---\n## Чтения\n\n"
                     "| シン | онное | [全](../words/全.md) |\n| ジン | онное | 欠 |\n"
                     "| あたら.しい | кунное | 新しい |\n\nСравните [古](古.md) и 無; не путайте с [旧](旧.md).\n"),
            STROKE: b"stroke\r\n",
            OLD: raw("---\nquiz_exclusions: [新, 末]\n---\n[新](新.md) и [旧](旧.md).\n"),
            FOIL: raw("---\ndistractors: [旧, 新, 今]\n---\nкнига\n"),
            HELD: raw("---\nquiz_exclusions: [新]\n---\n[新](新.md) сейчас.\n"),
            WORD: raw("---\ntitle: пример\n---\n[新](../kanji/新.md) и старое.\n"),
            WHOLE: self.base[WHOLE].replace("新 и".encode(), "[新](../kanji/新.md) и".encode())
                                   .replace("Старое.".encode(), "Новое.".encode())}
        self.edits = [{"path": WHOLE, "before": "Старое.", "after": "Новое."}]
        self.whole = {WHOLE}
        self.base_records = {p: {"path": p, "sourceSha256": h(self.source[p].replace(b"\r\n", b"\n"))}
                             for p in (OLD, FOIL, HELD, WORD)}
        self.base_records.update({WHOLE: {"path": WHOLE, "sourceSha256": "older source"},
                                  KEPT: {"path": KEPT, "reviewStatus": "accepted"}, END: {"path": END},
                                  OLD_STROKE: {"path": OLD_STROKE}})
        omitted = {NEW: {"omittedOptionalLinks": ["../words/欠.md", "無.md"], "omittedQuizExclusions": ["無"],
                         "omittedQuizReadings": {"quizOnyomi": ["ジン"]}},
                   OLD: {"omittedQuizExclusions": ["無"]}, WORD: {"omittedQuizExclusions": ["無"]},
                   WHOLE: {"omittedOptionalLinks": ["../kanji/欠.md"]}}
        self.records = deepcopy(self.base_records)
        for p in ROWS:
            self.records[p] = {"path": p, "sourceCommit": self.check["SOURCE"], "reviewStatus": "accepted",
                               "coverage": "complete", "ruRawSha256": h(self.current[p]),
                               "ruSha256": h(self.current[p].replace(b"\r\n", b"\n")),
                               "sourceRawSha256": h(self.source[p]),
                               "sourceSha256": h(self.source[p].replace(b"\r\n", b"\n")),
                               "reviewEvidence": [self.check["EVIDENCE"]], "adaptations": ["W14: fixture."],
                               **omitted.get(p, {})}
        self.declared = {"RU_ONLY_EXCLUSIONS": {NEW: ["末"]}, "REPLACED_DISTRACTORS": {NEW: {"欠": "旧"}},
                         "EXTRA_LINKS": {NEW: "旧"}}

    def audit(self, current=None, records=None, base_records=None, **declared):
        with patch.dict(self.check["audit"].__globals__, {**self.declared, **declared}):
            return self.check["audit"](self.base, self.source, self.current if current is None else current,
                                       {NEW}, self.whole, self.edits, records, base_records)

    def errors(self, current=None, records=None, base_records=None, **declared):
        return self.audit(current, records, base_records, **declared)["errors"]

    def ledger_errors(self, records=None, base_records=None):
        return self.errors(records=self.records if records is None else records,
                           base_records=self.base_records if base_records is None else base_records)

    def changed(self, path, old, new):
        data = self.current[path]
        self.assertEqual(1, data.count(old.encode()), (path, old))
        return {**self.current, path: data.replace(old.encode(), new.encode())}

    def both(self, path, old, new):
        for side in (self.base, self.current):
            self.assertEqual(1, side[path].count(old.encode()), (path, old))
            side[path] = side[path].replace(old.encode(), new.encode())

    def assertOnly(self, message, errors):
        self.assertEqual([message], errors)

    def test_valid_fixture_rows(self):
        report = self.audit()
        self.assertEqual([], report["errors"])
        rows = report["records"]
        self.assertEqual({NEW: "author", STROKE: "copy-strokes", OLD: "restore", FOIL: "restore", HELD: "wrap",
                          WORD: "wrap", WHOLE: "whole"}, {p: r["decision"] for p, r in rows.items()})
        self.assertEqual({"quiz_exclusions": ["新", "末"]}, rows[OLD]["restoredFields"])
        self.assertEqual({"distractors": ["旧", "新", "今"]}, rows[FOIL]["restoredFields"])
        self.assertEqual({NEW: 1}, rows[OLD]["addedLinks"])
        self.assertEqual({}, rows[FOIL]["addedLinks"])
        self.assertNotIn("restoredFields", rows[HELD])
        self.assertNotIn(KEPT, rows)
        self.assertEqual(["末"], rows[NEW]["ruOnlyExclusions"])
        self.assertEqual([["欠", "旧"]], rows[NEW]["replacedDistractors"])
        self.assertEqual([KEPT], rows[NEW]["extraLinks"])
        self.assertEqual({"quizOnyomi": ["ジン"]}, rows[NEW]["omittedQuizReadings"])
        self.assertEqual(2, rows[WHOLE]["examplePairs"])
        self.assertEqual([], self.ledger_errors())

    def test_stroke_must_be_present_and_raw_identical(self):
        for current in ({**self.current, STROKE: b"stroke\n"}, {k: v for k, v in self.current.items() if k != STROKE}):
            with self.subTest(present=STROKE in current):
                expected = [f"{STROKE}: missing or not raw-identical"]
                if STROKE in current:
                    expected.append(f"{STROKE}: unexpected runtime change")
                self.assertEqual(expected, self.errors(current))

    def test_cohort_lesson_metadata_and_readings(self):
        self.assertIn(f"{NEW}: missing cohort lesson", self.errors({k: v for k, v in self.current.items() if k != NEW}))
        cases = (("jlpt: 2", "jlpt: 1", "metadata changed: jlpt"),
                 ("title: новый\n", "title: новый\nimage: x.webp\n", "metadata changed: image"),
                 ("quizOnyomi: [シン]", "quizOnyomi: [シン, ジン]", "wrong quizOnyomi"),
                 ("quizOnyomi: [シン]", "quizOnyomi: []", "wrong quizOnyomi"),
                 ("quizKunyomi: [あたら.しい]\n", "", "wrong quizKunyomi"),
                 ("| ジン | онное", "|ジン | онное", "missing table row for ジン"))
        for old, new, message in cases:
            with self.subTest(old=old, new=new):
                self.assertOnly(f"{NEW}: {message}", self.errors(self.changed(NEW, old, new)))
        self.source[NEW] = self.source[NEW].replace("quizKunyomi: [あたら.しい]\r\n".encode(), b"")
        self.records[NEW]["sourceRawSha256"] = h(self.source[NEW])
        self.assertOnly(f"{NEW}: wrong quizKunyomi", self.errors())

    def test_cohort_lesson_exclusions_distractors_links_and_text(self):
        exclusions = "quiz_exclusions differ from available source list plus Russian-only guards"
        distractors = "distractors differ from source plus declared replacements"
        links = "outgoing link destinations differ from available source destinations plus declared additions"
        cases = (("[古, 末]", "[古]", exclusions), ("[古, 末]", "[末, 古]", exclusions),
                 ("[古, 末]", "[古, 末, 本]", exclusions), ("[今, 旧]", "[旧, 今]", distractors),
                 ("[今, 旧]", "[今]", distractors), ("[古](古.md)", "古", links),
                 ("[旧](旧.md)", "旧", links), ("и 無;", "и [無](無.md);", links),
                 ("и 無;", "и 無 [例](../words/例.md);", links),
                 ("新しい |", "новое |", "source Japanese text missing: ['新しい']"))
        for old, new, message in cases:
            with self.subTest(old=old, new=new):
                self.assertOnly(f"{NEW}: {message}", self.errors(self.changed(NEW, old, new)))
        without_end = {k: v for k, v in self.current.items() if k != END}
        self.assertIn(f"{NEW}: Russian-only exclusion target absent: 末", self.errors(without_end))
        self.assertIn(f"{NEW}: replaced source distractor is available: 欠",
                      self.errors({**self.current, "kanji/欠.md": b"---\ntitle: x\n---\n"}))
        for new, message in (("新", "distractor names the lesson itself"), ("今", "distractors repeat a kanji"),
                             ("古", "distractor is also a quiz exclusion: 古"),
                             ("無", "distractor is not an available kanji: 無")):
            with self.subTest(replacement=new):
                current = self.changed(NEW, "[今, 旧]", f"[今, {new}]")
                self.assertOnly(f"{NEW}: {message}", self.errors(current, REPLACED_DISTRACTORS={NEW: {"欠": new}}))
        broken = self.changed(NEW, "и 無;", "и [無](無.md);")
        self.assertOnly(f"{NEW}: declared added link is broken", self.errors(broken, EXTRA_LINKS={NEW: "旧無"}))
        self.assertOnly(f"{NEW}: " + links, self.errors(EXTRA_LINKS={}))

    def test_existing_cards_change_only_by_wrappers_registered_edits_and_restored_lines(self):
        unlisted = "unlisted byte change after removing wrappers"
        cases = ((OLD, "[新, 末]", "[末, 新]"), (OLD, "[新, 末]", "[新]"), (OLD, "[新, 末]", "[末]"),
                 (FOIL, "[旧, 新, 今]", "[旧, 末, 今]"), (FOIL, "[旧, 新, 今]", "[欠, 新, 今]"),
                 (WORD, "старое", "новое"), (WORD, "пример", "образец"), (WORD, "старое.\n", "старое.\r\n"),
                 (OLD, "[旧](旧.md)", "旧"), (WHOLE, "Новое.", "Старое."), (WHOLE, "Новое.", "Новое!"))
        for path, old, new in cases:
            with self.subTest(path=path, old=old, new=new):
                self.assertOnly(f"{path}: {unlisted}", self.errors(self.changed(path, old, new)))
        counts = f"{WORD}: cohort destination counts differ"
        self.assertIn(counts, self.errors(self.changed(WORD, "[新](../kanji/新.md)", "新")))
        self.assertIn(counts, self.errors(self.changed(WORD, "старое", "[新](../kanji/新.md)")))
        self.assertIn(f"{WORD}: missing inbound/restoration card",
                      self.errors({k: v for k, v in self.current.items() if k != WORD}))
        self.both(WORD, "старое", "[старое](../kanji/無.md)")
        self.assertOnly(f"{WORD}: broken outgoing link", self.errors())

    def test_restoration_applies_only_where_target_names_a_cohort_kanji_missing_at_base(self):
        self.base[KEPT] = self.base[KEPT].replace("[今, 新]".encode(), "[今, 末]".encode())
        self.assertEqual([f"{KEPT}: unlisted byte change after removing wrappers"],
                         self.errors({**self.current, KEPT: self.base[KEPT]}))
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual(("restore", {"distractors": ["今", "新"]}),
                         (report["records"][KEPT]["decision"], report["records"][KEPT]["restoredFields"]))
        self.setUp()
        self.base[FOIL] = self.base[FOIL].replace("[旧, 末, 今]".encode(), "[旧, 今]".encode())
        self.current[FOIL] = self.base[FOIL]
        self.assertEqual([f"{FOIL}: unhandled distractors restoration for 新"], self.errors())
        self.setUp()
        self.source[HELD] = self.source[HELD].replace(b"---\r\n[", "quiz_distractors: [新]\r\n---\r\n[".encode())
        self.assertEqual([f"{HELD}: unhandled quiz_distractors restoration for 新"], self.errors())
        self.setUp()
        self.source[WORD] = self.source[WORD].replace("[無]".encode(), "[新, 末]".encode())
        for side in (self.base, self.current):
            side[WORD] = side[WORD].replace("пример\n---".encode(), "пример\nquiz_exclusions: [末]\n---".encode())
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual("wrap", report["records"][WORD]["decision"])
        self.assertNotIn("restoredFields", report["records"][WORD])
        self.setUp()
        self.base[NEW] = self.current[NEW]
        self.assertOnly(f"{NEW}: cohort lesson already present at base", self.errors())
        self.setUp()
        self.base[OLD] = self.base[OLD].replace("quiz_exclusions: [末]\n".encode(), b"")
        self.current[OLD] = self.current[OLD].replace("quiz_exclusions: [新, 末]\n".encode(), b"")
        self.assertOnly(f"{OLD}: restored quiz_exclusions needs exactly one base line", self.errors())

    def test_whole_cards_keep_source_destinations_examples_and_register(self):
        self.both(WHOLE, "[古](../kanji/古.md)", "古")
        self.assertOnly(f"{WHOLE}: missing available source destination", self.errors())
        self.setUp()
        self.both(WHOLE, "  あたらしいぜんしゅうです。\n", "")
        self.assertOnly(f"{WHOLE}: source example/reading pairs missing", self.errors())
        self.setUp()
        self.whole = {WHOLE, "words/無.md"}
        self.assertOnly("words/無.md: whole reconciliation card not audited", self.errors())
        self.setUp()
        self.base[WHOLE] += "Старое.\n".encode()
        self.current[WHOLE] += "Старое.\n".encode()
        self.assertOnly(f"{WHOLE}: registered edit anchor not unique in base", self.errors())
        self.setUp()
        for path in (WORD, KEPT, NEW):
            with self.subTest(edit=path):
                self.edits[1:] = [{"path": path, "before": "x", "after": "x"}]
                self.assertIn(f"{path}: registered edit outside whole reconciliation cards", self.errors())
        self.setUp()
        self.whole = set()
        self.assertOnly(f"{WHOLE}: registered edit outside whole reconciliation cards", self.errors())
        self.setUp()
        self.source[WHOLE] = self.source[WHOLE].replace("[新](../kanji/新.md) and".encode(), "新 and".encode())
        self.current[WHOLE] = self.current[WHOLE].replace("[新](../kanji/新.md) и".encode(), "新 и".encode())
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual("whole", report["records"][WHOLE]["decision"])

    def test_unexpected_runtime_changes(self):
        for path, data in ((KEPT, b"changed"), (OLD_STROKE, b"old\r\n"), ("words/extra.md", b"x"),
                           ("strokes/extra.json", b"x")):
            with self.subTest(path=path):
                self.assertOnly(f"{path}: unexpected runtime change", self.errors({**self.current, path: data}))
        self.assertIn(f"{END}: unexpected runtime change",
                      self.errors({k: v for k, v in self.current.items() if k != END}))

    def test_ledger_fields_hashes_and_untouched_records(self):
        mutations = [(NEW, "omittedOptionalLinks", None), (NEW, "omittedQuizExclusions", None),
                     (NEW, "omittedQuizReadings", None), (OLD, "omittedQuizExclusions", ["新", "無"]),
                     (WHOLE, "omittedOptionalLinks", ["../kanji/欠.md", "../kanji/新.md"]),
                     (STROKE, "omittedQuizReadings", {"quizOnyomi": ["シン"]}),
                     (HELD, "omittedOptionalLinks", ["新.md"]), (NEW, "ruRawSha256", "0"), (WORD, "ruSha256", "0"),
                     (FOIL, "sourceRawSha256", "0"), (STROKE, "sourceSha256", "0"), (WORD, "sourceCommit", "0"),
                     (OLD, "reviewStatus", "draft"), (WHOLE, "coverage", "partial"), (HELD, "reviewEvidence", None),
                     (NEW, "reviewEvidence", ["docs/translation-batches/w13-words-reconciliation.md"]),
                     (STROKE, "adaptations", None), (WORD, "adaptations", ["W13: older note."])]
        for path, key, value in mutations:
            records = deepcopy(self.records)
            if value is None:
                del records[path][key]
            else:
                records[path][key] = value
            with self.subTest(path=path, key=key):
                errors = self.ledger_errors(records)
                self.assertEqual(1, len(errors), errors)
                self.assertTrue(errors[0].startswith(f"{path}: "), errors)
        records = deepcopy(self.records)
        del records[WORD]
        self.assertIn(f"{WORD}: missing ledger record", self.ledger_errors(records))
        for change in ("edit", "add", "remove"):
            records = deepcopy(self.records)
            if change == "edit":
                records[KEPT]["reviewStatus"] = "pending"
                target = KEPT
            elif change == "add":
                target = "words/other.md"
                records[target] = {"path": target}
            else:
                target = OLD_STROKE
                del records[target]
            with self.subTest(change=change):
                self.assertOnly(f"{target}: ledger record outside W14 changed", self.ledger_errors(records))

    def test_wrapper_and_restoration_need_an_unchanged_source_base_record(self):
        message = "base record missing or source changed; wrapper-only closure needs whole reconciliation"
        for path in (WORD, OLD, FOIL, HELD):
            for change in ("source", "missing"):
                base_records = deepcopy(self.base_records)
                if change == "source":
                    base_records[path]["sourceSha256"] = "older source"
                else:
                    del base_records[path]
                records = {**deepcopy(base_records), **{p: self.records[p] for p in ROWS}}
                with self.subTest(path=path, change=change):
                    self.assertOnly(f"{path}: {message}", self.ledger_errors(records, base_records))
        self.assertEqual("older source", self.base_records[WHOLE]["sourceSha256"])
        self.assertEqual([], self.ledger_errors())

    def test_exit_status_follows_actual_audit(self):
        for wrong, rc in ((False, 0), (True, 1)):
            current = self.changed(WORD, "старое", "новое") if wrong else self.current
            with redirect_stdout(io.StringIO()):
                actual = self.check["main"]([], loader=lambda *_: self.audit(current))
            self.assertEqual(rc, actual)

    def test_revision_and_ledger_mode_use_committed_register_and_base_ledger(self):
        trees = {self.check["BASE"]: self.base, self.check["SOURCE"]: self.source, "resolved": self.current}
        register = ("show", "resolved:docs/translation-batches/w14-status-edits.json")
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

        with patch.dict(self.check["snapshot"].__globals__, COHORT={NEW}, WHOLE={WHOLE}, tree=trees.__getitem__,
                        STATUS_EDITS_SHA256=h(objects[register]), **self.declared), \
             patch.dict(self.check["W10"], git=lambda *args: objects[args]):
            self.assertEqual((0, False, []), invoke())
            self.assertEqual((0, True, []), invoke("--ledger"))
            with tempfile.TemporaryDirectory() as folder:
                out = Path(folder) / "report.json"
                self.assertEqual((0, True, []), invoke("--ledger", "--output", str(out)))
                saved = json.loads(out.read_text(encoding="utf8"))
                self.assertEqual(("resolved", True, "whole"),
                                 (saved["revision"], saved["verifiedLedger"], saved["records"][WHOLE]["decision"]))
            base_records = deepcopy(self.base_records)
            del base_records[WORD]
            objects[base_tracking] = ledger(base_records)
            self.assertEqual((1, False, [f"{WORD}: base record missing or source changed; "
                                         "wrapper-only closure needs whole reconciliation"]), invoke("--ledger"))
            objects[base_tracking] = ledger(self.base_records)
            self.records[KEPT]["reviewStatus"] = "pending"
            objects[tracking] = ledger(self.records)
            self.assertEqual((1, False, [f"{KEPT}: ledger record outside W14 changed"]), invoke("--ledger"))
            self.assertEqual((0, False, []), invoke())
            objects[register] = json.dumps({"edits": self.edits + [
                {"path": WHOLE, "before": "весь", "after": "целый"}]}).encode()
            self.assertEqual((1, False, ["status edit register differs from the reviewed bytes"]), invoke())


if __name__ == "__main__":
    unittest.main()
