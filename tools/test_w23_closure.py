"""Tests for docs/translation-batches/w23-closure-check.py on small synthetic fixtures."""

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


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w23-closure-check.py"
ARTICLE = "articles/about-targets-and-perspectives.md"
CR = "grammar/compound-relations.json"
N5 = "grammar/n5-foundation-particles.json"
OTHER = "grammar/comparison-role-relations.json"
W21 = "docs/translation-batches/w21-grammar-scope.json"
NOUNS = "articles/japanese-nouns-and-basic-particles.md"
TRAVEL, TEACHER, BOOK = "words/旅行.md", "words/先生.md", "words/本.md"
TOPIC = "wa-ga-mo-topic-and-inclusion.md"
NOTE = "W23 fixed-order limitation: e1 feedback prints 旅行について before e3 asks for it."
EN_ARTICLE = "\r\n".join([
    "# Targets", "", "| 旅行 | travel |", "> Note: 旅行について.",
    f"See [particles](japanese-nouns-and-basic-particles.md#basics), [topics]({TOPIC}) and [travel](../words/旅行.md).",
    "External [site](https://example.com/a).", ""]).encode()
RU_ARTICLE = "\n".join([
    "# Цели", "", "| 旅行 | путешествие |", "> Заметка: 旅行について.",
    "См. [частицы](japanese-nouns-and-basic-particles.md); темы — позже; [путешествие](../words/旅行.md).",
    "Внешний [сайт](https://example.com/a).", ""]).encode()


def h(data):
    return sha256(data).hexdigest()


def js(value):
    return json.dumps(value, ensure_ascii=False).encode()


def span(start, end, text, reading, gloss, word=None):
    value = {"start": start, "end": end, "text": text, "reading": reading, "headword": text, "gloss": gloss}
    if word:
        value["word"] = word
    return value


def exercise(id_, group, prompt, answer, translation, explanation, rationale, spans):
    return {"id": id_, "group": group, "prompt": prompt, "answer": "o1", "acceptedAnswers": [answer],
            "translation": translation, "explanation": explanation,
            "options": [{"id": "o1", "text": answer, "label": answer, "rationale": rationale}],
            "vocabulary": {"promptSha256": h(prompt.encode()), "spans": spans}}


def relation_set(russian):
    t = (lambda en, ru: ru) if russian else (lambda en, ru: en)
    right = t("Right.", "Верно.")
    return {"id": "compound", "title": t("Compound particles", "Составные частицы"), "introductionGroups": [
        {"id": "g1", "title": t("Topics", "Тема"),
         "next": [{"groupId": "g2", "importance": 1, "reason": t("Then listeners.", "Затем адресат.")}]},
        {"id": "g2", "title": t("Listeners", "Адресат"), "next": []}],
        "constructions": [], "relationships": [], "exercises": [
            exercise("e1", "g1", "旅行____の本", "について", t("a book about travel", "Книга; тема — путешествие."),
                     t("Here 旅行について names the topic.",
                       "Перевод: «книга о путешествии». 旅行について называет тему."), right,
                     [span(0, 2, "旅行", "りょこう", t("travel", "путешествие"), "旅行"),
                      span(7, 8, "本", "ほん", t("book", "книга"), None if russian else "本")]),
            exercise("e2", "g2", "先生____話す", "に", t("talk to the teacher", "Обратиться к учителю."),
                     t("に marks 先生 as the listener, as with 家族.", "に отмечает 先生 как слушателя."), right,
                     [span(0, 2, "先生", "せんせい", t("teacher", "учитель"), "先生")]),
            exercise("e3", "g1", "旅行____の話", "について", t("a story about travel", "Рассказ; тема — путешествие."),
                     t("について names the topic again.", "について снова называет тему."), right,
                     [span(0, 2, "旅行", "りょこう", t("travel", "путешествие"), "旅行")])]}


def particle_set(russian):
    t = (lambda en, ru: ru) if russian else (lambda en, ru: en)
    return {"id": "n5", "title": t("Particles", "Частицы"),
            "introductionGroups": [{"id": "n1", "title": t("Goals", "Цель"), "next": []}],
            "constructions": [], "relationships": [], "exercises": [
                exercise("n-e1", "n1", "学校____行く", "に", t("go to school", "Идти в школу."),
                         t("に marks the goal.", "に отмечает цель."), t("Right.", "Верно."),
                         [span(0, 2, "学校", "がっこう", t("school", "школа"))])]}


class W23ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.check = runpy.run_path(str(SCRIPT))
        cls.globals = cls.check["audit"].__globals__

    def setUp(self):
        self.E = self.check["EVIDENCE"]
        other = {"id": "roles", "introductionGroups": [{"id": "r1", "title": "Roles", "next": [
            {"groupId": "g1", "importance": 1, "reason": "Back to topics."}]}], "exercises": []}
        other_text = json.dumps(other, indent=1)
        self.inbound_line = next(n for n, line in enumerate(other_text.split("\n"), 1) if '"groupId": "g1"' in line)
        self.source = {ARTICLE: EN_ARTICLE, CR: js(relation_set(False)), N5: js(particle_set(False)),
                       OTHER: other_text.encode()}
        self.base = {NOUNS: "# Существительные\n".encode(), TRAVEL: "# 旅行\nПоездка.\n".encode(),
                     TEACHER: "# 先生\nУчитель.\n".encode(), BOOK: "# 本\n旅行についての本を読む。\n".encode(),
                     W21: js({"deferrals": [{"item": N5, "reason": "later unit"}]})}
        self.current = {**self.base, ARTICLE: RU_ARTICLE, CR: js(relation_set(True)), N5: js(particle_set(True))}
        self.changed = {ARTICLE, CR, N5, "manifest.json", "docs/translation-tracking.json", self.E}
        self.scope = {
            "wordOmissions": {"entries": [{"exercise": "e1", "span": 1, "word": "本"}]},
            "japaneseAdaptations": {CR: {"exercises/1/explanation": ["家族"]}},
            "spanCorrections": [],
            "plannedAdaptations": {ARTICLE: ["W23: authored"], CR: ["W23: authored", NOTE], N5: ["W23: authored"]},
            "closesDeferrals": [{"item": N5}],
            "inboundNextDeferred": [{"sourcePath": OTHER, "sourceLine": self.inbound_line, "targetGroup": "g1",
                                     "inRussianTree": False}],
            "sets": {CR: {"exercises": 3, "constructions": 0, "relationships": 0, "introductionGroups": ["g1", "g2"],
                          "vocabularySpans": 4, "exercisesWithVocabulary": 3, "wordLinks": 3, "sourceWordLinks": 4},
                     N5: {"exercises": 1, "constructions": 0, "relationships": 0, "introductionGroups": ["n1"],
                          "vocabularySpans": 1, "exercisesWithVocabulary": 1, "wordLinks": 0, "sourceWordLinks": 0}},
            "nextDecisions": [{"path": CR, "ownerGroup": "g1", "targetGroup": "g2", "decision": "kept"}],
            "omittedOptionalLinks": {ARTICLE: [TOPIC]},
            "optionalNavigation": [{"sourceLine": 5, "destination": TOPIC, "russianLines": "5",
                                    "russianText": "темы — позже"}],
            "wordLinks": [{"sourceLine": 5, "sourceLabel": "travel", "russianLine": 5, "russianLabel": "путешествие",
                           "destination": "../words/旅行.md"}]}

        def record(p, **extra):
            src, ru = self.source[p], self.current[p]
            return {"path": p, "sourceCommit": self.check["SOURCE"], "sourceRawSha256": h(src),
                    "sourceSha256": h(src.replace(b"\r\n", b"\n")), "ruRawSha256": h(ru), "ruGitRawSha256": h(ru),
                    "ruSha256": h(ru), "reviewStatus": "accepted", "coverage": "complete",
                    "adaptations": ["W23: authored"], "reviewEvidence": [self.E], **extra}
        self.base_records = {BOOK: {"path": BOOK, "reviewStatus": "accepted"}}
        self.records = {BOOK: dict(self.base_records[BOOK]), ARTICLE: record(ARTICLE, omittedOptionalLinks=[TOPIC]),
                        CR: record(CR), N5: record(N5)}
        self.declared = {
            "SETS": {CR: 3, N5: 1}, "ARTICLE_OMITTED": [TOPIC],
            "JAPANESE_ADAPTATIONS": {CR: {"exercises/1/explanation": ["家族"]}},
            "WORD_OMISSIONS": {CR: {"e1": {1: "本"}}}, "DISCLOSURE": {CR: {"e1"}, N5: set()},
            "KEPT_SCAN_HITS": set(), "SPAN_CORRECTIONS": {}}

    def audit(self, current=None, *, base=None, source=None, paths=None, changed=None, scope=None, records=None,
              base_records=None, ledger=False, **declared):
        current = self.current if current is None else current
        with patch.dict(self.globals, {**self.declared, **declared}):
            return self.check["audit"](
                self.base if base is None else base, self.source if source is None else source, current,
                set(current) if paths is None else paths, self.changed if changed is None else changed,
                self.scope if scope is None else scope,
                (self.records if records is None else records) if ledger else None,
                (self.base_records if base_records is None else base_records) if ledger else None)

    def errors(self, *args, **kwargs):
        return self.audit(*args, **kwargs)["errors"]

    def set_current(self, mutate, path=CR):
        value = json.loads(self.current[path])
        mutate(value)
        return {**self.current, path: js(value)}

    def both(self, mutate, path=CR):
        """Apply one mutation to the target and Russian set, so only checks beyond the projection see it."""
        value = json.loads(self.source[path])
        mutate(value)
        return {"current": self.set_current(mutate, path), "source": {**self.source, path: js(value)}}

    def scoped(self, **changes):
        return {**self.scope, **changes}

    def text(self, old, new, path=ARTICLE):
        value = self.current[path].decode()
        self.assertIn(old, value)
        return {**self.current, path: value.replace(old, new, 1).encode()}

    def assertError(self, expected, errors):
        self.assertTrue(any(expected in e for e in errors), f"{expected!r} not in {errors}")

    def test_fixture_passes_with_and_without_ledger(self):
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual([], self.errors(ledger=True))
        rows = report["records"]
        self.assertEqual((3, 17, 4, 3, 1, 0, 1, 2, ["g1->g2"]), tuple(rows[CR][k] for k in (
            "exercises", "translatedStrings", "sourceWordLinks", "keptWordLinks", "omittedWordLinks",
            "adjudicatedScanHits", "movedTranslations", "crossItemHits", "keptNext")))
        self.assertEqual((1, 6, 0, 0, 0, []), tuple(rows[N5][k] for k in (
            "exercises", "translatedStrings", "keptWordLinks", "movedTranslations", "crossItemHits", "keptNext")))
        self.assertEqual((["../words/旅行.md", "japanese-nouns-and-basic-particles.md"], [TOPIC], 1),
                         tuple(rows[ARTICLE][k] for k in ("links", "omittedOptionalLinks", "deferredLinkOccurrences")))

    def test_changes_outside_scope_and_file_status(self):
        self.assertEqual([f"{BOOK}: change outside the W23 scope"], self.errors(changed=self.changed | {BOOK}))
        self.assertEqual(["docs/translation-batches/w22-review-001.md: change outside the W23 scope"],
                         self.errors(changed=self.changed | {"docs/translation-batches/w22-review-001.md"}))
        self.assertEqual([], self.errors(changed=self.changed | {
            "tools/test_w23_closure.py", "docs/translation-batches/w23-review-001.md",
            "docs/grammar-vocabulary-review.json", "docs/translation-progress.json"}))
        self.assertEqual([f"{N5}: missing W23 file"], self.errors({p: d for p, d in self.current.items() if p != N5}))
        self.assertEqual([f"{ARTICLE}: missing target file"],
                         self.errors(source={p: d for p, d in self.source.items() if p != ARTICLE}))
        self.assertEqual([f"{CR}: Russian file is not LF-only"],
                         self.errors({**self.current, CR: self.current[CR] + b"\r\n"}))
        self.assertEqual([f"{ARTICLE}: new status differs from the W23 scope"],
                         self.errors(base={**self.base, ARTICLE: b"old"}))

    def test_word_omission_register_matches_scope_and_target(self):
        entry = {"exercise": "e1", "span": 1, "word": "本"}
        self.assertEqual([f"{self.E}: duplicate word omission"],
                         self.errors(scope=self.scoped(wordOmissions={"entries": [entry, entry]})))
        self.assertEqual([f"{self.E}: word omissions differ from the checker register"],
                         self.errors(scope=self.scoped(wordOmissions={"entries": []})))
        wrong = {"exercise": "e2", "span": 0, "word": "本"}
        self.assertEqual([f"{CR}: e2/0: target span is not a 本 word link"], self.errors(
            scope=self.scoped(wordOmissions={"entries": [entry, wrong]}),
            WORD_OMISSIONS={CR: {"e1": {1: "本"}, "e2": {0: "本"}}}))
        restored = self.errors(self.set_current(lambda s: s["exercises"][0]["vocabulary"]["spans"][1].update(word="本")))
        self.assertError(f"{CR}: exercises/0/vocabulary/spans/1: keys differ", restored)
        self.assertError(f"{CR}: e1/1: kept word link card line 2 contains 旅行について", restored)
        self.assertError(f"{CR}: exercises/1/vocabulary/spans/0: keys differ",
                         self.errors(self.set_current(lambda s: s["exercises"][1]["vocabulary"]["spans"][0].pop("word"))))

    def test_span_corrections(self):
        fix = {N5: {"n-e1": {0: {"headword": ("学校", "学校する")}}}}
        entry = {"path": N5, "exercise": "n-e1", "span": 0, "field": "headword", "target": "学校",
                 "russian": "学校する"}
        corrected = self.set_current(lambda s: s["exercises"][0]["vocabulary"]["spans"][0].update(headword="学校する"),
                                     N5)
        self.assertEqual([], self.errors(corrected, scope=self.scoped(spanCorrections=[entry]),
                                         SPAN_CORRECTIONS=fix))
        self.assertError(f"{N5}: exercises/0/vocabulary/spans/0/headword", self.errors(corrected))
        self.assertEqual([f"{self.E}: span corrections differ from the checker register"],
                         self.errors(corrected, SPAN_CORRECTIONS=fix))
        self.assertEqual([f"{self.E}: span corrections differ from the checker register"], self.errors(
            corrected, scope=self.scoped(spanCorrections=[entry, entry]), SPAN_CORRECTIONS=fix))
        self.assertError(f"{N5}: exercises/0/vocabulary/spans/0/headword",
                         self.errors(scope=self.scoped(spanCorrections=[entry]), SPAN_CORRECTIONS=fix))
        second = {CR: {"e1": {1: {"gloss": ("book", "книжка")}}}}
        second_entry = {"path": CR, "exercise": "e1", "span": 1, "field": "gloss", "target": "book",
                        "russian": "книжка"}
        renamed = self.set_current(lambda s: s["exercises"][0]["vocabulary"]["spans"][1].update(gloss="книжка"), CR)
        self.assertEqual([], self.errors(renamed, scope=self.scoped(spanCorrections=[second_entry]),
                                         SPAN_CORRECTIONS=second))
        stale = {N5: {"n-e1": {0: {"headword": ("本", "学校する")}}}}
        self.assertError(f"{N5}: n-e1/0: target headword is not 本", self.errors(
            corrected, scope=self.scoped(spanCorrections=[{**entry, "target": "本"}]), SPAN_CORRECTIONS=stale))

    def test_japanese_adaptations(self):
        self.assertEqual([f"{self.E}: Japanese adaptations differ from the checker register"],
                         self.errors(scope=self.scoped(japaneseAdaptations={})))
        self.assertEqual([f"{CR}: exercises/2/explanation: Japanese dropped ['について']"],
                         self.errors(self.set_current(lambda s: s["exercises"][2].update(explanation="Снова тема."))))
        self.assertEqual([f"{CR}: registered Japanese adaptation unused or changed"], self.errors(self.set_current(
            lambda s: s["exercises"][1].update(explanation="に отмечает 先生 как слушателя, как и 家族."))))
        self.assertEqual([f"{CR}: exercises/1/explanation: Japanese dropped ['先生']",
                          f"{CR}: registered Japanese adaptation unused or changed"],
                         self.errors(self.set_current(lambda s: s["exercises"][1].update(explanation="に — слушатель."))))

    def test_planned_adaptations_and_w21_deferral(self):
        planned = self.scope["plannedAdaptations"]
        message = [f"{self.E}: planned adaptations are not W23 entries for the three paths"]
        self.assertEqual(message, self.errors(scope=self.scoped(plannedAdaptations={**planned, N5: ["W21: copied"]})))
        self.assertEqual(message, self.errors(scope=self.scoped(
            plannedAdaptations={p: v for p, v in planned.items() if p != ARTICLE})))
        self.assertEqual([f"{W21}: W21 deferral of the N5 set not found"],
                         self.errors({**self.current, W21: js({"deferrals": [{"item": OTHER}, {"item": N5}]})}))
        self.assertEqual([f"{self.E}: W23 does not record closing the W21 N5 deferral"],
                         self.errors(scope=self.scoped(closesDeferrals=[])))

    def test_inbound_next_deferrals(self):
        self.assertEqual([f"{self.E}: inbound next entries differ from the target: []"],
                         self.errors(source={p: d for p, d in self.source.items() if p != OTHER}))
        absent = [f"{self.E}: inbound next from {OTHER} is not a deferral to an absent set"]
        self.assertEqual(absent, self.errors({**self.current, OTHER: b"{}"}))
        entry = {**self.scope["inboundNextDeferred"][0], "inRussianTree": True}
        self.assertEqual(absent, self.errors(scope=self.scoped(inboundNextDeferred=[entry])))
        moved = {**self.scope["inboundNextDeferred"][0], "sourceLine": self.inbound_line + 1}
        self.assertError("inbound next entries differ from the target",
                         self.errors(scope=self.scoped(inboundNextDeferred=[moved])))
        other = json.loads(self.source[OTHER])
        other["alias"] = {"groupId": "g1"}
        self.assertError(f"('{OTHER}', 0, 'unparsed')",
                         self.errors(source={**self.source, OTHER: json.dumps(other, indent=1).encode()}))

    def test_projection_counts_and_next_availability(self):
        def first(mutate):
            return self.errors(self.set_current(mutate))
        self.assertEqual([f"{CR}: exercises/0/answer: non-learner value differs"],
                         first(lambda s: s["exercises"][0].update(answer="o2")))
        self.assertEqual([f"{CR}: exercises/2/explanation: learner text is not Russian"],
                         first(lambda s: s["exercises"][2].update(explanation="について names the topic.")))
        self.assertEqual([f"{CR}: exercises/2/explanation: learner text is not Russian"],
                         first(lambda s: s["exercises"][2].update(explanation="について names тему.")))
        self.assertEqual([f"{CR}: introductionGroups/0/next/0/importance: non-learner value differs"],
                         first(lambda s: s["introductionGroups"][0]["next"][0].update(importance=True)))
        self.assertEqual([f"{CR}: exercises/2: keys differ"], first(lambda s: s["exercises"][2].update(note="x")))
        self.assertEqual([f"{CR}: exercises/2/options: list differs"],
                         first(lambda s: s["exercises"][2]["options"].append(s["exercises"][2]["options"][0])))
        self.assertEqual([f"{CR}: exercise count is not 4"], self.errors(SETS={CR: 4, N5: 1}))
        unavailable = self.both(lambda s: s["introductionGroups"][0]["next"][0].update(groupId="g9"))
        decisions = [{**self.scope["nextDecisions"][0], "targetGroup": "g9"}]
        self.assertEqual([f"{CR}: g1: next g9 is not available"],
                         self.errors(unavailable["current"], source=unavailable["source"],
                                     scope=self.scoped(nextDecisions=decisions)))
        russian = self.both(lambda s: s["introductionGroups"][1]["next"].append(
            {"groupId": "x1", "importance": 1, "reason": "Затем связи."}))
        russian["source"][CR] = js({**json.loads(russian["source"][CR]), "introductionGroups": [
            {**g, "next": [{**n, "reason": "Then connections."} for n in g["next"]]}
            for g in json.loads(russian["source"][CR])["introductionGroups"]]})
        kept = self.scope["nextDecisions"] + [{"path": CR, "ownerGroup": "g2", "targetGroup": "x1",
                                               "decision": "kept"}]
        self.assertEqual([], self.errors(
            {**russian["current"], "grammar/basic-connections.json": js({"introductionGroups": [{"id": "x1"}]})},
            source=russian["source"], scope=self.scoped(nextDecisions=kept)))

    def test_prompt_blank_and_vocabulary_offsets(self):
        def twice(e):
            e["prompt"] += "____"
            e["vocabulary"]["promptSha256"] = h(e["prompt"].encode())
        blank = self.both(lambda s: twice(s["exercises"][2]))
        self.assertEqual([f"{CR}: e3: prompt has no single blank"],
                         self.errors(blank["current"], source=blank["source"]))
        stale = self.both(lambda s: s["exercises"][1]["vocabulary"].update(promptSha256="0" * 64))
        self.assertEqual([f"{CR}: e2: vocabulary promptSha256 differs from the prompt"],
                         self.errors(stale["current"], source=stale["source"]))
        for change in ({"start": 1}, {"end": 3}):
            offset = self.both(lambda s: s["exercises"][2]["vocabulary"]["spans"][0].update(change))
            self.assertEqual([f"{CR}: e3/0: span offsets do not select 旅行"],
                             self.errors(offset["current"], source=offset["source"]))

    def test_disclosure_register_and_moved_translation(self):
        def explain(index, text):
            return self.errors(self.set_current(lambda s: s["exercises"][index].update(explanation=text)))
        self.assertEqual([f"{CR}: moved translations differ from the register: ['e1']"],
                         explain(0, "旅行について называет тему."))
        self.assertEqual([f"{CR}: moved translations differ from the register: ['e3']"],
                         explain(2, "Перевод: «рассказ о путешествии». について снова называет тему."))
        self.assertEqual([f"{CR}: e1: explanation does not start with the moved translation"],
                         explain(0, "旅行について называет тему. Перевод: «книга о путешествии»."))
        self.assertEqual([f"{CR}: e1: solved translation still precedes the answer"], self.errors(
            self.set_current(lambda s: s["exercises"][0].update(translation="Это книга о путешествии."))))

    def test_cross_item_hits_need_a_fixed_order_limitation(self):
        added = self.set_current(lambda s: s["exercises"][1].update(
            explanation="に отмечает 先生 как слушателя; ср. についての."))
        self.assertEqual([f"{CR}: e2 feedback holds についての, a fragment of the later e3",
                          f"{self.E}: {CR}: no fixed-order limitation names e2 before e3"], self.errors(added))
        missing = [f"{self.E}: {CR}: no fixed-order limitation names e1 before e3"]

        def notes(*values, current=None):
            return self.errors(current, scope=self.scoped(plannedAdaptations={
                **self.scope["plannedAdaptations"], CR: ["W23: authored", *values]}))
        self.assertEqual(missing, notes())
        self.assertEqual([f"{CR}: e2 feedback holds についての, a fragment of the later e3"],
                         notes("W23 fixed-order limitation (range): e1 .. e3 share one worked topic.", current=added))
        self.assertEqual([f"{CR}: e2 feedback holds についての, a fragment of the later e3",
                          f"{self.E}: {CR}: no fixed-order limitation names e2 before e3"],
                         notes("W23 fixed-order limitation (range): e3 .. e1 share one worked topic.", current=added))
        self.assertEqual(missing, notes("W23 fixed-order limitation: e1 feedback precedes e3-extra."))
        self.assertEqual(missing, notes("W23: e1 feedback prints the fragment e3 asks for."))
        self.assertEqual(missing, notes("W23 fixed-order limitation: e1 alone.", "W23 fixed-order limitation: e3 alone."))
        rationale = self.set_current(lambda s: s["exercises"][1]["options"][0].update(rationale="Верно; ср. についての."))
        self.assertEqual([f"{CR}: e2 feedback holds についての, a fragment of the later e3",
                          f"{self.E}: {CR}: no fixed-order limitation names e2 before e3"], self.errors(rationale))

        def lead(s):
            e = s["exercises"][1]
            e["prompt"] = "旅行についての" + e["prompt"]
            e["vocabulary"]["promptSha256"] = h(e["prompt"].encode())
            for item in e["vocabulary"]["spans"]:
                item.update(start=item["start"] + 7, end=item["end"] + 7)
        prompt = self.both(lead)
        self.assertEqual([], self.errors(prompt["current"], source=prompt["source"]))

    def test_kept_word_link_card_scan(self):
        self.assertEqual([f"{CR}: e2/0: word card {TEACHER} missing"],
                         self.errors({p: d for p, d in self.current.items() if p != TEACHER}))
        revealing = {**self.current, TEACHER: "# 先生\n先生に聞く。\n".encode()}
        self.assertEqual([f"{CR}: e2/0: kept word link card line 2 contains 先生に",
                          f"{CR}: e2/0: kept word link card line 2 contains 生に"], self.errors(revealing))
        adjudicated = {("e2", 0, 2, "先生に"), ("e2", 0, 2, "生に")}
        report = self.audit(revealing, KEPT_SCAN_HITS=adjudicated)
        self.assertEqual(([], 2), (report["errors"], report["records"][CR]["adjudicatedScanHits"]))
        self.assertEqual([f"{CR}: registered scan hit no longer occurs"], self.errors(KEPT_SCAN_HITS=adjudicated))

    def test_set_counts_and_next_decisions(self):
        counts = deepcopy(self.scope["sets"])
        counts[CR]["exercises"] = 4
        self.assertError(f"{self.E}: {CR}: set counts differ", self.errors(scope=self.scoped(sets=counts)))
        self.assertEqual([f"{self.E}: {CR}: kept next decisions differ from the set"],
                         self.errors(scope=self.scoped(nextDecisions=[])))
        outside = {"path": OTHER, "ownerGroup": "r1", "targetGroup": "g1", "decision": "recorded"}
        self.assertEqual([f"{self.E}: next decision outside the W23 sets"], self.errors(scope=self.scoped(
            nextDecisions=self.scope["nextDecisions"] + [outside])))
        recorded = {"path": CR, "ownerGroup": "g2", "targetGroup": "x9", "decision": "recorded"}
        self.assertEqual([], self.errors(scope=self.scoped(nextDecisions=self.scope["nextDecisions"] + [recorded])))
        linked = self.both(lambda s: s["exercises"][0]["vocabulary"]["spans"][0].update(word="学校"), N5)
        errors = self.errors({**linked["current"], "words/学校.md": "# 学校\nШкола.\n".encode()},
                             source=linked["source"])
        self.assertError(f"{N5}: N5 set gained a word link", errors)

    def test_article_links_and_structure(self):
        def article(old, new, **kwargs):
            return self.errors(self.text(old, new), **kwargs)
        self.assertEqual([f"{ARTICLE}: broken link {TRAVEL}"], self.errors(paths=set(self.current) - {TRAVEL}))
        self.assertEqual([f"{ARTICLE}: anchor on link to {NOUNS}"],
                         article("particles.md)", "particles.md#basics)"))
        self.assertEqual([f"{ARTICLE}: link label is not Russian: particles"], article("[частицы]", "[particles]"))
        self.assertEqual([f"{ARTICLE}: link label is not Russian: 助詞 particles"],
                         article("[частицы]", "[助詞 particles]"))
        added = article("[путешествие](../words/旅行.md)", "[путешествие](../words/旅行.md), [книга](../words/本.md)")
        self.assertError(f"{ARTICLE}: links not in the target: ['{BOOK}']", added)
        self.assertEqual([f"{ARTICLE}: omitted links differ from the register: ['{TOPIC}']",
                          f"{self.E}: omittedOptionalLinks differ from the register"], self.errors(ARTICLE_OMITTED=[]))
        self.assertEqual([f"{self.E}: omittedOptionalLinks differ from the register"],
                         self.errors(scope=self.scoped(omittedOptionalLinks={})))
        self.assertEqual([f"{ARTICLE}: available target link omitted: articles/{TOPIC}"],
                         self.errors(paths=set(self.current) | {f"articles/{TOPIC}"}))
        self.assertError(f"{self.E}: optional navigation differs from the omitted target links: [(5, '{TOPIC}')]",
                         self.errors(scope=self.scoped(optionalNavigation=[])))
        navigation = [{**self.scope["optionalNavigation"][0], "russianLines": "4"}]
        self.assertEqual([f"{self.E}: deferred link text not at Russian lines 4"],
                         self.errors(scope=self.scoped(optionalNavigation=navigation)))
        spread = [{**self.scope["optionalNavigation"][0], "russianLines": "4-5"}]
        self.assertEqual([], self.errors(scope=self.scoped(optionalNavigation=spread)))
        kanji = "../kanji/旅.md"
        source = {**self.source, ARTICLE: EN_ARTICLE.replace(
            b"a).\r\n", f"a).\r\nKanji [旅]({kanji}).\r\n".encode())}
        current = self.text("a).\n", "a).\nКандзи 旅 — позже.\n")
        deferred = self.scope["optionalNavigation"] + [
            {"sourceLine": 7, "destination": kanji, "russianLines": "7", "russianText": "旅 — позже"}]
        self.assertEqual([], self.errors(current, source=source, ARTICLE_OMITTED=[kanji, TOPIC], scope=self.scoped(
            omittedOptionalLinks={ARTICLE: [kanji, TOPIC]}, optionalNavigation=deferred)))
        self.assertError(f"{self.E}: deferred link text not at Russian lines 5",
                         article("темы — позже", f"[темы — позже]({TOPIC})"))
        self.assertError(f"{self.E}: article word links differ from the record: [(5, 'поездка', '../words/旅行.md')]",
                         article("[путешествие]", "[поездка]"))
        words = [{**self.scope["wordLinks"][0], "sourceLabel": "trip"}]
        self.assertEqual([f"{self.E}: article word links differ from the target"],
                         self.errors(scope=self.scoped(wordLinks=words)))
        self.assertEqual([f"{ARTICLE}: Japanese dropped ['旅行について']"], article("Заметка: 旅行について.", "Заметка: тема."))
        self.assertEqual([f"{ARTICLE}: line count starting with '>' differs"], article("> Заметка", "Заметка"))

    def test_ledger_rules(self):
        def broken(path, **changes):
            records = deepcopy(self.records)
            records[path].update(changes)
            return self.errors(records=records, ledger=True)
        self.assertEqual([f"{CR}: ledger record missing"],
                         self.errors(records={p: r for p, r in self.records.items() if p != CR}, ledger=True))
        self.assertEqual([f"{N5}: base ledger already has the W23 path"],
                         self.errors(base_records={**self.base_records, N5: self.records[N5]}, ledger=True))
        for key in ("ruRawSha256", "ruGitRawSha256"):
            self.assertEqual([f"{ARTICLE}: ledger {key} differs"], broken(ARTICLE, **{key: "x"}))
        self.assertEqual([f"{ARTICLE}: ledger LF Russian hash differs"], broken(ARTICLE, ruSha256="x"))
        for change in ({"reviewStatus": "pending"}, {"coverage": "partial"}):
            self.assertEqual([f"{N5}: ledger record is not accepted and complete"], broken(N5, **change))
        self.assertEqual([f"{CR}: W23 evidence missing"], broken(CR, reviewEvidence=["w21"]))
        self.assertEqual([f"{CR}: ledger source commit differs"], broken(CR, sourceCommit="x"))
        self.assertEqual([f"{ARTICLE}: ledger raw source hash differs"],
                         broken(ARTICLE, sourceRawSha256=h(self.source[ARTICLE].replace(b"\r\n", b"\n"))))
        self.assertEqual([f"{ARTICLE}: ledger LF source hash differs"],
                         broken(ARTICLE, sourceSha256=h(self.source[ARTICLE])))
        self.assertEqual([f"{N5}: W23 adaptation missing"], broken(N5, adaptations=["W21: authored"]))
        omitted = "omittedOptionalLinks differ from the audited omissions"
        self.assertEqual([f"{ARTICLE}: {omitted}"], broken(ARTICLE, omittedOptionalLinks=[]))
        self.assertEqual([f"{CR}: {omitted}"], broken(CR, omittedOptionalLinks=[TOPIC]))
        self.assertEqual([f"{BOOK}: ledger record outside W23 changed"], broken(BOOK, reviewStatus="pending"))
        self.assertEqual([f"{TRAVEL}: ledger record outside W23 changed"],
                         self.errors(records={**self.records, TRAVEL: {"path": TRAVEL}}, ledger=True))
        self.assertEqual([f"{BOOK}: ledger record outside W23 changed"],
                         self.errors(records={p: r for p, r in self.records.items() if p != BOOK}, ledger=True))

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
        trees = {base: {**self.base, "manifest.json": b"[]"}, self.check["SOURCE"]: self.source, "resolved": current}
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
            self.assertIn(("resolved", (TEACHER, TRAVEL)), requests)
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "report.json"
                self.assertEqual((0, True, []), invoke("--ledger", "--output", str(output)))
                report = json.loads(output.read_text(encoding="utf8"))
            self.assertEqual(("resolved", True, ["author"] * 3),
                             (report["revision"], report["verifiedLedger"],
                              [r["decision"] for r in report["records"].values()]))
            trees["resolved"] = {**current, BOOK: b"x"}
            self.assertEqual((1, False, [f"{BOOK}: change outside the W23 scope"]), invoke())
            revealing = "# 先生\n先生に聞く。\n".encode()
            trees["resolved"] = {**current, TEACHER: revealing}
            trees[base] = {**trees[base], TEACHER: revealing}
            self.assertEqual((1, False, [f"{CR}: e2/0: kept word link card line 2 contains 先生に",
                                         f"{CR}: e2/0: kept word link card line 2 contains 生に"]), invoke())
            trees[base] = {**trees[base], TEACHER: self.base[TEACHER]}
            trees["resolved"] = {**current, self.E: js({})}
            self.assertIn(f"{self.E}: word omissions differ from the checker register", invoke()[2])
            trees["resolved"] = current
            records = deepcopy(self.records)
            records[BOOK]["reviewStatus"] = "pending"
            objects[tracking] = ledger(records)
            self.assertEqual((1, False, [f"{BOOK}: ledger record outside W23 changed"]), invoke("--ledger"))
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
        self.assertEqual([f"{p}: missing W23 file" for p in (ARTICLE, CR, N5)], summary["errors"])


if __name__ == "__main__":
    unittest.main()
