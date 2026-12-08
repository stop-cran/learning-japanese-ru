"""Exercise the W22 proof on small source/base/candidate blob maps."""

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


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w22-closure-check.py"
NEW, WORD, KEPT = "words/新.md", "words/例.md", "words/旧.md"
OLD, HELD, WHOLE = "kanji/古.md", "kanji/今.md", "kanji/受.md"
STROKE, ONLY = "strokes/古.json", "reading/ru.md"
ROWS = (NEW, OLD, WORD, HELD, WHOLE)
UNLISTED = "unlisted byte change after removing wrappers"
STALE = "base record missing or source changed; wrapper-only closure needs whole reconciliation"


def h(data):
    return sha256(data).hexdigest()


def lf(data):
    return data.replace(b"\r\n", b"\n")


class W22ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.check = runpy.run_path(str(SCRIPT))

    def setUp(self):
        def raw(text):
            return text.encode()
        self.base = {
            # コ is linked only to the cohort, ク only to an absent card, ム only to a present non-cohort card.
            OLD: raw("---\nquizOnyomi: [ゴ]\n---\n| コ | онное | 新 |\n| ク | онное | 欠 |\n"
                     "| ム | онное | [例](../words/例.md) |\n新 is absent. Keep.\n"),
            WORD: raw("---\ntitle: пример\n---\n新 и старое.\n"),
            # One cohort link already exists at base, so only the table link is added.
            HELD: raw("---\nquizOnyomi: [コン, キン]\n---\n| コン | онное | 新 |\n[新](../words/新.md) сейчас.\n"),
            WHOLE: raw("---\nquizOnyomi: [ジュ]\n---\n| ジュ | онное | [例](../words/例.md) |\n\n"
                       "- 受けます。（うけます。）\nСтарое.\n"),
            KEPT: raw("---\ntitle: старый\n---\nold\n"), STROKE: b"strokes\r\n", ONLY: raw("только\n")}
        self.source = {
            NEW: raw("---\r\ntitle: new\r\njlpt: 2\r\nquiz_exclusions: [例]\r\n---\r\n## Meaning\r\n\r\n"
                     "- 新しいです。（あたらしいです。）\r\n- 古いです。\r\n(ふるいです。)\r\n- 高いです。 (たかいです。)\r\n"
                     "\r\n[例](例.md)\r\n"),
            OLD: raw("---\r\nquizOnyomi: [コ, ク, ゴ, ム]\r\n---\r\n| コ | on | [新](../words/新.md) |\r\n"
                     "| ク | on | [欠](../words/欠.md) |\r\n| ム | on | [例](../words/例.md) |\r\n"),
            WORD: raw("---\r\ntitle: example\r\nquiz_exclusions: [無]\r\n---\r\n[新](新.md) and old.\r\n"),
            HELD: raw("---\r\nquizOnyomi: [コン, キン]\r\n---\r\n| コン | on | [新](../words/新.md) |\r\n"
                      "[新](../words/新.md) now.\r\n"),
            WHOLE: raw("---\r\nquizOnyomi: [ジュ]\r\n---\r\n| ジュ | on | [例](../words/例.md) |\r\n\r\n"
                       "- 受けます。（うけます。）\r\n- [新](../words/新.md) — new.\r\n[欠](../words/欠.md)\r\n"),
            KEPT: raw("---\r\ntitle: old\r\n---\r\nsource\r\n"), STROKE: b"x"}
        self.current = {**self.base,
            NEW: raw("---\ntitle: новый\njlpt: 2\nquiz_exclusions: [例, 旧]\n---\n## Значение\n\n"
                     "- 新しいです。（あたらしいです。）\n- 古いです。\n(ふるいです。)\n- 高いです。 (たかいです。)\n"
                     "\n[例](例.md)\n"),
            OLD: raw("---\nquizOnyomi: [コ, ゴ]\n---\n| コ | онное | [新](../words/新.md) |\n| ク | онное | 欠 |\n"
                     "| ム | онное | [例](../words/例.md) |\n新 is present. Keep.\n"),
            WORD: raw("---\ntitle: пример\n---\n[新](新.md) и старое.\n"),
            HELD: raw("---\nquizOnyomi: [コン, キン]\n---\n| コン | онное | [新](../words/新.md) |\n"
                      "[新](../words/新.md) сейчас.\n"),
            WHOLE: raw("---\nquizOnyomi: [ジュ]\n---\n| ジュ | онное | [例](../words/例.md) |\n\n"
                       "- 受けます。（うけます。）\n- [新](../words/新.md) — новое.\nНовое.\n")}
        # The whole card's registered insertion carries its cohort wrapper.
        self.edits = [{"path": OLD, "before": "新 is absent.", "after": "新 is present."},
                      {"path": WHOLE, "before": "Старое.", "after": "- [新](../words/新.md) — новое.\nНовое."}]
        self.whole = {WHOLE}
        self.base_records = {p: {"path": p, "sourceSha256": h(lf(self.source[p]))} for p in (OLD, WORD, HELD)}
        self.base_records.update({WHOLE: {"path": WHOLE, "sourceSha256": "older source"},
                                  KEPT: {"path": KEPT, "reviewStatus": "accepted"}, STROKE: {"path": STROKE}})
        omitted = {OLD: {"omittedOptionalLinks": ["../words/欠.md"], "omittedQuizReadings": {"quizOnyomi": ["ク"]}},
                   WORD: {"omittedQuizExclusions": ["無"]}, WHOLE: {"omittedOptionalLinks": ["../words/欠.md"]}}
        self.records = deepcopy(self.base_records)
        for p in ROWS:
            self.records[p] = {"path": p, "sourceCommit": self.check["SOURCE"], "reviewStatus": "accepted",
                               "coverage": "complete", "ruRawSha256": h(self.current[p]),
                               "ruSha256": h(lf(self.current[p])), "sourceRawSha256": h(self.source[p]),
                               "sourceSha256": h(lf(self.source[p])), "reviewEvidence": [self.check["EVIDENCE"]],
                               "adaptations": ["W22: fixture."], **omitted.get(p, {})}
        self.declared = {"RU_ONLY_EXCLUSIONS": {NEW: ["旧"]}}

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

    def test_valid_fixture_rows(self):
        report = self.audit()
        self.assertEqual([], report["errors"])
        rows = report["records"]
        self.assertEqual({NEW: "author", OLD: "restore", WORD: "wrap", HELD: "wrap", WHOLE: "whole"},
                         {p: r["decision"] for p, r in rows.items()})
        self.assertEqual({"quizOnyomi": ["コ", "ゴ"]}, rows[OLD]["restoredFields"])
        self.assertNotIn("restoredFields", rows[HELD])
        self.assertEqual({p: {NEW: 1} for p in (OLD, WORD, HELD, WHOLE)},
                         {p: rows[p]["addedLinks"] for p in (OLD, WORD, HELD, WHOLE)})
        self.assertEqual((["旧"], 3), (rows[NEW].get("ruOnlyExclusions"), rows[NEW]["exampleFragments"]))
        self.assertEqual(1, rows[WHOLE].get("examplePairs"))
        self.assertEqual((h(self.source[OLD]), h(self.current[OLD]), h(self.base[OLD])),
                         (rows[OLD]["sourceRaw"], rows[OLD]["ruRaw"], rows[OLD].get("baseRaw")))
        self.assertNotIn("baseRaw", rows[NEW])
        self.assertEqual({OLD: {"omittedOptionalLinks": ["../words/欠.md"], "omittedQuizReadings": {"quizOnyomi": ["ク"]}},
                          WORD: {"omittedQuizExclusions": ["無"]}, WHOLE: {"omittedOptionalLinks": ["../words/欠.md"]}},
                         {p: {k: v for k, v in r.items() if k.startswith("omitted")} for p, r in rows.items()
                          if any(k.startswith("omitted") for k in r)})
        self.assertEqual([], self.ledger_errors())

    def test_whole_card_without_cohort_link_is_still_audited(self):
        self.whole.add(KEPT)
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual("whole", report["records"][KEPT]["decision"])
        self.whole.add("kanji/無.md")
        self.assertEqual(["kanji/無.md: whole reconciliation card not audited"], self.errors())

    def test_cohort_lesson_guards(self):
        cases = (("title: новый\n", "title: новый\nimage: x.webp\n", "metadata changed: image"),
                 ("jlpt: 2", "jlpt: 1", "metadata changed: jlpt"), ("jlpt: 2\n", "", "metadata changed: jlpt"),
                 ("[例, 旧]", "[例]", "quiz_exclusions differ"), ("[例, 旧]", "[旧, 例]", "quiz_exclusions differ"),
                 ("[例, 旧]", "[例, 旧, 古]", "quiz_exclusions differ"),
                 ("[例](例.md)", "例", "outgoing link destinations differ"),
                 ("[例](例.md)", "[例](例.md) [x](旧.md)", "outgoing link destinations differ"),
                 ("（あたらしいです。）", "（новое）", "example/reading fragments differ"),
                 ("新しいです。", "Новое.", "source Japanese text missing"))
        for old, new, message in cases:
            with self.subTest(old=old, new=new):
                errors = self.errors(self.changed(NEW, old, new))
                self.assertTrue(any(e.startswith(f"{NEW}: {message}") for e in errors), errors)
        self.assertIn(f"{NEW}: missing cohort lesson", self.errors({k: v for k, v in self.current.items() if k != NEW}))
        self.assertIn(f"{NEW}: Russian-only exclusion target absent: 旧",
                      self.errors({k: v for k, v in self.current.items() if k != KEPT}))
        self.assertIn(f"{NEW}: required source destination absent: words/例.md",
                      self.errors({k: v for k, v in self.current.items() if k != WORD}))
        self.base[NEW] = self.current[NEW]
        self.assertEqual([f"{NEW}: cohort lesson already present at base"], self.errors())
        # A cohort lesson already at base is reported once and never re-audited as an existing card.
        self.source[NEW] += "See [新](新.md).\r\n".encode()
        self.current[NEW] += "См. [新](新.md).\n".encode()
        self.base[NEW] = self.current[NEW]
        report = self.audit()
        self.assertEqual([f"{NEW}: cohort lesson already present at base"], report["errors"])
        self.assertEqual("author", report["records"][NEW]["decision"])

    def test_russian_only_guard_must_be_new_and_unique(self):
        repeat = f"{NEW}: Russian-only exclusion repeats a listed value: "
        cases = ((["例"], "[例, 例]", "例"), (["旧", "旧"], "[例, 旧, 旧]", "旧"))
        for extra, listed, value in cases:
            with self.subTest(extra=extra):
                errors = self.errors(self.changed(NEW, "[例, 旧]", listed), RU_ONLY_EXCLUSIONS={NEW: extra})
                self.assertEqual([repeat + value] * len(extra), errors)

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

    def test_quoted_example_fragments_are_checked(self):
        # Review 001 finding 1: a sentence closed by 。」 before its reading was not extracted.
        fragment = f"{NEW}: example/reading fragments differ from source (text, separator or order)"
        quoted = ("- 「何を買う」と書いてください。 (「なにをかう」とかいてください。)\n"
                  "- 「何、もう一度。」 (「なに、もういちど。」)\n")
        self.source[NEW] += quoted.replace("\n", "\r\n").encode()
        self.current[NEW] += quoted.encode()
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual(5, report["records"][NEW]["exampleFragments"])
        first, second = quoted.splitlines()
        cases = ((quoted, f"{second}\n{first}\n"),
                 ("「何、もう一度。」 (", "「何、もう一度。」\t("))
        for old, new in cases:
            with self.subTest(old=old, new=new):
                self.assertEqual([fragment], self.errors(self.changed(NEW, old, new)))

    def test_existing_cards_change_only_by_wrappers_registered_edits_and_restored_lines(self):
        cases = ((OLD, "[コ, ゴ]", "[ゴ]", UNLISTED), (OLD, "[コ, ゴ]", "[コ, ク, ゴ]", UNLISTED),
                 (OLD, "[コ, ゴ]", "[コ, ゴ, ム]", UNLISTED), (OLD, "[コ, ゴ]", "[ゴ, コ]", UNLISTED),
                 (OLD, "is present.", "is absent.", UNLISTED), (OLD, "Keep.", "Keep!", UNLISTED),
                 (OLD, "| ク | онное | 欠 |", "| ク | онное | [欠](../words/欠.md) |", "broken outgoing link"),
                 (WORD, "старое", "новое", UNLISTED), (WORD, "старое", "[старое](旧.md)", UNLISTED),
                 (WORD, "пример", "образец", UNLISTED), (WHOLE, "Новое.", "Новое!", UNLISTED))
        for path, old, new, message in cases:
            with self.subTest(path=path, old=old, new=new):
                self.assertIn(f"{path}: {message}", self.errors(self.changed(path, old, new)))
        self.assertEqual([f"{OLD}: {UNLISTED}"],
                         self.errors({**self.current, OLD: self.current[OLD].replace(b"\n", b"\r\n")}))
        self.assertEqual([f"{WORD}: cohort destination counts differ"],
                         self.errors(self.changed(WORD, "[新](新.md)", "新")))
        self.assertIn(f"{WORD}: missing inbound/restoration card",
                      self.errors({k: v for k, v in self.current.items() if k != WORD}))
        for side in (self.source, self.current):
            side[HELD] = side[HELD].replace("[コン, キン]".encode(), "[キン, コン]".encode())
        self.assertEqual([f"{HELD}: {UNLISTED}"], self.errors())
        self.setUp()
        for path, data in ((KEPT, b"changed"), (STROKE, b"strokes\n"), (ONLY, b"changed\n"), ("words/extra.md", b"x")):
            with self.subTest(unexpected=path):
                self.assertEqual([f"{path}: unexpected runtime change"], self.errors({**self.current, path: data}))
        self.assertEqual([f"{STROKE}: unexpected runtime change"],
                         self.errors({k: v for k, v in self.current.items() if k != STROKE}))

    def test_restored_reading_needs_exactly_one_quiz_line(self):
        self.base[OLD] += "quizOnyomi: [ゴ]\n".encode()
        self.current[OLD] += "quizOnyomi: [コ, ゴ]\n".encode()
        self.assertEqual([f"{OLD}: restored quizOnyomi needs exactly one base line"], self.errors())
        self.setUp()
        self.base[OLD] = self.base[OLD].replace("quizOnyomi: [ゴ]\n".encode(), b"")
        self.assertIn(f"{OLD}: restored quizOnyomi needs exactly one base line", self.errors())

    def test_target_quiz_guard_naming_a_cohort_word_must_be_restored(self):
        for key in ("quiz_exclusions", "quiz_distractors", "distractors"):
            with self.subTest(key=key):
                self.setUp()
                self.source[WORD] = self.source[WORD].replace("quiz_exclusions: [無]".encode(), f"{key}: [新]".encode())
                self.assertEqual([f"{WORD}: unhandled {key} restoration for 新"], self.errors())
                self.both(WORD, "title:", f"{key}: [新]\ntitle:")
                self.assertEqual([], self.errors())
        self.setUp()
        # A kanji card's guard names kanji/新.md, not the cohort word words/新.md.
        self.source[OLD] = self.source[OLD].replace(b"quizOnyomi:", "quiz_exclusions: [新]\r\nquizOnyomi:".encode())
        report = self.audit()
        self.assertEqual(([], ["新"]), (report["errors"], report["records"][OLD].get("omittedQuizExclusions")))

    def rehash(self, path):
        self.records[path].update(ruRawSha256=h(self.current[path]), ruSha256=h(lf(self.current[path])),
                                  sourceRawSha256=h(self.source[path]), sourceSha256=h(lf(self.source[path])))

    def test_kunyomi_and_whole_card_restorations(self):
        for side in (self.base, self.source, self.current):
            side[OLD] = side[OLD].replace(b"quizOnyomi", b"quizKunyomi")
        self.records[OLD]["omittedQuizReadings"] = {"quizKunyomi": ["ク"]}
        self.rehash(OLD)
        self.base_records[OLD]["sourceSha256"] = h(lf(self.source[OLD]))
        report = self.audit()
        self.assertEqual(([], "restore", {"quizKunyomi": ["コ", "ゴ"]}),
                         (report["errors"], report["records"][OLD]["decision"],
                          report["records"][OLD].get("restoredFields")))
        self.assertEqual([], self.ledger_errors())
        self.setUp()

        def insert(data, old, new):
            self.assertEqual(1, data.count(old.encode()), old)
            return data.replace(old.encode(), new.encode())
        # A whole card that also restores a reading stays whole, so its older base record is allowed.
        row, source_row = "| ジュ | онное | [例](../words/例.md) |\n", "| ジュ | on | [例](../words/例.md) |\r\n"
        self.base[WHOLE] = insert(self.base[WHOLE], row, row + "| ズ | онное | 新 |\n")
        self.current[WHOLE] = insert(insert(self.current[WHOLE], row, row + "| ズ | онное | [新](../words/新.md) |\n"),
                                     "[ジュ]", "[ジュ, ズ]")
        self.source[WHOLE] = insert(insert(self.source[WHOLE], source_row,
                                           source_row + "| ズ | on | [新](../words/新.md) |\r\n"), "[ジュ]", "[ジュ, ズ]")
        self.rehash(WHOLE)
        report = self.audit()
        rows = report["records"]
        self.assertEqual(([], "whole", {"quizOnyomi": ["ジュ", "ズ"]}, {NEW: 2}),
                         (report["errors"], rows[WHOLE]["decision"], rows[WHOLE].get("restoredFields"),
                          rows[WHOLE]["addedLinks"]))
        self.assertEqual([], self.ledger_errors())

    def test_status_register_anchor_and_scope(self):
        self.both(OLD, "Keep.", "Keep. 新 is absent.")
        self.assertEqual([f"{OLD}: registered edit anchor not unique in base"], self.errors())
        for path in (KEPT, NEW):
            with self.subTest(path=path):
                self.setUp()
                self.edits.append({"path": path, "before": "old", "after": "old"})
                self.assertEqual([f"{path}: registered edit outside whole or restored cards"], self.errors())
        self.setUp()
        self.edits.append({"path": WORD, "before": "старое", "after": "новое"})
        self.assertEqual([f"{WORD}: registered edit outside whole or restored cards"],
                         self.errors(self.changed(WORD, "старое", "новое")))

    def test_whole_card_guards(self):
        # Both sides are unwrapped, so a dropped insertion wrapper is caught by counts, not as a byte change.
        self.assertEqual([f"{WHOLE}: cohort destination counts differ", f"{WHOLE}: missing available source destination"],
                         self.errors(self.changed(WHOLE, "- [新](../words/新.md) — новое.", "- 新 — новое.")))
        self.both(WHOLE, "[例](../words/例.md)", "例")
        self.assertEqual([f"{WHOLE}: missing available source destination"], self.errors())
        self.setUp()
        self.both(WHOLE, "（うけます。）", "（うけます）")
        self.assertEqual([f"{WHOLE}: source example/reading pairs missing"], self.errors())
        self.setUp()
        self.both(WORD, "старое.", "старое. [x](無.md)")
        self.assertEqual([f"{WORD}: broken outgoing link"], self.errors())

    def test_ledger_fields_hashes_and_untouched_records(self):
        mutations = [(OLD, "omittedOptionalLinks", None), (OLD, "omittedQuizReadings", None),
                     (WHOLE, "omittedOptionalLinks", None), (WORD, "omittedQuizExclusions", None),
                     (NEW, "omittedQuizExclusions", ["例"]), (NEW, "omittedQuizReadings", {"quizOnyomi": ["シン"]}),
                     (HELD, "omittedOptionalLinks", ["新.md"]), (NEW, "ruRawSha256", "0"), (WORD, "ruSha256", "0"),
                     (OLD, "sourceRawSha256", "0"), (WHOLE, "sourceSha256", "0"), (HELD, "sourceCommit", "0"),
                     (OLD, "reviewStatus", "draft"), (WORD, "coverage", "partial"),
                     (HELD, "reviewEvidence", ["docs/other.md"]), (WHOLE, "adaptations", ["W14: fixture."]),
                     (NEW, "adaptations", None)]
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
        for path in (OLD, WORD):
            for change in ("older", "missing"):
                base_records = deepcopy(self.base_records)
                if change == "older":
                    base_records[path]["sourceSha256"] = "older source"
                else:
                    del base_records[path]
                with self.subTest(path=path, change=change):
                    self.assertEqual([f"{path}: {STALE}"], self.ledger_errors(base_records=base_records))
        for change in ("edit", "add", "remove"):
            records = deepcopy(self.records)
            if change == "edit":
                target = KEPT
                records[target]["reviewStatus"] = "pending"
            elif change == "add":
                target = "words/other.md"
                records[target] = {"path": target}
            else:
                target = STROKE
                del records[target]
            with self.subTest(change=change):
                self.assertEqual([f"{target}: ledger record outside W22 changed"], self.ledger_errors(records))
        # Ledger mode without a base ledger cannot vouch for a wrapper-only closure.
        self.assertIn(f"{WORD}: {STALE}", self.errors(records=self.records))

    def test_file_absent_from_source_is_compared_only_as_bytes(self):
        try:
            self.assertEqual([], self.errors())
            self.assertEqual([f"{ONLY}: unexpected runtime change"],
                             self.errors(self.changed(ONLY, "только", "иначе")))
        except KeyError as missing:
            self.fail(f"a base file absent from the source was read from the source: {missing}")

    def test_exit_status_follows_actual_audit(self):
        for wrong, rc in ((False, 0), (True, 1)):
            current = self.changed(WORD, "старое", "новое") if wrong else self.current
            with redirect_stdout(io.StringIO()):
                actual = self.check["main"]([], loader=lambda *_: self.audit(current))
            self.assertEqual(rc, actual)

    def test_revision_and_ledger_mode_use_committed_register_and_base_ledger(self):
        trees = {self.check["BASE"]: self.base, self.check["SOURCE"]: self.source, "resolved": self.current}
        register = ("show", "resolved:docs/translation-batches/w22-status-edits.json")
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
            summary = json.loads(output.getvalue())
            self.assertEqual("resolved", summary["revision"])
            return rc, summary["verifiedLedger"], summary["errors"]

        def lookup(table, key):
            if key not in table:
                self.fail(f"unexpected object request: {key}")
            return table[key]

        with patch.dict(self.check["snapshot"].__globals__, COHORT={NEW}, WHOLE=self.whole,
                        tree=lambda name: lookup(trees, name),
                        STATUS_EDITS_SHA256=h(objects[register]), **self.declared), \
             patch.dict(self.check["W10"], git=lambda *args: lookup(objects, args)):
            self.assertEqual((0, False, []), invoke())
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "report.json"
                self.assertEqual((0, True, []), invoke("--ledger", "--output", str(output)))
                report = json.loads(output.read_text(encoding="utf8"))
            self.assertEqual(("resolved", True, [], "restore"), (report["revision"], report["verifiedLedger"],
                                                                 report["errors"], report["records"][OLD]["decision"]))
            objects[base_tracking] = ledger({p: r for p, r in self.base_records.items() if p != WORD})
            self.assertEqual((1, False, [f"{WORD}: {STALE}"]), invoke("--ledger"))
            objects[base_tracking] = ledger(self.base_records)
            self.records[KEPT]["reviewStatus"] = "pending"
            objects[tracking] = ledger(self.records)
            self.assertEqual((1, False, [f"{KEPT}: ledger record outside W22 changed"]), invoke("--ledger"))
            self.assertEqual((0, False, []), invoke())
            objects[register] = json.dumps({"edits": self.edits + [
                {"path": OLD, "before": "Keep.", "after": "Changed."}]}).encode()
            self.assertEqual((1, False, ["status edit register differs from the reviewed bytes"]), invoke())

    def test_script_entry_point_exits_with_audit_status(self):
        def run(register):
            def git(command, **_):
                self.assertEqual("git", command[0])
                if command[1:3] == ["rev-parse", "--verify"]:
                    return b"resolved\n"
                if command[1:] == ["show", "resolved:docs/translation-batches/w22-status-edits.json"]:
                    return register
                self.fail(f"unexpected Git call: {command}")
            with patch("subprocess.check_output", git), redirect_stdout(io.StringIO()) as output, \
                 patch("sys.argv", [str(SCRIPT), "--revision", "candidate"]), \
                 self.assertRaises(SystemExit) as raised:
                runpy.run_path(str(SCRIPT), run_name="__main__")
            return raised.exception.code, json.loads(output.getvalue())["errors"]

        self.assertEqual((1, ["status edit register differs from the reviewed bytes"]), run(b'{"edits": []}'))

    def test_script_entry_point_exit_status_matches_main_result(self):
        source = SCRIPT.read_text(encoding="utf8")
        footer = compile(source[source.index('if __name__ == "__main__":'):], str(SCRIPT), "exec")
        for result in (0, 1):
            with self.subTest(result=result):
                with self.assertRaises(SystemExit) as raised:
                    exec(footer, {"__name__": "__main__", "main": lambda: result})
                self.assertEqual(result, raised.exception.code)


if __name__ == "__main__":
    unittest.main()
