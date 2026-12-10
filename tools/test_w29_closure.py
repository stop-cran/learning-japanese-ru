"""Tests for docs/translation-batches/w29-closure-check.py on small synthetic fixtures."""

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


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w29-closure-check.py"
ARTICLE = "articles/basis-field-and-viewpoint.md"
SET = "grammar/basis-field-viewpoint.json"
TARGETS = "articles/about-targets-and-perspectives.md"
COMPARISON = "articles/comparison-and-role-relations.md"
OTHER = "grammar/other.json"
BOOK = "words/本.md"
EVIDENCE = "docs/translation-batches/w29-grammar-scope.json"
W23 = "docs/translation-batches/w23-grammar-scope.json"
W27 = "docs/translation-batches/w27-grammar-scope.json"
CURRICULUM = "curriculum/grammar.json"
DEST = "basis-field-and-viewpoint.md"
LABEL = "Основание, сфера и точка зрения"
SECTION = "разделе о сфере"
CYRILLIC = re.compile(r"[А-Яа-яЁё]")
RATIONALE = "exercises/1/options/0/rationale"
GLOSS = "exercises/3/vocabulary/spans/1/gloss"
SET_NOTE = "W29 fixed-order limitation: -b1 and -b2 share one stem."
ARTICLE_NOTE = "W29 fixed-order limitation: the article prints the solved sentence of -b1."
LABELS = {"yotte": "によって", "motozuite": "に基づいて", "oite": "において", "tsuite": "について"}
CUES = {"r1": ("Insert one: によって or に基づいて.", "Вставьте одну конструкцию: によって или に基づいて."),
        "r2": ("Insert one: において or について.", "Вставьте одну конструкцию: において или について.")}
EN_ARTICLE = "\r\n".join([
    "# Basis", "", "## 1. Field", "",
    "会議において説明した。 See [targets](about-targets-and-perspectives.md), [absent](absent.md) and "
    "[site](https://example.com/a).",
    "", "## 2. Viewpoint", "", "| a | b |", "> note について", ""]).encode()
RU_ARTICLE = "\n".join([
    "# Основание", "", "## 1. Сфера", "",
    "会議において説明した。 См. [Цели](about-targets-and-perspectives.md), отсутствующая статья и "
    "[сайт](https://example.com/a).",
    "", "## 2. Точка зрения", "", "| а | かえる こと |", "> заметка について", ""]).encode()
EN_TARGETS = ("# Targets\r\n\r\nSee [basis](basis-field-and-viewpoint.md#2-viewpoint)\r\n"
              "and the [field section](basis-field-and-viewpoint.md#1-field).\r\n").encode()
RU_TARGETS = f"# Цели\n\nВведение.\nСм. {LABEL} и {SECTION}.\n".encode()
NEW_TARGETS = f"# Цели\n\nВведение.\nСм. [{LABEL}]({DEST}) и [{SECTION}]({DEST}).\n".encode()
EN_COMPARISON = "# Comparison\r\nSee [basis](basis-field-and-viewpoint.md).\r\n".encode()
RU_COMPARISON = f"# Сравнение\nСм. {LABEL}.\n".encode()
NEW_COMPARISON = f"# Сравнение\nСм. [{LABEL}]({DEST}).\n".encode()
RESTORED = [(TARGETS, 3, 4, LABEL, "2-viewpoint", "2-точка-зрения", "dropped"),
            (TARGETS, 4, 4, SECTION, "1-field", "1-сфера", "dropped"),
            (COMPARISON, 2, 2, LABEL, None, None, "none in the target")]
W23_RECORD = {"inboundNextDeferred": [{"sourcePath": SET, "sourceLine": 7, "targetGroup": "x-g9"}],
              "deferrals": [{"item": "the x set and its article"}]}
W27_RECORD = {"optionalNavigation": [{"path": COMPARISON, "sourceLine": 2, "destination": DEST}],
              "deferrals": [{"item": "other"}, {"item": f"the link to {DEST}"}]}


def h(data):
    return sha256(data).hexdigest()


def blob(data):
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


def js(value):
    return json.dumps(value, ensure_ascii=False).encode()


def text(value, indent=2):
    return (json.dumps(value, ensure_ascii=False, indent=indent) + "\n").encode()


def span(prompt, surface, reading, gloss):
    start = prompt.index(surface)
    return {"start": start, "end": start + len(surface), "text": surface, "reading": reading, "headword": surface,
            "gloss": gloss}


def exercise(t, ident, target, relationship, prompt, accepted, evidence, explanation, rationales, spans):
    labels = ("yotte", "motozuite") if relationship == "r1" else ("oite", "tsuite")
    return {"id": ident, "jlpt": 3, "target": target, "relationship": relationship, "prompt": prompt,
            "translation": t(*CUES[relationship]), "evidence": t(*evidence), "explanation": t(*explanation),
            "answer": target, "acceptedAnswers": accepted,
            "options": [{"id": k, "label": LABELS[k], "rationale": t(*r)} for k, r in zip(labels, rationales)],
            "vocabulary": {"schemaVersion": 1, "promptSha256": h(prompt.encode()),
                           "spans": [span(prompt, s, r, t(*g)) for s, r, g in spans]}}


def build_set(russian):
    t = (lambda en, ru: ru) if russian else (lambda en, ru: en)
    a1, a2 = "台風が来た。\n台風____電車が止まった。", "台風が来た。\n駅で予報____計画を変えた。"
    b1, b2 = "会議____説明した。", "会議で計画____説明した。"
    exercises = [
        exercise(t, "x-a1", "yotte", "r1", a1, ["によって", "により"],
                 ("A typhoon came.", "Пришёл тайфун."),
                 ("Translation: The trains stopped because of the typhoon. によって names a cause.",
                  "Перевод: «Из-за тайфуна электрички остановились». によって называет причину."),
                 [("Right: によって names a cause.", "Подходит: によって называет причину."),
                  ("Wrong: に基づいて names a basis.", "Не подходит: に基づいて называет основание.")],
                 [("台風", "たいふう", ("typhoon", "тайфун")), ("電車", "でんしゃ", ("train", "электричка"))]),
        exercise(t, "x-a2", "motozuite", "r1", a2, ["に基づいて", "にもとづいて"],
                 ("The forecast is the basis.", "Прогноз служит основанием."),
                 ("Translation: At the station they changed the plan based on the forecast. に基づいて names a basis.",
                  "Перевод: «На станции план изменили на основании прогноза». に基づいて называет основание."),
                 [("Wrong: によって止まった fits a cause, not this.", "Не подходит: によって назвало бы причину."),
                  ("Right: に基づいて names a basis.", "Подходит: に基づいて называет основание.")],
                 [("予報", "よほう", ("forecast", "прогноз")), ("計画", "けいかく", ("plan", "план"))]),
        exercise(t, "x-b1", "oite", "r2", b1, ["において", "で"],
                 ("The meeting is the setting.", "Совещание — обстановка действия."),
                 ("Translation: It was explained at the meeting. において names a setting.",
                  "Перевод: «Это объяснили на совещании». において называет обстановку."),
                 [("Right: において names a setting.", "Подходит: において называет обстановку."),
                  ("Wrong: について names a topic.", "Не подходит: について называет тему.")],
                 [("会議", "かいぎ", ("meeting", "совещание"))]),
        exercise(t, "x-b2", "tsuite", "r2", b2, ["について"],
                 ("The plan is the topic.", "План — тема объяснения."),
                 ("Translation: At the meeting they explained the plan. について names a topic.",
                  "Перевод: «На совещании рассказали о плане». について называет тему."),
                 [("Wrong: において names a setting.", "Не подходит: において называет обстановку."),
                  ("Right: について names a topic.", "Подходит: について называет тему.")],
                 [("計画", "けいかく", ("plan", "план")),
                  ("説明した", "せつめいした", ("explained", "объяснять (ср. форму на て)"))]),
    ]
    dropped = [] if russian else [{"groupId": "gone", "importance": "related", "reason": "Later unit"}]
    return {
        "schemaVersion": 1, "id": "x", "title": t("Basis", "Основание"), "article": ARTICLE,
        "constructions": [{"id": k, "label": t(f"Noun + {v}", f"Существительное + {v}")} for k, v in LABELS.items()],
        "relationships": [
            {"id": "r1", "label": t("Cause or basis", "Причина или основание"), "constructions": ["yotte", "motozuite"]},
            {"id": "r2", "label": t("Setting or topic", "Обстановка или тема"), "constructions": ["oite", "tsuite"]}],
        "exercises": exercises,
        "introductionGroups": [
            {"id": "x-g1", "label": t("Basis: によって", "Основание: によって"),
             "facets": [{"id": "f1", "label": t("Noun + によって", "Существительное + によって")}],
             "members": [{"exerciseId": "x-a1", "facetId": "f1", "exampleKey": "typhoon"},
                         {"exerciseId": "x-a2", "facetId": "f1", "exampleKey": "typhoon"}],
             "next": [{"groupId": "x-g2", "importance": "core", "reason": t("Then fields", "Затем сферы")}, *dropped,
                      {"groupId": "other-g", "importance": "related", "reason": t("Related", "Связано")}],
             "requires": []},
            {"id": "x-g2", "label": t("Field: において", "Сфера: において"),
             "facets": [{"id": "f2", "label": t("Noun + において", "Существительное + において")}],
             "members": [{"exerciseId": "x-b1", "facetId": "f2", "exampleKey": "meeting"},
                         {"exerciseId": "x-b2", "facetId": "f2", "exampleKey": "meeting"}],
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


def restoration(path, source_line, line, label, fragment, ru_slug, decision, heading=None):
    record = {"operation": "restored", "path": path, "sourceLine": source_line, "russianLine": line, "label": label,
              "destination": DEST, "sourceFragment": fragment, "fragmentDecision": decision,
              "russianSlugThatWouldExist": ru_slug}
    if heading is not None:
        record.update(russianHeadingLine=heading, fragmentReason="The target slug has no Russian heading.")
    return record


class W29ClosureTest(unittest.TestCase):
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
        self.source = {ARTICLE: EN_ARTICLE, SET: en_set, TARGETS: EN_TARGETS, COMPARISON: EN_COMPARISON,
                       OTHER: other_en}
        self.base = {TARGETS: RU_TARGETS, COMPARISON: RU_COMPARISON, OTHER: text(other_set(True)),
                     BOOK: "# 本\n".encode(), W23: text(W23_RECORD), W27: text(W27_RECORD)}
        self.current = {**self.base, ARTICLE: RU_ARTICLE, SET: text(build_set(True)), TARGETS: NEW_TARGETS,
                        COMPARISON: NEW_COMPARISON}
        self.changed = {ARTICLE, SET, TARGETS, COMPARISON, EVIDENCE, "manifest.json", "docs/translation-tracking.json"}
        edges = [("x-g1", "x-g2"), ("x-g1", "gone"), ("x-g1", "other-g"), ("x-g2", "x-g1")]
        self.scope = {
            "japaneseAdaptations": {"note": "reviewed", ARTICLE: {"l9": "adds かえる and こと"},
                                    SET: {RATIONALE: "drops によって止まった, keeps によって", GLOSS: "adds て"}},
            "plannedAdaptations": {ARTICLE: ["W29: authored", ARTICLE_NOTE], SET: ["W29: authored", SET_NOTE],
                                   TARGETS: ["W29: restored links"], COMPARISON: ["W29: restored link"]},
            "closesDeferrals": [
                {"item": "x-g9 next", "deferredBy": f"{W23} inboundNextDeferred[0] and deferrals[0]",
                 "closure": "W29 adds the set"},
                {"item": "comparison link", "deferredBy": f"{W27} optionalNavigation[0]",
                 "closure": "W29 restores the link"},
                {"item": "comparison deferral", "deferredBy": f"{W27} deferrals[1]",
                 "closure": "W29 closes the link part"}],
            "inboundNextDeferred": [{"sourcePath": OTHER, "sourceLine": self.inbound_line, "targetGroup": "x-g1"}],
            "sets": {SET: {"exercises": 4, "constructions": 4, "relationships": 2,
                           "introductionGroups": ["x-g1", "x-g2"], "vocabularySpans": 7,
                           "exercisesWithVocabulary": 4, "wordLinks": 0, "sourceWordLinks": 0}},
            "wordOmissions": {"entries": [], "auditedSpans": 7}, "spanCorrections": [],
            "nextDecisions": [{"path": SET, "ownerGroup": o, "targetGroup": t,
                               "sourceLine": line_of(en_set, f'"groupId": "{t}"'),
                               "decision": "dropped-deferred-restoration" if t == "gone" else "kept"}
                              for o, t in edges],
            "disclosureAudit": {"exercisesAudited": 4, "keysIdsLabelsPromptsChanged": 0,
                                "pairs": [{"pair": ["a1", "a2"], "finding": "checked, no change",
                                           "detail": "Shared context; neither prompt solves the other."}]},
            "omittedOptionalLinks": {ARTICLE: ["absent.md"]},
            "optionalNavigation": [
                {"path": ARTICLE, "sourceLine": 5, "destination": "absent.md", "operation": "deferred-plain-text",
                 "russianLines": "5", "russianText": "отсутствующая статья"},
                {"path": ARTICLE, "sourceLine": 5, "destination": "about-targets-and-perspectives.md",
                 "operation": "kept-link", "russianLines": "5", "russianText": "Цели"},
                {"path": TARGETS, "sourceLine": 3, "russianLines": "4", "operation": "restored-link-without-anchor",
                 "destination": DEST},
                {"path": TARGETS, "sourceLine": 4, "russianLines": "4", "operation": "restored-link-without-anchor",
                 "destination": DEST},
                {"path": COMPARISON, "sourceLine": 2, "russianLines": "2",
                 "operation": "restored-link-without-anchor", "destination": DEST}],
            "wordLinks": [],
            "inboundRestorations": [restoration(*RESTORED[0], heading=7), restoration(*RESTORED[1], heading=3),
                                    restoration(*RESTORED[2])],
            "anchorDecision": {"decision": "no-anchor", "sourceFragments": ["2-viewpoint", "1-field"]},
            "priorRussian": {p: {"gitBlob": blob(self.base[p]), "rawSha256": h(self.base[p])}
                             for p in (TARGETS, COMPARISON)}}
        old = {p: ledger_record(p, self.source[p], self.base[p], source_commit, adaptations=["W27: authored"],
                                reviewEvidence=["docs/old.json"], omittedOptionalLinks=[DEST, "other.md"])
               for p in (TARGETS, COMPARISON)}
        self.base_records = {**old, BOOK: {"path": BOOK, "reviewStatus": "accepted"}}
        self.records = {
            BOOK: dict(self.base_records[BOOK]),
            ARTICLE: ledger_record(ARTICLE, EN_ARTICLE, RU_ARTICLE, source_commit, adaptations=["W29: authored"],
                                   reviewEvidence=[EVIDENCE], omittedOptionalLinks=["absent.md"]),
            SET: ledger_record(SET, en_set, self.current[SET], source_commit, adaptations=["W29: authored"],
                               reviewEvidence=[EVIDENCE, "docs/grammar-vocabulary-review.json"],
                               omittedOptionalLinks=[]),
            **{p: {**old[p], **ledger_record(p, self.source[p], self.current[p], source_commit),
                   "adaptations": old[p]["adaptations"] + ["W29: restored link"],
                   "reviewEvidence": old[p]["reviewEvidence"] + [EVIDENCE], "omittedOptionalLinks": ["other.md"]}
               for p in (TARGETS, COMPARISON)}}
        self.declared = {
            "SETS": {SET: 4}, "PREFIX": "x-", "RELATIONSHIPS": {"r1": 2, "r2": 2}, "CUES": {"r1": 1, "r2": 1},
            "SHARED": [("x-a1", "x-a2")], "STEMS": [("x-b1", "x-b2")], "SPAN_CORRECTIONS": [],
            "DROPS": {SET: {RATIONALE: ["によって止まった"]}},
            "ADDITIONS": {SET: {RATIONALE: ["によって"], GLOSS: ["て"]}},
            "ARTICLE_ADDITIONS": {9: ["かえる", "こと"]}, "ARTICLE_OMITTED": ["absent.md"], "RESTORED": RESTORED,
            "DROPPED_NEXT": ("x-g1", "gone", self.dropped_line),
            "CLOSES": {(W23, "inboundNextDeferred", 0): {"sourcePath": SET, "sourceLine": 7, "targetGroup": "x-g9"},
                       (W27, "optionalNavigation", 0): {"path": COMPARISON, "sourceLine": 2, "destination": DEST}},
            "PARTIAL_CLOSES": {(W23, "deferrals", 0): "x set", (W27, "deferrals", 1): DEST},
            "CLOSED_ENTRIES": 3}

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

    def with_scope(self, mutate):
        scope = deepcopy(self.scope)
        mutate(scope)
        return scope

    def replace(self, old, new, path=ARTICLE, data=None):
        value = (self.current if data is None else data)[path].decode()
        self.assertIn(old, value)
        return value.replace(old, new, 1).encode()

    def assertError(self, expected, errors):
        self.assertTrue(any(expected in e for e in errors), f"{expected!r} not in {errors}")

    def ledger_errors(self, records=None, base_records=None):
        return self.errors(ledger=True, records=records, base_records=base_records)

    def with_record(self, path, **changes):
        records = deepcopy(self.records)
        records[path].update(changes)
        return records

    def test_fixture_passes_with_and_without_ledger(self):
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual([], self.errors(ledger=True))
        rows = report["records"]
        self.assertEqual((4, 4, 0, 0, 0, 1, 1, 1, 1, ["x-g1->other-g", "x-g1->x-g2", "x-g2->x-g1"], ["x-g1->gone"]),
                         tuple(rows[SET][k] for k in ("exercises", "movedTranslations", "crossItemHits", "promptHits",
                                                     "keptWordLinks", "sharedContextPairs", "stemPairs",
                                                     "auditedPairs", "limitations", "keptNext", "droppedNext")))
        self.assertEqual((["about-targets-and-perspectives.md"], ["absent.md"], 1, 1),
                         tuple(rows[ARTICLE][k] for k in ("links", "omittedOptionalLinks", "deferredLinkOccurrences",
                                                         "solvedSentences")))
        for p, lines, count, fragments in ((TARGETS, [4], 2, ["dropped"]),
                                           (COMPARISON, [2], 1, ["none in the target"])):
            self.assertEqual(("restore-link", lines, count, fragments, h(self.base[p]), h(self.current[p])),
                             tuple(rows[p][k] for k in ("decision", "restoredLines", "restoredLinks", "fragments",
                                                        "baseRuRaw", "ruRaw")))

    def test_change_scope_and_file_status_stop_early(self):
        support = set(self.check["SUPPORT"]) | {"docs/translation-batches/w29-mutation-sites-001.json"}
        self.assertEqual([], self.errors(changed=self.changed | support))
        self.assertEqual([f"{BOOK}: change outside the W29 scope"], self.errors(changed=self.changed | {BOOK}))
        self.assertEqual(["docs/translation-batches/w28-x.json: change outside the W29 scope"],
                         self.errors(changed=self.changed | {"docs/translation-batches/w28-x.json"}))
        self.assertEqual([f"{ARTICLE}: missing W29 file"],
                         self.errors({k: v for k, v in self.current.items() if k != ARTICLE}))
        self.assertEqual([f"{SET}: missing target file"],
                         self.errors(source={k: v for k, v in self.source.items() if k != SET}))
        self.assertEqual([f"{TARGETS}: Russian file is not LF-only"],
                         self.errors({**self.current, TARGETS: self.current[TARGETS].replace(b"\n", b"\r\n")}))
        self.assertEqual([f"{ARTICLE}: new status differs from the W29 scope"],
                         self.errors(base={**self.base, ARTICLE: RU_ARTICLE}))
        self.assertEqual([f"{COMPARISON}: new status differs from the W29 scope"],
                         self.errors(base={k: v for k, v in self.base.items() if k != COMPARISON}))

    def test_curriculum_file_is_rejected(self):
        self.assertEqual([f"{CURRICULUM}: curriculum file present"], self.errors(paths=set(self.current) | {CURRICULUM}))

    def test_scope_adaptations_match_the_register(self):
        def ja(mutate):
            return self.errors(scope=self.with_scope(lambda s: mutate(s["japaneseAdaptations"])))
        self.assertEqual([f"{EVIDENCE}: Japanese adaptations name other paths"], ja(lambda j: j.update({TARGETS: {}})))
        self.assertEqual([f"{EVIDENCE}: Japanese adaptations name other paths"], ja(lambda j: j.pop("note")))
        self.assertEqual([f"{EVIDENCE}: Japanese adaptations differ from the checker register"],
                         ja(lambda j: j[SET].pop(GLOSS)))
        self.assertEqual([f"{EVIDENCE}: {RATIONALE}: adaptation note does not name ['によって止まった', 'によって']"],
                         ja(lambda j: j[SET].update({RATIONALE: "keeps によって"})))
        self.assertEqual([f"{EVIDENCE}: {GLOSS}: adaptation note does not name ['て']"],
                         ja(lambda j: j[SET].update({GLOSS: "adds nothing"})))
        runs = f"{EVIDENCE}: l9: article adaptation note does not name ['かえる', 'こと']"
        self.assertEqual([f"{EVIDENCE}: article Japanese adaptations differ from the checker register", runs],
                         ja(lambda j: j.update({ARTICLE: {"l8": "adds かえる and こと"}})))
        self.assertEqual([runs], ja(lambda j: j.update({ARTICLE: {"l9": "adds かえる"}})))
        message = [f"{EVIDENCE}: planned adaptations are not W29 entries for the four paths"]
        self.assertEqual(message, self.errors(scope=self.with_scope(lambda s: s["plannedAdaptations"].pop(TARGETS))))
        self.assertEqual(message, self.errors(scope=self.with_scope(
            lambda s: s["plannedAdaptations"][COMPARISON].append("W27: restored link"))))

    def test_closed_deferrals_match_the_signed_records(self):
        closes = self.scope["closesDeferrals"]
        count = f"{EVIDENCE}: closed deferrals differ from the register"

        def named(record, key):
            return f"{EVIDENCE}: no closed deferral names {record} {key}"
        every = [named(W23, "inboundNextDeferred[0]"), named(W27, "optionalNavigation[0]"),
                 named(W23, "deferrals[0]"), named(W27, "deferrals[1]")]
        self.assertEqual([count, *every], self.errors(scope=self.scoped(closesDeferrals=[])))
        self.assertEqual([count], self.errors(scope=self.scoped(closesDeferrals=closes * 2)))

        def cite(index, **changes):
            return self.errors(scope=self.with_scope(lambda s: s["closesDeferrals"][index].update(changes)))
        self.assertEqual([named(W23, "deferrals[0]")], cite(0, deferredBy=f"{W23} inboundNextDeferred[0]"))
        self.assertEqual([named(W23, "inboundNextDeferred[0]")],
                         cite(0, deferredBy=f"{W23} xinboundNextDeferred[0] and deferrals[0]"))
        self.assertEqual([named(W23, "deferrals[0]")], cite(0, deferredBy=f"{W23} inboundNextDeferred[0] deferrals[01]"))
        moved = f"see {W23} inboundNextDeferred[0] and deferrals[0]"
        self.assertEqual([named(W23, "inboundNextDeferred[0]"), named(W23, "deferrals[0]"),
                          f"{EVIDENCE}: closed deferral outside the register: {moved}"], cite(0, deferredBy=moved))
        self.assertEqual([f"{EVIDENCE}: closed deferral outside the register: {W27} optionalNavigation[0]"],
                         cite(1, closure="W27 restores the link"))
        self.assertEqual([f"{EVIDENCE}: closed deferral outside the register: {W27} optionalNavigation[0]"],
                         cite(1, closure=None))
        entry = f"{W23}: inboundNextDeferred[0] is not the closed deferral"
        record = deepcopy(W23_RECORD)
        record["inboundNextDeferred"][0]["targetGroup"] = "x-g8"
        self.assertEqual([entry], self.errors({**self.current, W23: text(record)}))
        self.assertEqual([entry], self.errors({**self.current, W23: text({**W23_RECORD, "inboundNextDeferred": []})}))
        self.assertEqual([entry, f"{W23}: deferrals[0] does not name x set"],
                         self.errors({k: v for k, v in self.current.items() if k != W23}))
        partial = deepcopy(W27_RECORD)
        partial["deferrals"][1]["item"] = "the link"
        self.assertEqual([f"{W27}: deferrals[1] does not name {DEST}"], self.errors({**self.current, W27: text(partial)}))
        partial["deferrals"] = partial["deferrals"][:1]
        self.assertEqual([f"{W27}: deferrals[1] does not name {DEST}"], self.errors({**self.current, W27: text(partial)}))

    def test_inbound_next_entries_match_the_target(self):
        found = [(OTHER, self.inbound_line, "x-g1")]
        message = f"{EVIDENCE}: inbound next entries differ from the target"
        self.assertEqual([f"{message}: {found}"], self.errors(scope=self.scoped(inboundNextDeferred=[])))
        moved = [{"sourcePath": OTHER, "sourceLine": self.inbound_line + 1, "targetGroup": "x-g1"}]
        self.assertEqual([f"{message}: {found}"], self.errors(scope=self.scoped(inboundNextDeferred=moved)))
        other = other_set(False)
        other["introductionGroups"][0]["see"] = {"groupId": "x-g1"}
        self.assertEqual([f"{message}: [('{OTHER}', 0, 'unparsed')]"],
                         self.errors(source={**self.source, OTHER: text(other)}))

    def test_set_projection_walk(self):
        def ex(i, key, value):
            return self.set_current(lambda v: v["exercises"][i].update({key: value}))
        self.assertEqual([f"{SET}: exercises/0: keys differ"], self.errors(ex(0, "extra", 1)))
        self.assertEqual([f"{SET}: exercises/0: keys differ"],
                         self.errors(self.set_current(lambda v: v["exercises"][0].pop("evidence"))))
        self.assertEqual([f"{SET}: exercises/0/acceptedAnswers: list differs"], self.errors(ex(0, "acceptedAnswers", ["によって"])))
        latin = f"{SET}: learner text holds Latin letters"
        not_russian = f"{SET}: exercises/2/evidence: learner text is not Russian"
        self.assertEqual([not_russian, latin], self.errors(ex(2, "evidence", "Meeting — обстановка.")))
        self.assertEqual([not_russian], self.errors(ex(2, "evidence", "123")))
        self.assertEqual([not_russian], self.errors(ex(2, "evidence", ["Совещание — обстановка."])))
        explanation = json.loads(self.current[SET])["exercises"][2]["explanation"]
        self.assertEqual([f"{SET}: exercises/2/explanation: Japanese dropped ['において']",
                          f"{SET}: registered Japanese adaptation unused or changed"],
                         self.errors(ex(2, "explanation", explanation.replace("において", "это"))))
        self.assertEqual([f"{SET}: exercises/2/explanation: Japanese added ['です']",
                          f"{SET}: registered Japanese adaptation unused or changed"],
                         self.errors(ex(2, "explanation", explanation + " Ср. です.")))
        self.assertEqual([f"{SET}: exercises/0/jlpt: non-learner value differs"], self.errors(ex(0, "jlpt", 3.0)))
        self.assertEqual([f"{SET}: exercises/0/answer: non-learner value differs"], self.errors(ex(0, "answer", "yote")))
        label = self.set_current(lambda v: v["exercises"][0]["options"][0].update(label="によって。"))
        self.assertError(f"{SET}: exercises/0/options/0/label: non-learner value differs", self.errors(label))
        reordered = self.set_current(lambda v: v["exercises"].__setitem__(0, dict(reversed(v["exercises"][0].items()))))
        self.assertError(f"{SET}: exercises/0: keys differ", self.errors(reordered))
        rationale = json.loads(self.current[SET])["exercises"][1]["options"][0]["rationale"]
        self.assertEqual([f"{SET}: {RATIONALE}: Japanese added ['によって', 'によって']"],
                         self.errors(ex(1, "options", [{**json.loads(self.current[SET])["exercises"][1]["options"][0],
                                                       "rationale": rationale + " によって"},
                                                      json.loads(self.current[SET])["exercises"][1]["options"][1]])))

    def field(self, i, key, value):
        return self.set_current(lambda v: v["exercises"][i].update({key: value}))

    def prompt_both(self, i, prompt):
        def mutate(v):
            v["exercises"][i]["prompt"] = prompt
            v["exercises"][i]["vocabulary"]["promptSha256"] = h(prompt.encode())
        return self.both(mutate)

    def test_dropped_next_entry_is_located_and_removed_once(self):
        line = self.dropped_line
        self.assertEqual([f"{SET}: target next x-g1->gone is not at line {line + 1}"],
                         self.errors(DROPPED_NEXT=("x-g1", "gone", line + 1)))
        en = json.loads(self.source[SET])
        del en["introductionGroups"][0]["next"][1]
        self.assertEqual([f"{SET}: target next x-g1->gone is not at line {line}",
                          f"{SET}: x-g1: target next to gone not found once",
                          f"{EVIDENCE}: {SET}: next decision lines differ from the target"],
                         self.errors(source={**self.source, SET: text(en)}))
        en = json.loads(self.source[SET])
        en["introductionGroups"][0]["next"].insert(1, dict(en["introductionGroups"][0]["next"][1]))
        twice = self.errors(source={**self.source, SET: text(en)})
        self.assertError(f"{SET}: x-g1: target next to gone not found once", twice)
        self.assertError(f"{SET}: introductionGroups/0/next: list differs", twice)
        other = other_set(True)
        other["introductionGroups"].append({"id": "gone", "label": "Ушло", "next": []})
        self.assertEqual([f"{SET}: dropped next target gone is available"],
                         self.errors({**self.current, OTHER: text(other)}))
        self.assertEqual([f"{SET}: x-g1: next other-g is not available"],
                         self.errors({k: v for k, v in self.current.items() if k != OTHER}))

    def test_next_lines_and_next_decisions(self):
        next_lines = self.check["next_lines"]
        en = self.source[SET]
        self.assertEqual({(o, t): line_of(en, f'"groupId": "{t}"')
                          for o, t in (("x-g1", "x-g2"), ("x-g1", "gone"), ("x-g1", "other-g"), ("x-g2", "x-g1"))},
                         next_lines(en.decode()))
        seen = self.both(lambda v: v["introductionGroups"][0].update(see={"groupId": "x-g1"}))
        self.assertEqual({}, next_lines(seen["source"][SET].decode()))
        self.assertEqual([f"{SET}: target next x-g1->gone is not at line {self.dropped_line}",
                          f"{EVIDENCE}: {SET}: next decision lines differ from the target"], self.errors(**seen))

        def decide(mutate):
            return self.errors(scope=self.with_scope(lambda s: mutate(s["nextDecisions"])))
        kept = f"{EVIDENCE}: {SET}: kept next decisions differ from the set"
        lines = f"{EVIDENCE}: {SET}: next decision lines differ from the target"
        self.assertEqual([kept, lines], decide(lambda d: d.pop(0)))
        self.assertEqual([kept, lines], decide(lambda d: d[0].update(targetGroup="x-g9")))
        self.assertEqual([f"{EVIDENCE}: {SET}: dropped next decision differs from the register"],
                         decide(lambda d: d[1].update(decision="dropped")))
        self.assertEqual([lines], decide(lambda d: d[0].update(sourceLine=1)))
        self.assertEqual([kept, lines], decide(lambda d: d.append(dict(d[0]))))
        self.assertEqual([f"{EVIDENCE}: next decision outside the W29 set"],
                         decide(lambda d: d.append({"path": OTHER, "ownerGroup": "other-g", "targetGroup": "x-g1",
                                                    "decision": "kept"})))

    def test_counts_word_links_and_omissions(self):
        self.assertEqual([f"{SET}: exercise count is not 5",
                          f"{EVIDENCE}: {SET}: disclosure audit does not cover every exercise unchanged"],
                         self.errors(SETS={SET: 5}))
        self.assertEqual([f"{EVIDENCE}: Japanese adaptations differ from the checker register",
                          f"{SET}: registered Japanese adaptation unused or changed"],
                         self.errors(ADDITIONS={SET: {RATIONALE: ["によって"], GLOSS: ["て"], "exercises/0/evidence": []}}))
        actual = {"exercises": 4, "constructions": 4, "relationships": 2, "introductionGroups": ["x-g1", "x-g2"],
                  "vocabularySpans": 7, "exercisesWithVocabulary": 4, "wordLinks": 1, "sourceWordLinks": 1}
        old, new = b'"headword": "\xe5\x8f\xb0\xe9\xa2\xa8",', '"headword": "台風", "word": "台風",'.encode()
        linked = {"current": {**self.current, SET: self.current[SET].replace(old, new, 1)},
                  "source": {**self.source, SET: self.source[SET].replace(old, new, 1)}}
        self.assertEqual([f"{SET}: vocabulary word link present", f"{EVIDENCE}: {SET}: set counts differ: {actual}"],
                         self.errors(**linked))
        counts = self.with_scope(lambda s: s["sets"][SET].update(exercisesWithVocabulary=3))
        self.assertEqual([f"{EVIDENCE}: {SET}: set counts differ: {dict(actual, wordLinks=0, sourceWordLinks=0)}"],
                         self.errors(scope=counts))
        omissions = f"{EVIDENCE}: word omissions are not an empty audit of every span"
        self.assertEqual([omissions], self.errors(scope=self.scoped(wordOmissions={"entries": [], "auditedSpans": 6})))
        self.assertEqual([omissions], self.errors(scope=self.scoped(wordOmissions={"entries": [{}], "auditedSpans": 7})))
        self.assertEqual([f"{EVIDENCE}: span corrections differ from the register"],
                         self.errors(scope=self.scoped(spanCorrections=[{}])))

    def test_prompts_and_span_offsets(self):
        a1 = json.loads(self.current[SET])["exercises"][0]["prompt"]
        self.assertEqual([f"{SET}: x-a1: prompt has no single blank"], self.errors(**self.prompt_both(0, a1 + "\n____")))
        self.assertEqual([f"{SET}: x-a1: vocabulary promptSha256 differs from the prompt"],
                         self.errors(**self.both(lambda v: v["exercises"][0]["vocabulary"].update(promptSha256="0" * 64))))
        self.assertEqual([f"{SET}: x-a1/0: span offsets do not select 台風"],
                         self.errors(**self.both(lambda v: v["exercises"][0]["vocabulary"]["spans"][0].update(start=1, end=3))))
        self.assertEqual([f"{SET}: x-a1/1: span offsets do not select 電車"],
                         self.errors(**self.both(lambda v: v["exercises"][0]["vocabulary"]["spans"][1].update(end=12))))

    def test_cue_register(self):
        self.assertEqual([f"{SET}: relationships differ from the cue register"],
                         self.errors(RELATIONSHIPS={"r1": 2, "r2": 1}))
        self.assertEqual([f"{SET}: r1: cue texts differ from the register"], self.errors(CUES={"r1": 2, "r2": 1}))
        split = self.field(1, "translation", "Вставьте: によって или に基づいて.")
        self.assertEqual([f"{SET}: r1: cue serves one key only"] * 2, self.errors(split, CUES={"r1": 2, "r2": 1}))
        self.assertEqual([f"{SET}: x-b1: cue does not name option とについて"],
                         self.errors(**self.both(lambda v: v["exercises"][2]["options"][1].update(label="とについて"))))

    def test_moved_translations(self):
        def explain(i, value):
            return self.errors(self.field(i, "explanation", value))
        b1 = "Это объяснили на совещании». において называет обстановку."
        missing = [f"{SET}: explanations without the moved translation: ['x-b1']"]
        self.assertEqual(missing, explain(2, "Это объяснили на совещании. において называет обстановку."))
        self.assertEqual(missing, explain(2, "Ответ. Перевод: «" + b1))
        self.assertEqual([f"{SET}: explanations without the moved translation: ['x-a1']"],
                         explain(0, "Ответ. Перевод: «Вставьте одну конструкцию». によって называет причину."))
        self.assertEqual([], explain(2, "Перевод: текст — «" + b1))
        self.assertEqual([], explain(2, "Перевод: утверждение — «" + b1))
        self.assertEqual([f"{SET}: x-a1: solved translation precedes the answer"],
                         explain(0, "Перевод: «Вставьте одну конструкцию». によって называет причину."))

    def test_cross_item_hits_need_an_audit_and_new_ones_fail(self):
        evidence = "exercises/0/evidence"
        unnamed = f"{EVIDENCE}: {SET}: no disclosure audit entry or fixed-order limitation names x-a1 and x-b2"
        entry = {"pair": ["a1", "b2"], "finding": "adapted", "detail": "Moved the solved sentence."}
        shared = self.both(lambda v: v["exercises"][0].update(evidence=v["exercises"][0]["evidence"] + " 計画について"))
        self.assertEqual([unnamed], self.errors(**shared))
        audited = self.with_scope(lambda s: s["disclosureAudit"]["pairs"].append(entry))
        self.assertEqual([], self.errors(**shared, scope=audited))
        current = self.set_current(lambda v: v["exercises"][0].update(evidence="Пришёл тайфун. 計画について"))
        additions = {SET: {RATIONALE: ["によって"], GLOSS: ["て"], evidence: ["計画について"]}}

        def note(s):
            s["japaneseAdaptations"][SET][evidence] = "adds 計画について"
        hits = [f"{SET}: x-a1 feedback holds {f}, a fragment of the later x-b2" for f in ("画について", "計画について")]
        self.assertEqual([*hits, unnamed], self.errors(current, scope=self.with_scope(note), ADDITIONS=additions))
        both = self.with_scope(lambda s: (note(s), s["disclosureAudit"]["pairs"].append(entry)))
        self.assertEqual(hits, self.errors(current, scope=both, ADDITIONS=additions))

    def test_prompt_hits_need_a_filled_run(self):
        prompt_hits, ru = self.check["prompt_hits"], json.loads(self.current[SET])
        self.assertIn("で", ru["exercises"][1]["prompt"])
        self.assertIn("で", ru["exercises"][2]["acceptedAnswers"])
        self.assertEqual(set(), prompt_hits(ru))
        stems = f"{EVIDENCE}: {SET}: fixed-order limitation names no pair"
        self.assertEqual([stems], self.errors(STEMS=[]))
        b1 = ru["exercises"][2]["prompt"]
        bare = self.prompt_both(2, b1 + "について")
        self.assertEqual(set(), prompt_hits(json.loads(bare["current"][SET])))
        self.assertEqual([stems], self.errors(**bare, STEMS=[]))
        filled = self.prompt_both(2, b1 + "計画について")
        self.assertEqual({("x-b1", "x-b2")}, prompt_hits(json.loads(filled["current"][SET])))
        self.assertEqual([], self.errors(**filled, STEMS=[]))
        self.assertEqual({"台風によって", "風によって", "によって電", "によって電車", "台風により", "風により", "により電",
                          "により電車"}, self.check["fragments"](ru["exercises"][0]["prompt"], ["によって", "により"]))
        self.assertEqual({"会議で", "議で", "で説明", "で説"}, self.check["fragments"]("会議____説明した。", ["で"]))
        split = {"id": "a", "prompt": "計画に____ついて話した。", "acceptedAnswers": ["に"]}
        later = {"id": "b", "prompt": "計画____話した。", "acceptedAnswers": ["について"]}
        self.assertEqual({("a", "b")}, prompt_hits({"exercises": [split, later]}))
        answer = {"id": "a", "prompt": "x____x", "acceptedAnswers": ["台風によって"], "explanation": "нет"}
        typhoon = {"id": "b", "prompt": "台風____電車", "acceptedAnswers": ["によって"]}
        self.assertEqual(set(), self.check["cross_hits"]({"exercises": [answer, typhoon]}))
        self.assertEqual(set(), self.check["fragments"]("x____x", ["に"]))

    def test_disclosure_audit(self):
        pair = self.scope["disclosureAudit"]["pairs"][0]["pair"]

        def audit(mutate):
            return self.errors(scope=self.with_scope(lambda s: mutate(s["disclosureAudit"])))
        finding = [f"{EVIDENCE}: {SET}: disclosure audit entry {pair} has no finding"]
        self.assertEqual(finding, audit(lambda d: d["pairs"][0].update(finding="fine")))
        self.assertEqual(finding, audit(lambda d: d["pairs"][0].update(detail="  ")))
        self.assertEqual(finding, audit(lambda d: d["pairs"][0].pop("detail")))
        for finding_name in ("checked, no change", "fixed-order limitation", "adapted"):
            self.assertEqual([], audit(lambda d: d["pairs"][0].update(finding=finding_name)))
        cover = [f"{EVIDENCE}: {SET}: disclosure audit does not cover every exercise unchanged"]
        self.assertEqual(cover, audit(lambda d: d.update(exercisesAudited=3)))
        self.assertEqual(cover, audit(lambda d: d.update(keysIdsLabelsPromptsChanged=1)))
        unnamed = [f"{EVIDENCE}: {SET}: no disclosure audit entry or fixed-order limitation names x-a1 and x-a2"]
        self.assertEqual(unnamed, audit(lambda d: d.update(pairs=[])))
        self.assertEqual(unnamed, audit(lambda d: d["pairs"][0].update(pair=["a1", "b1"])))
        self.assertEqual([], audit(lambda d: d["pairs"][0].update(pair=["a1 / a2"])))
        self.assertEqual(unnamed, audit(lambda d: d["pairs"][0].update(pair=["x-a1", "a2"])))
        self.assertEqual([f"{SET}: audited pair x-a1 / x-zz is not in the set",
                          f"{EVIDENCE}: {SET}: no disclosure audit entry or fixed-order limitation names x-a1 and x-zz"],
                         self.errors(SHARED=[("x-a1", "x-zz")]))

        def notes(mutate):
            return self.with_scope(lambda s: (mutate(s["plannedAdaptations"][SET]), s["disclosureAudit"].update(pairs=[])))
        self.assertEqual([*unnamed, f"{EVIDENCE}: {SET}: fixed-order limitation names no pair"],
                         self.errors(scope=notes(lambda n: n.append("W29 fixed-order limitation: -a2 only."))))
        self.assertEqual([], self.errors(scope=notes(lambda n: n.append("W29 fixed-order limitation: -a1 and -a2."))))
        self.assertEqual(unnamed, self.errors(scope=notes(lambda n: n.append("W29 note: -a1 and -a2."))))

    def test_span_corrections(self):
        b1 = json.loads(self.current[SET])["exercises"][2]["prompt"]
        b2 = json.loads(self.current[SET])["exercises"][3]["prompt"]
        removal = {"exercise": "x-b2", "index": 1, "start": b2.index("説明した"), "text": "説明した",
                   "reading": "せつめいした", "headword": "説明した", "sourceGloss": "explained", "russianGloss": None}
        removed = self.set_current(lambda v: v["exercises"][3]["vocabulary"]["spans"].pop(1))

        def fix(edit, spans):
            def mutate(s):
                s["spanCorrections"] = [edit]
                s["sets"][SET]["vocabularySpans"] = spans
                s["wordOmissions"]["auditedSpans"] = spans
                if edit["russianGloss"] is None:
                    del s["japaneseAdaptations"][SET][GLOSS]
            return self.with_scope(mutate)
        rationale = {SET: {RATIONALE: ["によって"]}}
        self.assertEqual([], self.errors(removed, scope=fix(removal, 6), SPAN_CORRECTIONS=[removal], ADDITIONS=rationale))
        self.assertEqual([f"{EVIDENCE}: span corrections differ from the register"],
                         self.errors(removed, scope=fix(removal, 6), SPAN_CORRECTIONS=[dict(removal, index=1)] * 2,
                                     ADDITIONS=rationale)[-1:])
        for wrong in (dict(removal, sourceGloss="explain"), dict(removal, index=5), dict(removal, exercise="x-zz")):
            self.assertEqual([f"{SET}: {wrong['exercise']}/{wrong['index']}: source span differs from the reviewed correction",
                              f"{SET}: exercises/3/vocabulary/spans: list differs"],
                             self.errors(removed, scope=fix(wrong, 6), SPAN_CORRECTIONS=[wrong], ADDITIONS=rationale))
        addition = {"exercise": "x-b1", "index": 1, "start": b1.index("説明した"), "text": "説明した",
                    "reading": "せつめいした", "headword": "説明した", "sourceGloss": None, "russianGloss": "объяснять"}
        added = self.set_current(lambda v: v["exercises"][2]["vocabulary"]["spans"].append(
            {k: addition[k] for k in ("start", "text", "reading", "headword")}
            | {"end": addition["start"] + 4, "gloss": "объяснять"}))
        added = {**added, SET: text({**json.loads(added[SET])})}
        value = json.loads(added[SET])
        span = value["exercises"][2]["vocabulary"]["spans"][1]
        value["exercises"][2]["vocabulary"]["spans"][1] = {k: span[k] for k in
                                                           ("start", "end", "text", "reading", "headword", "gloss")}
        added = {**added, SET: text(value)}
        kw = {"SPAN_CORRECTIONS": [addition]}
        self.assertEqual([], self.errors(added, scope=fix(addition, 8), **kw))
        self.assertEqual([f"{SET}: exercises/2/vocabulary/spans/1/gloss: non-learner value differs"],
                         self.errors(added, scope=fix(dict(addition, russianGloss="объяснить"), 8),
                                     SPAN_CORRECTIONS=[dict(addition, russianGloss="объяснить")]))
        for wrong in (dict(addition, index=-1), dict(addition, index=2)):
            self.assertEqual([f"{SET}: x-b1/{wrong['index']}: source span differs from the reviewed correction",
                              f"{SET}: exercises/2/vocabulary/spans: list differs"],
                             self.errors(added, scope=fix(wrong, 8), SPAN_CORRECTIONS=[wrong]))

    def test_article_links(self):
        article = lambda old, new: {**self.current, ARTICLE: self.replace(old, new)}
        targets = "(about-targets-and-perspectives.md)"
        self.assertEqual([f"{ARTICLE}: broken link articles/about-targets-and-perspectives.md"],
                         self.errors(paths=set(self.current) - {TARGETS}))
        self.assertEqual([f"{ARTICLE}: anchor on link to articles/about-targets-and-perspectives.md"],
                         self.errors(article(targets, "(about-targets-and-perspectives.md#x)")))
        self.assertEqual([f"{ARTICLE}: link label is not Russian: targets",
                          f"{EVIDENCE}: navigation text not at Russian lines 5"],
                         self.errors(article("[Цели]", "[targets]")))
        self.assertEqual([f"{ARTICLE}: links not in the target: ['articles/comparison-and-role-relations.md']"],
                         self.errors(article("статья и", "статья, [сравнение](comparison-and-role-relations.md) и")))
        self.assertEqual([f"{ARTICLE}: links not in the target: ['words/本.md']",
                          f"{EVIDENCE}: article word links present"],
                         self.errors(article("статья и", "статья, [книга](../words/本.md) и")))
        self.assertEqual([f"{EVIDENCE}: article word links present"],
                         self.errors(scope=self.scoped(wordLinks=[{"path": ARTICLE}])))
        self.assertEqual([f"{ARTICLE}: omitted links differ from the register: ['absent.md']",
                          f"{EVIDENCE}: omittedOptionalLinks differ from the register"],
                         self.errors(ARTICLE_OMITTED=[]))
        self.assertEqual([f"{EVIDENCE}: omittedOptionalLinks differ from the register"],
                         self.errors(scope=self.scoped(omittedOptionalLinks={ARTICLE: ["absent.md", "x.md"]})))
        self.assertEqual([f"{ARTICLE}: available target link omitted: articles/absent.md"],
                         self.errors(paths=set(self.current) | {"articles/absent.md"}))
        book = EN_ARTICLE.replace(b"and [site]", "and [book](../words/本.md), [site]".encode())
        self.assertEqual([f"{ARTICLE}: omitted links differ from the register: ['../words/本.md', 'absent.md']",
                          f"{ARTICLE}: available target link omitted: words/本.md",
                          f"{EVIDENCE}: optional navigation differs from the omitted target links: "
                          "[(5, '../words/本.md'), (5, 'absent.md')]",
                          f"{EVIDENCE}: article navigation has other operations",
                          f"{EVIDENCE}: article word links present"],
                         self.errors(source={**self.source, ARTICLE: book}))

    def test_article_navigation(self):
        def nav(mutate):
            return self.errors(scope=self.with_scope(lambda s: mutate(s["optionalNavigation"])))
        self.assertEqual([f"{EVIDENCE}: navigation outside the W29 paths"],
                         nav(lambda n: n.append({"path": OTHER, "operation": "kept-link"})))
        self.assertEqual([f"{EVIDENCE}: optional navigation differs from the omitted target links: [(5, 'absent.md')]",
                          f"{EVIDENCE}: article navigation has other operations"], nav(lambda n: n.pop(0)))
        self.assertEqual([f"{EVIDENCE}: kept-link navigation differs from the kept target links: "
                          "[(5, 'about-targets-and-perspectives.md')]",
                          f"{EVIDENCE}: navigation text not at Russian lines 5"],
                         nav(lambda n: n[1].update(operation="kept")))
        self.assertEqual([f"{EVIDENCE}: article navigation has other operations"],
                         nav(lambda n: n.append({"path": ARTICLE, "operation": "other", "russianLines": "1",
                                                 "russianText": "Основание"})))
        for lines in ("4", "x", "0", "-5", "12"):
            self.assertEqual([f"{EVIDENCE}: navigation text not at Russian lines {lines}"],
                             nav(lambda n: n[0].update(russianLines=lines)))
        self.assertEqual([], nav(lambda n: n[0].update(russianLines="4-6")))
        self.assertEqual([f"{EVIDENCE}: navigation text not at Russian lines 5"],
                         nav(lambda n: n[0].update(russianText="другая статья")))
        self.assertEqual([], nav(lambda n: n[0].update(russianText="отсутствующая  статья")))
        moved = {**self.current, ARTICLE: self.replace("отсутствующая статья и", "и")}
        moved = {**moved, ARTICLE: self.replace("# Основание", "# Основание: отсутствующая статья", data=moved)}
        self.assertEqual([f"{EVIDENCE}: navigation text not at Russian lines 5"], self.errors(moved))
        self.assertEqual([], self.errors(moved, scope=self.with_scope(
            lambda s: s["optionalNavigation"][0].update(russianLines="1"))))
        linked = {**self.current, ARTICLE: self.replace("отсутствующая статья", "[Цели](about-targets-and-perspectives.md)")}
        self.assertEqual([f"{EVIDENCE}: navigation text not at Russian lines 5"], self.errors(
            linked, scope=self.with_scope(lambda s: s["optionalNavigation"][0].update(
                destination="about-targets-and-perspectives.md", russianText="Цели")))[-1:])

    def test_article_japanese_and_marks(self):
        article = lambda old, new: {**self.current, ARTICLE: self.replace(old, new)}
        self.assertEqual([f"{ARTICLE}: Japanese dropped ['について']"], self.errors(article("> заметка について", "> заметка")))
        self.assertEqual([f"{ARTICLE}: Japanese added ['かえる', 'こと', '会議']"],
                         self.errors(article("# Основание", "# Основание 会議")))
        self.assertEqual([f"{ARTICLE}: Japanese added ['かえる']", f"{ARTICLE}: line 9 does not hold ['かえる', 'こと']"],
                         self.errors(article("かえる こと", "かえる")))
        self.assertEqual([f"{ARTICLE}: line 9 does not hold ['かえる', 'こと']"],
                         self.errors(article("| а | かえる こと |\n> заметка", "| а |\n> заметка かえる こと"))[-1:])
        self.assertEqual([f"{ARTICLE}: line 12 does not hold ['かえる', 'こと']"],
                         self.errors(ARTICLE_ADDITIONS={12: ["かえる", "こと"]},
                                     scope=self.with_scope(lambda s: s["japaneseAdaptations"].update(
                                         {ARTICLE: {"l12": "adds かえる and こと"}}))))
        self.assertEqual([f"{ARTICLE}: line count starting with '>' differs"],
                         self.errors(article("> заметка", "заметка")))
        self.assertEqual([f"{ARTICLE}: line count starting with '|' differs"], self.errors(article("| а |", "а |")))
        self.assertEqual([f"{ARTICLE}: line count starting with '#' differs",
                          f"{ARTICLE}: Russian heading slug 2-точка-зрения is not at line 7"],
                         self.errors(article("## 2. Точка зрения", "2. Точка зрения")))

    def test_article_solved_sentences_and_limitation(self):
        hits = self.check["article_hits"]
        ru = json.loads(self.current[SET])
        self.assertEqual({"x-b1"}, hits(RU_ARTICLE.decode(), ru))
        self.assertEqual({"x-b1"}, hits("会議において、[説明](x.md)した", ru))
        self.assertEqual(set(), hits("会議で説明した", ru))
        blank = {"id": "q", "prompt": "「雨____試合は中止だ。」", "acceptedAnswers": ["により"]}
        self.assertEqual(set(), hits("例：「雨____試合は中止だ。」", {"exercises": [blank]}))
        limitation = f"{EVIDENCE}: article limitation does not name the 1 solved sentences"
        self.assertEqual([limitation], self.errors(scope=self.with_scope(
            lambda s: s["plannedAdaptations"][ARTICLE].remove(ARTICLE_NOTE))))
        self.assertEqual([limitation], self.errors(scope=self.with_scope(
            lambda s: s["plannedAdaptations"][ARTICLE].append(ARTICLE_NOTE))))
        self.assertEqual([limitation], self.errors(scope=self.with_scope(
            lambda s: s["plannedAdaptations"][ARTICLE].append("W29 fixed-order limitation: -b1 and -b2."))))
        quoted = self.prompt_both(3, "会議で計画____説明した。「会議において説明した」")
        self.assertEqual({"x-b1", "x-b2"}, hits(RU_ARTICLE.decode(), json.loads(quoted["current"][SET])))
        self.assertEqual([f"{EVIDENCE}: article limitation does not name the 2 solved sentences"],
                         self.errors(**quoted))
        both = self.with_scope(lambda s: s["plannedAdaptations"].update(
            {ARTICLE: ["W29: authored", "W29 fixed-order limitation: the article prints -b1 and -b2."]}))
        self.assertEqual([], self.errors(**quoted, scope=both))
        unsolved = {**self.current, ARTICLE: self.replace("会議において説明した。", "会議で説明した。")}
        self.assertEqual([f"{ARTICLE}: Japanese dropped ['会議において説明した']",
                          f"{ARTICLE}: Japanese added ['かえる', 'こと', '会議で説明した']",
                          f"{ARTICLE}: article prints other solved sentences than the target",
                          f"{EVIDENCE}: article limitation does not name the 0 solved sentences"],
                         self.errors(unsolved))
        source = {**self.source, ARTICLE: self.replace("会議において説明した。", "会議で説明した。", data=self.source)}
        self.assertEqual([f"{EVIDENCE}: article limitation does not name the 0 solved sentences"],
                         self.errors(unsolved, source=source))

    def test_slugs(self):
        slug, slugs = self.check["slug"], self.check["slugs"]
        self.assertEqual("2-точка-зрения", slug("## 2. Точка зрения"))
        self.assertEqual("a_b-c-d", slug("### A_b-c (d)!"))
        self.assertEqual("основание-сфера", slug("# Основание, сфера"))
        self.assertEqual({"основание", "1-сфера", "2-точка-зрения"}, slugs(RU_ARTICLE.decode()))
        self.assertEqual({"basis", "1-field", "2-viewpoint"}, slugs(EN_ARTICLE.decode().replace("\r", "")))

    def test_inbound_restoration_records(self):
        def rest(mutate):
            return self.errors(scope=self.with_scope(lambda s: mutate(s["inboundRestorations"])))
        count = f"{EVIDENCE}: inbound restorations differ from the register"
        differs = lambda p, sl: f"{EVIDENCE}: {p}:{sl}: inbound restoration record differs from the register"
        self.assertEqual([count, differs(COMPARISON, 2)], rest(lambda r: r.pop(2)))
        self.assertEqual([count, differs(COMPARISON, 2)], rest(lambda r: r.append(dict(r[2]))))
        self.assertEqual([count, differs(TARGETS, 3), f"{ARTICLE}: Russian heading slug 2-точка-зрения is not at line 0"],
                         rest(lambda r: r.pop(0)))
        for key, value in (("fragmentDecision", "kept"), ("russianSlugThatWouldExist", "2-x"), ("label", "x"),
                           ("operation", "added"), ("russianLine", 5), ("destination", "x.md")):
            self.assertEqual([differs(TARGETS, 3)], rest(lambda r: r[0].update({key: value})), key)
        self.assertEqual([], rest(lambda r: r.reverse()))
        anchor = f"{EVIDENCE}: anchor decision is not no-anchor for the restored fragments"
        for decision in ({"decision": "keep", "sourceFragments": ["2-viewpoint", "1-field"]},
                         {"decision": "no-anchor", "sourceFragments": ["1-field", "2-viewpoint"]},
                         {"decision": "no-anchor", "sourceFragments": ["2-viewpoint", "1-field", None]}, {}):
            self.assertEqual([anchor], self.errors(scope=self.scoped(anchorDecision=decision)))

    def test_inbound_restoration_sources_and_headings(self):
        def source(path, old, new):
            return {**self.source, path: self.replace(old, new, path=path, data=self.source)}
        self.assertEqual([f"{TARGETS}: target line 3 has no link with fragment 2-viewpoint"],
                         self.errors(source=source(TARGETS, "#2-viewpoint", "#2-view")))
        self.assertEqual([f"{COMPARISON}: target line 2 has no link with fragment None"],
                         self.errors(source=source(COMPARISON, "viewpoint.md)", "viewpoint.md#1-field)")))
        self.assertEqual([f"{TARGETS}: target line 4 has no link with fragment 1-field"],
                         self.errors(source=source(TARGETS, "\r\nand the", " and the")))
        self.assertEqual([f"{ARTICLE}: target heading slug 2-viewpoint not found"],
                         self.errors(source=source(ARTICLE, "## 2. Viewpoint", "## 2. Views")))
        heading = lambda at: self.with_scope(lambda s: s["inboundRestorations"][0].update(russianHeadingLine=at))
        for at, shown in ((3, 3), (0, 0), ("7", 0), (99, 99), (1, 1)):
            self.assertEqual([f"{ARTICLE}: Russian heading slug 2-точка-зрения is not at line {shown}"],
                             self.errors(scope=heading(at)), at)

    def test_inbound_restoration_bytes(self):
        def nav(mutate):
            return self.errors(scope=self.with_scope(lambda s: mutate(s["optionalNavigation"])))
        navigation = f"{EVIDENCE}: {TARGETS}: navigation records differ from the restorations"
        for key, value in (("russianLines", "5"), ("operation", "restored-link"), ("destination", "x.md"),
                           ("sourceLine", 5)):
            self.assertEqual([navigation], nav(lambda n: n[2].update({key: value})), key)
        self.assertEqual([navigation], nav(lambda n: n.pop(3)))
        self.assertEqual([f"{EVIDENCE}: {COMPARISON}: navigation records differ from the restorations"],
                         nav(lambda n: n.append(dict(n[4]))))
        inbound = lambda old, new, path=TARGETS: {**self.current, path: self.replace(old, new, path=path)}
        other = f"{TARGETS}: lines other than [4] differ from the accepted bytes"
        self.assertEqual([other], self.errors(inbound("# Цели", "# Цели!")))
        self.assertEqual([other, f"{TARGETS}: line 4 is not the restored links without an anchor",
                          f"{TARGETS}: line 4 differs beyond the restored links"],
                         self.errors(inbound("Введение.\n", "Введение.\n\n")))
        self.assertEqual([other], self.errors(inbound(f"({DEST}).\n", f"({DEST}).\nЕщё.\n")))
        self.assertEqual([other], self.errors(inbound(f"({DEST}).\n", f"({DEST}).\n\n")))
        self.assertEqual([f"{COMPARISON}: lines other than [2] differ from the accepted bytes",
                          f"{COMPARISON}: line 2 is not the restored links without an anchor"],
                         self.errors(inbound(f"См. [{LABEL}]({DEST}).", f"См. {LABEL}.", path=COMPARISON)))
        restored = f"{TARGETS}: line 4 is not the restored links without an anchor"
        beyond = f"{TARGETS}: line 4 differs beyond the restored links"
        self.assertEqual([restored, beyond], self.errors(inbound(f"[{SECTION}]({DEST})", f"[{SECTION}]({DEST}#1-сфера)")))
        self.assertEqual([restored], self.errors(inbound(f"[{SECTION}]({DEST})", SECTION)))
        self.assertEqual([restored, beyond], self.errors(inbound(f"[{SECTION}]({DEST})", f"[{SECTION}](other.md)")))
        self.assertEqual([restored, beyond],
                         self.errors(inbound(f"[{LABEL}]({DEST}) и [{SECTION}]({DEST})",
                                             f"[{SECTION}]({DEST}) и [{LABEL}]({DEST})")))
        self.assertEqual([beyond], self.errors(inbound("См. [", "Смотрите [")))
        image_old = f"# Сравнение\nСм. {LABEL} ![{LABEL}]({DEST}).\n".encode()
        image_new = f"# Сравнение\nСм. [{LABEL}]({DEST}) ![{LABEL}]({DEST}).\n".encode()
        self.assertEqual([], self.errors(
            {**self.current, COMPARISON: image_new}, base={**self.base, COMPARISON: image_old},
            scope=self.with_scope(lambda s: s["priorRussian"][COMPARISON].update(
                {"gitBlob": blob(image_old), "rawSha256": h(image_old)}))))
        prior = f"{EVIDENCE}: {TARGETS}: prior Russian bytes differ from the base"
        for key in ("gitBlob", "rawSha256"):
            self.assertEqual([prior], self.errors(scope=self.with_scope(
                lambda s: s["priorRussian"][TARGETS].update({key: "0" * 40}))), key)
        self.assertEqual([prior], self.errors(scope=self.with_scope(lambda s: s["priorRussian"].pop(TARGETS))))

    def test_ledger_new_records(self):
        self.assertEqual([f"{ARTICLE}: ledger record missing"],
                         self.ledger_errors(records={p: r for p, r in self.records.items() if p != ARTICLE}))
        self.assertEqual([f"{ARTICLE}: base ledger status differs from the W29 scope"],
                         self.ledger_errors(base_records={**self.base_records, ARTICLE: self.records[ARTICLE]}))
        cases = [(dict(ruRawSha256="0"), "ledger ruRawSha256 differs"),
                 (dict(ruGitRawSha256="0"), "ledger ruGitRawSha256 differs"),
                 (dict(ruSha256="0"), "ledger LF Russian hash differs"),
                 (dict(reviewStatus="pending"), "ledger record is not accepted and complete"),
                 (dict(coverage="partial"), "ledger record is not accepted and complete"),
                 (dict(reviewEvidence=[]), "W29 evidence missing"),
                 (dict(sourceCommit="0" * 40), "ledger source commit differs"),
                 (dict(sourceRawSha256="0"), "ledger raw source hash differs"),
                 (dict(sourceSha256="0"), "ledger LF source hash differs"),
                 (dict(adaptations=["W27: authored"]), "W29 adaptation missing"),
                 (dict(adaptations=[]), "W29 adaptation missing"),
                 (dict(omittedOptionalLinks=[]), "omittedOptionalLinks differ from the audited omissions")]
        for change, message in cases:
            self.assertEqual([f"{ARTICLE}: {message}"], self.ledger_errors(self.with_record(ARTICLE, **change)),
                             change)
        self.assertEqual([f"{SET}: omittedOptionalLinks differ from the audited omissions"],
                         self.ledger_errors(self.with_record(SET, omittedOptionalLinks=["absent.md"])))
        records = deepcopy(self.records)
        del records[SET]["omittedOptionalLinks"]
        self.assertEqual([], self.ledger_errors(records))
        records[ARTICLE]["sourceRawSha256"] = h(self.source[ARTICLE].replace(b"\r\n", b"\n"))
        self.assertEqual([f"{ARTICLE}: ledger raw source hash differs"], self.ledger_errors(records))

    def test_ledger_restored_records(self):
        self.assertEqual([f"{TARGETS}: base ledger status differs from the W29 scope"],
                         self.ledger_errors(base_records={p: r for p, r in self.base_records.items() if p != TARGETS}))
        old = self.base_records[TARGETS]
        cases = [(dict(adaptations=["W29: restored link"]),
                  ["base adaptations not preserved as a prefix", "one W29 adaptation expected"]),
                 (dict(adaptations=old["adaptations"]), ["one W29 adaptation expected"]),
                 (dict(adaptations=old["adaptations"] + ["W29: a", "W29: b"]), ["one W29 adaptation expected"]),
                 (dict(adaptations=old["adaptations"] + ["W30: a"]), ["one W29 adaptation expected"]),
                 (dict(reviewEvidence=[EVIDENCE]),
                  ["base reviewEvidence not preserved as a prefix", "W29 evidence is not the one added review evidence"]),
                 (dict(reviewEvidence=old["reviewEvidence"] + [EVIDENCE, "x.json"]),
                  ["W29 evidence is not the one added review evidence"]),
                 (dict(reviewEvidence=old["reviewEvidence"] + ["x.json", EVIDENCE]),
                  ["W29 evidence is not the one added review evidence"]),
                 (dict(omittedOptionalLinks=[DEST, "other.md"]), [f"omittedOptionalLinks do not drop only {DEST}"]),
                 (dict(omittedOptionalLinks=[]), [f"omittedOptionalLinks do not drop only {DEST}"]),
                 (dict(omittedOptionalLinks=["other.md", "x.md"]), [f"omittedOptionalLinks do not drop only {DEST}"]),
                 (dict(notes="x"), ["other ledger fields changed"]),
                 (dict(kind="article"), ["other ledger fields changed"])]
        for change, messages in cases:
            self.assertEqual([f"{TARGETS}: {m}" for m in messages],
                             self.ledger_errors(self.with_record(TARGETS, **change)), change)
        base = deepcopy(self.base_records)
        base[TARGETS]["omittedOptionalLinks"] = ["other.md"]
        self.assertEqual([f"{TARGETS}: omittedOptionalLinks do not drop only {DEST}"], self.ledger_errors(base_records=base))
        base[TARGETS]["notes"] = "x"
        self.assertEqual([f"{TARGETS}: omittedOptionalLinks do not drop only {DEST}",
                          f"{TARGETS}: other ledger fields changed"], self.ledger_errors(base_records=base))

    def test_ledger_records_outside_w29(self):
        outside = f"{BOOK}: ledger record outside W29 changed"
        self.assertEqual([outside], self.ledger_errors(self.with_record(BOOK, reviewStatus="pending")))
        self.assertEqual([outside], self.ledger_errors({p: r for p, r in self.records.items() if p != BOOK}))
        self.assertEqual(["words/x.md: ledger record outside W29 changed"],
                         self.ledger_errors({**self.records, "words/x.md": {"path": "words/x.md"}}))
        self.assertEqual([], self.errors(records={}, base_records={}))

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
        self.assertEqual(({"grammar/x.json": "aaa", BOOK: "bbb"}, {"grammar/x.json": b"abc", BOOK: b"de"}), (oids, blobs))
        self.assertEqual(["git", "cat-file", "--batch"], calls[1][0])
        self.assertEqual(b"aaa\nbbb\n", calls[1][1])
        with patch("subprocess.check_output", output):
            calls.clear()
            self.assertEqual(({"grammar/x.json": "aaa", BOOK: "bbb"}, {}), self.check["tree"]("rev", ["kanji/"]))
            self.assertEqual({"grammar/x.json": b"abc"}, self.check["tree"]("rev", ["grammar/x.json"])[1])
        self.assertEqual(3, len(calls))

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

        wanted = tuple(sorted([ARTICLE, SET, TARGETS, COMPARISON]) + ["grammar/", EVIDENCE, W23, W27])
        with patch.dict(self.globals, tree=tree, git=lambda *args: lookup(objects, args), **self.declared):
            self.assertEqual((0, False, []), invoke())
            self.assertEqual({("resolved", wanted), (base, wanted),
                              (self.check["SOURCE"], tuple(sorted([ARTICLE, SET, TARGETS, COMPARISON]) + ["grammar/"]))},
                             set(requests))
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "report.json"
                self.assertEqual((0, True, []), invoke("--ledger", "--output", str(output)))
                report = json.loads(output.read_text(encoding="utf8"))
            self.assertEqual(("resolved", True, ["restore-link", "author", "restore-link", "author"]),
                             (report["revision"], report["verifiedLedger"],
                              [r["decision"] for r in report["records"].values()]))
            with redirect_stdout(io.StringIO()) as printed:
                self.check["main"](["--revision", "candidate"])
            self.assertEqual({"author": 2, "restore-link": 2}, json.loads(printed.getvalue())["decisions"])
            trees["resolved"] = {**current, BOOK: b"x"}
            self.assertEqual((1, False, [f"{BOOK}: change outside the W29 scope"]), invoke())
            self.assertEqual((1, False, [f"{BOOK}: change outside the W29 scope"]), invoke("--ledger"))
            for scope in ({**current, EVIDENCE: js({})}, {k: v for k, v in current.items() if k != EVIDENCE}):
                trees["resolved"] = scope
                self.assertIn(f"{EVIDENCE}: Japanese adaptations name other paths", invoke()[2])
            trees["resolved"] = current
            objects[tracking] = ledger(self.with_record(BOOK, reviewStatus="pending"))
            self.assertEqual((1, False, [f"{BOOK}: ledger record outside W29 changed"]), invoke("--ledger"))
            self.assertEqual((0, False, []), invoke())
            objects[tracking] = ledger(self.records)
            objects[("show", f"{base}:docs/translation-tracking.json")] = ledger(
                {**self.base_records, BOOK: {"path": BOOK, "reviewStatus": "pending"}})
            self.assertEqual((1, False, [f"{BOOK}: ledger record outside W29 changed"]), invoke("--ledger"))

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
        self.assertEqual([f"{TARGETS}: missing W29 file", f"{ARTICLE}: missing W29 file",
                          f"{COMPARISON}: missing W29 file", f"{SET}: missing W29 file"], summary["errors"])

    def test_main_reports_a_loader_result(self):
        def loader(revision, ledger):
            seen.append((revision, ledger))
            return {"records": {"a": {"decision": "author"}}, "errors": errors}
        for errors, flags, expected in (([], [], (0, False)), ([], ["--ledger"], (0, True)),
                                        (["x: y"], ["--ledger"], (1, False))):
            seen = []
            with redirect_stdout(io.StringIO()) as output:
                rc = self.check["main"](flags, loader=loader)
            summary = json.loads(output.getvalue())
            self.assertEqual((expected, "HEAD", errors, {"author": 1}, [("HEAD", "--ledger" in flags)]),
                             ((rc, summary["verifiedLedger"]), summary["revision"], summary["errors"],
                              summary["decisions"], seen))

    def test_named_and_audited_helpers(self):
        named, audited = self.check["named"], self.check["audited"]
        ids = ["x-a1", "x-a2", "x-a10", "x-b1"]
        with patch.dict(self.globals, PREFIX="x-"):
            self.assertEqual({"x-a1", "x-b1"}, named(ids, "W29 fixed-order limitation: -a1 and x-b1."))
            self.assertEqual(set(), named(ids, "W29 fixed-order limitation: -a1x, y-a1, a1 and -a1-z."))
            self.assertEqual({"x-a10"}, named(ids, "(-a10)"))
            data = {"exercises": [{"id": i} for i in ids]}
            self.assertEqual({"x-a1", "x-a2"}, audited(data, {"pair": ["a1", "a2"]}))
            self.assertEqual({"x-a1", "x-a2", "x-b1"}, audited(data, {"pair": ["a1 / a2", " b1 "]}))
            self.assertEqual(set(), audited(data, {"pair": ["x-a1", "zz"]}))
            self.assertEqual(set(), audited(data, {}))


if __name__ == "__main__":
    unittest.main()
