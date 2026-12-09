"""Exercise the W26 proof on small source/base/candidate blob maps."""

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


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w26-closure-check.py"
NEW, STROKE, WNEW = "kanji/新.md", "strokes/新.json", "words/新しい.md"
OLD, FOIL, HELD = "kanji/古.md", "kanji/本.md", "kanji/今.md"
KEPT, END, OLD_STROKE = "kanji/旧.md", "kanji/末.md", "strokes/古.json"
WORD, GUARD, DEFER, DEFER_KANJI = "words/例.md", "words/古い.md", "words/延.md", "kanji/延.md"
COHORT = {NEW, WNEW}
ROWS = (NEW, STROKE, WNEW, OLD, FOIL, HELD, WORD)
NOT_AT_LINE = "registered edit not at its recorded line"
UNLISTED = "unlisted byte change after removing wrappers"
LABELS = "wrapper labels differ from the source's labels for cohort destinations"
FRAGMENT = f"{WNEW}: example/reading fragments differ from source (text, separator or order)"
STALE = "base record missing or source changed; wrapper-only closure needs whole reconciliation"


def h(data):
    return sha256(data).hexdigest()


def lf(data):
    return data.replace(b"\r\n", b"\n")


class W26ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.check = runpy.run_path(str(SCRIPT))

    def setUp(self):
        def raw(text):
            return text.encode()
        self.base = {
            OLD: raw("---\nquiz_exclusions: [末]\n---\n新 и [旧](旧.md).\nНет 新.\n"),
            FOIL: raw("---\ndistractors: [旧, 末, 今]\n---\nкнига\n"),
            HELD: raw("---\nquiz_exclusions: [新]\n---\n新 сейчас.\n"),
            KEPT: raw("---\ndistractors: [今, 新]\n---\nстарый\n"),
            END: raw("---\ntitle: конец\n---\nконец\n"),
            WORD: raw("---\ntitle: пример\n---\n新 и 新しい старое.\n"),
            GUARD: raw("---\ntitle: старый\n---\nстарый\n"),
            DEFER: raw("---\ntitle: продление\n---\n新 и далее.\n"),
            OLD_STROKE: b"old\n"}
        self.source = {
            NEW: raw("---\r\ntitle: new\r\njlpt: 2\r\nquizOnyomi: [シン, ジン]\r\nquizKunyomi: [あたら.しい]\r\n"
                     "quiz_exclusions: [古, 無]\r\ndistractors: [今, 欠]\r\n---\r\n## Readings\r\n\r\n"
                     "| シン | on | [例](../words/例.md) |\r\n| ジン | on | [欠](../words/欠.md) |\r\n"
                     "| あたら.しい | kun | [新しい](../words/新しい.md) |\r\n\r\nCompare [古](古.md) and [無](無.md).\r\n"),
            STROKE: b"stroke\r\n",
            WNEW: raw("---\r\ntitle: new\r\njlpt: 2\r\nkanji: [新]\r\nquiz_exclusions: [無い]\r\n---\r\n## Meaning\r\n\r\n"
                      "New; see [新](../kanji/新.md), [無い](無い.md) and [例](例.md).\r\n\r\n"
                      "- 新しい本です。（あたらしいほんです。）\r\n- 新しい車です。\r\n  (あたらしいくるまです。)\r\n"
                      "- 「新しい」と書きます。 (「あたらしい」とかきます。)\r\n"),
            OLD: raw("---\r\nquiz_exclusions: [新, 無]\r\n---\r\n[新](新.md) and [旧](旧.md).\r\nHas [新](新.md).\r\n"),
            FOIL: raw("---\r\ndistractors: [欠, 新, 今]\r\n---\r\nbook\r\n"),
            HELD: raw("---\r\nquiz_exclusions: [新]\r\n---\r\n[新](新.md) now.\r\n"),
            KEPT: raw("---\r\ndistractors: [今, 新]\r\n---\r\nold\r\n"),
            END: raw("---\r\ntitle: end\r\n---\r\nend\r\n"),
            WORD: raw("---\r\ntitle: example\r\nquiz_exclusions: [無]\r\n---\r\n"
                      "[新](../kanji/新.md) and [新しい](新しい.md) old.\r\n"),
            GUARD: raw("---\r\ntitle: old\r\n---\r\nold\r\n"),
            DEFER: raw("---\r\ntitle: extension\r\n---\r\n[新](../kanji/新.md) and later, rewritten.\r\n")}
        self.current = {**self.base,
            NEW: raw("---\ntitle: новый\njlpt: 2\nquizOnyomi: [シン]\nquizKunyomi: [あたら.しい]\n"
                     "quiz_exclusions: [古, 末]\ndistractors: [今, 旧]\n---\n## Чтения\n\n"
                     "| シン | онное | [例](../words/例.md) |\n| ジン | онное | 欠 |\n"
                     "| あたら.しい | кунное | [新しい](../words/新しい.md) |\n\n"
                     "Сравните [古](古.md) и 無; не путайте с [旧](旧.md).\n"),
            STROKE: b"stroke\r\n",
            WNEW: raw("---\ntitle: новый\njlpt: 2\nkanji: [新]\nquiz_exclusions: [古い]\n---\n## Значение\n\n"
                      "Новый; см. [新](../kanji/新.md), 無い и [例](例.md).\n\n"
                      "- 新しい本です。（あたらしいほんです。）\n- 新しい車です。\n  (あたらしいくるまです。)\n"
                      "- 「新しい」と書きます。 (「あたらしい」とかきます。)\n"),
            OLD: raw("---\nquiz_exclusions: [新, 末]\n---\n[新](新.md) и [旧](旧.md).\nЕсть [新](新.md).\n"),
            FOIL: raw("---\ndistractors: [旧, 新, 今]\n---\nкнига\n"),
            HELD: raw("---\nquiz_exclusions: [新]\n---\n[新](新.md) сейчас.\n"),
            WORD: raw("---\ntitle: пример\n---\n[新](../kanji/新.md) и [新しい](新しい.md) старое.\n")}
        # The pre-ruled replacement on a restored card carries its own cohort wrapper, as on 催 l45.
        self.edits = [{"path": OLD, "line": "5", "operation": "replace-line", "before": "Нет 新.", "after": "Есть [新](新.md)."}]
        self.deferred = {DEFER}
        self.base_records = {p: {"path": p, "sourceSha256": h(lf(self.source[p]))} for p in (OLD, FOIL, HELD, WORD)}
        self.base_records.update({DEFER: {"path": DEFER, "sourceSha256": "older defer source"},
                                  KEPT: {"path": KEPT, "reviewStatus": "accepted"}, END: {"path": END},
                                  GUARD: {"path": GUARD}, OLD_STROKE: {"path": OLD_STROKE}})
        omitted = {NEW: {"omittedOptionalLinks": ["../words/欠.md", "無.md"], "omittedQuizExclusions": ["無"],
                         "omittedQuizReadings": {"quizOnyomi": ["ジン"]}},
                   WNEW: {"omittedOptionalLinks": ["無い.md"], "omittedQuizExclusions": ["無い"]},
                   OLD: {"omittedQuizExclusions": ["無"]}, WORD: {"omittedQuizExclusions": ["無"]}}
        self.records = deepcopy(self.base_records)
        for p in ROWS:
            self.records[p] = {"path": p, "sourceCommit": self.check["SOURCE"], "reviewStatus": "accepted",
                               "coverage": "complete", "ruRawSha256": h(self.current[p]),
                               "ruSha256": h(lf(self.current[p])), "sourceRawSha256": h(self.source[p]),
                               "sourceSha256": h(lf(self.source[p])), "reviewEvidence": [self.check["EVIDENCE"]],
                               "adaptations": ["W26: fixture."], **omitted.get(p, {})}
        # FOIL's target list keeps 欠, which has no lesson; its base adaptation 旧 stays, as on 旬, 激 and 階.
        self.declared = {"RU_ONLY_EXCLUSIONS": {NEW: ["末"], WNEW: ["古い"]}, "REPLACED_DISTRACTORS": {NEW: {"欠": "旧"}},
                         "EXTRA_LINKS": {NEW: {KEPT}}, "NOTATION": {}, "KEPT_ADAPTED": {FOIL: {0: "旧"}}}

    def audit(self, current=None, records=None, base_records=None, **declared):
        with patch.dict(self.check["audit"].__globals__, {**self.declared, **declared}):
            return self.check["audit"](self.base, self.source, self.current if current is None else current,
                                       COHORT, self.edits, records, base_records, self.deferred)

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

    def without(self, path):
        return {k: v for k, v in self.current.items() if k != path}

    def assertOnly(self, message, errors):
        self.assertEqual([message], errors)

    def test_valid_fixture_rows(self):
        report = self.audit()
        self.assertEqual([], report["errors"])
        rows = report["records"]
        self.assertEqual({NEW: "author", STROKE: "copy-strokes", WNEW: "author", OLD: "restore", FOIL: "restore",
                          HELD: "wrap", WORD: "wrap", DEFER: "defer"},
                         {p: r["decision"] for p, r in rows.items()})
        self.assertEqual({"quiz_exclusions": ["新", "末"]}, rows[OLD]["restoredFields"])
        self.assertEqual({"distractors": ["旧", "新", "今"]}, rows[FOIL]["restoredFields"])
        self.assertEqual(({NEW: 2}, {}, {NEW: 1}, {NEW: 1, WNEW: 1}),
                         tuple(rows[p]["addedLinks"] for p in (OLD, FOIL, HELD, WORD)))
        self.assertNotIn("restoredFields", rows[HELD])
        self.assertNotIn(KEPT, rows)
        self.assertEqual((["末"], ["古い"]), (rows[NEW]["ruOnlyExclusions"], rows[WNEW]["ruOnlyExclusions"]))
        self.assertEqual([["欠", "旧"]], rows[NEW]["replacedDistractors"])
        self.assertEqual([KEPT], rows[NEW]["extraLinks"])
        self.assertEqual(3, rows[WNEW]["exampleFragments"])
        self.assertNotIn("exampleFragments", rows[NEW])
        self.assertEqual({NEW: {"omittedOptionalLinks": ["../words/欠.md", "無.md"], "omittedQuizExclusions": ["無"],
                                "omittedQuizReadings": {"quizOnyomi": ["ジン"]}},
                          WNEW: {"omittedOptionalLinks": ["無い.md"], "omittedQuizExclusions": ["無い"]},
                          OLD: {"omittedQuizExclusions": ["無"]}, WORD: {"omittedQuizExclusions": ["無"]}},
                         {p: {k: v for k, v in r.items() if k.startswith("omitted")} for p, r in rows.items()
                          if any(k.startswith("omitted") for k in r)})
        self.assertEqual((h(self.source[OLD]), h(self.current[OLD]), h(self.base[OLD])),
                         (rows[OLD]["sourceRaw"], rows[OLD]["ruRaw"], rows[OLD]["baseRaw"]))
        self.assertNotIn("baseRaw", rows[WNEW])
        self.assertEqual({"decision": "defer", "sourceRaw": h(self.source[DEFER]), "baseRaw": h(self.base[DEFER]),
                          "ruRaw": h(self.base[DEFER]), "deferredLinks": {NEW: 1}}, rows[DEFER])
        self.assertEqual([], self.ledger_errors())

    def test_stroke_must_be_present_and_raw_identical(self):
        for current in ({**self.current, STROKE: b"stroke\n"}, self.without(STROKE)):
            with self.subTest(present=STROKE in current):
                expected = [f"{STROKE}: missing or not raw-identical"]
                if STROKE in current:
                    expected.append(f"{STROKE}: unexpected runtime change")
                self.assertEqual(expected, self.errors(current))

    def test_cohort_kanji_metadata_and_readings(self):
        self.assertIn(f"{NEW}: missing cohort lesson", self.errors(self.without(NEW)))
        cases = (("jlpt: 2\nquizOn", "jlpt: 1\nquizOn", "metadata changed: jlpt"),
                 ("title: новый\njlpt: 2\nquizOn", "title: новый\nimage: x.webp\njlpt: 2\nquizOn",
                  "metadata changed: image"),
                 ("quizOnyomi: [シン]", "quizOnyomi: [シン, ジン]", "wrong quizOnyomi"),
                 ("quizOnyomi: [シン]", "quizOnyomi: []", "wrong quizOnyomi"),
                 ("quizKunyomi: [あたら.しい]\n", "", "wrong quizKunyomi"),
                 ("| ジン | онное", "|ジン | онное", "missing table row for ジン"))
        for old, new, message in cases:
            with self.subTest(old=old, new=new):
                self.assertOnly(f"{NEW}: {message}", self.errors(self.changed(NEW, old, new)))
        self.source[NEW] = self.source[NEW].replace("quizKunyomi: [あたら.しい]\r\n".encode(), b"")
        self.assertOnly(f"{NEW}: wrong quizKunyomi", self.errors())

    def test_cohort_kanji_exclusions_distractors_links_and_text(self):
        exclusions = "quiz_exclusions differ from available source list plus Russian-only guards"
        distractors = "distractors differ from source plus declared replacements"
        links = "outgoing link destinations differ from available source destinations plus declared additions"
        cases = (("[古, 末]", "[古]", exclusions), ("[古, 末]", "[末, 古]", exclusions),
                 ("[古, 末]", "[古, 末, 本]", exclusions), ("[今, 旧]", "[旧, 今]", distractors),
                 ("[今, 旧]", "[今]", distractors), ("[古](古.md)", "古", links),
                 ("[旧](旧.md)", "旧", links), ("и 無;", "и [無](無.md);", links),
                 ("и 無;", "и 無 [古い](../words/古い.md);", links),
                 ("и 無;", "и нет;", "source Japanese text missing: ['無']"))
        for old, new, message in cases:
            with self.subTest(old=old, new=new):
                self.assertOnly(f"{NEW}: {message}", self.errors(self.changed(NEW, old, new)))
        self.assertIn(f"{NEW}: Russian-only exclusion target absent: 末", self.errors(self.without(END)))
        self.assertIn(f"{NEW}: replaced source distractor is available: 欠",
                      self.errors({**self.current, "kanji/欠.md": b"---\ntitle: x\n---\n"}))
        for new, message in (("新", "distractor names the lesson itself"), ("今", "distractors repeat a kanji"),
                             ("古", "distractor is also a quiz exclusion: 古"),
                             ("無", "distractor is not an available kanji: 無")):
            with self.subTest(replacement=new):
                current = self.changed(NEW, "[今, 旧]", f"[今, {new}]")
                self.assertOnly(f"{NEW}: {message}", self.errors(current, REPLACED_DISTRACTORS={NEW: {"欠": new}}))
        broken = self.changed(NEW, "и 無;", "и [無](無.md);")
        self.assertOnly(f"{NEW}: declared added link is broken",
                        self.errors(broken, EXTRA_LINKS={NEW: {KEPT, "kanji/無.md"}}))
        self.assertOnly(f"{NEW}: " + links, self.errors(EXTRA_LINKS={}))

    def test_declared_inline_reading_notation_stands_for_its_source_token(self):
        self.source[NEW] = self.source[NEW].replace("Compare [古]".encode(), "Compare 新た, [古]".encode())
        current = self.changed(NEW, "Сравните [古]", "Сравните 新（た）, [古]")
        notation = {NEW: {"新た": "新（た）"}}
        self.assertEqual([], self.errors(current, NOTATION=notation))
        for declared in ({}, {OLD: notation[NEW]}, {NEW: {"新た": "新（い）"}}):
            with self.subTest(notation=declared):
                self.assertOnly(f"{NEW}: source Japanese text missing: ['新た']",
                                self.errors(current, NOTATION=declared))

    def test_cohort_word_metadata_exclusions_links_and_text(self):
        exclusions = "quiz_exclusions differ from available source list plus Russian-only guards"
        links = "outgoing link destinations differ from available source destinations plus declared additions"
        # Distractors and quiz readings are free only on kanji lessons.
        cases = (("jlpt: 2\nkanji", "jlpt: 1\nkanji", "metadata changed: jlpt"),
                 ("kanji: [新]", "kanji: [新, 古]", "metadata changed: kanji"),
                 ("jlpt: 2\nkanji", "jlpt: 2\ndistractors: [古]\nkanji", "metadata changed: distractors"),
                 ("jlpt: 2\nkanji", "jlpt: 2\nquizOnyomi: [シン]\nkanji", "metadata changed: quizOnyomi"),
                 ("[古い]", "[]", exclusions), ("[古い]", "[古い, 例]", exclusions),
                 ("quiz_exclusions: [古い]\n", "", exclusions),
                 ("[例](例.md)", "例", links), ("無い и", "[無い](無い.md) и", links),
                 ("無い и", "無い [古い](古い.md) и", links),
                 ("無い и", "нет и", "source Japanese text missing: ['無い']"))
        for old, new, message in cases:
            with self.subTest(old=old, new=new):
                self.assertOnly(f"{WNEW}: {message}", self.errors(self.changed(WNEW, old, new)))
        # A word lesson takes no declared link additions: its destinations are exactly the available source ones.
        self.assertOnly(f"{WNEW}: " + links,
                        self.errors(self.changed(WNEW, "無い и", "無い [古い](古い.md) и"), EXTRA_LINKS={NEW: {KEPT}}))
        self.assertIn(f"{WNEW}: missing cohort lesson", self.errors(self.without(WNEW)))
        self.assertIn(f"{WNEW}: Russian-only exclusion target absent: 古い", self.errors(self.without(GUARD)))
        self.assertIn(f"{WNEW}: " + links, self.errors(self.without(WORD)))
        self.base[WNEW] = self.current[WNEW]
        report = self.audit()
        self.assertEqual([f"{WNEW}: cohort lesson already present at base"], report["errors"])
        self.assertEqual("author", report["records"][WNEW]["decision"])

    def test_russian_only_guard_must_be_new_and_unique(self):
        cases = ((NEW, ["古"], "[古, 末]", "[古, 古]", "古"), (NEW, ["末", "末"], "[古, 末]", "[古, 末, 末]", "末"),
                 (WNEW, ["古い", "古い"], "[古い]", "[古い, 古い]", "古い"))
        for path, extra, old, new, value in cases:
            with self.subTest(path=path, extra=extra):
                guards = {**self.declared["RU_ONLY_EXCLUSIONS"], path: extra}
                errors = self.errors(self.changed(path, old, new), RU_ONLY_EXCLUSIONS=guards)
                self.assertEqual([f"{path}: Russian-only exclusion repeats a listed value: {value}"] * len(extra),
                                 errors)
        # A guard names a lesson of the card's own group; the same spelling in the other group does not count.
        for path, extra, old, new in ((NEW, ["古い"], "[古, 末]", "[古, 古い]"), (WNEW, ["末"], "[古い]", "[末]")):
            with self.subTest(path=path, guard=extra):
                guards = {**self.declared["RU_ONLY_EXCLUSIONS"], path: extra}
                self.assertOnly(f"{path}: Russian-only exclusion target absent: {extra[0]}",
                                self.errors(self.changed(path, old, new), RU_ONLY_EXCLUSIONS=guards))

    def test_example_fragments_must_match_text_separator_and_order(self):
        first, second = "- 新しい本です。（あたらしいほんです。）\n", "- 新しい車です。\n  (あたらしいくるまです。)\n"
        cases = ((first + second, second + first),
                 ("車です。\n  (", "車です。 ("), ("車です。\n  (", "車です。\n\n  ("),
                 ("です。（あたらしいほん", "です。 （あたらしいほん"),
                 ("書きます。 (", "書きます。\n("), ("書きます。 (", "書きます。\t("),
                 ("（あたらしいほんです。）", "（あたらしいほんです）"))
        for old, new in cases:
            with self.subTest(old=old, new=new):
                self.assertOnly(FRAGMENT, self.errors(self.changed(WNEW, old, new)))
        # Fragments closed by a quotation mark after the terminator are extracted (W22 review 001 finding 1).
        quoted = "- 「何、もう一度。」 (「なに、もういちど。」)\n"
        self.source[WNEW] += quoted.replace("\n", "\r\n").encode()
        self.current[WNEW] += quoted.encode()
        report = self.audit()
        self.assertEqual(([], 4), (report["errors"], report["records"][WNEW]["exampleFragments"]))
        self.assertOnly(FRAGMENT, self.errors(self.changed(WNEW, "「何、もう一度。」 (", "「何、もう一度。」\t(")))

    def test_existing_cards_change_only_by_wrappers_registered_edits_and_restored_lines(self):
        cases = ((OLD, "[新, 末]", "[末, 新]"), (OLD, "[新, 末]", "[新]"), (OLD, "[新, 末]", "[末]"),
                 (OLD, "Есть", "Был"), (FOIL, "[旧, 新, 今]", "[旧, 末, 今]"), (FOIL, "[旧, 新, 今]", "[欠, 新, 今]"),
                 (FOIL, "[旧, 新, 今]", "[新, 旧, 今]"), (FOIL, "[旧, 新, 今]", "[旧, 新]"),
                 (WORD, "старое", "новое"), (WORD, "пример", "образец"), (WORD, "старое.\n", "старое.\r\n"),
                 (OLD, "[旧](旧.md)", "旧"), (HELD, "сейчас", "теперь"))
        for path, old, new in cases:
            with self.subTest(path=path, old=old, new=new):
                self.assertOnly(f"{path}: {UNLISTED}", self.errors(self.changed(path, old, new)))
        counts = f"{WORD}: cohort destination counts differ"
        self.assertIn(counts, self.errors(self.changed(WORD, "[新](../kanji/新.md)", "新")))
        self.assertIn(counts, self.errors(self.changed(WORD, "[新しい](新しい.md)", "新しい")))
        self.assertIn(counts, self.errors(self.changed(WORD, "старое", "[新](../kanji/新.md)")))
        self.assertIn(f"{WORD}: missing inbound/restoration card", self.errors(self.without(WORD)))
        self.both(WORD, "старое", "[старое](../kanji/無.md)")
        self.assertOnly(f"{WORD}: broken outgoing link", self.errors())

    def test_existing_card_wrappers_carry_the_source_label(self):
        moved = self.changed(WORD, "[新](../kanji/新.md) и [新しい](新しい.md) старое.",
                             "新 и [新しい](新しい.md) [старое](../kanji/新.md).")
        self.assertOnly(f"{WORD}: {LABELS}", self.errors(moved))
        swapped = self.changed(WORD, "[新](../kanji/新.md) и [新しい](新しい.md)",
                               "[新](新しい.md) и [新しい](../kanji/新.md)")
        self.assertOnly(f"{WORD}: {LABELS}", self.errors(swapped))
        # The rule follows the source's label, not the destination glyph: a source wrapping 新た takes 新た.
        self.source[HELD] = self.source[HELD].replace("[新](新.md) now".encode(), "[新た](新.md) now".encode())
        self.base[HELD] = self.base[HELD].replace("新 сейчас".encode(), "新た сейчас".encode())
        self.assertOnly(f"{HELD}: {LABELS}", self.errors(self.changed(HELD, "[新](新.md) сейчас", "[新](新.md)た сейчас")))
        self.assertEqual([], self.errors(self.changed(HELD, "[新](新.md) сейчас", "[新た](新.md) сейчас")))

    def test_registered_edits_apply_only_to_restored_cards_and_may_carry_cohort_wrappers(self):
        edits = self.edits
        self.edits = []
        self.assertOnly(f"{OLD}: {UNLISTED}", self.errors())
        self.edits = edits
        unwrapped = self.changed(OLD, "Есть [新](新.md).", "Есть 新.")
        self.assertEqual([f"{OLD}: cohort destination counts differ", f"{OLD}: {LABELS}"], self.errors(unwrapped))
        for side in (self.base, self.current):
            side[OLD] += "Нет 新.\n".encode()
        self.assertOnly(f"{OLD}: registered edit anchor not unique in base", self.errors())
        self.setUp()
        for path in (WORD, HELD, KEPT, NEW, WNEW, DEFER):
            with self.subTest(edit=path):
                self.edits[1:] = [{"path": path, "line": "1", "operation": "replace-line", "before": "x", "after": "x"}]
                self.assertIn(f"{path}: registered edit outside restored cards", self.errors())

    def test_restoration_applies_only_where_target_names_a_cohort_lesson_missing_at_base(self):
        self.base[KEPT] = self.base[KEPT].replace("[今, 新]".encode(), "[今, 末]".encode())
        self.assertEqual([f"{KEPT}: {UNLISTED}"], self.errors({**self.current, KEPT: self.base[KEPT]}))
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual(("restore", {"distractors": ["今", "新"]}),
                         (report["records"][KEPT]["decision"], report["records"][KEPT]["restoredFields"]))
        self.setUp()
        # A shorter base list still takes the whole target list back; keeping the base bytes is an unlisted change.
        self.base[FOIL] = self.base[FOIL].replace("[旧, 末, 今]".encode(), "[旧, 今]".encode())
        self.assertEqual([], self.errors())
        self.assertOnly(f"{FOIL}: {UNLISTED}", self.errors({**self.current, FOIL: self.base[FOIL]}))
        self.setUp()
        # A non-cohort kanji missing from the base list (an adaptation outside this wave) restores nothing.
        self.source[KEPT] = self.source[KEPT].replace("[今, 新]".encode(), "[今, 古]".encode())
        for side in (self.base, self.current):
            side[KEPT] = side[KEPT].replace("[今, 新]".encode(), "[今, 末]".encode())
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertNotIn(KEPT, report["records"])
        self.setUp()
        self.source[HELD] = self.source[HELD].replace(b"---\r\n[", "quiz_distractors: [新]\r\n---\r\n[".encode())
        self.assertOnly(f"{HELD}: unhandled quiz_distractors restoration for 新", self.errors())
        self.setUp()
        # Word cards restore nothing: a target exclusion naming a cohort word must be handled by a ruling.
        self.source[WORD] = self.source[WORD].replace("[無]".encode(), "[新しい, 末]".encode())
        self.assertOnly(f"{WORD}: unhandled quiz_exclusions restoration for 新しい", self.errors())
        self.source[WORD] = self.source[WORD].replace("[新しい, 末]".encode(), "[新, 末]".encode())
        report = self.audit()
        self.assertEqual(([], "wrap"), (report["errors"], report["records"][WORD]["decision"]))
        self.assertNotIn("restoredFields", report["records"][WORD])
        self.setUp()
        self.base[OLD] = self.base[OLD].replace("quiz_exclusions: [末]\n".encode(), b"")
        self.current[OLD] = self.current[OLD].replace("quiz_exclusions: [新, 末]\n".encode(), b"")
        self.edits[0]["line"] = "4"
        self.assertOnly(f"{OLD}: restored quiz_exclusions needs exactly one base line", self.errors())
        self.setUp()
        # A base value kept by the target stays in target order before the restored kanji; base-only guards follow.
        self.source[OLD] = self.source[OLD].replace("[新, 無]".encode(), "[古, 新]".encode())
        self.base[OLD] = self.base[OLD].replace("[末]".encode(), "[末, 古]".encode())
        self.current[OLD] = self.current[OLD].replace("[新, 末]".encode(), "[古, 新, 末]".encode())
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual({"quiz_exclusions": ["古", "新", "末"]}, report["records"][OLD]["restoredFields"])

    def test_quiz_reading_linked_to_a_cohort_lesson_must_not_return_silently(self):
        self.source[HELD] = ("---\r\nquizOnyomi: [コン, シン]\r\nquiz_exclusions: [新]\r\n---\r\n"
                             "| シン | on | [新しい](../words/新しい.md) |\r\n[新](新.md) now.\r\n").encode()
        self.base[HELD] = "---\nquizOnyomi: [コン]\nquiz_exclusions: [新]\n---\n| シン | онное | 新しい |\n新 сейчас.\n".encode()
        self.current[HELD] = ("---\nquizOnyomi: [コン]\nquiz_exclusions: [新]\n---\n"
                              "| シン | онное | [新しい](../words/新しい.md) |\n[新](新.md) сейчас.\n").encode()
        self.assertOnly(f"{HELD}: unhandled quizOnyomi restoration for シン", self.errors())
        self.source[HELD] = self.source[HELD].replace("[コン, シン]".encode(), "[コン]\r\nquizKunyomi: [シン]".encode())
        self.assertOnly(f"{HELD}: unhandled quizKunyomi restoration for シン", self.errors())
        # A reading already listed at base, or one whose examples are not cohort lessons, raises nothing.
        self.source[HELD] = self.source[HELD].replace("[コン]\r\nquizKunyomi: [シン]".encode(), "[コン, シン]".encode())
        for side in (self.base, self.current):
            side[HELD] = side[HELD].replace("[コン]".encode(), "[コン, シン]".encode())
        self.assertEqual([], self.errors())
        self.source[HELD] = self.source[HELD].replace("[コン, シン]".encode(), "[コン, シン, ゴン]".encode()).replace(
            b"[\xe6\x96\xb0](", "| ゴン | on | [古い](../words/古い.md) |\r\n[新](".encode(), 1)
        self.assertEqual([], self.errors())

    def test_restored_distractors_follow_target_order_with_only_declared_kept_adaptations(self):
        # The base list is a reorder of other kanji; a positional merge would keep [今, 新, 旧].
        self.base[FOIL] = self.base[FOIL].replace("[旧, 末, 今]".encode(), "[今, 末, 旧]".encode())
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual({"distractors": ["旧", "新", "今"]}, report["records"][FOIL]["restoredFields"])
        self.assertOnly(f"{FOIL}: {UNLISTED}", self.errors(self.changed(FOIL, "[旧, 新, 今]", "[今, 新, 旧]")))
        self.setUp()
        self.assertEqual([f"{FOIL}: restored distractor is not an available kanji: 欠", f"{FOIL}: {UNLISTED}"],
                         self.errors(KEPT_ADAPTED={}))
        self.assertEqual([f"{FOIL}: restored distractor is not an available kanji: 欠"],
                         self.errors(self.changed(FOIL, "[旧, 新, 今]", "[欠, 新, 今]"), KEPT_ADAPTED={}))
        cases = (({0: "旧", 2: "末"}, "[旧, 新, 末]", ["kept adaptation at 2 replaces an available target kanji"]),
                 ({0: "旧", 5: "末"}, "[旧, 新, 今]", ["kept adaptation at 5 replaces an available target kanji"]),
                 ({0: "古"}, "[古, 新, 今]", ["kept adaptation 古 is not an available base distractor"]))
        for kept, line, messages in cases:
            with self.subTest(kept=kept):
                self.assertEqual([f"{FOIL}: {m}" for m in messages],
                                 self.errors(self.changed(FOIL, "[旧, 新, 今]", line), KEPT_ADAPTED={FOIL: kept}))
        self.base[FOIL] = self.base[FOIL].replace("[旧, 末, 今]".encode(), "[無, 末, 今]".encode())
        self.assertEqual([f"{FOIL}: kept adaptation 無 is not an available base distractor",
                          f"{FOIL}: restored distractor is not an available kanji: 無"],
                         self.errors(self.changed(FOIL, "[旧, 新, 今]", "[無, 新, 今]"),
                                     KEPT_ADAPTED={FOIL: {0: "無"}}))
        self.setUp()
        self.assertOnly(f"{KEPT}: kept adaptation outside a distractor restoration",
                        self.errors(KEPT_ADAPTED={FOIL: {0: "旧"}, KEPT: {0: "今"}}))
        # A card restored only for quiz_exclusions is not a distractor restoration.
        self.assertOnly(f"{OLD}: kept adaptation outside a distractor restoration",
                        self.errors(KEPT_ADAPTED={FOIL: {0: "旧"}, OLD: {0: "末"}}))

    def test_registered_line_deletion_on_a_restored_card(self):
        line = "- Вариант [旧](旧.md) тоже помогает."
        for side in (self.base, self.current):
            side[FOIL] += f"{line}\nКонец.\n".encode()
        number = str(self.base[FOIL].split(b"\n").index(line.encode()) + 1)
        # As on 島 l42: a delete-line edit names the whole line without its newline and records no after text.
        self.edits.append({"path": FOIL, "line": number, "operation": "delete-line", "before": line, "after": None})
        self.assertOnly(f"{FOIL}: {UNLISTED}", self.errors())
        current = self.changed(FOIL, f"{line}\n", "")
        self.assertEqual([], self.errors(current))
        # The newline goes with the line: a blank line left in its place, or a lost neighbour, is unlisted.
        for old, new in ((f"{line}\n", "\n"), (f"{line}\nКонец.\n", ""), (f"{line}\n", " \n")):
            with self.subTest(old=old, new=new):
                self.assertOnly(f"{FOIL}: {UNLISTED}", self.errors(self.changed(FOIL, old, new)))
        # The anchor is a whole line: a fragment of it, or a line absent from the base, matches nothing.
        for before in ("Вариант [旧](旧.md) тоже помогает.", line + " Ещё.", "- Вариант [旧](旧.md)"):
            with self.subTest(before=before):
                self.edits[-1] = {"path": FOIL, "line": number, "operation": "delete-line", "before": before, "after": None}
                self.assertEqual([f"{FOIL}: {NOT_AT_LINE}", f"{FOIL}: registered edit anchor not unique in base",
                                  f"{FOIL}: {UNLISTED}"], self.errors(current))
        # A repeated base line is ambiguous even though both copies are whole lines.
        self.edits[-1] = {"path": FOIL, "line": number, "operation": "delete-line", "before": line, "after": None}
        for side in (self.base, self.current):
            side[FOIL] += f"{line}\n".encode()
        self.assertIn(f"{FOIL}: registered edit anchor not unique in base",
                      self.errors(self.changed(FOIL, f"{line}\nКонец.", "Конец.")))

    def test_registered_edit_sits_whole_at_its_recorded_line(self):
        # The register names the base line; the same text at another line number is not the reviewed edit.
        for number in ("4", "6", "0", "-1"):
            with self.subTest(line=number):
                self.edits[0] = {**self.edits[0], "line": number}
                self.assertOnly(f"{OLD}: {NOT_AT_LINE}", self.errors())
        self.setUp()
        # Recorded lines are base lines: an earlier deletion on the same card does not renumber a later edit.
        self.base[OLD] = self.base[OLD].replace("---\n新 и".encode(), "---\nЛишнее.\n新 и".encode())
        self.edits = [{"path": OLD, "line": "4", "operation": "delete-line", "before": "Лишнее.", "after": None},
                      {**self.edits[0], "line": "6"}]
        self.assertEqual([], self.errors())
        self.edits.reverse()
        self.assertEqual([], self.errors())
        self.setUp()
        # A replace-line anchor is a whole line: a fragment fails even where it would substitute cleanly.
        self.edits[0] = {"path": OLD, "line": "5", "operation": "replace-line", "before": "Нет", "after": "Есть [新](新.md)."}
        self.assertEqual([f"{OLD}: {NOT_AT_LINE}", f"{OLD}: registered edit anchor not unique in base",
                          f"{OLD}: {UNLISTED}"], self.errors(self.changed(OLD, "Есть [新](新.md).", "Есть [新](新.md). 新.")))
        # A replacement stays one line: after text that adds a line is refused even when the card matches it.
        self.edits[0] = {"path": OLD, "line": "5", "operation": "replace-line", "before": "Нет 新.",
                         "after": "Есть [新](新.md).\nЕщё."}
        self.assertOnly(f"{OLD}: registered replacement spans lines",
                        self.errors(self.changed(OLD, "Есть [新](新.md).", "Есть [新](新.md).\nЕщё.")))

    def test_registered_edit_operation_must_be_known(self):
        for operation in ("insert-line", "replace", ""):
            with self.subTest(operation=operation):
                self.edits[0] = {**self.edits[0], "operation": operation}
                self.assertOnly(f"{OLD}: unknown edit operation {operation}", self.errors())
        # A replacement is not a deletion: replace-line keeps the line's newline and inserts its after text.
        self.edits[0] = {**self.edits[0], "operation": "replace-line"}
        self.assertEqual([], self.errors())
        self.edits[0] = {**self.edits[0], "operation": "delete-line", "after": None}
        self.assertOnly(f"{OLD}: {UNLISTED}", self.errors())

    def test_deferred_cards_stay_at_base_bytes_and_base_record(self):
        self.deferred = set()
        self.assertEqual([f"{DEFER}: cohort destination counts differ", f"{DEFER}: {LABELS}"], self.errors())
        self.setUp()
        self.assertOnly(f"{DEFER}: deferred card changed", self.errors(self.changed(DEFER, "新 и", "[新](../kanji/新.md) и")))
        self.assertOnly(f"{DEFER}: deferred card changed", self.errors(self.without(DEFER)))
        records = deepcopy(self.records)
        records[DEFER]["reviewStatus"] = "accepted"
        self.assertOnly(f"{DEFER}: deferred ledger record changed", self.ledger_errors(records))
        records = {p: r for p, r in self.records.items() if p != DEFER}
        base_records = {p: r for p, r in self.base_records.items() if p != DEFER}
        self.assertOnly(f"{DEFER}: deferred card is not source-changed", self.ledger_errors(records, base_records))
        self.assertEqual([f"{DEFER}: deferred ledger record changed", f"{DEFER}: deferred card is not source-changed"],
                         self.ledger_errors(base_records=base_records))
        for side in (self.records, self.base_records):
            side[DEFER]["sourceSha256"] = h(lf(self.source[DEFER]))
        self.assertOnly(f"{DEFER}: deferred card is not source-changed", self.ledger_errors())
        self.setUp()
        self.source[DEFER] = self.source[DEFER].replace("[新](../kanji/新.md)".encode(), "新".encode())
        self.assertOnly(f"{DEFER}: deferred card links no cohort lesson", self.errors())
        self.setUp()
        self.deferred = {DEFER, "words/欠.md"}
        self.assertOnly("words/欠.md: deferred card not audited", self.errors())

    def test_deferred_kanji_card_may_wait_on_a_curated_restoration_alone(self):
        self.base[DEFER_KANJI] = self.current[DEFER_KANJI] = "---\ndistractors: [今]\n---\nдлить\n".encode()
        self.source[DEFER_KANJI] = "---\r\ndistractors: [新]\r\n---\r\nextend\r\n".encode()
        self.base_records[DEFER_KANJI] = {"path": DEFER_KANJI, "sourceSha256": "older kanji source"}
        self.records[DEFER_KANJI] = deepcopy(self.base_records[DEFER_KANJI])
        self.deferred.add(DEFER_KANJI)
        report = self.audit(records=self.records, base_records=self.base_records)
        self.assertEqual([], report["errors"])
        self.assertEqual(("defer", {}), (report["records"][DEFER_KANJI]["decision"],
                                         report["records"][DEFER_KANJI]["deferredLinks"]))
        self.source[DEFER_KANJI] = self.source[DEFER_KANJI].replace("[新]".encode(), "[今]".encode())
        self.assertOnly(f"{DEFER_KANJI}: deferred card links no cohort lesson", self.errors())

    def test_base_files_outside_markdown_or_source_are_compared_only_as_bytes(self):
        local = "words/局所.md"
        self.base[local] = self.current[local] = "---\ntitle: локальное\n---\n[新](../kanji/新.md)\n".encode()
        try:
            self.assertEqual([], self.errors())
        except KeyError as missing:
            self.fail(f"a base file absent from the source was read from the source: {missing}")
        self.assertOnly(f"{local}: unexpected runtime change",
                        self.errors({**self.current, local: self.current[local] + b"x"}))
        self.source[OLD_STROKE] = '{"note": "[x](../kanji/新.md)"}\r\n'.encode()
        self.assertEqual([], self.errors())
        # Articles carry no front matter, so only card groups are read as metadata.
        article = "articles/статья.md"
        self.base[article] = self.source[article] = self.current[article] = "# Статья\n\nТекст.\n".encode()
        self.assertEqual([], self.errors())
        self.assertOnly(f"{OLD_STROKE}: unexpected runtime change", self.errors({**self.current, OLD_STROKE: b"x"}))

    def test_unexpected_runtime_changes(self):
        for path, data in ((KEPT, b"changed"), (GUARD, b"changed"), (OLD_STROKE, b"old\r\n"),
                           ("words/extra.md", b"x"), ("strokes/extra.json", b"x")):
            with self.subTest(path=path):
                self.assertOnly(f"{path}: unexpected runtime change", self.errors({**self.current, path: data}))
        self.assertIn(f"{END}: unexpected runtime change", self.errors(self.without(END)))

    def test_ledger_fields_hashes_and_untouched_records(self):
        mutations = [(NEW, "omittedOptionalLinks", None), (NEW, "omittedQuizExclusions", None),
                     (NEW, "omittedQuizReadings", None), (WNEW, "omittedOptionalLinks", None),
                     (WNEW, "omittedQuizExclusions", ["無い", "古い"]), (OLD, "omittedQuizExclusions", ["新", "無"]),
                     (STROKE, "omittedQuizReadings", {"quizOnyomi": ["シン"]}),
                     (HELD, "omittedOptionalLinks", ["新.md"]), (NEW, "ruRawSha256", "0"), (WNEW, "ruSha256", "0"),
                     (FOIL, "sourceRawSha256", "0"), (STROKE, "sourceSha256", "0"), (WORD, "sourceCommit", "0"),
                     (OLD, "reviewStatus", "draft"), (WNEW, "coverage", "partial"), (HELD, "reviewEvidence", None),
                     (NEW, "reviewEvidence", ["docs/translation-batches/w22-words-reconciliation.md"]),
                     (STROKE, "adaptations", None), (WORD, "adaptations", ["W23: older note."])]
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
        del records[WNEW]
        self.assertIn(f"{WNEW}: missing ledger record", self.ledger_errors(records))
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
                self.assertOnly(f"{target}: ledger record outside W26 changed", self.ledger_errors(records))

    def test_wrapper_and_restoration_need_an_unchanged_source_base_record(self):
        for path in (WORD, OLD, FOIL, HELD):
            for change in ("source", "missing"):
                base_records = deepcopy(self.base_records)
                if change == "source":
                    base_records[path]["sourceSha256"] = "older source"
                else:
                    del base_records[path]
                records = {**deepcopy(base_records), **{p: self.records[p] for p in ROWS}}
                with self.subTest(path=path, change=change):
                    self.assertOnly(f"{path}: {STALE}", self.ledger_errors(records, base_records))
        self.assertEqual([], self.ledger_errors())
        # Ledger mode without a base ledger cannot vouch for a wrapper-only closure.
        self.assertIn(f"{WORD}: {STALE}", self.errors(records=self.records))

    def test_exit_status_follows_actual_audit(self):
        for wrong, rc in ((False, 0), (True, 1)):
            current = self.changed(WORD, "старое", "новое") if wrong else self.current
            with redirect_stdout(io.StringIO()):
                actual = self.check["main"]([], loader=lambda *_: self.audit(current))
            self.assertEqual(rc, actual)

    def test_revision_and_ledger_mode_use_committed_register_and_base_ledger(self):
        trees = {self.check["BASE"]: self.base, self.check["SOURCE"]: self.source, "resolved": self.current}
        register = ("show", "resolved:docs/translation-batches/w26-status-edits.json")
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

        with patch.dict(self.check["snapshot"].__globals__, COHORT=COHORT, DEFERRED=self.deferred,
                        tree=lambda name: lookup(trees, name),
                        STATUS_EDITS_SHA256=h(objects[register]), **self.declared), \
             patch.dict(self.check["W10"], git=lambda *args: lookup(objects, args)):
            self.assertEqual((0, False, []), invoke())
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "report.json"
                self.assertEqual((0, True, []), invoke("--ledger", "--output", str(output)))
                report = json.loads(output.read_text(encoding="utf8"))
            self.assertEqual(("resolved", True, [], "restore", "defer", "author"),
                             (report["revision"], report["verifiedLedger"], report["errors"],
                              report["records"][OLD]["decision"], report["records"][DEFER]["decision"],
                              report["records"][WNEW]["decision"]))
            objects[base_tracking] = ledger({p: r for p, r in self.base_records.items() if p != WORD})
            self.assertEqual((1, False, [f"{WORD}: {STALE}"]), invoke("--ledger"))
            objects[base_tracking] = ledger({p: r for p, r in self.base_records.items() if p != DEFER})
            self.assertEqual((1, False, [f"{DEFER}: deferred ledger record changed",
                                         f"{DEFER}: deferred card is not source-changed"]), invoke("--ledger"))
            objects[base_tracking] = ledger(self.base_records)
            self.records[KEPT]["reviewStatus"] = "pending"
            objects[tracking] = ledger(self.records)
            self.assertEqual((1, False, [f"{KEPT}: ledger record outside W26 changed"]), invoke("--ledger"))
            self.assertEqual((0, False, []), invoke())
            objects[register] = json.dumps({"edits": self.edits + [
                {"path": OLD, "operation": "replace-line", "before": "и [旧](旧.md)", "after": "и [旧](旧.md)!"}]}).encode()
            self.assertEqual((1, False, ["status edit register differs from the reviewed bytes"]), invoke())

    def test_script_entry_point_exits_with_audit_status(self):
        def run(register):
            def git(command, **_):
                self.assertEqual("git", command[0])
                if command[1:3] == ["rev-parse", "--verify"]:
                    return b"resolved\n"
                if command[1:] == ["show", "resolved:docs/translation-batches/w26-status-edits.json"]:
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
