"""Tests for docs/translation-batches/w27-closure-check.py on small synthetic fixtures."""

from contextlib import redirect_stdout
from copy import deepcopy
from hashlib import sha1, sha256
import io
import json
import re
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w27-closure-check.py"
ARTICLE = "articles/comparison-and-role-relations.md"
SET = "grammar/comparison-role-relations.json"
NOUNS = "articles/japanese-nouns-and-basic-particles.md"
TARGETS = "articles/about-targets-and-perspectives.md"
OTHER = "grammar/other.json"
EVIDENCE = "docs/translation-batches/w27-grammar-scope.json"
W21 = "docs/translation-batches/w21-grammar-scope.json"
W23 = "docs/translation-batches/w23-grammar-scope.json"
CURRICULUM = "curriculum/grammar.json"
DEST = "comparison-and-role-relations.md"
LABEL = "Сравнение, роли и отношения частиц"
CYRILLIC = re.compile(r"[А-Яа-яЁё]")
RATIONALE = "exercises/1/options/0/rationale"
EXPLANATION = "exercises/2/explanation"
SET_NOTE = "W27 fixed-order limitation: x-a1 and x-a2 share one context."
ARTICLE_NOTE = "W27 fixed-order limitation: the article prints the solved sentence of -a1."
LABELS = {"kurabete": "に比べて", "onaji": "と同じくらい", "toshite": "として", "kawatte": "に代わって"}
CUES = {"r1": ("Insert one: に比べて or と同じくらい.", "Вставьте одну конструкцию: に比べて или と同じくらい."),
        "r2": ("Insert one: として or に代わって.", "Вставьте одну конструкцию: として или に代わって.")}
EN_ARTICLE = "\r\n".join([
    "# Comparison", "", "## 1. Degree", "",
    "今日は昨日に比べて暖かい。 See [nouns](japanese-nouns-and-basic-particles.md), [absent](absent.md) and "
    "[site](https://example.com/a).",
    "", "## 2. Roles", "", "| a | b |", "> note として", ""]).encode()
RU_ARTICLE = "\n".join([
    "# Сравнение", "", "## 1. Степень", "",
    "今日は昨日に比べて暖かい。 См. [Существительные](japanese-nouns-and-basic-particles.md), отсутствующая "
    "статья и [сайт](https://example.com/a).",
    "", "## 2. Роли", "", "| а | かえる |", "> заметка として", ""]).encode()
EN_NOUNS = "# Nouns\r\nSee [comparison](comparison-and-role-relations.md#1-degree).\r\n".encode()
RU_NOUNS = f"# Существительные\nСм. {LABEL}.\n".encode()
EN_TARGETS = "# Targets\r\n\r\nUse [comparison](comparison-and-role-relations.md#2-roles).\r\n".encode()
RU_TARGETS = f"# Цели\n\nВведение.\nИспользуйте {LABEL}.\n".encode()


def h(data):
    return sha256(data).hexdigest()


def blob(data):
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


def js(value):
    return json.dumps(value, ensure_ascii=False).encode()


def text(value, indent=2):
    return (json.dumps(value, ensure_ascii=False, indent=indent) + "\n").encode()


def crlf(value):
    return text(value, 1).replace(b"\n", b"\r\n")


def restore(data):
    return data.replace(f"{LABEL}.".encode(), f"[{LABEL}]({DEST}).".encode())


def span(prompt, surface, reading, gloss):
    start = prompt.index(surface)
    return {"start": start, "end": start + len(surface), "text": surface, "reading": reading, "headword": surface,
            "gloss": gloss}


def exercise(t, ident, target, relationship, prompt, accepted, evidence, explanation, rationales, spans):
    labels = ("kurabete", "onaji") if relationship == "r1" else ("toshite", "kawatte")
    return {"id": ident, "jlpt": 3, "target": target, "relationship": relationship, "prompt": prompt,
            "translation": t(*CUES[relationship]), "evidence": t(*evidence), "explanation": t(*explanation),
            "answer": target, "acceptedAnswers": accepted,
            "options": [{"id": k, "label": LABELS[k], "rationale": t(*r)} for k, r in zip(labels, rationales)],
            "vocabulary": {"schemaVersion": 1, "promptSha256": h(prompt.encode()),
                           "spans": [span(prompt, s, r, t(*g)) for s, r, g in spans]}}


def build_set(russian):
    t = (lambda en, ru: ru) if russian else (lambda en, ru: en)
    a1, a2 = "昨日は寒かった。\n今日は昨日____暖かい。", "昨日は寒かった。\n今日も昨日____寒い。"
    b1, b2 = "田中さんが部長____話した。", "病気の部長____田中さんが話した。"
    exercises = [
        exercise(t, "x-a1", "kurabete", "r1", a1, ["に比べて", "と比べて"],
                 ("The context says yesterday was cold.", "В контексте вчера было холодно."),
                 ("Translation: Today is warmer than yesterday. に比べて names a difference.",
                  "Перевод: «Сегодня теплее, чем вчера». に比べて называет различие."),
                 [("Right: に比べて names a difference.", "Подходит: に比べて называет различие."),
                  ("Wrong: と同じくらい would say equal.", "Не подходит: と同じくらい означало бы равную степень.")],
                 [("昨日", "きのう", ("yesterday", "вчера")), ("今日", "きょう", ("today", "сегодня"))]),
        exercise(t, "x-a2", "onaji", "r1", a2, ["と同じくらい", "と同じぐらい"],
                 ("Both days are cold.", "Оба дня холодные."),
                 ("Translation: Today is as cold as yesterday. と同じくらい names equal degree.",
                  "Перевод: «Сегодня так же холодно, как вчера». と同じくらい называет равную степень."),
                 [("Wrong: に比べて暖かい fits a difference, not this.", "Не подходит: に比べて назвало бы различие."),
                  ("Right: と同じくらい says equal.", "Подходит: と同じくらい говорит о равной степени.")],
                 [("寒い", "さむい", ("cold", "холодный"))]),
        exercise(t, "x-b1", "toshite", "r2", b1, ["として"],
                 ("Tanaka is the head.", "Танака — руководитель."),
                 ("Translation: Tanaka spoke as the head. として marks a role.",
                  "Перевод: «Танака выступил как руководитель». として обозначает роль; いただきます ни при чём."),
                 [("Right: として marks a role.", "Подходит: として обозначает роль."),
                  ("Wrong: に代わって marks a substitute.", "Не подходит: に代わって обозначает замену.")],
                 [("部長", "ぶちょう", ("head", "руководитель"))]),
        exercise(t, "x-b2", "kawatte", "r2", b2, ["に代わって", "にかわって"],
                 ("The head is ill.", "Руководитель болен."),
                 ("Translation: Tanaka spoke instead of the ill head. に代わって marks a substitute.",
                  "Перевод: «Танака выступил вместо больного руководителя». に代わって обозначает замену."),
                 [("Wrong: として marks a role.", "Не подходит: として обозначает роль."),
                  ("Right: に代わって marks a substitute.", "Подходит: に代わって обозначает замену.")],
                 [("病気", "びょうき", ("illness", "болезнь")), ("話した", "はなした", ("spoke", "сказал"))]),
    ]
    dropped = [] if russian else [{"groupId": "gone", "importance": "related", "reason": "Later unit"}]
    return {
        "schemaVersion": 1, "id": "x", "title": t("Comparison", "Сравнение"), "article": ARTICLE,
        "constructions": [{"id": k, "label": t(f"Noun + {v}", f"Существительное + {v}")} for k, v in LABELS.items()],
        "relationships": [
            {"id": "r1", "label": t("Difference or equal", "Различие или равенство"), "constructions": ["kurabete", "onaji"]},
            {"id": "r2", "label": t("Role or substitute", "Роль или замена"), "constructions": ["toshite", "kawatte"]}],
        "exercises": exercises,
        "introductionGroups": [
            {"id": "x-g1", "label": t("Degree: に比べて", "Степень: に比べて"),
             "facets": [{"id": "f1", "label": t("Noun + に比べて", "Существительное + に比べて")}],
             "members": [{"exerciseId": "x-a1", "facetId": "f1", "exampleKey": "cold"},
                         {"exerciseId": "x-a2", "facetId": "f1", "exampleKey": "cold"}],
             "next": [{"groupId": "x-g2", "importance": "core", "reason": t("Then roles", "Затем роли")}, *dropped,
                      {"groupId": "other-g", "importance": "related", "reason": t("Related", "Связано")}],
             "requires": []},
            {"id": "x-g2", "label": t("Roles: として", "Роли: として"),
             "facets": [{"id": "f2", "label": t("Noun + として", "Существительное + として")}],
             "members": [{"exerciseId": "x-b1", "facetId": "f2", "exampleKey": "head"},
                         {"exerciseId": "x-b2", "facetId": "f2", "exampleKey": "head"}],
             "next": [{"groupId": "x-g1", "importance": "core", "reason": t("Back", "Назад")}],
             "requires": ["x-g1"]}]}


def other_set(russian):
    return {"id": "other", "introductionGroups": [{"id": "other-g", "label": "Другое" if russian else "Other",
                                                   "next": [{"groupId": "x-g1", "reason": "See"}]}]}


def line_of(data, needle):
    found = [n for n, line in enumerate(data.decode().split("\n"), 1) if needle in line]
    assert len(found) == 1, (needle, found)
    return found[0]


def ledger_record(path, source, ru, source_commit, **extra):
    return {"path": path, "sourceCommit": source_commit, "sourceRawSha256": h(source),
            "sourceSha256": h(source.replace(b"\r\n", b"\n")), "ruRawSha256": h(ru), "ruGitRawSha256": h(ru),
            "ruSha256": h(ru.replace(b"\r\n", b"\n")), "reviewStatus": "accepted", "coverage": "complete", **extra}


def restoration(path, source_line, line, fragment, ru_slug):
    return {"operation": "restored", "path": path, "sourceLine": source_line, "russianLine": line, "label": LABEL,
            "destination": DEST, "sourceFragment": fragment, "fragmentDecision": "dropped",
            "russianSlugThatWouldExist": ru_slug}


class W27ClosureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.check = runpy.run_path(str(SCRIPT))
        cls.globals = cls.check["audit"].__globals__

    def setUp(self):
        source_commit = self.check["SOURCE"]
        en_set = text(build_set(False))
        other_en = text(other_set(False))
        self.dropped_line = line_of(en_set, '"groupId": "gone"')
        self.inbound_line = line_of(other_en, '"groupId": "x-g1"')
        self.source = {ARTICLE: EN_ARTICLE, SET: en_set, NOUNS: EN_NOUNS, TARGETS: EN_TARGETS, OTHER: other_en}
        self.base = {NOUNS: RU_NOUNS, TARGETS: RU_TARGETS, OTHER: text(other_set(True)), "words/本.md": "# 本\n".encode(),
                     W21: text({"inboundNextDeferred": [{"sourcePath": SET, "sourceLine": 7, "targetGroup": "x-g9"}]}),
                     W23: text({"inboundNextDeferred": []})}
        self.current = {**self.base, ARTICLE: RU_ARTICLE, SET: text(build_set(True)), NOUNS: restore(RU_NOUNS),
                        TARGETS: restore(RU_TARGETS)}
        self.changed = {ARTICLE, SET, NOUNS, TARGETS, EVIDENCE, "manifest.json", "docs/translation-tracking.json"}
        edges = [("x-g1", "x-g2"), ("x-g1", "gone"), ("x-g1", "other-g"), ("x-g2", "x-g1")]
        self.scope = {
            "japaneseAdaptations": {"note": "reviewed", ARTICLE: {"l9": "adds かえる"},
                                    SET: {RATIONALE: "drops に比べて暖かい, keeps に比べて",
                                          EXPLANATION: "adds いただきます"}},
            "plannedAdaptations": {ARTICLE: ["W27: authored", ARTICLE_NOTE], SET: ["W27: authored", SET_NOTE],
                                   NOUNS: ["W27: restored link"], TARGETS: ["W27: restored link"]},
            "closesDeferrals": [{"deferredBy": f"{W21} inboundNextDeferred[0]", "closedBy": "W27"}],
            "inboundNextDeferred": [{"sourcePath": OTHER, "sourceLine": self.inbound_line, "targetGroup": "x-g1"}],
            "sets": {SET: {"exercises": 4, "constructions": 4, "relationships": 2,
                           "introductionGroups": ["x-g1", "x-g2"], "vocabularySpans": 6,
                           "exercisesWithVocabulary": 4, "wordLinks": 0, "sourceWordLinks": 0}},
            "wordOmissions": {"entries": [], "auditedSpans": 6}, "spanCorrections": [],
            "nextDecisions": [{"path": SET, "ownerGroup": o, "targetGroup": t,
                               "sourceLine": line_of(en_set, f'"groupId": "{t}"'),
                               "decision": "dropped-deferred-restoration" if t == "gone" else "kept"}
                              for o, t in edges],
            "omittedOptionalLinks": {ARTICLE: ["absent.md"]},
            "optionalNavigation": [
                {"path": ARTICLE, "sourceLine": 5, "destination": "absent.md", "operation": "deferred-plain-text",
                 "russianLines": "5", "russianText": "отсутствующая статья"},
                {"path": ARTICLE, "sourceLine": 5, "destination": "japanese-nouns-and-basic-particles.md",
                 "operation": "kept-link", "russianLines": "5", "russianText": "Существительные"},
                {"path": NOUNS, "sourceLine": 2, "russianLines": "2", "operation": "restored-link-without-anchor",
                 "destination": DEST},
                {"path": TARGETS, "sourceLine": 3, "russianLines": "4", "operation": "restored-link-without-anchor",
                 "destination": DEST}],
            "wordLinks": [],
            "inboundRestorations": [restoration(NOUNS, 2, 2, "1-degree", "1-степень"),
                                    restoration(TARGETS, 3, 4, "2-roles", "2-роли")],
            "anchorDecision": {"decision": "no-anchor", "sourceFragments": ["1-degree", "2-roles"]},
            "priorRussian": {p: {"gitBlob": blob(self.base[p]), "rawSha256": h(self.base[p])} for p in (NOUNS, TARGETS)}}
        old = {p: ledger_record(p, self.source[p], self.base[p], source_commit, adaptations=["W21: authored"],
                                reviewEvidence=["docs/old.json"], omittedOptionalLinks=[DEST, "other.md"])
               for p in (NOUNS, TARGETS)}
        self.base_records = {**old, "words/本.md": {"path": "words/本.md", "reviewStatus": "accepted"}}
        self.records = {
            "words/本.md": dict(self.base_records["words/本.md"]),
            ARTICLE: ledger_record(ARTICLE, EN_ARTICLE, RU_ARTICLE, source_commit, adaptations=["W27: authored"],
                                   reviewEvidence=[EVIDENCE], omittedOptionalLinks=["absent.md"]),
            SET: ledger_record(SET, en_set, self.current[SET], source_commit, adaptations=["W27: authored"],
                               reviewEvidence=[EVIDENCE], omittedOptionalLinks=[]),
            **{p: {**old[p], **ledger_record(p, self.source[p], self.current[p], source_commit),
                   "adaptations": old[p]["adaptations"] + ["W27: restored link"],
                   "reviewEvidence": old[p]["reviewEvidence"] + [EVIDENCE], "omittedOptionalLinks": ["other.md"]}
               for p in (NOUNS, TARGETS)}}
        self.declared = {
            "SETS": {SET: 4}, "PREFIX": "x-", "RELATIONSHIPS": {"r1": 2, "r2": 2}, "SHARED": [("x-a1", "x-a2")],
            "SPAN_CORRECTIONS": [], "DROPS": {SET: {RATIONALE: ["に比べて暖かい"]}},
            "ADDITIONS": {SET: {RATIONALE: ["に比べて"], EXPLANATION: ["いただきます"]}},
            "ARTICLE_ADDITIONS": {9: "かえる"}, "ARTICLE_OMITTED": ["absent.md"],
            "RESTORED": {NOUNS: (2, 2, "1-degree", "1-степень"), TARGETS: (3, 4, "2-roles", "2-роли")},
            "DROPPED_NEXT": ("x-g1", "gone", self.dropped_line),
            "CLOSES": {(W21, "inboundNextDeferred", 0): {"sourcePath": SET, "sourceLine": 7, "targetGroup": "x-g9"}}}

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

    def set_current(self, mutate, path=SET):
        value = json.loads(self.current[path])
        mutate(value)
        return {**self.current, path: text(value)}

    def both(self, mutate, path=SET):
        """Apply one mutation to the target and Russian set, so only checks beyond the projection see it."""
        value = json.loads(self.source[path])
        mutate(value)
        return {"current": self.set_current(mutate, path), "source": {**self.source, path: text(value)}}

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
        self.assertEqual((4, 4, 0, 0, 0, 1, ["x-g1->other-g", "x-g1->x-g2", "x-g2->x-g1"], ["x-g1->gone"]),
                         tuple(rows[SET][k] for k in ("exercises", "movedTranslations", "crossItemHits", "promptHits",
                                                     "keptWordLinks", "sharedContextPairs", "keptNext",
                                                     "droppedNext")))
        self.assertEqual((["japanese-nouns-and-basic-particles.md"], ["absent.md"], 1, 1),
                         tuple(rows[ARTICLE][k] for k in ("links", "omittedOptionalLinks", "deferredLinkOccurrences",
                                                         "solvedSentences")))
        for p, line in ((NOUNS, 2), (TARGETS, 4)):
            self.assertEqual(("restore-link", line, "dropped", h(self.base[p]), h(self.current[p])),
                             tuple(rows[p][k] for k in ("decision", "restoredLine", "fragment", "baseRuRaw", "ruRaw")))

    def with_scope(self, mutate):
        scope = deepcopy(self.scope)
        mutate(scope)
        return scope

    def ledger_errors(self, records=None, base_records=None):
        return self.errors(ledger=True, records=records, base_records=base_records)

    def with_record(self, path, **changes):
        records = deepcopy(self.records)
        records[path].update(changes)
        return records

    def test_early_checks_return_before_content(self):
        support = {"docs/translation-batches/w27-x.json", "tools/test_w27_closure.py", "docs/translation-progress.json",
                   "docs/grammar-vocabulary-review.json"}
        self.assertEqual([], self.errors(changed=self.changed | support))
        self.assertEqual(["words/本.md: change outside the W27 scope"], self.errors(changed=self.changed | {"words/本.md"}))
        self.assertEqual(["docs/translation-batches/w26-x.json: change outside the W27 scope"],
                         self.errors(changed=self.changed | {"docs/translation-batches/w26-x.json"}))
        missing = {k: v for k, v in self.current.items() if k != ARTICLE}
        self.assertEqual([f"{ARTICLE}: missing W27 file"], self.errors(missing))
        self.assertEqual([f"{SET}: missing target file"],
                         self.errors(source={k: v for k, v in self.source.items() if k != SET}))
        self.assertEqual([f"{NOUNS}: Russian file is not LF-only"],
                         self.errors({**self.current, NOUNS: self.current[NOUNS].replace(b"\n", b"\r\n")}))
        self.assertEqual([f"{ARTICLE}: new status differs from the W27 scope"],
                         self.errors(base={**self.base, ARTICLE: RU_ARTICLE}))
        self.assertEqual([f"{NOUNS}: new status differs from the W27 scope"],
                         self.errors(base={k: v for k, v in self.base.items() if k != NOUNS}))

    def test_curriculum_file_is_rejected(self):
        self.assertEqual([f"{CURRICULUM}: curriculum file present"], self.errors(paths=set(self.current) | {CURRICULUM}))

    def test_scope_adaptations_match_the_register(self):
        def ja(mutate):
            return self.errors(scope=self.with_scope(lambda s: mutate(s["japaneseAdaptations"])))
        self.assertEqual([f"{EVIDENCE}: Japanese adaptations name other paths"], ja(lambda j: j.update({NOUNS: {}})))
        self.assertEqual([f"{EVIDENCE}: Japanese adaptations differ from the checker register"],
                         ja(lambda j: j[SET].pop(EXPLANATION)))
        self.assertEqual([f"{EVIDENCE}: {RATIONALE}: adaptation note does not name ['に比べて暖かい', 'に比べて']"],
                         ja(lambda j: j[SET].update({RATIONALE: "drops に比べて"})))
        self.assertEqual([f"{EVIDENCE}: article Japanese adaptations differ from the checker register"],
                         ja(lambda j: j.update({ARTICLE: {"l8": "adds かえる"}})))
        message = [f"{EVIDENCE}: planned adaptations are not W27 entries for the four paths"]
        self.assertEqual(message, self.errors(scope=self.with_scope(lambda s: s["plannedAdaptations"].pop(NOUNS))))
        self.assertEqual(message, self.errors(scope=self.with_scope(
            lambda s: s["plannedAdaptations"].update({TARGETS: ["W21: restored link"]}))))

    def test_closed_deferrals_match_the_signed_records(self):
        closes = self.scope["closesDeferrals"]
        count = f"{EVIDENCE}: closed deferrals differ from the register"
        named = f"{EVIDENCE}: no closed deferral names {W21} inboundNextDeferred[0]"
        self.assertEqual([count, named], self.errors(scope=self.scoped(closesDeferrals=[])))
        self.assertEqual([count, named], self.errors(scope=self.scoped(closesDeferrals=closes * 2)))
        self.assertEqual([named], self.errors(scope=self.scoped(
            closesDeferrals=[{"deferredBy": f"{W21} inboundNextDeferred[1]", "closedBy": "W27"}])))
        entry = f"{W21}: inboundNextDeferred[0] is not the closed deferral"
        moved = text({"inboundNextDeferred": [{"sourcePath": SET, "sourceLine": 8, "targetGroup": "x-g9"}]})
        self.assertEqual([entry], self.errors({**self.current, W21: moved}))
        self.assertEqual([entry], self.errors({**self.current, W21: text({"inboundNextDeferred": []})}))
        self.assertEqual([entry], self.errors({k: v for k, v in self.current.items() if k != W21}))

    def test_inbound_next_entries_match_the_target(self):
        found = [(OTHER, self.inbound_line, "x-g1")]
        self.assertEqual([f"{EVIDENCE}: inbound next entries differ from the target: {found}"],
                         self.errors(scope=self.scoped(inboundNextDeferred=[])))
        moved = [{"sourcePath": OTHER, "sourceLine": self.inbound_line + 1, "targetGroup": "x-g1"}]
        self.assertEqual([f"{EVIDENCE}: inbound next entries differ from the target: {found}"],
                         self.errors(scope=self.scoped(inboundNextDeferred=moved)))
        other = other_set(False)
        other["introductionGroups"][0]["see"] = {"groupId": "x-g1"}
        self.assertEqual([f"{EVIDENCE}: inbound next entries differ from the target: [('{OTHER}', 0, 'unparsed')]"],
                         self.errors(source={**self.source, OTHER: text(other)}))

    def test_set_projection_walk(self):
        def ex(i, key, value):
            return self.set_current(lambda v: v["exercises"][i].update({key: value}))
        self.assertEqual([f"{SET}: exercises/0: keys differ"], self.errors(ex(0, "extra", 1)))
        self.assertEqual([f"{SET}: exercises/0/acceptedAnswers: list differs"], self.errors(ex(0, "acceptedAnswers", ["に比べて"])))
        latin = f"{SET}: learner text holds Latin letters"
        not_russian = f"{SET}: exercises/2/evidence: learner text is not Russian"
        self.assertEqual([not_russian, latin], self.errors(ex(2, "evidence", "Tanaka — руководитель.")))
        self.assertEqual([not_russian], self.errors(ex(2, "evidence", "123")))
        self.assertEqual([not_russian], self.errors(ex(2, "evidence", ["Танака — руководитель."])))
        explanation = json.loads(self.current[SET])["exercises"][3]["explanation"]
        unused = f"{SET}: registered Japanese adaptation unused or changed"
        self.assertEqual([f"{SET}: exercises/3/explanation: Japanese dropped ['に代わって']", unused],
                         self.errors(ex(3, "explanation", explanation.replace("に代わって", "это"))))
        self.assertEqual([f"{SET}: exercises/3/explanation: Japanese added ['です']", unused],
                         self.errors(ex(3, "explanation", explanation + " Ср. です.")))
        self.assertEqual([f"{SET}: exercises/0/jlpt: non-learner value differs"], self.errors(ex(0, "jlpt", 3.0)))
        self.assertEqual([f"{SET}: exercises/0/answer: non-learner value differs"], self.errors(ex(0, "answer", "onaji")))
        label = self.set_current(lambda v: v["exercises"][0]["options"][0].update(label="にくらべて"))
        self.assertError(f"{SET}: exercises/0/options/0/label: non-learner value differs", self.errors(label))
        reordered = self.set_current(lambda v: v["exercises"].__setitem__(0, dict(reversed(v["exercises"][0].items()))))
        self.assertError(f"{SET}: exercises/0: keys differ", self.errors(reordered))

    def test_next_entries(self):
        owner, target, line = self.declared["DROPPED_NEXT"]
        self.assertEqual([f"{SET}: target next x-g1->gone is not at line {line + 1}"],
                         self.errors(DROPPED_NEXT=(owner, target, line + 1)))
        self.assertError(f"{SET}: x-g2: target next to gone not found once", self.errors(DROPPED_NEXT=("x-g2", target, line)))
        en = json.loads(self.source[SET])
        en["introductionGroups"][0]["next"].insert(1, {"groupId": "gone", "importance": "related", "reason": "Again"})
        self.assertError(f"{SET}: x-g1: target next to gone not found once",
                         self.errors(source={**self.source, SET: text(en)}))
        gone = text({"id": "other", "introductionGroups": [*other_set(True)["introductionGroups"], {"id": "gone"}]})
        self.assertEqual([f"{SET}: dropped next target gone is available"], self.errors({**self.current, OTHER: gone}))
        self.assertEqual([f"{SET}: x-g1: next other-g is not available"],
                         self.errors({**self.current, OTHER: text({"id": "other", "introductionGroups": []})}))
        self.assertEqual([f"{SET}: exercise count is not 5"], self.errors(SETS={SET: 5}))
        additions = deepcopy(self.declared["ADDITIONS"])
        additions[SET]["exercises/0/id"] = ["ア"]
        scope = self.with_scope(lambda s: s["japaneseAdaptations"][SET].update({"exercises/0/id": "adds ア"}))
        self.assertEqual([f"{SET}: registered Japanese adaptation unused or changed"],
                         self.errors(scope=scope, ADDITIONS=additions))

    def test_vocabulary_word_links_and_latin_learner_text(self):
        def word(v):
            v["exercises"][0]["vocabulary"]["spans"][0]["word"] = "昨日"
        en = json.loads(self.source[SET])
        word(en)
        present = f"{SET}: vocabulary word link present"
        self.assertError(present, self.errors(source={**self.source, SET: text(en)}))
        self.assertError(present, self.errors(self.set_current(word)))
        self.assertEqual([f"{SET}: learner text holds Latin letters"],
                         self.errors(**self.both(lambda v: v["introductionGroups"][1]["next"][0].update(reason=["Back"]))))

    def test_exercise_prompts_and_spans(self):
        def prompt(value):
            def mutate(v):
                e = v["exercises"][2]
                e["prompt"] = value
                e["vocabulary"]["promptSha256"] = h(value.encode())
            return self.both(mutate)
        self.assertEqual([f"{SET}: x-b1: prompt has no single blank"], self.errors(**prompt("田中さんが部長____話した。____")))
        self.assertEqual([f"{SET}: x-b1: prompt has no single blank"], self.errors(**prompt("田中さんが部長と話した。")))
        self.assertEqual([f"{SET}: x-a1: vocabulary promptSha256 differs from the prompt"],
                         self.errors(**self.both(lambda v: v["exercises"][0]["vocabulary"].update(promptSha256=h(b"x")))))
        self.assertEqual([f"{SET}: x-a1/0: span offsets do not select 昨日"],
                         self.errors(**self.both(lambda v: v["exercises"][0]["vocabulary"]["spans"][0].update(start=1))))
        end = json.loads(self.current[SET])["exercises"][0]["vocabulary"]["spans"][0]["end"]
        self.assertEqual([f"{SET}: x-a1/0: span offsets do not select 昨日"],
                         self.errors(**self.both(lambda v: v["exercises"][0]["vocabulary"]["spans"][0].update(end=end + 1))))
        self.assertError(f"{EVIDENCE}: {SET}: set counts differ",
                         self.errors(**self.both(lambda v: v["exercises"][0].pop("vocabulary"))))

    def test_cue_register(self):
        self.assertEqual([f"{SET}: relationships differ from the cue register"],
                         self.errors(RELATIONSHIPS={"r1": 2, "r2": 3}))
        self.assertEqual([f"{SET}: r1: cue is not shared"], self.errors(self.set_current(
            lambda v: v["exercises"][1].update(translation="Вставьте: に比べて или と同じくらい."))))
        self.assertEqual([f"{SET}: r1: cue serves one key only"],
                         self.errors(**self.both(lambda v: v["exercises"][1].update(target="kurabete"))))

        def narrow(v):
            for e in v["exercises"][:2]:
                e["translation"] = "Вставьте: に比べて." if CYRILLIC.search(e["evidence"]) else "Insert: に比べて."
        self.assertEqual([f"{SET}: x-a1: cue does not name option と同じくらい", f"{SET}: x-a2: cue does not name option と同じくらい"],
                         self.errors(**self.both(narrow)))

    def test_moved_translation(self):
        explanation = json.loads(self.current[SET])["exercises"][3]["explanation"]
        self.assertEqual([f"{SET}: explanations without the moved translation: ['x-b2']"], self.errors(self.set_current(
            lambda v: v["exercises"][3].update(explanation=explanation.replace("Перевод:", "Смысл:")))))
        cue = CUES["r2"][1] + " Танака выступил как руководитель"

        def reveal(v):
            for e in v["exercises"][2:]:
                e["translation"] = cue
        self.assertEqual([f"{SET}: x-b1: solved translation precedes the answer"], self.errors(self.set_current(reveal)))
        quoted = "Ср. Перевод: «Вставьте» " + explanation
        self.assertEqual([f"{SET}: explanations without the moved translation: ['x-b2']"],
                         self.errors(self.set_current(lambda v: v["exercises"][3].update(explanation=quoted))))

    def test_cross_and_prompt_hits_need_limitations(self):
        def evidence(v):
            e = v["exercises"][0]
            e["evidence"] += " 部長として"
        shared = self.both(evidence)
        missing = f"{EVIDENCE}: {SET}: no fixed-order limitation names x-a1 before x-b1"
        self.assertEqual([missing], self.errors(**shared))

        def noted(note):
            return self.with_scope(lambda s: s["plannedAdaptations"][SET].append(note))
        report = self.audit(scope=noted("W27 fixed-order limitation: -a1 before -b1."), **shared)
        self.assertEqual(([], 2), (report["errors"], report["records"][SET]["crossItemHits"]))
        self.assertEqual([missing, f"{EVIDENCE}: {SET}: fixed-order limitation names no pair"],
                         self.errors(scope=noted("W27 fixed-order limitation: x-a12 before -b1."), **shared))
        explanation = json.loads(self.current[SET])["exercises"][0]["explanation"]
        additions = deepcopy(self.declared["ADDITIONS"])
        additions[SET]["exercises/0/explanation"] = ["部長として"]
        scope = self.with_scope(lambda s: s["japaneseAdaptations"][SET].update({"exercises/0/explanation": "adds 部長として"}))
        current = self.set_current(lambda v: v["exercises"][0].update(explanation=explanation + " Ср. 部長として."))
        self.assertEqual([f"{SET}: x-a1 feedback holds 部長として, a fragment of the later x-b1",
                          f"{SET}: x-a1 feedback holds 長として, a fragment of the later x-b1", missing],
                         self.errors(current, scope=scope, ADDITIONS=additions))
        joined = self.both(lambda v: v["exercises"][2].update(acceptedAnswers=["昨日暖"]))
        report = self.audit(**joined)
        self.assertEqual(([missing], 1), (report["errors"], report["records"][SET]["promptHits"]))

    def test_shared_context_and_limitation_notes(self):
        missing = f"{EVIDENCE}: {SET}: no fixed-order limitation names x-a1 before x-b1"
        no_pair = f"{EVIDENCE}: {SET}: fixed-order limitation names no pair"
        self.assertEqual([f"{SET}: x-a1 and x-b1 are not adjacent", missing, no_pair],
                         self.errors(SHARED=[("x-a1", "x-b1")]))
        self.assertEqual([f"{SET}: x-a2 and x-a1 are not adjacent"], self.errors(SHARED=[("x-a2", "x-a1")]))
        self.assertError(f"{SET}: x-zz and x-a1 are not adjacent", self.errors(SHARED=[("x-zz", "x-a1")]))
        self.assertError(f"{SET}: x-a1 and x-zz are not adjacent", self.errors(SHARED=[("x-a1", "x-zz")]))

        def notes(*values):
            return self.with_scope(lambda s: s["plannedAdaptations"].update({SET: ["W27: authored", *values]}))
        self.assertEqual([no_pair], self.errors(scope=notes(SET_NOTE, "W27 fixed-order limitation: x-b1 alone.")))
        self.assertEqual([], self.errors(scope=notes(SET_NOTE, "W27 note: x-b1 alone.")))
        self.assertEqual([f"{EVIDENCE}: {SET}: no fixed-order limitation names x-a1 before x-a2", no_pair],
                         self.errors(scope=notes("W27 fixed-order limitation: x-a1 only.")))
        self.assertEqual([f"{EVIDENCE}: {SET}: no fixed-order limitation names x-a1 before x-a2"], self.errors(scope=notes()))

    def test_counts_and_next_decisions(self):
        counts = f"{EVIDENCE}: {SET}: set counts differ: {self.scope['sets'][SET]}"
        for key, value in (("vocabularySpans", 5), ("wordLinks", 1), ("introductionGroups", ["x-g1"])):
            self.assertEqual([counts], self.errors(scope=self.with_scope(lambda s: s["sets"][SET].update({key: value}))))
        audit = f"{EVIDENCE}: word omissions are not an empty audit of every span"
        self.assertEqual([audit], self.errors(scope=self.scoped(wordOmissions={"entries": [], "auditedSpans": 5})))
        self.assertEqual([audit], self.errors(scope=self.scoped(wordOmissions={"entries": [{}], "auditedSpans": 6})))
        self.assertEqual([f"{EVIDENCE}: span corrections differ from the register"], self.errors(scope=self.scoped(spanCorrections=[1])))
        self.assertEqual([f"{EVIDENCE}: span corrections differ from the register"],
                         self.errors(scope=self.with_scope(lambda s: s.pop("spanCorrections"))))
        kept = f"{EVIDENCE}: {SET}: kept next decisions differ from the set"
        dropped = f"{EVIDENCE}: {SET}: dropped next decision differs from the register"
        lines = f"{EVIDENCE}: {SET}: next decision lines differ from the target"

        def decision(i, **changes):
            return self.with_scope(lambda s: s["nextDecisions"][i].update(changes))
        self.assertEqual([dropped, lines], self.errors(scope=self.with_scope(lambda s: s["nextDecisions"].pop(1))))
        self.assertEqual([lines], self.errors(scope=decision(0, sourceLine=self.scope["nextDecisions"][0]["sourceLine"] + 1)))
        self.assertEqual([dropped], self.errors(scope=decision(1, decision="dropped")))
        self.assertEqual([kept, lines], self.errors(scope=decision(0, targetGroup="x-g9")))
        outside = {"path": OTHER, "ownerGroup": "other-g", "targetGroup": "x-g1", "sourceLine": 1, "decision": "kept"}
        self.assertEqual([f"{EVIDENCE}: next decision outside the W27 set"],
                         self.errors(scope=self.with_scope(lambda s: s["nextDecisions"].append(outside))))

    def test_article_links_and_omissions(self):
        def line6(value):
            return {**self.current, ARTICLE: self.replace("\n\n## 2.", f"\n{value}\n## 2.")}
        self.assertEqual([f"{ARTICLE}: broken link articles/missing.md",
                          f"{ARTICLE}: links not in the target: ['articles/missing.md']"],
                         self.errors(line6("[Нет](missing.md)")))
        self.assertEqual([f"{ARTICLE}: broken link {NOUNS}"], self.errors(paths=set(self.current) - {NOUNS}))
        self.assertEqual([f"{ARTICLE}: links not in the target: ['{TARGETS}']"],
                         self.errors(line6("[Цели](about-targets-and-perspectives.md)")))
        nouns = "japanese-nouns-and-basic-particles.md"
        self.assertEqual([f"{ARTICLE}: anchor on link to {NOUNS}"],
                         self.errors({**self.current, ARTICLE: self.replace(f"({nouns})", f"({nouns}#x)")}))

        def label(value, register=False):
            current = {**self.current, ARTICLE: self.replace("[Существительные]", f"[{value}]")}
            scope = self.with_scope(lambda s: s["optionalNavigation"][1].update(russianText=value))
            if not register:
                return self.errors(current, scope=scope)
            scope["japaneseAdaptations"][ARTICLE]["l5"] = "adds 名詞"
            return self.errors(current, scope=scope, ARTICLE_ADDITIONS={5: "名詞", 9: "かえる"})
        self.assertEqual([f"{ARTICLE}: link label is not Russian: Nouns"], label("Nouns"))
        self.assertEqual([], label("名詞", register=True))
        self.assertEqual([f"{ARTICLE}: link label is not Russian: 名詞 Nouns"], label("名詞 Nouns", register=True))
        register = f"{EVIDENCE}: omittedOptionalLinks differ from the register"
        self.assertEqual([f"{ARTICLE}: omitted links differ from the register: ['absent.md']", register],
                         self.errors(ARTICLE_OMITTED=["other.md"]))
        self.assertEqual([register], self.errors(scope=self.scoped(omittedOptionalLinks={ARTICLE: []})))
        omitted = sorted(["absent.md", nouns])

        def unlinked(s):
            s["omittedOptionalLinks"] = {ARTICLE: omitted}
            s["optionalNavigation"][1]["operation"] = "deferred-plain-text"
        current = {**self.current, ARTICLE: self.replace(f"[Существительные]({nouns})", "Существительные")}
        self.assertEqual([f"{ARTICLE}: available target link omitted: {NOUNS}"],
                         self.errors(current, scope=self.with_scope(unlinked), ARTICLE_OMITTED=omitted))

    def test_article_navigation(self):
        def nav(mutate):
            return self.errors(scope=self.with_scope(lambda s: mutate(s["optionalNavigation"])))
        self.assertEqual([f"{EVIDENCE}: navigation outside the W27 paths"], nav(lambda n: n.append({"path": "articles/x.md"})))
        self.assertEqual([f"{EVIDENCE}: optional navigation differs from the omitted target links: [(5, 'absent.md')]"],
                         nav(lambda n: n[0].update(sourceLine=6)))
        self.assertEqual([f"{EVIDENCE}: kept-link navigation differs from the kept target links: "
                          "[(5, 'japanese-nouns-and-basic-particles.md')]", f"{EVIDENCE}: article navigation has other operations"],
                         nav(lambda n: n.pop(1)))
        other = {"path": ARTICLE, "sourceLine": 5, "destination": "x.md", "operation": "other", "russianLines": "5",
                 "russianText": "См."}
        self.assertEqual([f"{EVIDENCE}: article navigation has other operations"], nav(lambda n: n.append(other)))
        self.assertEqual([f"{EVIDENCE}: navigation text not at Russian lines 1"],
                         nav(lambda n: n[1].update(russianLines="1", russianText="Сравнение")))
        self.assertEqual([], nav(lambda n: n[0].update(russianLines="5-6", russianText="отсутствующая\n  статья")))
        self.assertEqual([], nav(lambda n: n[0].update(russianLines=5)))
        for lines in ("0", "x", "7-8"):
            self.assertEqual([f"{EVIDENCE}: navigation text not at Russian lines {lines}"],
                             nav(lambda n: n[0].update(russianLines=lines)))
        self.assertEqual([f"{EVIDENCE}: navigation text not at Russian lines None"],
                         nav(lambda n: n[0].update(russianLines=None)))

    def test_article_japanese_marks_and_hits(self):
        def article(old, new):
            return {**self.current, ARTICLE: self.replace(old, new)}
        present = f"{EVIDENCE}: article word links present"
        self.assertEqual([present], self.errors(scope=self.scoped(wordLinks=["本"])))
        self.assertError(present, self.errors(source={**self.source, ARTICLE: EN_ARTICLE + "[book](../words/本.md)".encode()}))
        self.assertEqual([f"{ARTICLE}: Japanese dropped ['として']"], self.errors(article("заметка として", "заметка")))
        self.assertEqual([f"{ARTICLE}: Japanese added ['かえる', 'です']"], self.errors(article("\n\n## 2.", "\nです\n## 2.")))

        def moved(n):
            scope = self.with_scope(lambda s: s["japaneseAdaptations"].update({ARTICLE: {f"l{n}": "adds かえる"}}))
            return self.errors(scope=scope, ARTICLE_ADDITIONS={n: "かえる"})
        self.assertEqual([f"{ARTICLE}: line 8 does not hold かえる"], moved(8))
        self.assertEqual([f"{ARTICLE}: line 99 does not hold かえる"], moved(99))
        for old, new, mark in (("| а |", "а |", "|"), ("> заметка", "заметка", ">"), ("\n\n## 2.", "\n# Ещё\n## 2.", "#")):
            self.assertEqual([f"{ARTICLE}: line count starting with {mark!r} differs"], self.errors(article(old, new)))
        self.assertEqual([f"{ARTICLE}: Japanese added ['かえる', '今日も昨日と同じくらい寒い']",
                          f"{ARTICLE}: article prints other solved sentences than the target",
                          f"{EVIDENCE}: article limitation does not name the 2 solved sentences"],
                         self.errors(article("\n\n## 2.", "\n今日も昨日と同じくらい寒い。\n## 2.")))

        def notes(*values):
            return self.with_scope(lambda s: s["plannedAdaptations"].update({ARTICLE: ["W27: authored", *values]}))
        limitation = f"{EVIDENCE}: article limitation does not name the 1 solved sentences"
        self.assertEqual([limitation], self.errors(scope=notes()))
        self.assertEqual([limitation], self.errors(scope=notes(ARTICLE_NOTE, ARTICLE_NOTE)))
        self.assertEqual([limitation], self.errors(scope=notes("W27 fixed-order limitation: -a2.")))

    def test_slugs_follow_github_headings(self):
        slug = self.check["slug"]
        self.assertEqual("6-として-and-に代わって-as-or-in-place-of", slug("## 6. として and に代わって: as or in place of"))
        self.assertEqual("7-particle--の-before-a-noun", slug("## 7. Particle + の before a noun"))
        self.assertEqual("7-частица--の-перед-существительным", slug("### 7. Частица + の перед существительным"))
        self.assertEqual("a_b-c", slug("# A_b-c."))
        self.assertEqual({"а", "б"}, self.check["slugs"]("# А\nтекст в\n## Б"))

    def test_inbound_restorations(self):
        def scope(mutate):
            return self.errors(scope=self.with_scope(mutate))
        count = f"{EVIDENCE}: inbound restorations differ from the register"
        record = f"{EVIDENCE}: {{}}: inbound restoration record differs from the register"
        self.assertEqual([count, record.format(TARGETS)], scope(lambda s: s["inboundRestorations"].pop(1)))
        self.assertEqual([count, record.format(NOUNS)],
                         scope(lambda s: s["inboundRestorations"].append(s["inboundRestorations"][0])))
        self.assertEqual([record.format(NOUNS)], scope(lambda s: s["inboundRestorations"][0].update(fragmentDecision="kept")))
        anchor = f"{EVIDENCE}: anchor decision is not no-anchor for the restored fragments"
        self.assertEqual([anchor], scope(lambda s: s["anchorDecision"].update(decision="anchor")))
        self.assertEqual([anchor], scope(lambda s: s["anchorDecision"].update(sourceFragments=["1-degree"])))
        self.assertEqual([f"{EVIDENCE}: {NOUNS}: navigation record differs from the restoration"],
                         scope(lambda s: s["optionalNavigation"][2].update(russianLines="3")))
        self.assertEqual([f"{NOUNS}: target line 2 is not the link with fragment 1-degree"],
                         self.errors(source={**self.source, NOUNS: EN_NOUNS.replace(b"#1-degree", b"#1-deg")}))
        far = {**self.declared["RESTORED"], NOUNS: (99, 2, "1-degree", "1-степень")}
        self.assertError(f"{NOUNS}: target line 99 is not the link with fragment 1-degree", self.errors(RESTORED=far))
        self.assertEqual([f"{ARTICLE}: target heading slug 1-degree not found"],
                         self.errors(source={**self.source, ARTICLE: EN_ARTICLE.replace(b"## 1. Degree", b"## 1. Degrees")}))
        self.assertEqual([f"{ARTICLE}: Russian heading slug 1-степень не found".replace("не", "not")],
                         self.errors({**self.current, ARTICLE: self.replace("## 1. Степень", "## 1. Степени")}))
        other = f"{NOUNS}: lines other than 2 differ from the accepted bytes"
        unlinked = f"{NOUNS}: line 2 is not the restored link without an anchor"
        beyond = f"{NOUNS}: line 2 differs beyond the restored link"

        def nouns(data):
            return self.errors({**self.current, NOUNS: data})
        restored = self.current[NOUNS]
        self.assertEqual([other], nouns(restored.replace("# Существительные".encode(), "# Сущ".encode())))
        self.assertEqual([other], nouns(restored + b"x\n"))
        self.assertEqual([other], nouns(restored + b"\n"))
        self.assertEqual([other, unlinked], nouns(RU_NOUNS))
        self.assertEqual([unlinked, beyond], nouns(restored.replace(f"({DEST})".encode(), f"({DEST}#1-степень)".encode())))
        self.assertEqual([beyond], nouns(restored.replace(b").", b")!")))
        self.assertEqual([unlinked, beyond], nouns(restored.replace(f"[{LABEL}]".encode(), "[Сравнение]".encode())))
        self.assertError(f"{NOUNS}: line 99 is not the restored link without an anchor",
                         self.errors(RESTORED={**self.declared["RESTORED"], NOUNS: (2, 99, "1-degree", "1-степень")}))
        prior = f"{EVIDENCE}: {NOUNS}: prior Russian bytes differ from the base"
        self.assertEqual([prior], scope(lambda s: s["priorRussian"][NOUNS].update(gitBlob=h(RU_NOUNS))))
        self.assertEqual([prior], scope(lambda s: s["priorRussian"][NOUNS].update(rawSha256=blob(RU_NOUNS))))

    def test_ledger_records(self):
        def one(path, **changes):
            return self.ledger_errors(self.with_record(path, **changes))
        records = deepcopy(self.records)
        del records[ARTICLE]
        self.assertEqual([f"{ARTICLE}: ledger record missing"], self.ledger_errors(records))
        status = "base ledger status differs from the W27 scope"
        self.assertEqual([f"{ARTICLE}: {status}"],
                         self.ledger_errors(base_records={**self.base_records, ARTICLE: self.records[ARTICLE]}))
        self.assertEqual([f"{NOUNS}: {status}"],
                         self.ledger_errors(base_records={k: v for k, v in self.base_records.items() if k != NOUNS}))
        for key in ("ruRawSha256", "ruGitRawSha256"):
            self.assertEqual([f"{ARTICLE}: ledger {key} differs"], one(ARTICLE, **{key: h(b"x")}))
        self.assertEqual([f"{ARTICLE}: ledger LF Russian hash differs"], one(ARTICLE, ruSha256=h(b"x")))
        accepted = f"{SET}: ledger record is not accepted and complete"
        self.assertEqual([accepted], one(SET, reviewStatus="pending"))
        self.assertEqual([accepted], one(SET, coverage="partial"))
        self.assertEqual([f"{SET}: W27 evidence missing"], one(SET, reviewEvidence=["docs/old.json"]))
        self.assertEqual([f"{ARTICLE}: ledger source commit differs"], one(ARTICLE, sourceCommit="0" * 40))
        lf_source = EN_ARTICLE.replace(b"\r\n", b"\n")
        self.assertEqual([f"{ARTICLE}: ledger raw source hash differs"], one(ARTICLE, sourceRawSha256=h(lf_source)))
        self.assertEqual([f"{ARTICLE}: ledger LF source hash differs"], one(ARTICLE, sourceSha256=h(EN_ARTICLE)))
        self.assertEqual([f"{SET}: W27 adaptation missing"], one(SET, adaptations=["W21: authored"]))
        omissions = "omittedOptionalLinks differ from the audited omissions"
        self.assertEqual([f"{ARTICLE}: {omissions}"], one(ARTICLE, omittedOptionalLinks=[]))
        self.assertEqual([f"{SET}: {omissions}"], one(SET, omittedOptionalLinks=["absent.md"]))
        prefix = f"{NOUNS}: base {{}} not preserved as a prefix"
        single = f"{NOUNS}: one W27 adaptation expected"
        evidence = f"{NOUNS}: W27 evidence is not the one added review evidence"
        self.assertEqual([prefix.format("adaptations"), single], one(NOUNS, adaptations=["W27: restored link"]))
        self.assertEqual([prefix.format("reviewEvidence"), evidence], one(NOUNS, reviewEvidence=[EVIDENCE]))
        self.assertEqual([single], one(NOUNS, adaptations=["W21: authored", "W27: a", "W27: b"]))
        self.assertEqual([single], one(NOUNS, adaptations=["W21: authored", "W28: restored link"]))
        self.assertEqual([evidence], one(NOUNS, reviewEvidence=["docs/old.json", EVIDENCE, "docs/x.json"]))
        links = f"{NOUNS}: omittedOptionalLinks do not drop only {DEST}"
        self.assertEqual([links], one(NOUNS, omittedOptionalLinks=[DEST, "other.md"]))
        self.assertEqual([links], one(NOUNS, omittedOptionalLinks=[]))
        base = deepcopy(self.base_records)
        base[NOUNS]["omittedOptionalLinks"] = ["other.md"]
        self.assertEqual([links], self.ledger_errors(base_records=base))
        self.assertEqual([f"{NOUNS}: other ledger fields changed"], one(NOUNS, jlpt=5))
        outside = "words/本.md: ledger record outside W27 changed"
        self.assertEqual([outside], one("words/本.md", reviewStatus="pending"))
        records = deepcopy(self.records)
        del records["words/本.md"]
        self.assertEqual([outside], self.ledger_errors(records))
        self.assertEqual(["words/x.md: ledger record outside W27 changed"],
                         self.ledger_errors({**self.records, "words/x.md": {"path": "words/x.md"}}))

    def test_tree_reads_wanted_blobs(self):
        calls = []
        book = "words/本.md"

        def output(command, **kwargs):
            calls.append((command, kwargs.get("input")))
            if command[1:4] == ["-c", "core.quotePath=false", "ls-tree"]:
                return (b"100644 blob aaa\tgrammar/x.json\x00100644 blob bbb\twords/\xe6\x9c\xac.md\x00"
                        b"160000 commit ccc\tsub\x00")
            return b"aaa blob 3\nabc\nbbb blob 2\nde\n" if b"bbb" in kwargs["input"] else b"aaa blob 3\nabc\n"
        with patch("subprocess.check_output", output):
            oids, blobs = self.check["tree"]("rev", ["grammar/", book])
        self.assertEqual(({"grammar/x.json": "aaa", book: "bbb"}, {"grammar/x.json": b"abc", book: b"de"}), (oids, blobs))
        self.assertEqual(b"aaa\nbbb\n", calls[1][1])
        with patch("subprocess.check_output", output):
            calls.clear()
            self.assertEqual({}, self.check["tree"]("rev", ["kanji/"])[1])
        self.assertEqual(1, len(calls))

    def test_revision_and_ledger_mode(self):
        base = self.check["BASE"]
        current = {**self.current, "manifest.json": b"{}", EVIDENCE: js(self.scope)}
        trees = {base: {**self.base, "manifest.json": b"[]"}, self.check["SOURCE"]: self.source, "resolved": current}
        tracking = ("show", "resolved:docs/translation-tracking.json")

        def ledger(records):
            return json.dumps({"records": list(records.values())}, ensure_ascii=False).encode()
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

        wanted = tuple(sorted([ARTICLE, SET, NOUNS, TARGETS]) + ["grammar/", EVIDENCE, W21, W23])
        with patch.dict(self.globals, tree=tree, git=lambda *args: lookup(objects, args), **self.declared):
            self.assertEqual((0, False, []), invoke())
            self.assertIn(("resolved", wanted), requests)
            self.assertIn((base, wanted), requests)
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "report.json"
                self.assertEqual((0, True, []), invoke("--ledger", "--output", str(output)))
                report = json.loads(output.read_text(encoding="utf8"))
            self.assertEqual(("resolved", True, ["restore-link", "author", "restore-link", "author"]),
                             (report["revision"], report["verifiedLedger"],
                              [r["decision"] for r in report["records"].values()]))
            trees["resolved"] = {**current, "words/本.md": b"x"}
            self.assertEqual((1, False, ["words/本.md: change outside the W27 scope"]), invoke())
            for scope in ({**current, EVIDENCE: js({})}, {k: v for k, v in current.items() if k != EVIDENCE}):
                trees["resolved"] = scope
                self.assertIn(f"{EVIDENCE}: Japanese adaptations name other paths", invoke()[2])
            trees["resolved"] = current
            objects[tracking] = ledger(self.with_record("words/本.md", reviewStatus="pending"))
            self.assertEqual((1, False, ["words/本.md: ledger record outside W27 changed"]), invoke("--ledger"))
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
        self.assertEqual((1, "resolved", False), (raised.exception.code, summary["revision"], summary["verifiedLedger"]))
        self.assertEqual([f"{TARGETS}: missing W27 file", f"{ARTICLE}: missing W27 file", f"{NOUNS}: missing W27 file",
                          f"{SET}: missing W27 file"], summary["errors"])

    def test_helpers_read_link_labels_and_both_sides_of_the_blank(self):
        c = self.check
        self.assertEqual({"比べる": 1}, dict(c["japanese"]("[比べる](../words/比べる.md)")))
        self.assertEqual({"あに", "にい", "にいう"}, c["fragments"]("あ____いう", ["に"]))
        later = {"id": "b", "prompt": "あ____いう", "acceptedAnswers": ["に"], "translation": "Вставьте"}
        earlier = {"id": "a", "prompt": "にい____", "acceptedAnswers": ["x"], "translation": "Вставьте"}
        self.assertEqual(set(), c["cross_hits"]({"exercises": [earlier, later]}))
        self.assertEqual({("a", "b", "にい")}, c["cross_hits"]({"exercises": [{**earlier, "evidence": "Ср. にい"}, later]}))
        data = {"exercises": [{"id": "a", "prompt": "今日は昨日____暖かい。", "acceptedAnswers": ["に比べて"]}]}
        self.assertEqual({"a"}, c["article_hits"]("[今日は昨日に比べて](x.md)暖かい。", data))

    def test_next_lines_need_every_group_id_in_next(self):
        value = {"introductionGroups": [{"id": "g", "next": [{"groupId": "h"}]}]}
        self.assertEqual({("g", "h"): 7}, self.check["next_lines"](json.dumps(value, indent=2)))
        value["exercises"] = [{"groupId": "z"}]
        self.assertEqual({}, self.check["next_lines"](json.dumps(value, indent=2)))

    def test_navigation_range_covers_every_listed_line(self):
        split = self.replace("отсутствующая статья", "отсутствующая\nстатья")

        def nav(lines):
            def update(s):
                s["optionalNavigation"][0].update(russianLines=lines)
                s["japaneseAdaptations"][ARTICLE] = {"l10": "adds かえる"}
            return self.errors({**self.current, ARTICLE: split}, scope=self.with_scope(update), ARTICLE_ADDITIONS={10: "かえる"})
        self.assertEqual([], nav("5-6"))
        self.assertEqual([f"{EVIDENCE}: navigation text not at Russian lines 5"], nav("5"))


    def test_only_reviewed_vocabulary_changes_pass_projection(self):
        edits = [
            dict(exercise="x-a1", index=0, start=0, text="昨日", reading="きのう", headword="昨日",
                 sourceGloss="yesterday", russianGloss=None),
            dict(exercise="x-b1", index=0, start=0, text="田中", reading="たなか", headword="田中",
                 sourceGloss=None, russianGloss="Танака"),
            dict(exercise="x-b2", index=1, start=14, text="話した", reading="はなした", headword="話した",
                 sourceGloss="spoke", russianGloss="говорить (прошедшее время)"),
        ]
        def corrected(v):
            spans = [e["vocabulary"]["spans"] for e in v["exercises"]]
            del spans[0][0]
            spans[2].insert(0, {"start": 0, "end": 2, "text": "田中", "reading": "たなか",
                                "headword": "田中", "gloss": "Танака"})
            spans[3][1]["gloss"] = "говорить (прошедшее время)"

        current = self.set_current(corrected)
        scope = self.scoped(spanCorrections=edits)
        self.assertEqual([], self.errors(current=current, scope=scope, SPAN_CORRECTIONS=edits))
        bad = json.loads(current[SET])
        bad["exercises"][3]["vocabulary"]["spans"][1]["gloss"] = "говорил с ним"
        self.assertError("gloss: non-learner value differs", self.errors(
            current={**current, SET: text(bad)}, scope=scope, SPAN_CORRECTIONS=edits))
        self.assertError("span corrections differ", self.errors(current=current, SPAN_CORRECTIONS=edits))
        for which, change in ((0, {"sourceGloss": "last week"}), (1, {"exercise": "absent"}),
                              (1, {"index": 200}), (1, {"index": -1})):
            changed = deepcopy(edits)
            changed[which].update(change)
            self.assertError("source span differs", self.errors(
                current=current, scope=self.scoped(spanCorrections=changed), SPAN_CORRECTIONS=changed))


if __name__ == "__main__":
    unittest.main()
