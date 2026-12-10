"""Exercise the W30 proof with real Markdown and deliberately bad candidates."""

import copy
from contextlib import redirect_stdout
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w30-closure-check.py"
K, S, NW = "kanji/帝.md", "strokes/帝.json", "words/新帝.md"
R, OLD, WRAP = "words/皇帝.md", "kanji/皇.md", "kanji/国.md"
DEFER, OTHER = "words/帝政.md", "words/他.md"
COHORT = {K, NW}
OLD_SOURCE = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"


def md(front, body):
    return f"---\n{front}\n---\n{body}\n".encode()


def raw(text):
    return text.encode()


class W30Proof(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "W30 proof is not implemented")
        self.proof = runpy.run_path(str(SCRIPT))
        stable = {"kanji/王.md": md("title: король", "王"), "words/王.md": md("title: король", "王"),
                  OTHER: md("title: другое", "другое")}
        self.base = {**stable,
                     R: md("title: император\nkanji: [皇, 帝]\nquiz_exclusions: [王]",
                           "[皇](../kanji/皇.md) и 帝; 皇族.\n- 皇帝です。（こうていです。） — Это император."),
                     OLD: md("title: государь\ndistractors: [国, 王]", "帝 и 皇.\nПрежняя строка.\n\nКонец."),
                     WRAP: md("title: страна", "国 и 帝."), DEFER: md("title: монархия", "帝政")}
        self.en = {**stable,
                   K: md("title: emperor\nquizOnyomi: [テイ, ダイ]\nquiz_exclusions: [皇]\ndistractors: [国, 王]",
                         "[皇](皇.md) 帝みかど\n| テイ | on | [新帝](../words/新帝.md) |\n"
                         "| ダイ | on | [帝釈天](../words/帝釈天.md) |\n[無](無.md)"),
                   S: b"stroke\r\n",
                   NW: md("title: new emperor\nkanji: [新, 帝]", "[帝](../kanji/帝.md)\n- 新帝です。 (しんていです。)"),
                   R: md("title: emperor\nkanji: [皇, 帝]",
                         "[皇](../kanji/皇.md) and [帝](../kanji/帝.md); [皇族](../words/皇族.md).\n"
                         "- 皇帝です。 (こうていです。)"),
                   OLD: md("title: sovereign\nquiz_exclusions: [帝, 族]\ndistractors: [帝, 野]",
                           "[帝](帝.md) and 皇.\nNew line.\nEnd."),
                   WRAP: md("title: country", "国 and [帝](帝.md)."),
                   DEFER: md("title: monarchy", "[帝](../kanji/帝.md)")}
        self.ru = {**stable,
                   K: md("title: император\nquizOnyomi: [テイ]\nquiz_exclusions: [皇, 国]\ndistractors: [王]",
                         "[皇](皇.md) 帝 みかど\n| テイ | онное | [新帝](../words/新帝.md) |\n| ダイ | онное | 帝釈天 |\n無"),
                   S: b"stroke\r\n",
                   NW: md("title: новый император\nkanji: [新, 帝]",
                          "[帝](../kanji/帝.md)\n- 新帝です。 (しんていです。) — Это новый император."),
                   R: md("title: император\nkanji: [皇, 帝]\nquiz_exclusions: [王]",
                         "[皇](../kanji/皇.md) и [帝](../kanji/帝.md); 皇族.\n- 皇帝です。（こうていです。） — Это император."),
                   OLD: md("title: государь\ndistractors: [帝, 王]\nquiz_exclusions: [帝]",
                           "[帝](帝.md) и 皇.\nНовая строка.\nКонец."),
                   WRAP: md("title: страна", "国 и [帝](帝.md)."), DEFER: self.base[DEFER]}
        self.register = {
            R: {"6": {"before": "[皇](../kanji/皇.md) и 帝; 皇族.",
                      "after": "[皇](../kanji/皇.md) и [帝](../kanji/帝.md); 皇族."}},
            OLD: {"3": {"before": "distractors: [国, 王]", "after": "distractors: [帝, 王]",
                        "insertAfter": ["quiz_exclusions: [帝]"]},
                  "5": {"before": "帝 и 皇.", "after": "[帝](帝.md) и 皇."},
                  "6": {"before": "Прежняя строка.", "after": "Новая строка."},
                  "7": {"before": "", "after": None}},
            WRAP: {"4": {"before": "国 и 帝.", "after": "国 и [帝](帝.md)."}}}
        self.guards = {K: ["国"], R: ["王"]}
        self.narrowed = {K: {"quizOnyomi": ["ダイ"]}}
        self.non_wrapper = {OLD: (3, 6, 7)}
        self.notation = {K: {"帝みかど": "帝 みかど"}}

    def review_guard(self, values):
        line = f"quiz_exclusions: {values}"
        self.ru[R] = self.ru[R].replace(raw("quiz_exclusions: [王]"), raw(line))
        self.register[R]["4"] = {"before": "quiz_exclusions: [王]", "after": line}
        self.non_wrapper[R] = (4,)
        self.guards[R] = [v.strip() for v in values[1:-1].split(",")]
        self.base["words/国.md"] = self.ru["words/国.md"] = md("title: страна", "国")

    def report(self, **kw):
        return self.proof["audit"](self.base, self.en, self.ru, COHORT, {R}, self.register, self.guards,
                                   self.narrowed, self.non_wrapper, {DEFER}, self.notation, **kw)

    def audit(self, **kw):
        return self.report(**kw)["errors"]

    def has(self, errors, *terms):
        for term in terms:
            with self.subTest(term=term):
                self.assertTrue(any(term in e for e in errors), errors)

    def test_exact_candidate_and_its_decisions(self):
        report = self.report()
        self.assertEqual([], report["errors"])
        rows = report["records"]
        self.assertEqual(Counter(author=2, reconcile=1, restore=1, wrap=1, defer=1, **{"copy-strokes": 1}),
                         Counter(r["decision"] for r in rows.values()))
        self.assertEqual({"omittedOptionalLinks": ["../words/帝釈天.md", "無.md"],
                          "omittedQuizReadings": {"quizOnyomi": ["ダイ"]}}, rows[K]["omissions"])
        self.assertEqual({"omittedOptionalLinks": ["皇族.md"]}, rows[R]["omissions"])
        self.assertEqual({"distractors": ["帝"], "quiz_exclusions": ["帝"]}, rows[OLD]["restored"])
        self.assertEqual({K: 1}, rows[DEFER]["deferredLinks"])

    def test_cohort_presence_and_raw_stroke_bytes(self):
        self.ru[S] = b"stroke\n"
        self.base["kanji/帝.md"] = self.ru[K]
        del self.ru[NW]
        errors = self.audit()
        self.assertIn(f"{S}: stroke missing, already present at base or not raw-identical", errors)
        self.assertIn(f"{K}: missing or pre-existing cohort card", errors)
        self.assertIn(f"{NW}: missing or pre-existing cohort card", errors)
        self.setUp()
        self.base[S] = self.en[S]
        self.assertEqual([f"{S}: stroke missing, already present at base or not raw-identical"], self.audit())

    def test_narrowed_reading_must_match_the_declaration(self):
        self.assertEqual([], self.audit())
        self.narrowed = {}
        self.has(self.audit(), "reading omissions differ")
        self.narrowed = {K: {"quizOnyomi": ["ダイ"]}}
        self.ru[K] = self.ru[K].replace(raw("quizOnyomi: [テイ]"), raw("quizOnyomi: [テイ, ダイ]"))
        self.has(self.audit(), "narrowed quizOnyomi differs")

    def test_cohort_guards_distractors_and_metadata(self):
        self.ru[K] = self.ru[K].replace(raw("distractors: [王]"), raw("distractors: [国, 王]"))
        self.has(self.audit(), f"{K}: distractors differ")
        for foils in ("[王, 無]", "[王, 皇]", "[王, 帝]", "[王, 王]"):
            with self.subTest(foils=foils):
                self.setUp()
                self.en[K] = self.en[K].replace(raw("distractors: [国, 王]"), raw(f"distractors: [国, {foils[1:]}"))
                self.ru[K] = self.ru[K].replace(raw("distractors: [王]"), raw(f"distractors: {foils}"))
                self.has(self.audit(), f"{K}: distractors differ from the source or do not resolve")
        self.setUp()
        self.ru[NW] = self.ru[NW].replace(raw("kanji: [新, 帝]"), raw("kanji: [新, 帝]\ndistractors: [王]"))
        self.en[NW] = self.en[NW].replace(raw("kanji: [新, 帝]"), raw("kanji: [新, 帝]\ndistractors: [皇]"))
        self.has(self.audit(), f"{NW}: metadata outside adaptations differs")
        self.setUp()
        self.ru[K] = self.ru[K].replace(raw("quiz_exclusions: [皇, 国]"), raw("quiz_exclusions: [皇]"))
        self.has(self.audit(), f"{K}: quiz_exclusions differ")
        for guard, values in ((["国", "無"], "[皇, 国, 無]"), (["国", "皇"], "[皇, 国, 皇]")):
            with self.subTest(guard=guard):
                self.setUp()
                self.guards[K] = guard
                self.ru[K] = self.ru[K].replace(raw("quiz_exclusions: [皇, 国]"), raw(f"quiz_exclusions: {values}"))
                self.has(self.audit(), f"{K}: quiz_exclusions differ")
        self.setUp()
        self.en[K] = self.en[K].replace(raw("quiz_exclusions: [皇]"), raw("quiz_exclusions: [皇, 無]"))
        report = self.report()
        self.assertEqual([], report["errors"])
        self.assertEqual(["無"], report["records"][K]["omissions"]["omittedQuizExclusions"])
        self.setUp()
        self.ru[NW] = self.ru[NW].replace(raw("kanji: [新, 帝]"), raw("kanji: [帝]"))
        self.has(self.audit(), f"{NW}: metadata outside adaptations differs")
        self.setUp()
        self.ru[NW] = self.ru[NW].replace(raw(" (しんていです。)"), raw("（しんていです。）"))
        self.has(self.audit(), f"{NW}: word example or reading differs")
        self.setUp()
        self.ru[K] = self.ru[K].replace(raw("[新帝](../words/新帝.md)"), raw("新帝"))
        self.has(self.audit(), f"{K}: outbound source link counts differ")

    def test_spaced_reading_notation_is_declared_and_cannot_hide_loss(self):
        self.notation = {}
        self.assertIn(f"{K}: source Japanese text missing: ['帝みかど']", self.audit())
        self.notation = {K: {"帝みかど": "帝 みかど"}}
        self.ru[K] = self.ru[K].replace(raw("帝 みかど"), raw("帝"))
        self.assertIn(f"{K}: source Japanese text missing: ['帝みかど']", self.audit())
        self.setUp()
        self.ru[R] = self.ru[R].replace(raw("皇族."), raw("."))
        self.assertIn(f"{R}: source Japanese text missing: ['皇族']", self.audit())

    def test_reconciled_word_keeps_russian_decisions_and_target_links(self):
        self.ru[R] = self.ru[R].replace(raw("title: император"), raw("title: государь"))
        self.has(self.audit(), f"{R}: reconciled Russian title or quiz decision changed")
        self.setUp()
        self.ru[R] = self.ru[R].replace(raw("quiz_exclusions: [王]"), raw("quiz_exclusions: [王, 国]"))
        self.guards[R] = ["王", "国"]
        self.has(self.audit(), f"{R}: reconciled Russian title or quiz decision changed")
        self.setUp()
        self.review_guard("[王, 国]")
        self.assertEqual([f"{R}: reconciled Russian title or quiz decision changed"], self.audit())
        report = self.report(review_added={R: ["国"]})
        self.assertEqual([], report["errors"])
        self.assertEqual(["国"], report["records"][R]["reviewAddedGuards"])
        self.assertEqual([4], report["records"][R]["nonWrapperLines"])
        for listed, values in ((["国"], "[王]"), (["国"], "[国, 王]"), (["無"], "[王, 国]"), (["国", "無"], "[王, 国]")):
            with self.subTest(listed=listed, values=values):
                self.setUp()
                self.review_guard(values)
                self.has(self.audit(review_added={R: listed}), f"{R}: reconciled Russian title or quiz decision changed")
        self.setUp()
        self.ru[R] = self.ru[R].replace(raw("kanji: [皇, 帝]"), raw("kanji: [帝]"))
        self.base[R] = self.base[R].replace(raw("kanji: [皇, 帝]"), raw("kanji: [帝]"))
        self.has(self.audit(), f"{R}: reconciled metadata differs from the source")
        self.setUp()
        self.guards[R] = []
        self.has(self.audit(), f"{R}: quiz_exclusions differ")
        self.setUp()
        self.en[R] = self.en[R].replace(raw("; [皇族](../words/皇族.md)"), raw("; [皇族](../words/皇族.md) [王](../words/王.md)"))
        self.has(self.audit(), f"{R}: reconciled link counts differ from the source")
        self.setUp()
        del self.register[R]
        self.has(self.audit(), f"{R}: reconciled card missing from register", "reconciled cards missing")

    def test_reconciled_readings_keep_the_accepted_layout_but_not_other_kana(self):
        self.en[R] = self.en[R].replace(raw(" (こうていです。)"), raw("\n  (こうていです。)"))
        self.assertEqual([], self.audit())
        self.ru[R] = self.ru[R].replace(raw("（こうていです。）"), raw("（こうてい。）"))
        self.base[R] = self.base[R].replace(raw("（こうていです。）"), raw("（こうてい。）"))
        self.has(self.audit(), f"{R}: word example or reading differs")
        self.setUp()
        for tree in (self.en, self.ru, self.base):
            tree[R] = tree[R].replace(raw("（こうていです。）"), b"").replace(raw(" (こうていです。)"), b"")
        self.has(self.audit(), f"{R}: word example or reading differs")

    def test_line_classes_and_unwrapping(self):
        self.non_wrapper = {OLD: (3, 6, 7), WRAP: (4,)}
        self.has(self.audit(), f"{WRAP}: line 4 is a wrapper against its declared class")
        self.non_wrapper = {OLD: (3, 7)}
        self.has(self.audit(), f"{OLD}: line 6 is not a wrapper against its declared class")
        self.non_wrapper = {OLD: (3, 6, 7, 9)}
        self.has(self.audit(), f"{OLD}: declared non-wrapper line not registered")
        self.setUp()
        self.register[WRAP]["4"]["after"] = "国, [帝](帝.md)."
        self.ru[WRAP] = md("title: страна", "国, [帝](帝.md).")
        self.has(self.audit(), f"{WRAP}: line 4 is not a wrapper", f"{WRAP}: unwrapping does not reproduce base bytes")
        self.setUp()
        self.register[OLD]["8"] = {"before": "Конец.", "after": "Конец."}
        self.has(self.audit(), f"{OLD}: line 8 is not a wrapper against its declared class")
        self.setUp()
        self.register[WRAP]["4"]["insertAfter"] = ["Ещё."]
        self.ru[WRAP] = md("title: страна", "国 и [帝](帝.md).\nЕщё.")
        self.has(self.audit(), f"{WRAP}: line 4 is not a wrapper against its declared class")

    def test_registered_bytes_insert_delete_and_anchor(self):
        self.assertEqual(self.ru[OLD], self.proof["registered_bytes"](self.base[OLD], self.register[OLD]))
        crlf = self.base[OLD].replace(b"\n", b"\r\n")
        self.assertEqual(self.ru[OLD].replace(b"\n", b"\r\n"),
                         self.proof["registered_bytes"](crlf, self.register[OLD]))
        with self.assertRaisesRegex(ValueError, "anchor"):
            self.proof["registered_bytes"](self.base[OLD], {"0": {"before": "Конец.", "after": "x"}})
        self.register[OLD]["7"]["before"] = "Конец."
        self.has(self.audit(), f"{OLD}: register anchor differs at line 7")
        self.setUp()
        self.ru[OLD] += b"\n"
        self.has(self.audit(), f"{OLD}: candidate differs from registered bytes")
        self.setUp()
        self.ru[WRAP] = self.ru[WRAP].replace(raw("[帝](帝.md)"), raw("[皇帝](帝.md)"))
        self.register[WRAP]["4"]["after"] = "国 и [皇帝](帝.md)."
        self.has(self.audit(), f"{WRAP}: inbound wrapper count or label differs")

    def test_restorations_follow_target_order_with_positional_fallback(self):
        for line, text, term in (("3", "distractors: [王, 帝]", "restored distractors"),
                                 ("3", "distractors: [帝, 国]", "restored distractors")):
            with self.subTest(text=text):
                self.setUp()
                self.register[OLD][line]["after"] = text
                self.ru[OLD] = self.ru[OLD].replace(raw("distractors: [帝, 王]"), raw(text))
                self.has(self.audit(), term)
        self.setUp()
        self.register[OLD]["3"]["insertAfter"] = ["quiz_exclusions: [帝, 族]"]
        self.ru[OLD] = self.ru[OLD].replace(raw("quiz_exclusions: [帝]"), raw("quiz_exclusions: [帝, 族]"))
        self.has(self.audit(), "restored quiz_exclusions")
        self.setUp()
        self.en[OLD] = self.en[OLD].replace(raw("[帝, 野]"), raw("[帝, 野, 族]"))
        self.has(self.audit(), "restored distractor positions differ in number")
        self.setUp()
        self.register[OLD]["2"] = {"before": "title: государь", "after": "title: правитель"}
        self.non_wrapper = {OLD: (2, 3, 6, 7)}
        self.ru[OLD] = self.ru[OLD].replace(raw("title: государь"), raw("title: правитель"))
        self.has(self.audit(), f"{OLD}: metadata outside the restorations changed")

    def test_quiz_exclusion_restoration_keeps_russian_extras(self):
        self.base[OLD] = md("title: государь\ndistractors: [国, 王]\nquiz_exclusions: [王]",
                            "帝 и 皇.\nПрежняя строка.\n\nКонец.")
        self.ru[OLD] = md("title: государь\ndistractors: [帝, 王]\nquiz_exclusions: [帝, 王]",
                          "[帝](帝.md) и 皇.\nНовая строка.\nКонец.")
        body = {str(int(k) + 1): v for k, v in self.register[OLD].items() if k != "3"}
        self.register[OLD] = {"3": {"before": "distractors: [国, 王]", "after": "distractors: [帝, 王]"},
                              "4": {"before": "quiz_exclusions: [王]", "after": "quiz_exclusions: [帝, 王]"}, **body}
        self.non_wrapper = {OLD: (3, 4, 7, 8)}
        report = self.report()
        self.assertEqual([], report["errors"])
        self.assertEqual({"distractors": ["帝"], "quiz_exclusions": ["帝"]}, report["records"][OLD]["restored"])
        self.register[OLD]["4"]["after"] = "quiz_exclusions: [帝]"
        self.ru[OLD] = self.ru[OLD].replace(raw("quiz_exclusions: [帝, 王]"), raw("quiz_exclusions: [帝]"))
        self.has(self.audit(), f"{OLD}: restored quiz_exclusions differs from source order")

    def reading_fixture(self):
        self.base[WRAP] = md("title: страна\nquizOnyomi: [コク]", "国 и 帝.\n| テイ | онное | 新帝 |")
        self.en[WRAP] = md("title: country\nquizOnyomi: [コク, テイ]",
                           "国 and [帝](帝.md).\n| テイ | on | [新帝](../words/新帝.md) |")
        self.ru[WRAP] = md("title: страна\nquizOnyomi: [コク, テイ]",
                           "国 и [帝](帝.md).\n| テイ | онное | [新帝](../words/新帝.md) |")
        self.register[WRAP] = {
            "3": {"before": "quizOnyomi: [コク]", "after": "quizOnyomi: [コク, テイ]"},
            "5": {"before": "国 и 帝.", "after": "国 и [帝](帝.md)."},
            "6": {"before": "| テイ | онное | 新帝 |", "after": "| テイ | онное | [新帝](../words/新帝.md) |"}}
        self.non_wrapper[WRAP] = (3,)

    def test_reading_restoration_on_an_existing_card(self):
        self.reading_fixture()
        report = self.report()
        self.assertEqual([], report["errors"])
        self.assertEqual(("restore", {"quizOnyomi": ["テイ"]}),
                         (report["records"][WRAP]["decision"], report["records"][WRAP]["restored"]))
        baseline, records = self.ledgers()
        baseline[WRAP]["omittedQuizReadings"] = {"quizOnyomi": ["テイ"]}
        self.assertEqual([], self.audit(records=records, base_records=baseline))
        records[WRAP]["omittedQuizReadings"] = {"quizOnyomi": ["テイ"]}
        self.assertIn(f"{WRAP}: ledger omittedQuizReadings differs", self.audit(records=records, base_records=baseline))
        self.register[WRAP]["3"]["after"] = "quizOnyomi: [テイ, コク]"
        self.ru[WRAP] = self.ru[WRAP].replace(raw("[コク, テイ]"), raw("[テイ, コク]"))
        self.has(self.audit(), f"{WRAP}: restored quizOnyomi differs from source order")
        self.setUp()
        self.base[WRAP] = md("title: страна\nquizOnyomi: [コク]", "国 и 帝.")
        self.en[WRAP] = md("title: country\nquizOnyomi: [コク, テイ]", "国 and [帝](帝.md).")
        self.ru[WRAP] = md("title: страна\nquizOnyomi: [コク, テイ]", "国 и [帝](帝.md).")
        self.register[WRAP] = {"3": {"before": "quizOnyomi: [コク]", "after": "quizOnyomi: [コク, テイ]"},
                               "5": {"before": "国 и 帝.", "after": "国 и [帝](帝.md)."}}
        self.non_wrapper[WRAP] = (3,)
        self.has(self.audit(), f"{WRAP}: metadata outside the restorations changed")

    def test_deferred_and_out_of_scope_cards_stay_unchanged(self):
        self.ru[DEFER] += b"!"
        self.ru[OTHER] += b"!"
        self.ru["words/余計.md"] = md("title: лишний", "вне партии")
        self.register["words/不明.md"] = {}
        errors = self.audit()
        self.assertIn(f"{DEFER}: deferred card changed", errors)
        self.assertIn(f"{OTHER}: unexpected runtime change", errors)
        self.assertIn("words/余計.md: unexpected runtime change", errors)
        self.assertIn(f"{self.proof['REGISTER']}: registered paths missing", errors)
        self.setUp()
        self.en[OTHER] = md("title: other", "[帝](../kanji/帝.md)")
        self.assertIn(f"{OTHER}: inbound link missing from register", self.audit())
        self.setUp()
        del self.ru[WRAP]
        self.assertIn(f"{WRAP}: registered card missing", self.audit())
        self.setUp()
        sets = "grammar/set.json"
        self.base[sets] = self.ru[sets] = b'{"note": "\\u5e1d"}\n'
        self.en[sets] = '{"note": "[帝](../kanji/帝.md)"}\n'.encode()
        self.assertEqual([], self.audit())
        self.ru[sets] = self.en[sets]
        self.register[sets] = {"1": {"before": '{"note": "\\u5e1d"}', "after": '{"note": "[帝](../kanji/帝.md)"}'}}
        self.assertIn(f"{sets}: unexpected runtime change", self.audit())

    def test_other_runtime_namespaces_cannot_escape_the_revision_proof(self):
        self.assertEqual([], self.proof["outside_runtime"](["manifest.json", "docs/note.md", "kanji/帝.md",
                                                            "content-language.json.bak", "imagesx/a.webp"]))
        protected = ["images/extra.webp", "content-language.json", "scenes/a.json", "listening/a.json",
                     "audio/a.mp3", "listening-tasks/a.json", "task-images/a.webp", "task-audio/a.mp3",
                     "reading-images/a.webp"]
        self.assertEqual(protected, self.proof["outside_runtime"](protected))

    def ledgers(self):
        h = lambda b: hashlib.sha256(b).hexdigest()
        def rec(p, ru, adaptations, evidence):
            return dict(path=p, reviewStatus="accepted", coverage="complete", sourceCommit=self.proof["SOURCE"],
                        sourceRawSha256=h(self.en[p]), sourceSha256=h(self.en[p].replace(b"\r\n", b"\n")),
                        ruGitRawSha256=h(ru), ruRawSha256=h(ru), ruSha256=h(ru.replace(b"\r\n", b"\n")),
                        reviewEvidence=evidence, adaptations=adaptations)
        baseline = {p: rec(p, b, ["W14: earlier"], ["earlier"]) for p, b in self.base.items()}
        for p in (R, DEFER):
            baseline[p].update(sourceCommit=OLD_SOURCE, sourceSha256="older", sourceRawSha256="older-raw")
        baseline[R]["omittedOptionalLinks"] = ["../kanji/帝.md"]
        baseline[OLD].update(omittedOptionalLinks=["帝.md"], omittedQuizExclusions=["帝", "族"])
        baseline[WRAP]["omittedOptionalLinks"] = ["帝.md"]
        records = copy.deepcopy(baseline)
        later = (["W14: earlier", "W30: fixture"], ["earlier", self.proof["EVIDENCE"]])
        for p in (R, OLD, WRAP):
            records[p] = rec(p, self.ru[p], *later)
        for p in (K, S, NW):
            records[p] = rec(p, self.ru[p], ["W30: fixture"], [self.proof["EVIDENCE"]])
        records[K].update(omittedOptionalLinks=["../words/帝釈天.md", "無.md"],
                          omittedQuizReadings={"quizOnyomi": ["ダイ"]})
        records[R]["omittedOptionalLinks"] = ["皇族.md"]
        records[OLD]["omittedQuizExclusions"] = ["族"]
        return baseline, records

    def test_ledger_binds_bytes_and_accounts_for_omissions_both_ways(self):
        baseline, records = self.ledgers()
        self.assertEqual([], self.audit(records=records, base_records=baseline))
        del records[K]["omittedOptionalLinks"]
        records[R]["omittedOptionalLinks"] = ["../kanji/帝.md"]
        records[OLD]["omittedQuizExclusions"] = ["帝", "族"]
        records[WRAP]["omittedOptionalLinks"] = ["帝.md"]
        records[S]["ruRawSha256"] = "wrong"
        records[NW]["coverage"] = "partial"
        errors = self.audit(records=records, base_records=baseline)
        for term in (f"{K}: ledger omittedOptionalLinks", f"{R}: ledger omittedOptionalLinks",
                     f"{OLD}: ledger omittedQuizExclusions", f"{WRAP}: ledger omittedOptionalLinks",
                     f"{S}: ledger ruRawSha256", f"{NW}: ledger coverage"):
            self.has(errors, term)

    def test_ledger_checks_each_base_status(self):
        baseline, records = self.ledgers()
        baseline[S] = copy.deepcopy(records[S])
        baseline[R].update(sourceCommit=self.proof["SOURCE"], sourceSha256=records[R]["sourceSha256"])
        baseline[OLD]["sourceSha256"] = "previous-source"
        del records[NW]
        errors = self.audit(records=records, base_records=baseline)
        self.assertIn(f"{S}: unexpected base ledger record", errors)
        self.assertIn(f"{R}: base not source-changed", errors)
        self.assertIn(f"{OLD}: base not reviewed-current", errors)
        self.assertIn(f"{NW}: missing ledger record", errors)
        for field in ("sourceCommit", "sourceSha256"):
            with self.subTest(current_field=field):
                baseline, records = self.ledgers()
                baseline[R][field] = records[R][field]
                self.assertIn(f"{R}: base not source-changed", self.audit(records=records, base_records=baseline))

    def test_each_bound_ledger_field_is_checked(self):
        for key in ("ruRawSha256", "ruGitRawSha256", "ruSha256", "sourceRawSha256", "sourceSha256",
                    "sourceCommit", "reviewStatus", "coverage"):
            with self.subTest(key=key):
                baseline, records = self.ledgers()
                records[K][key] = "wrong"
                self.assertIn(f"{K}: ledger {key} differs", self.audit(records=records, base_records=baseline))

    def test_only_reconciled_records_may_rebind_source_hashes(self):
        baseline, records = self.ledgers()
        baseline[OLD]["sourceRawSha256"] = "crlf-era"
        self.assertIn(f"{OLD}: other ledger fields changed", self.audit(records=records, base_records=baseline))
        baseline, records = self.ledgers()
        baseline[R]["originalClaim"] = "keep"
        self.assertIn(f"{R}: other ledger fields changed", self.audit(records=records, base_records=baseline))
        baseline, records = self.ledgers()
        baseline[OLD]["sourceCommit"] = OLD_SOURCE
        self.assertEqual([], self.audit(records=records, base_records=baseline))

    def test_ledger_keeps_scope_deferral_and_prior_history(self):
        baseline, records = self.ledgers()
        records[DEFER]["adaptations"] = ["W30: changed"]
        records[OTHER]["coverage"] = "partial"
        errors = self.audit(records=records, base_records=baseline)
        self.assertIn(f"{DEFER}: ledger outside scope changed", errors)
        self.assertIn(f"{OTHER}: ledger outside scope changed", errors)
        baseline, records = self.ledgers()
        for tree in (baseline, records):
            tree[DEFER]["omittedOptionalLinks"] = ["../kanji/帝.md"]
            tree[OTHER]["omittedQuizExclusions"] = ["新帝"]
        errors = self.audit(records=records, base_records=baseline)
        self.assertIn(f"{DEFER}: ledger omission names a cohort card (deferred)", errors)
        self.assertIn(f"{OTHER}: ledger omission names a cohort card", errors)
        baseline, records = self.ledgers()
        records[S]["reviewEvidence"] = ["other-receipt"]
        records[K]["adaptations"] = ["older adaptation"]
        records[R]["reviewEvidence"] = [self.proof["EVIDENCE"]]
        records[WRAP]["adaptations"] = ["W30: fixture"]
        errors = self.audit(records=records, base_records=baseline)
        self.assertIn(f"{S}: W30 review evidence or adaptation missing", errors)
        self.assertIn(f"{K}: W30 review evidence or adaptation missing", errors)
        self.assertIn(f"{R}: lost prior reviewEvidence", errors)
        self.assertIn(f"{WRAP}: lost prior adaptations", errors)
        with self.assertRaisesRegex(ValueError, "baseline"):
            self.audit(records=records)

    def test_duplicate_ledger_paths_do_not_silently_replace_a_review(self):
        first, last = {"path": K, "reviewStatus": "pending"}, {"path": K, "reviewStatus": "accepted"}
        with self.assertRaisesRegex(ValueError, "duplicate tracking path"):
            self.proof["tracking_records"](json.dumps({"records": [first, last]}).encode())
        self.assertEqual({K: last}, self.proof["tracking_records"](json.dumps({"records": [last]}).encode()))

    def test_audited_revision_cannot_extend_edit_register(self):
        register = json.dumps(self.register, ensure_ascii=False).encode()
        with self.assertRaisesRegex(ValueError, "register"):
            self.proof["read_register"](register, hashlib.sha256(register + b"\n").hexdigest())
        self.assertEqual(self.register, self.proof["read_register"](register, hashlib.sha256(register).hexdigest()))

    def test_command_distinguishes_candidate_from_verified_tracking(self):
        baseline, records = self.ledgers()
        main = self.proof["main"]
        refs = {self.proof["BASE"]: self.base, self.proof["SOURCE"]: self.en, "resolved": self.ru}
        objects = {}

        def run(*options, diff=b"", review_added=None):
            register = json.dumps(self.register).encode()
            objects["resolved:" + self.proof["REGISTER"]] = register

            def git(*args):
                if args == ("rev-parse", "--verify", "candidate^{commit}"):
                    return b"resolved\n"
                if args[:2] == ("cat-file", "blob"):
                    return objects[args[2]]
                self.assertEqual(("diff", "--name-only", "--no-renames", "-z", self.proof["BASE"], "resolved"), args)
                return diff

            with patch.dict(main.__globals__, COHORT=COHORT, RECONCILED={R}, GUARDS=self.guards,
                            NARROWED=self.narrowed, NON_WRAPPER=self.non_wrapper, DEFERRED={DEFER},
                            NOTATION=self.notation, REGISTER_HASH=hashlib.sha256(register).hexdigest(),
                            REVIEW_ADDED=review_added or {}), \
                 patch.dict(self.proof["W10"], git=git), patch.dict(self.proof["W13"], tree=refs.__getitem__), \
                 patch("sys.argv", [str(SCRIPT), "--revision", "candidate", *options]), redirect_stdout(io.StringIO()) as out:
                status = main()
            result = json.loads(out.getvalue())
            self.assertEqual("resolved", result["revision"])
            return status, result["verifiedLedger"], result["errors"]

        self.assertEqual((0, False, []), run())
        tracking = ":docs/translation-tracking.json"
        objects[self.proof["BASE"] + tracking] = json.dumps({"records": list(baseline.values())}).encode()
        objects["resolved" + tracking] = json.dumps({"records": list(records.values())}).encode()
        self.assertEqual((0, True, []), run("--ledger"))
        self.assertEqual((1, False, ["content-language.json: unexpected runtime change"]),
                         run("--ledger", diff=b"content-language.json\0"))
        del records[S]
        objects["resolved" + tracking] = json.dumps({"records": list(records.values())}).encode()
        self.assertEqual((1, False, [f"{S}: missing ledger record"]), run("--ledger"))
        self.review_guard("[王, 国]")
        self.assertEqual((0, False, []), run(review_added={R: ["国"]}))
        self.assertEqual((1, False, [f"{R}: reconciled Russian title or quiz decision changed"]), run())

    def test_script_propagates_failure_on_an_empty_revision(self):
        def git(command, **_):
            if command[1:3] == ["rev-parse", "--verify"]:
                return b"resolved\n"
            if command[1:3] == ["cat-file", "blob"]:
                self.assertEqual("resolved:" + self.proof["REGISTER"], command[3])
                return SCRIPT.with_name("w30-existing-edits.json").read_bytes()
            self.assertIn(command[1:3], (["ls-tree", "-r"], ["cat-file", "--batch"], ["diff", "--name-only"]))
            return b""

        with patch("subprocess.check_output", git), patch("sys.argv", [str(SCRIPT)]), \
             redirect_stdout(io.StringIO()) as out, self.assertRaises(SystemExit) as caught:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(1, caught.exception.code)
        errors = json.loads(out.getvalue())["errors"]
        self.assertIn("words/四季.md: missing or pre-existing cohort card", errors)
        self.assertIn("strokes/坊.json: stroke missing, already present at base or not raw-identical", errors)


if __name__ == "__main__":
    unittest.main()
