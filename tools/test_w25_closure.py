"""Tests for docs/translation-batches/w25-closure-check.py on small synthetic fixtures."""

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


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w25-closure-check.py"
ARTICLE = "articles/japanese-listing-and-examples.md"
LISTING = "grammar/listing-and-examples.json"
N5C = "grammar/n5-foundation-connections.json"
OTHER = "grammar/quantity-scope.json"
PILOT_B = "docs/pilot-b-sources.json"
VERBS = "articles/japanese-verb-foundations.md"
BOOK, MAGAZINE, GO, RAIN = "words/本.md", "words/雑誌.md", "words/行く.md", "words/雨.md"
CONDITIONALS = "japanese-conditionals.md"
NOTE = "W25 fixed-order limitation: e1 feedback prints 本や雑誌 before e3 asks for it."
EN_ARTICLE = "\r\n".join([
    "# Listing", "",
    f"See [verbs](japanese-verb-foundations.md), [conditionals]({CONDITIONALS}#if) and [site](https://example.com/a).",
    ""]).encode()
RU_ARTICLE = "\n".join([
    "# Перечисление", "",
    "См. [глагольные формы](japanese-verb-foundations.md); условия — позже; [сайт](https://example.com/a).",
    ""]).encode()


def h(data):
    return sha256(data).hexdigest()


def js(value):
    return json.dumps(value, ensure_ascii=False).encode()


def text(value, indent=2):
    return (json.dumps(value, ensure_ascii=False, indent=indent) + "\n").encode()


def span(prompt, surface, reading, gloss, word=None):
    start = prompt.index(surface)
    value = {"start": start, "end": start + len(surface), "text": surface, "reading": reading, "headword": surface,
             "gloss": gloss}
    if word:
        value["word"] = word
    return value


def exercise(id_, group, prompt, answer, translation, explanation, rationale, spans):
    return {"id": id_, "group": group, "prompt": prompt, "answer": "o1", "acceptedAnswers": [answer],
            "translation": translation, "explanation": explanation,
            "options": [{"id": "o1", "text": answer, "label": answer, "rationale": rationale}],
            "vocabulary": {"promptSha256": h(prompt.encode()), "spans": spans}}


def listing_set(russian):
    t = (lambda en, ru: ru) if russian else (lambda en, ru: en)
    right = t("Right.", "Верно.")
    p1, p2, p3 = "本____雑誌を読む", "雨だ____行かない", "本____雑誌が好き"
    return {"id": "listing", "title": t("Listing", "Перечисление"), "introductionGroups": [
        {"id": "l1", "title": t("Examples", "Примеры"),
         "next": [{"groupId": "l2", "importance": 2, "reason": t("Then reasons.", "Затем причины.")}]},
        {"id": "l2", "title": t("Reasons", "Причины"), "next": []}],
        "constructions": [], "relationships": [], "exercises": [
            exercise("e1", "l1", p1, "や", t("read books, magazines and so on", "Чтение; примеры — книги и журналы."),
                     t("Here 本や雑誌 gives examples.",
                       "Перевод: «читать книги, журналы и т. п.». 本や雑誌 даёт примеры."), right,
                     [span(p1, "本", "ほん", t("book", "книга"), "本"),
                      span(p1, "雑誌", "ざっし", t("magazine", "журнал"), "雑誌")]),
            exercise("e2", "l2", p2, "し", t("it rains, so I will not go", "Дождь; решение — не идти."),
                     t("し adds a reason, as with 天気.", "し добавляет причину."), right,
                     [span(p2, "雨", "あめ", t("rain", "дождь"), None if russian else "雨"),
                      span(p2, "行かない", "いかない", t("not go", "не идти"), "行く")]),
            exercise("e3", "l1", p3, "や", t("like books and magazines", "Нравятся книги и журналы."),
                     t("や gives examples again.", "や снова даёт примеры."), right,
                     [span(p3, "本", "ほん", t("book", "книга"), "本"),
                      span(p3, "雑誌", "ざっし", t("magazine", "журнал"), "雑誌")])]}


def n5c_set(russian, linked=True, reason=None):
    t = (lambda en, ru: ru) if russian else (lambda en, ru: en)
    group = {"id": "c1", "title": t("Linking", "Соединение")}
    if linked:
        group["next"] = [{"groupId": "l1", "importance": 1,
                          "reason": reason or t("Move to examples.", "Затем примеры.")}]
    group["requires"] = []
    prompt = "パン____牛乳"
    return {"id": "n5c", "title": t("Connections", "Связи"), "introductionGroups": [group],
            "constructions": [], "relationships": [], "exercises": [
                exercise("c-e1", "c1", prompt, "と", t("bread and milk", "Хлеб и молоко."),
                         t("と joins nouns.", "と соединяет существительные."), t("Right.", "Верно."),
                         [span(prompt, "牛乳", "ぎゅうにゅう", t("milk", "молоко"))])]}


class W25ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.check = runpy.run_path(str(SCRIPT))
        cls.globals = cls.check["audit"].__globals__

    def setUp(self):
        self.E = self.check["EVIDENCE"]
        self.closes = self.check["CLOSES"]
        other = {"id": "qs", "introductionGroups": [{"id": "q1", "title": "Scope", "next": [
            {"groupId": "l2", "importance": 1, "reason": "Back to reasons."}]}], "exercises": []}
        other_text = text(other, 1)
        self.inbound_line = next(n for n, line in enumerate(other_text.decode().split("\n"), 1)
                                 if '"groupId": "l2"' in line)
        en_n5c = text(n5c_set(False))
        self.source_line = next(n for n, line in enumerate(en_n5c.decode().split("\n"), 1)
                                if '"groupId": "l1"' in line)
        self.source = {ARTICLE: EN_ARTICLE, LISTING: text(listing_set(False), 1).replace(b"\n", b"\r\n"),
                       N5C: en_n5c, OTHER: other_text}
        self.prior = {N5C: en_n5c}
        omission = self.check["PILOT_B_OMISSION"]
        self.base = {VERBS: "# Глаголы\n".encode(), ARTICLE: RU_ARTICLE, N5C: text(n5c_set(True, linked=False)),
                     PILOT_B: js({"intentionalOmissions": {N5C: [omission]}}),
                     BOOK: "# 本\nКнига.\n".encode(), MAGAZINE: "# 雑誌\nЖурнал.\n".encode(),
                     GO: "# 行く\nИдти.\n".encode(), RAIN: "# 雨\n雨だし、出かけない。\n".encode()}
        self.current = {**self.base, LISTING: js(listing_set(True)), N5C: text(n5c_set(True))}
        self.restored_at = self.current[N5C].decode().split("\n").index('      "next": [') + 1
        self.changed = {LISTING, N5C, "manifest.json", "docs/translation-tracking.json", self.E}
        self.restoration = {"operation": "restored", "path": N5C, "ownerGroup": "c1", "targetGroup": "l1",
                            "importance": 1, "sourceLine": self.source_line, "sourceReason": "Move to examples.",
                            "russianReason": "Затем примеры."}
        self.scope = {
            "wordOmissions": {"entries": [{"exercise": "e2", "span": 0, "word": "雨"}]},
            "japaneseAdaptations": {LISTING: {"exercises/1/explanation": ["天気"], "note": "reviewed"},
                                    N5C: {"note": "none"}},
            "spanCorrections": [],
            "plannedAdaptations": {LISTING: ["W25: authored", NOTE], N5C: ["W25: restored next"]},
            "closesDeferrals": [{"item": self.closes}],
            "inboundRestorations": [dict(self.restoration)],
            "inboundNextDeferred": [{"sourcePath": OTHER, "sourceLine": self.inbound_line, "targetGroup": "l2",
                                     "inRussianTree": False}],
            "sets": {LISTING: {"exercises": 3, "constructions": 0, "relationships": 0,
                               "introductionGroups": ["l1", "l2"], "vocabularySpans": 6,
                               "exercisesWithVocabulary": 3, "wordLinks": 5, "sourceWordLinks": 6},
                     N5C: {"exercises": 1, "constructions": 0, "relationships": 0, "introductionGroups": ["c1"],
                           "vocabularySpans": 1, "exercisesWithVocabulary": 1, "wordLinks": 0,
                           "sourceWordLinks": 0}},
            "nextDecisions": [{"path": LISTING, "ownerGroup": "l1", "targetGroup": "l2", "decision": "kept"}],
            "omittedOptionalLinks": {}, "optionalNavigation": [], "wordLinks": []}

        def hashes(p):
            src, ru = self.source[p], self.current[p]
            return {"sourceCommit": self.check["SOURCE"], "sourceRawSha256": h(src),
                    "sourceSha256": h(src.replace(b"\r\n", b"\n")), "ruRawSha256": h(ru), "ruGitRawSha256": h(ru),
                    "ruSha256": h(ru)}
        old = {"path": N5C, "sourceCommit": self.check["PRIOR_SOURCE"], "sourceRawSha256": h(self.prior[N5C]),
               "sourceSha256": h(self.prior[N5C]), "ruRawSha256": h(self.base[N5C]), "ruSha256": h(self.base[N5C]),
               "reviewStatus": "accepted", "coverage": "complete", "adaptations": ["Pilot B: authored"],
               "reviewEvidence": ["docs/PILOT-B.md"], "omittedOptionalLinks": []}
        self.base_records = {BOOK: {"path": BOOK, "reviewStatus": "accepted"}, N5C: old}
        self.records = {
            BOOK: dict(self.base_records[BOOK]),
            LISTING: {"path": LISTING, **hashes(LISTING), "reviewStatus": "accepted", "coverage": "complete",
                      "adaptations": ["W25: authored"], "reviewEvidence": [self.E]},
            N5C: {**old, **hashes(N5C), "adaptations": old["adaptations"] + ["W25: restored next"],
                  "reviewEvidence": old["reviewEvidence"] + [self.E]}}
        self.declared = {
            "SETS": {LISTING: 3}, "ARTICLE_OMITTED": [CONDITIONALS],
            "JAPANESE_ADAPTATIONS": {LISTING: {"exercises/1/explanation": ["天気"]}},
            "WORD_OMISSIONS": {LISTING: {"e2": {0: "雨"}}}, "DISCLOSURE": {LISTING: {"e1"}},
            "KEPT_SCAN_HITS": set(), "SPAN_CORRECTIONS": {},
            "RESTORED": {"owner": "c1", "groupId": "l1", "importance": 1, "sourceLine": self.source_line,
                         "reason": "Затем примеры."},
            "RESTORED_AT": self.restored_at}

    def audit(self, current=None, *, base=None, source=None, prior=None, paths=None, changed=None, scope=None,
              records=None, base_records=None, ledger=False, **declared):
        current = self.current if current is None else current
        with patch.dict(self.globals, {**self.declared, **declared}):
            return self.check["audit"](
                self.base if base is None else base, self.source if source is None else source,
                self.prior if prior is None else prior, current,
                set(current) if paths is None else paths, self.changed if changed is None else changed,
                self.scope if scope is None else scope,
                (self.records if records is None else records) if ledger else None,
                (self.base_records if base_records is None else base_records) if ledger else None)

    def errors(self, *args, **kwargs):
        return self.audit(*args, **kwargs)["errors"]

    def set_current(self, mutate, path=LISTING):
        value = json.loads(self.current[path])
        mutate(value)
        return {**self.current, path: js(value)}

    def both(self, mutate, path=LISTING):
        """Apply one mutation to the target and Russian set, so only checks beyond the projection see it."""
        value = json.loads(self.source[path])
        mutate(value)
        return {"current": self.set_current(mutate, path), "source": {**self.source, path: js(value)}}

    def scoped(self, **changes):
        return {**self.scope, **changes}

    def replace(self, old, new, path=ARTICLE, data=None):
        value = (self.current if data is None else data)[path].decode()
        self.assertIn(old, value)
        return value.replace(old, new, 1).encode()

    def assertError(self, expected, errors):
        self.assertTrue(any(expected in e for e in errors), f"{expected!r} not in {errors}")

    def test_fixture_passes_with_and_without_ledger(self):
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual([], self.errors(ledger=True))
        rows = report["records"]
        self.assertEqual((3, 19, 6, 5, 1, 0, 1, 3, ["l1->l2"]), tuple(rows[LISTING][k] for k in (
            "exercises", "translatedStrings", "sourceWordLinks", "keptWordLinks", "omittedWordLinks",
            "adjudicatedScanHits", "movedTranslations", "crossItemHits", "keptNext")))
        last = self.restored_at + self.check["RESTORED_LINES"] - 1
        self.assertEqual(("restore-next", f"{self.restored_at}-{last}", "c1->l1", h(self.base[N5C])),
                         tuple(rows[N5C][k] for k in ("decision", "restoredLines", "restoredNext", "baseRuRaw")))
        self.assertEqual(("unchanged", 1, 2, [CONDITIONALS]), tuple(rows[ARTICLE][k] for k in (
            "decision", "relativeLinks", "sourceRelativeLinks", "omittedOptionalLinks")))

    def test_changes_outside_scope_and_file_status(self):
        self.assertEqual([f"{BOOK}: change outside the W25 scope"], self.errors(changed=self.changed | {BOOK}))
        self.assertEqual([f"{PILOT_B}: change outside the W25 scope"], self.errors(changed=self.changed | {PILOT_B}))
        self.assertEqual(["docs/translation-batches/w24-review-001.md: change outside the W25 scope"],
                         self.errors(changed=self.changed | {"docs/translation-batches/w24-review-001.md"}))
        self.assertEqual([], self.errors(changed=self.changed | {
            "tools/test_w25_closure.py", "docs/translation-batches/w25-review-001.md",
            "docs/grammar-vocabulary-review.json", "docs/translation-progress.json"}))
        self.assertEqual([f"{LISTING}: missing W25 file"],
                         self.errors({p: d for p, d in self.current.items() if p != LISTING}))
        self.assertEqual([f"{N5C}: missing target file"],
                         self.errors(source={p: d for p, d in self.source.items() if p != N5C}))
        self.assertEqual([f"{LISTING}: Russian file is not LF-only"],
                         self.errors({**self.current, LISTING: self.current[LISTING] + b"\r\n"}))
        self.assertEqual([f"{N5C}: Russian file is not LF-only"],
                         self.errors({**self.current, N5C: self.current[N5C].replace(b"\n", b"\r\n")}))
        self.assertEqual([f"{LISTING}: new status differs from the W25 scope"],
                         self.errors(base={**self.base, LISTING: b"old"}))
        self.assertEqual([f"{N5C}: new status differs from the W25 scope"],
                         self.errors(base={p: d for p, d in self.base.items() if p != N5C}))
        for missing in (ARTICLE, PILOT_B):
            self.assertEqual([f"{missing}: missing accepted file"],
                             self.errors(base={p: d for p, d in self.base.items() if p != missing}))

    def test_restored_next_block(self):
        last = self.restored_at + self.check["RESTORED_LINES"] - 1
        outside = f"{N5C}: accepted bytes differ outside the restored lines {self.restored_at}-{last}"
        retitled = {**self.current, N5C: self.replace('"Связи"', '"Связь"', N5C)}
        self.assertEqual([outside, f"{N5C}: parsed set differs from the accepted set beyond the restored entry"],
                         self.errors(retitled))
        missing = self.errors({**self.current, N5C: self.base[N5C]})
        self.assertError(outside, missing)
        self.assertError(f"{N5C}: restored group keys differ from the target", missing)
        for old, new in (("Затем примеры.", "Затем связи."), ('"importance": 1', '"importance": 2')):
            self.assertEqual([f"{N5C}: restored next entry differs"],
                             self.errors({**self.current, N5C: self.replace(old, new, N5C)}))
        self.assertEqual([outside.replace(f"{self.restored_at}-{last}", f"{self.restored_at + 1}-{last + 1}"),
                          f"{N5C}: restored lines are not one next block"],
                         self.errors(RESTORED_AT=self.restored_at + 1))
        late = n5c_set(True)
        late["introductionGroups"][0]["next"] = late["introductionGroups"][0].pop("next")
        moved = self.errors({**self.current, N5C: text(late)})
        self.assertError(outside, moved)
        self.assertError(f"{N5C}: restored group keys differ from the target", moved)
        unavailable = self.errors(RESTORED={**self.declared["RESTORED"], "groupId": "l9"})
        self.assertError(f"{N5C}: restored next target is not available", unavailable)

    def test_restoration_source_records_and_pilot_b(self):
        self.assertEqual([f"{N5C}: target source bytes differ from the Pilot B source"],
                         self.errors(prior={N5C: b"{}"}))
        changed = n5c_set(False)
        changed["introductionGroups"][0]["next"][0]["importance"] = 2
        en = text(changed)
        self.assertEqual([f"{N5C}: target next entry is not the registered restoration"],
                         self.errors(source={**self.source, N5C: en}, prior={N5C: en}))
        en = text(n5c_set(False, reason="Move on."))
        record = [f"{self.E}: inbound restoration record differs from the register"]
        self.assertEqual(record, self.errors(source={**self.source, N5C: en}, prior={N5C: en}))
        for entry in ([], [{**self.restoration, "operation": "added"}], [{**self.restoration, "sourceLine": 1}],
                      [{**self.restoration, "russianReason": "Затем связи."}]):
            self.assertEqual(record, self.errors(scope=self.scoped(inboundRestorations=entry)))
        en = text(n5c_set(False, linked=False))
        self.assertError(f"{self.E}: restored inbound next entries differ from the target: []",
                         self.errors(source={**self.source, N5C: en}, prior={N5C: en}))
        self.assertEqual([f"{self.E}: restored inbound next entries differ from the target: "
                          f"[('{N5C}', {self.source_line}, 'l1')]"],
                         self.errors(RESTORED={**self.declared["RESTORED"], "sourceLine": 1},
                                     scope=self.scoped(inboundRestorations=[{**self.restoration, "sourceLine": 1}])))
        self.assertEqual([f"{PILOT_B}: Pilot B omission of the next entry not found"],
                         self.errors({**self.current, PILOT_B: js({"intentionalOmissions": {N5C: ["other"]}})}))
        self.assertEqual([f"{self.E}: W25 does not record closing the Pilot B next omission"],
                         self.errors(scope=self.scoped(closesDeferrals=[])))
        self.assertEqual([f"{self.E}: W25 does not record closing the Pilot B next omission"],
                         self.errors(scope=self.scoped(closesDeferrals=[{"item": self.closes}] * 2)))

    def test_inbound_next_deferrals(self):
        self.assertEqual([f"{self.E}: deferred inbound next entries differ from the target: []"],
                         self.errors(source={p: d for p, d in self.source.items() if p != OTHER}))
        absent = [f"{self.E}: inbound next from {OTHER} is not a deferral to an absent set"]
        self.assertEqual(absent, self.errors({**self.current, OTHER: b"{}"}))
        entry = {**self.scope["inboundNextDeferred"][0], "inRussianTree": True}
        self.assertEqual(absent, self.errors(scope=self.scoped(inboundNextDeferred=[entry])))
        moved = {**self.scope["inboundNextDeferred"][0], "sourceLine": self.inbound_line + 1}
        self.assertError("deferred inbound next entries differ from the target",
                         self.errors(scope=self.scoped(inboundNextDeferred=[moved])))
        other = json.loads(self.source[OTHER])
        other["alias"] = {"groupId": "l2"}
        self.assertError(f"('{OTHER}', 0, 'unparsed')",
                         self.errors(source={**self.source, OTHER: json.dumps(other, indent=1).encode()}))

    def test_word_omission_register_matches_scope_and_target(self):
        entry = {"exercise": "e2", "span": 0, "word": "雨"}
        self.assertEqual([f"{self.E}: duplicate word omission"],
                         self.errors(scope=self.scoped(wordOmissions={"entries": [entry, entry]})))
        self.assertEqual([f"{self.E}: word omissions differ from the checker register"],
                         self.errors(scope=self.scoped(wordOmissions={"entries": []})))
        wrong = {"exercise": "e3", "span": 0, "word": "雨"}
        self.assertEqual([f"{LISTING}: e3/0: target span is not a 雨 word link"], self.errors(
            scope=self.scoped(wordOmissions={"entries": [entry, wrong]}),
            WORD_OMISSIONS={LISTING: {"e2": {0: "雨"}, "e3": {0: "雨"}}}))
        restored = self.errors(self.set_current(
            lambda s: s["exercises"][1]["vocabulary"]["spans"][0].update(word="雨")))
        self.assertError(f"{LISTING}: exercises/1/vocabulary/spans/0: keys differ", restored)
        self.assertError(f"{LISTING}: e2/0: kept word link card line 2 contains だし", restored)
        self.assertError(f"{LISTING}: exercises/0/vocabulary/spans/1: keys differ", self.errors(
            self.set_current(lambda s: s["exercises"][0]["vocabulary"]["spans"][1].pop("word"))))
        second = {"exercise": "e2", "span": 1, "word": "行く"}

        def swap(s):
            s["exercises"][1]["vocabulary"]["spans"][0]["word"] = "雨"
            s["exercises"][1]["vocabulary"]["spans"][1].pop("word")
        self.assertEqual([f"{LISTING}: e2/0: kept word link card line 2 contains だし",
                          f"{LISTING}: e2/0: kept word link card line 2 contains 雨だし"], self.errors(
            self.set_current(swap), scope=self.scoped(wordOmissions={"entries": [second]}),
            WORD_OMISSIONS={LISTING: {"e2": {1: "行く"}}}))

    def test_span_corrections(self):
        fix = {LISTING: {"e3": {1: {"headword": ("雑誌", "雑誌類")}}}}
        entry = {"path": LISTING, "exercise": "e3", "span": 1, "field": "headword", "target": "雑誌",
                 "russian": "雑誌類"}
        corrected = self.set_current(lambda s: s["exercises"][2]["vocabulary"]["spans"][1].update(headword="雑誌類"))
        self.assertEqual([], self.errors(corrected, scope=self.scoped(spanCorrections=[entry]), SPAN_CORRECTIONS=fix))
        self.assertError(f"{LISTING}: exercises/2/vocabulary/spans/1/headword", self.errors(corrected))
        self.assertEqual([f"{self.E}: span corrections differ from the checker register"],
                         self.errors(corrected, SPAN_CORRECTIONS=fix))
        self.assertEqual([f"{self.E}: span corrections differ from the checker register"], self.errors(
            corrected, scope=self.scoped(spanCorrections=[entry, entry]), SPAN_CORRECTIONS=fix))
        stale = {LISTING: {"e3": {1: {"headword": ("本", "雑誌類")}}}}
        self.assertError(f"{LISTING}: e3/1: target headword is not 本", self.errors(
            corrected, scope=self.scoped(spanCorrections=[{**entry, "target": "本"}]), SPAN_CORRECTIONS=stale))

    def test_japanese_adaptations_and_note_keys(self):
        drops = [f"{self.E}: Japanese adaptations differ from the checker register"]
        self.assertEqual(drops, self.errors(scope=self.scoped(japaneseAdaptations={})))
        self.assertEqual(drops, self.errors(scope=self.scoped(japaneseAdaptations={
            **self.scope["japaneseAdaptations"], N5C: {"note": "none", "exercises/0/translation": ["と"]}})))
        self.assertEqual([], self.errors(scope=self.scoped(japaneseAdaptations={
            LISTING: {"exercises/1/explanation": ["天気"]}})))
        self.assertEqual([f"{LISTING}: exercises/2/explanation: Japanese dropped ['や']"],
                         self.errors(self.set_current(lambda s: s["exercises"][2].update(explanation="Снова примеры."))))
        self.assertEqual([f"{LISTING}: registered Japanese adaptation unused or changed"], self.errors(self.set_current(
            lambda s: s["exercises"][1].update(explanation="し добавляет причину, как и 天気."))))
        self.assertEqual([f"{LISTING}: exercises/1/explanation: Japanese dropped ['し']",
                          f"{LISTING}: registered Japanese adaptation unused or changed"],
                         self.errors(self.set_current(lambda s: s["exercises"][1].update(explanation="Причина."))))
        self.assertEqual({"本": 1, "を": 1}, self.check["japanese"]("См. [本](../words/本.md) и を."))

    def test_planned_adaptations(self):
        planned = self.scope["plannedAdaptations"]
        message = [f"{self.E}: planned adaptations are not W25 entries for the two paths"]
        self.assertEqual(message, self.errors(scope=self.scoped(plannedAdaptations={**planned, N5C: ["W24: x"]})))
        self.assertEqual(message, self.errors(scope=self.scoped(
            plannedAdaptations={p: v for p, v in planned.items() if p != N5C})))
        self.assertEqual(message, self.errors(scope=self.scoped(plannedAdaptations={**planned, ARTICLE: ["W25: x"]})))

    def test_projection_counts_and_next_availability(self):
        def first(mutate):
            return self.errors(self.set_current(mutate))
        self.assertEqual([f"{LISTING}: exercises/0/answer: non-learner value differs"],
                         first(lambda s: s["exercises"][0].update(answer="o2")))
        self.assertEqual([f"{LISTING}: exercises/2/explanation: learner text is not Russian"],
                         first(lambda s: s["exercises"][2].update(explanation="や gives examples.")))
        self.assertEqual([f"{LISTING}: exercises/2/explanation: learner text is not Russian"],
                         first(lambda s: s["exercises"][2].update(explanation="や gives примеры.")))
        self.assertEqual([f"{LISTING}: introductionGroups/0/next/0/importance: non-learner value differs"],
                         first(lambda s: s["introductionGroups"][0]["next"][0].update(importance=2.0)))
        self.assertEqual([f"{LISTING}: exercises/2: keys differ"], first(lambda s: s["exercises"][2].update(note="x")))
        self.assertEqual([f"{LISTING}: exercises/2/options: list differs"],
                         first(lambda s: s["exercises"][2]["options"].append(s["exercises"][2]["options"][0])))
        self.assertEqual([f"{LISTING}: exercise count is not 4"], self.errors(SETS={LISTING: 4}))
        unavailable = self.both(lambda s: s["introductionGroups"][0]["next"][0].update(groupId="l9"))
        decisions = [{**self.scope["nextDecisions"][0], "targetGroup": "l9"}]
        self.assertEqual([f"{LISTING}: l1: next l9 is not available"],
                         self.errors(unavailable["current"], source=unavailable["source"],
                                     scope=self.scoped(nextDecisions=decisions)))
        russian = self.both(lambda s: s["introductionGroups"][1]["next"].append(
            {"groupId": "x1", "importance": 1, "reason": "Затем связи."}))
        russian["source"][LISTING] = js({**json.loads(russian["source"][LISTING]), "introductionGroups": [
            {**g, "next": [{**n, "reason": "Then connections."} for n in g["next"]]}
            for g in json.loads(russian["source"][LISTING])["introductionGroups"]]})
        kept = self.scope["nextDecisions"] + [{"path": LISTING, "ownerGroup": "l2", "targetGroup": "x1",
                                               "decision": "kept"}]
        self.assertEqual([], self.errors(
            {**russian["current"], "grammar/basic-connections.json": js({"introductionGroups": [{"id": "x1"}]})},
            source=russian["source"], scope=self.scoped(nextDecisions=kept)))

    def test_prompt_blank_and_vocabulary_offsets(self):
        def twice(e):
            e["prompt"] += "____"
            e["vocabulary"]["promptSha256"] = h(e["prompt"].encode())
        blank = self.both(lambda s: twice(s["exercises"][2]))
        self.assertEqual([f"{LISTING}: e3: prompt has no single blank"],
                         self.errors(blank["current"], source=blank["source"]))
        stale = self.both(lambda s: s["exercises"][1]["vocabulary"].update(promptSha256="0" * 64))
        self.assertEqual([f"{LISTING}: e2: vocabulary promptSha256 differs from the prompt"],
                         self.errors(stale["current"], source=stale["source"]))
        for change in ({"start": 6}, {"end": 9}):
            offset = self.both(lambda s: s["exercises"][2]["vocabulary"]["spans"][1].update(change))
            self.assertEqual([f"{LISTING}: e3/1: span offsets do not select 雑誌"],
                             self.errors(offset["current"], source=offset["source"]))

    def test_disclosure_register_and_moved_translation(self):
        def explain(index, value):
            return self.errors(self.set_current(lambda s: s["exercises"][index].update(explanation=value)))
        self.assertEqual([f"{LISTING}: moved translations differ from the register: ['e1']"],
                         explain(0, "本や雑誌 даёт примеры."))
        self.assertEqual([f"{LISTING}: moved translations differ from the register: ['e3']"],
                         explain(2, "Перевод: «любить книги и журналы». や снова даёт примеры."))
        self.assertEqual([f"{LISTING}: e1: explanation does not start with the moved translation"],
                         explain(0, "本や雑誌 даёт примеры. Перевод: «читать книги, журналы и т. п.»."))
        self.assertEqual([f"{LISTING}: e1: solved translation still precedes the answer"], self.errors(
            self.set_current(lambda s: s["exercises"][0].update(translation="Я: читать книги, журналы и т. п."))))

    def test_cross_item_hits_need_a_fixed_order_limitation(self):
        added = self.set_current(lambda s: s["exercises"][1].update(explanation="し добавляет причину; ср. 本や."))
        self.assertEqual([f"{LISTING}: e2 feedback holds 本や, a fragment of the later e3",
                          f"{self.E}: {LISTING}: no fixed-order limitation names e2 before e3"], self.errors(added))
        missing = [f"{self.E}: {LISTING}: no fixed-order limitation names e1 before e3"]

        def notes(*values, current=None):
            return self.errors(current, scope=self.scoped(plannedAdaptations={
                **self.scope["plannedAdaptations"], LISTING: ["W25: authored", *values]}))
        self.assertEqual(missing, notes())
        self.assertEqual([f"{LISTING}: e2 feedback holds 本や, a fragment of the later e3"],
                         notes("W25 fixed-order limitation (range): e1 .. e3 share one worked example.", current=added))
        self.assertEqual([f"{LISTING}: e2 feedback holds 本や, a fragment of the later e3",
                          f"{self.E}: {LISTING}: no fixed-order limitation names e2 before e3"],
                         notes("W25 fixed-order limitation (range): e3 .. e1 share one worked example.", current=added))
        self.assertEqual(missing, notes("W25 fixed-order limitation: e1 feedback precedes e3-extra."))
        self.assertEqual(missing, notes("W25: e1 feedback prints the fragment e3 asks for."))
        self.assertEqual(missing, notes("W25 fixed-order limitation: e1 alone.", "W25 fixed-order limitation: e3 alone."))
        later = {"id": "b", "prompt": "本____", "acceptedAnswers": ["や"]}
        earlier = {"id": "a", "prompt": "本や", "acceptedAnswers": ["本や"], "explanation": "Нет."}
        self.assertEqual(set(), self.check["cross_hits"]({"exercises": [earlier, later]}))
        self.assertEqual({("a", "b", "本や")}, self.check["cross_hits"](
            {"exercises": [{**earlier, "explanation": "Ср. 本や."}, later]}))
        rationale = self.set_current(lambda s: s["exercises"][1]["options"][0].update(rationale="Верно; ср. 本や."))
        self.assertEqual([f"{LISTING}: e2 feedback holds 本や, a fragment of the later e3",
                          f"{self.E}: {LISTING}: no fixed-order limitation names e2 before e3"], self.errors(rationale))

    def test_kept_word_link_card_scan(self):
        self.assertEqual([f"{LISTING}: e2/1: word card {GO} missing"],
                         self.errors({p: d for p, d in self.current.items() if p != GO}))
        revealing = {**self.current, GO: "# 行く\n暑いし行かない。\n".encode()}
        self.assertEqual([f"{LISTING}: e2/1: kept word link card line 2 contains し行",
                          f"{LISTING}: e2/1: kept word link card line 2 contains し行か"], self.errors(revealing))
        adjudicated = {("e2", 1, 2, "し行"), ("e2", 1, 2, "し行か")}
        report = self.audit(revealing, KEPT_SCAN_HITS=adjudicated)
        self.assertEqual(([], 2), (report["errors"], report["records"][LISTING]["adjudicatedScanHits"]))
        self.assertEqual([f"{LISTING}: registered scan hit no longer occurs"], self.errors(KEPT_SCAN_HITS=adjudicated))

    def test_set_counts_and_next_decisions(self):
        for path in (LISTING, N5C):
            counts = deepcopy(self.scope["sets"])
            counts[path]["exercises"] += 1
            self.assertError(f"{self.E}: {path}: set counts differ", self.errors(scope=self.scoped(sets=counts)))
        self.assertError(f"{self.E}: {N5C}: set counts differ", self.errors(scope=self.scoped(
            sets={LISTING: self.scope["sets"][LISTING]})))
        self.assertEqual([f"{self.E}: {LISTING}: kept next decisions differ from the set"],
                         self.errors(scope=self.scoped(nextDecisions=[])))
        outside = {"path": N5C, "ownerGroup": "c1", "targetGroup": "l1", "decision": "restored"}
        self.assertEqual([f"{self.E}: next decision outside the W25 set"], self.errors(scope=self.scoped(
            nextDecisions=self.scope["nextDecisions"] + [outside])))
        recorded = {"path": LISTING, "ownerGroup": "l2", "targetGroup": "x9", "decision": "recorded"}
        self.assertEqual([], self.errors(scope=self.scoped(nextDecisions=self.scope["nextDecisions"] + [recorded])))

    def test_article_unchanged_and_links(self):
        def article(old, new, **kwargs):
            data = self.replace(old, new)
            return self.errors({**self.current, ARTICLE: data}, base={**self.base, ARTICLE: data}, **kwargs)
        changed = [f"{ARTICLE}: accepted article changed"]
        edited = {**self.current, ARTICLE: self.replace("Перечисление", "Перечисления")}
        self.assertEqual(changed, self.errors(edited))
        self.assertEqual([f"{ARTICLE}: change outside the W25 scope"],
                         self.errors(edited, changed=self.changed | {ARTICLE}))
        self.assertEqual([f"{ARTICLE}: broken link {VERBS}"], self.errors(paths=set(self.current) - {VERBS}))
        self.assertEqual([f"{ARTICLE}: anchor on link to {VERBS}"],
                         article("foundations.md)", "foundations.md#verbs)"))
        self.assertError(f"{ARTICLE}: links not in the target: ['{BOOK}']",
                         article("; условия", ", [книга](../words/本.md); условия"))
        self.assertEqual([f"{ARTICLE}: omitted links differ from the W19 register: ['{CONDITIONALS}']"],
                         self.errors(ARTICLE_OMITTED=[]))
        self.assertEqual([f"{ARTICLE}: destination arrived for an omitted link: articles/{CONDITIONALS}"],
                         self.errors(paths=set(self.current) | {f"articles/{CONDITIONALS}"}))
        for key, value in (("optionalNavigation", [{"destination": CONDITIONALS}]),
                           ("wordLinks", [{"destination": BOOK}])):
            self.assertEqual([f"{self.E}: {key} is not empty"], self.errors(scope=self.scoped(**{key: value})))
        self.assertEqual([f"{self.E}: omittedOptionalLinks is not empty"],
                         self.errors(scope=self.scoped(omittedOptionalLinks={ARTICLE: [CONDITIONALS]})))

    def test_ledger_rules_for_the_new_set(self):
        def broken(path, **changes):
            records = deepcopy(self.records)
            records[path].update(changes)
            return self.errors(records=records, ledger=True)
        self.assertEqual([f"{LISTING}: ledger record missing"],
                         self.errors(records={p: r for p, r in self.records.items() if p != LISTING}, ledger=True))
        self.assertEqual([f"{LISTING}: base ledger status differs from the W25 scope"],
                         self.errors(base_records={**self.base_records, LISTING: self.records[LISTING]}, ledger=True))
        for key in ("ruRawSha256", "ruGitRawSha256"):
            self.assertEqual([f"{LISTING}: ledger {key} differs"], broken(LISTING, **{key: "x"}))
        self.assertEqual([f"{LISTING}: ledger LF Russian hash differs"], broken(LISTING, ruSha256="x"))
        for change in ({"reviewStatus": "pending"}, {"coverage": "partial"}):
            self.assertEqual([f"{LISTING}: ledger record is not accepted and complete"], broken(LISTING, **change))
        self.assertEqual([f"{LISTING}: W25 evidence missing"], broken(LISTING, reviewEvidence=["w23"]))
        self.assertEqual([f"{LISTING}: ledger source commit differs"], broken(LISTING, sourceCommit="x"))
        raw = self.source[LISTING]
        self.assertEqual([f"{LISTING}: ledger raw source hash differs"],
                         broken(LISTING, sourceRawSha256=h(raw.replace(b"\r\n", b"\n"))))
        self.assertEqual([f"{LISTING}: ledger LF source hash differs"], broken(LISTING, sourceSha256=h(raw)))
        self.assertEqual([f"{LISTING}: W25 adaptation missing"], broken(LISTING, adaptations=["W23: authored"]))
        self.assertEqual([f"{LISTING}: omittedOptionalLinks is not empty"],
                         broken(LISTING, omittedOptionalLinks=[CONDITIONALS]))
        self.assertEqual([f"{BOOK}: ledger record outside W25 changed"], broken(BOOK, reviewStatus="pending"))
        self.assertEqual([f"{GO}: ledger record outside W25 changed"],
                         self.errors(records={**self.records, GO: {"path": GO}}, ledger=True))
        self.assertEqual([f"{BOOK}: ledger record outside W25 changed"],
                         self.errors(records={p: r for p, r in self.records.items() if p != BOOK}, ledger=True))

    def test_ledger_rules_for_the_restored_set(self):
        def broken(**changes):
            records = deepcopy(self.records)
            records[N5C].update(changes)
            return self.errors(records=records, ledger=True)
        old = self.base_records[N5C]
        self.assertEqual([f"{N5C}: base ledger status differs from the W25 scope"],
                         self.errors(base_records={BOOK: self.base_records[BOOK]}, ledger=True))
        for key in ("ruRawSha256", "ruGitRawSha256"):
            self.assertEqual([f"{N5C}: ledger {key} differs"], broken(**{key: old["ruRawSha256"]}))
        self.assertEqual([f"{N5C}: ledger LF Russian hash differs"], broken(ruSha256=old["ruSha256"]))
        missing = deepcopy(self.records)
        del missing[N5C]["ruGitRawSha256"]
        self.assertEqual([f"{N5C}: ledger ruGitRawSha256 differs"], self.errors(records=missing, ledger=True))
        self.assertEqual([f"{N5C}: ledger source commit differs"], broken(sourceCommit=old["sourceCommit"]))
        self.assertEqual([f"{N5C}: ledger raw source hash differs", f"{N5C}: other ledger fields changed"],
                         broken(sourceRawSha256="x"))
        self.assertEqual([f"{N5C}: base ledger source is not the Pilot B source"],
                         self.errors(base_records={**self.base_records, N5C: {**old, "sourceCommit": "x"}},
                                     ledger=True))
        self.assertEqual([f"{N5C}: base ledger source is not the Pilot B source"], self.errors(
            prior={N5C: b"{}"}, ledger=True)[1:])
        self.assertEqual([f"{N5C}: base adaptations not preserved as a prefix", f"{N5C}: one W25 adaptation expected"],
                         broken(adaptations=["W25: restored next"]))
        self.assertEqual([f"{N5C}: one W25 adaptation expected"],
                         broken(adaptations=old["adaptations"] + ["W25: a", "W25: b"]))
        self.assertEqual([f"{N5C}: one W25 adaptation expected"], broken(adaptations=old["adaptations"] + ["W24: a"]))
        self.assertEqual([f"{N5C}: base reviewEvidence not preserved as a prefix",
                          f"{N5C}: W25 evidence is not the one added review evidence"],
                         broken(reviewEvidence=[self.E]))
        self.assertEqual([f"{N5C}: W25 evidence is not the one added review evidence"],
                         broken(reviewEvidence=old["reviewEvidence"] + [self.E, "x"]))
        self.assertEqual([f"{N5C}: W25 evidence missing", f"{N5C}: W25 evidence is not the one added review evidence"],
                         broken(reviewEvidence=old["reviewEvidence"]))
        for change in ({"omittedOptionalLinks": [CONDITIONALS]}, {"note": "x"}):
            self.assertEqual([f"{N5C}: other ledger fields changed"], broken(**change))
        self.assertEqual([f"{N5C}: ledger record is not accepted and complete", f"{N5C}: other ledger fields changed"],
                         broken(coverage="partial"))

    def test_tree_reads_wanted_blobs(self):
        calls = []

        def output(command, **kwargs):
            calls.append((command, kwargs.get("input")))
            if command[1:4] == ["-c", "core.quotePath=false", "ls-tree"]:
                return (b"100644 blob aaa\tgrammar/x.json\x00100644 blob bbb\twords/\xe6\x9c\xac.md\x00"
                        b"160000 commit ccc\tsub\x00")
            return b"aaa blob 3\nabc\nbbb blob 2\nde\n" if b"bbb" in kwargs["input"] else b"aaa blob 3\nabc\n"
        with patch("subprocess.check_output", output):
            oids, blobs = self.check["tree"]("rev", ["grammar/", BOOK])
        self.assertEqual(({"grammar/x.json": "aaa", BOOK: "bbb"}, {"grammar/x.json": b"abc", BOOK: b"de"}),
                         (oids, blobs))
        self.assertEqual(b"aaa\nbbb\n", calls[1][1])
        with patch("subprocess.check_output", output):
            calls.clear()
            self.assertEqual({}, self.check["tree"]("rev", ["kanji/"])[1])
        self.assertEqual(1, len(calls))

    def test_revision_and_ledger_mode(self):
        base = self.check["BASE"]
        current = {**self.current, "manifest.json": b"{}", self.E: js(self.scope)}
        trees = {base: {**self.base, "manifest.json": b"[]"}, self.check["SOURCE"]: self.source,
                 self.check["PRIOR_SOURCE"]: {**self.prior, "grammar/other.json": b"{}"}, "resolved": current}
        tracking = ("show", "resolved:docs/translation-tracking.json")

        def ledger(records):
            return json.dumps({"records": list(records.values())}).encode()
        objects = {("rev-parse", "--verify", "candidate^{commit}"): b"resolved\n", tracking: ledger(self.records),
                   ("show", f"{base}:docs/translation-tracking.json"): ledger(self.base_records)}
        requests = []

        def lookup(table, key):
            if key not in table:
                self.fail(f"unexpected object request: {key}")
            return table[key]

        def tree(revision, wanted=None):
            requests.append((revision, tuple(wanted)))
            blobs = lookup(trees, revision)
            return ({p: h(d) for p, d in blobs.items()},
                    {p: d for p, d in blobs.items() if any(p == w or p.startswith(w) for w in wanted)})

        def invoke(*flags):
            with redirect_stdout(io.StringIO()) as output:
                rc = self.check["main"](["--revision", "candidate", *flags])
            summary = json.loads(output.getvalue())
            self.assertEqual("resolved", summary["revision"])
            return rc, summary["verifiedLedger"], summary["errors"]

        with patch.dict(self.globals, tree=tree, git=lambda *args: lookup(objects, args), **self.declared):
            self.assertEqual((0, False, []), invoke())
            self.assertIn(("resolved", tuple(sorted([BOOK, GO, MAGAZINE]))), requests)
            self.assertIn((self.check["PRIOR_SOURCE"], (N5C,)), requests)
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "report.json"
                self.assertEqual((0, True, []), invoke("--ledger", "--output", str(output)))
                report = json.loads(output.read_text(encoding="utf8"))
            self.assertEqual(("resolved", True, ["unchanged", "author", "restore-next"]),
                             (report["revision"], report["verifiedLedger"],
                              [r["decision"] for r in report["records"].values()]))
            trees["resolved"] = {**current, BOOK: b"x"}
            self.assertEqual((1, False, [f"{BOOK}: change outside the W25 scope"]), invoke())
            revealing = "# 行く\n暑いし行かない。\n".encode()
            trees["resolved"] = {**current, GO: revealing}
            trees[base] = {**trees[base], GO: revealing}
            self.assertEqual((1, False, [f"{LISTING}: e2/1: kept word link card line 2 contains し行",
                                         f"{LISTING}: e2/1: kept word link card line 2 contains し行か"]), invoke())
            trees[base] = {**trees[base], GO: self.base[GO]}
            trees[self.check["PRIOR_SOURCE"]] = {N5C: b"{}"}
            trees["resolved"] = current
            self.assertEqual((1, False, [f"{N5C}: target source bytes differ from the Pilot B source"]), invoke())
            trees[self.check["PRIOR_SOURCE"]] = self.prior
            trees["resolved"] = {**current, self.E: js({})}
            self.assertIn(f"{self.E}: word omissions differ from the checker register", invoke()[2])
            trees["resolved"] = current
            records = deepcopy(self.records)
            records[BOOK]["reviewStatus"] = "pending"
            objects[tracking] = ledger(records)
            self.assertEqual((1, False, [f"{BOOK}: ledger record outside W25 changed"]), invoke("--ledger"))
            self.assertEqual((0, False, []), invoke())

    def test_script_entry_point_exits_with_audit_status(self):
        def git(command, **_):
            self.assertEqual("git", command[0])
            if command[1:3] == ["rev-parse", "--verify"]:
                return b"resolved\n"
            if command[1:4] == ["-c", "core.quotePath=false", "ls-tree"]:
                return b""
            self.fail(f"unexpected Git call: {command}")
        with patch("subprocess.check_output", git), redirect_stdout(io.StringIO()) as output, \
             patch("sys.argv", [str(SCRIPT), "--revision", "candidate"]), self.assertRaises(SystemExit) as raised:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        summary = json.loads(output.getvalue())
        self.assertEqual((1, "resolved"), (raised.exception.code, summary["revision"]))
        self.assertEqual([f"{LISTING}: missing W25 file", f"{N5C}: missing W25 file",
                          f"{ARTICLE}: missing accepted file", f"{PILOT_B}: missing accepted file"], summary["errors"])


if __name__ == "__main__":
    unittest.main()
