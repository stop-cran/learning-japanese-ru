"""Exercise the W21 proof on small source/base/current blob maps."""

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


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w21-closure-check.py"
ARTICLE = "articles/japanese-nouns-and-basic-particles.md"
SET = "grammar/basic-particles.json"
ADJ, VERB = "articles/japanese-adjective-foundations.md", "articles/japanese-verb-foundations.md"
NUM = "articles/numbers-and-counters.md"
BOOK, READ, SCHOOL, GO = "words/本.md", "words/読む.md", "words/学校.md", "words/行く.md"
FLAT = "Существительные и базовые частицы"


def h(data):
    return sha256(data).hexdigest()


def js(value):
    return json.dumps(value, ensure_ascii=False).encode()


def span(start, end, text, reading, gloss, word=None):
    value = {"start": start, "end": end, "text": text, "reading": reading, "headword": text, "gloss": gloss}
    if word:
        value["word"] = word
    return value


class W21ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.check = runpy.run_path(str(SCRIPT))
        cls.globals = cls.check["audit"].__globals__

    def setUp(self):
        def particle_set(russian):
            t = (lambda en, ru: ru) if russian else (lambda en, ru: en)
            book = span(0, 1, "本", "ほん", t("book", "книга"), None if russian else "本")
            return {"id": "basic", "title": t("Particles", "Частицы"), "introductionGroups": [
                {"id": "basic-a", "title": t("Objects", "Объект"),
                 "next": [{"groupId": "basic-bridge", "importance": 1, "reason": t("Go on.", "Дальше.")}]},
                {"id": "basic-bridge", "title": t("Bridge", "Мост"), "next": [] if russian else [
                    {"groupId": "topic-later", "importance": 1, "reason": "Later."}]}],
                "exercises": [
                    {"id": "e1", "group": "basic-a", "prompt": "本____読む", "answer": "o1", "acceptedAnswers": ["を"],
                     "explanation": t("を marks 本 as what is read.", "を показывает, что 本 — то, что читают."),
                     "options": [{"id": "o1", "text": "を", "label": "を", "rationale": t("Right.", "Верно.")}],
                     "vocabulary": {"spans": [book, span(5, 7, "読む", "よむ", t("read", "читать"), "読む")]}},
                    {"id": "e2", "group": "basic-bridge", "prompt": "学校____行く", "answer": "o1",
                     "acceptedAnswers": ["に", "へ"], "explanation": t("に marks the goal.", "に отмечает цель."),
                     "options": [{"id": "o1", "text": "に", "label": "に", "rationale": t("Right.", "Верно.")}],
                     "vocabulary": {"spans": [span(0, 2, "学校", "がっこう", t("school", "школа"), "学校"),
                                              span(6, 8, "行く", "いく", t("go", "идти"), "行く")]}}]}
        self.ru_set = particle_set(True)
        evidence = self.check["EVIDENCE"]
        source_commit, prior_commit = self.check["SOURCE"], self.check["PRIOR_SOURCE"]
        self.source = {
            ARTICLE: ("# Nouns\r\n\r\n| 本 | book |\r\n> Note: 本を読む.\r\nSee [verbs](japanese-verb-foundations.md#te), "
                      "[topics](wa-ga-mo-topic-and-inclusion.md) and [book](../words/本.md).\r\n").encode(),
            SET: js(particle_set(False)),
            ADJ: b"# Adjectives\r\nSee [nouns](japanese-nouns-and-basic-particles.md#when).\r\n",
            VERB: b"Noun phrases: [nouns](japanese-nouns-and-basic-particles.md).\r\n# Verbs\r\n"}
        self.prior = {NUM: b"# Numbers\r\nText.\r\nSee [particles](japanese-nouns-and-basic-particles.md).\r\n"}
        self.base = {
            ADJ: f"# Прилагательные\nПодробнее — в теме «{FLAT}».\n".encode(),
            VERB: f"Именные группы разбираются в теме «{FLAT}».\n# Глаголы\n".encode(),
            NUM: f"# Числа\nТекст.\nразбираются в теме «{FLAT}».\n".encode(),
            BOOK: "# 本\n本を読む — читать книгу.\n".encode(), READ: "# 読む\nКнигу читают.\n".encode(),
            SCHOOL: "# 学校\n学校です。\n".encode(), GO: "# 行く\n海に行く。\n".encode()}
        linked = f"[{FLAT}](japanese-nouns-and-basic-particles.md)"
        self.current = {**self.base, **{p: self.base[p].decode().replace(FLAT, linked).encode() for p in (ADJ, VERB, NUM)},
            ARTICLE: ("# Существительные\n\n| 本 | книга |\n> Заметка: 本を読む.\nСм. [глаголы]"
                      "(japanese-verb-foundations.md) и [книга](../words/本.md); темы — позже.\n").encode(),
            SET: js(self.ru_set)}
        self.changed = {ARTICLE, SET, ADJ, VERB, NUM, "manifest.json", "docs/translation-tracking.json", evidence}
        self.scope = {"wordOmissions": {"entries": [{"exercise": "e1", "span": 0, "word": "本", "status": "reveal"}]}}

        def record(p, commit, src, ru, adaptations, review, **extra):
            return {"path": p, "sourceCommit": commit, "sourceRawSha256": h(src),
                    "sourceSha256": h(src.replace(b"\r\n", b"\n")), "ruRawSha256": h(ru), "ruGitRawSha256": h(ru),
                    "ruSha256": h(ru), "reviewStatus": "accepted", "coverage": "complete",
                    "adaptations": adaptations, "reviewEvidence": review, **extra}
        name = "japanese-nouns-and-basic-particles.md"
        self.base_records = {
            ADJ: record(ADJ, source_commit, self.source[ADJ], self.base[ADJ], ["W19: a"], ["w19"],
                        omittedOptionalLinks=[name, "x.md"]),
            VERB: record(VERB, source_commit, self.source[VERB], self.base[VERB], ["W19: v"], ["w19"],
                         omittedOptionalLinks=["../words/来る.md", name]),
            NUM: record(NUM, prior_commit, self.prior[NUM], self.base[NUM], ["old"], ["168"]),
            BOOK: {"path": BOOK, "reviewStatus": "accepted"}}
        restored, batch = "W21: restored the topic link", self.check["BATCH_168"]
        self.records = {
            BOOK: dict(self.base_records[BOOK]),
            ARTICLE: record(ARTICLE, source_commit, self.source[ARTICLE], self.current[ARTICLE], ["W21: authored"],
                            [evidence], omittedOptionalLinks=["wa-ga-mo-topic-and-inclusion.md"]),
            SET: record(SET, source_commit, self.source[SET], self.current[SET], ["W21: authored"], [evidence]),
            ADJ: record(ADJ, source_commit, self.source[ADJ], self.current[ADJ], ["W19: a", restored],
                        ["w19", evidence], omittedOptionalLinks=["x.md"]),
            VERB: record(VERB, source_commit, self.source[VERB], self.current[VERB], ["W19: v", restored],
                         ["w19", evidence], omittedOptionalLinks=["../words/来る.md"]),
            NUM: record(NUM, prior_commit, self.prior[NUM], self.current[NUM], ["old", batch], ["168", evidence])}
        self.declared = {
            "SETS": {SET: 2}, "INBOUND": {ADJ: (2, source_commit), VERB: (1, source_commit), NUM: (3, prior_commit)},
            "ARTICLE_OMITTED": ["wa-ga-mo-topic-and-inclusion.md"], "DROPPED_NEXT": {SET: {"basic-bridge": "topic-later"}},
            "JAPANESE_ADAPTATIONS": {}, "WORD_OMISSIONS": {SET: {"e1": {0: "本"}}},
            "KEPT_SCAN_HITS": {("e2", 1, 2, "に行"), ("e2", 1, 2, "に行く")}}

    def audit(self, current=None, *, base=None, source=None, prior=None, paths=None, changed=None, scope=None,
              records=None, base_records=None, ledger=False, **declared):
        current = self.current if current is None else current
        with patch.dict(self.globals, {**self.declared, **declared}):
            return self.check["audit"](
                self.base if base is None else base, self.source if source is None else source,
                self.prior if prior is None else prior, current, set(current) if paths is None else paths,
                self.changed if changed is None else changed, self.scope if scope is None else scope,
                (self.records if records is None else records) if ledger else None,
                (self.base_records if base_records is None else base_records) if ledger else None)

    def errors(self, *args, **kwargs):
        return self.audit(*args, **kwargs)["errors"]

    def set_current(self, mutate):
        value = deepcopy(self.ru_set)
        mutate(value)
        return {**self.current, SET: js(value)}

    def source_set(self, mutate):
        value = json.loads(self.source[SET])
        mutate(value)
        return {**self.source, SET: js(value)}

    def text(self, path, old, new, blobs=None):
        blobs = self.current if blobs is None else blobs
        value = blobs[path].decode()
        self.assertIn(old, value)
        return {**blobs, path: value.replace(old, new, 1).encode()}

    def assertError(self, expected, errors):
        self.assertTrue(any(expected in e for e in errors), f"{expected!r} not in {errors}")

    def test_fixture_passes_with_and_without_ledger(self):
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual([], self.errors(ledger=True))
        rows = report["records"]
        self.assertEqual((2, 4, 3, 1, 2), tuple(rows[SET][k] for k in (
            "exercises", "sourceWordLinks", "keptWordLinks", "omittedWordLinks", "adjudicatedScanHits")))
        self.assertEqual(({"basic-bridge": "topic-later"}, ["basic-a->basic-bridge"]),
                         (rows[SET]["droppedNext"], rows[SET]["keptNext"]))
        self.assertEqual((["../words/本.md", "japanese-verb-foundations.md"], ["wa-ga-mo-topic-and-inclusion.md"]),
                         (rows[ARTICLE]["links"], rows[ARTICLE]["omittedOptionalLinks"]))
        self.assertEqual([("inbound-link", 2), ("inbound-link", 1), ("inbound-link", 3)],
                         [(rows[p]["decision"], rows[p]["line"]) for p in (ADJ, VERB, NUM)])

    def test_changes_outside_scope_and_file_status(self):
        self.assertEqual([f"{BOOK}: change outside the W21 scope"], self.errors(changed=self.changed | {BOOK}))
        self.assertEqual([], self.errors(changed=self.changed | {"tools/test_w21_closure.py",
                                                                 "docs/translation-batches/w21-review-001.md"}))
        self.assertEqual([f"{VERB}: missing W21 file"],
                         self.errors({p: d for p, d in self.current.items() if p != VERB}))
        self.assertEqual([f"{NUM}: missing target file"], self.errors(prior={}))
        self.assertEqual([f"{ADJ}: Russian file is not LF-only"], self.errors(self.text(ADJ, "\n", "\r\n")))
        self.assertEqual([f"{ARTICLE}: new/existing status differs from the W21 scope"],
                         self.errors(base={**self.base, ARTICLE: b"old"}))
        self.assertEqual([f"{ADJ}: new/existing status differs from the W21 scope"],
                         self.errors(base={p: d for p, d in self.base.items() if p != ADJ}))

    def test_word_omission_register_matches_scope_and_target(self):
        evidence = self.check["EVIDENCE"]
        entry = {"exercise": "e1", "span": 1, "word": "読む"}
        self.assertEqual([f"{evidence}: word omissions differ from the checker register"],
                         self.errors(scope={"wordOmissions": {"entries": [entry]}}))
        self.assertEqual([f"{evidence}: word omissions differ from the checker register"], self.errors(scope={}))
        twice = self.scope["wordOmissions"]["entries"] * 2
        self.assertEqual([f"{evidence}: duplicate word omission"],
                         self.errors(scope={"wordOmissions": {"entries": twice}}))
        errors = self.errors(scope={"wordOmissions": {"entries": [{"exercise": "e1", "span": 0, "word": "読む"}]}},
                             WORD_OMISSIONS={SET: {"e1": {0: "読む"}}})
        self.assertIn(f"{SET}: e1/0: target span is not a 読む word link", errors)
        self.assertError("exercises/0/vocabulary/spans/0: keys differ", errors)
        self.assertEqual([f"{SET}: e9/0: target span is not a 本 word link",
                          f"{SET}: exercises/0/vocabulary/spans/0: keys differ"],
                         self.errors(scope={"wordOmissions": {"entries": [{"exercise": "e9", "span": 0, "word": "本"}]}},
                                     WORD_OMISSIONS={SET: {"e9": {0: "本"}}}))
        kept = self.set_current(lambda s: s["exercises"][0]["vocabulary"]["spans"][0].update(word="本"))
        self.assertEqual([f"{SET}: exercises/0/vocabulary/spans/0: keys differ"] +
                         [f"{SET}: e1/0: kept word link card line 2 contains {f}" for f in ("を読", "を読む", "本を")],
                         self.errors(kept))
        dropped = self.set_current(lambda s: s["exercises"][1]["vocabulary"]["spans"][0].pop("word"))
        self.assertEqual([f"{SET}: exercises/1/vocabulary/spans/0: keys differ"], self.errors(dropped))
        second = self.set_current(lambda s: s["exercises"][0]["vocabulary"]["spans"][1].pop("word"))
        both = self.scope["wordOmissions"]["entries"] + [entry]
        self.assertEqual([], self.errors(second, scope={"wordOmissions": {"entries": both}},
                                         WORD_OMISSIONS={SET: {"e1": {0: "本", 1: "読む"}}}))

    def test_projection_preserves_non_learner_values_and_japanese(self):
        def first(mutate):
            return self.set_current(lambda s: mutate(s["exercises"][0]))
        self.assertEqual([f"{SET}: exercises/0/acceptedAnswers/0: non-learner value differs"],
                         self.errors(first(lambda e: e.update(acceptedAnswers=["が"]))))
        self.assertEqual([f"{SET}: exercises/0/vocabulary/spans/1/start: non-learner value differs"],
                         self.errors(first(lambda e: e["vocabulary"]["spans"][1].update(start=6))))
        self.assertEqual([f"{SET}: exercises/0/vocabulary/spans/1/start: non-learner value differs"],
                         self.errors(first(lambda e: e["vocabulary"]["spans"][1].update(start=5.0))))
        self.assertEqual([f"{SET}: exercises/0/explanation: learner text is not Russian"],
                         self.errors(first(lambda e: e.update(explanation="を показывает object 本."))))
        self.assertEqual([f"{SET}: exercises/0/explanation: Japanese dropped ['本']"],
                         self.errors(first(lambda e: e.update(explanation="を показывает, что читают."))))
        self.assertEqual([f"{SET}: exercises/0/options: list differs"],
                         self.errors(first(lambda e: e["options"].append({}))))
        self.assertEqual([f"{SET}: exercises/0: keys differ"],
                         self.errors(first(lambda e: e.update(prompt=e.pop("prompt")))))
        adapted = first(lambda e: e.update(explanation="を показывает, что читают."))
        self.assertEqual([], self.errors(adapted, JAPANESE_ADAPTATIONS={SET: {"exercises/0/explanation": ["本"]}}))
        self.assertEqual([f"{SET}: registered Japanese adaptation unused or changed"],
                         self.errors(JAPANESE_ADAPTATIONS={SET: {"exercises/0/explanation": ["本"]}}))

    def test_next_drop_and_counts(self):
        self.assertEqual([f"{SET}: basic-bridge: target next differs from the registered drop"],
                         self.errors(DROPPED_NEXT={SET: {"basic-bridge": "other"}}))
        other = {**self.current, "grammar/later.json": js({"introductionGroups": [{"id": "topic-later", "next": []}]})}
        self.assertEqual([f"{SET}: basic-bridge: dropped next topic-later is available"], self.errors(other))
        self.assertIn(f"{SET}: registered group missing",
                      self.errors(DROPPED_NEXT={SET: {"basic-bridge": "topic-later", "gone": "x"}}))
        kept = self.set_current(lambda s: s["introductionGroups"][1].update(
            next=[{"groupId": "topic-later", "importance": 1, "reason": "Позже."}]))
        errors = self.errors(kept)
        self.assertIn(f"{SET}: basic-bridge: next topic-later is not available", errors)
        missing = self.set_current(lambda s: s["introductionGroups"][0]["next"][0].update(groupId="absent"))
        source = self.source_set(lambda s: s["introductionGroups"][0]["next"][0].update(groupId="absent"))
        self.assertEqual([f"{SET}: basic-a: next absent is not available"], self.errors(missing, source=source))
        self.assertEqual([f"{SET}: exercise count is not 3"], self.errors(SETS={SET: 3}))

    def test_answer_fragment_scan(self):
        self.assertEqual({"校に", "学校に", "に行", "に行く"}, self.check["fragments"]("学校____行く", ["に"]))
        self.assertEqual({"を読", "を読む", "本を"}, self.check["fragments"]("本____読む", ["を"]))
        self.assertEqual(set(), self.check["fragments"]("____。", ["を"]))
        revealing = self.text(READ, "Книгу читают.", "本を読む。")
        self.assertEqual([f"{SET}: e1/1: kept word link card line 2 contains {f}" for f in ("を読", "を読む", "本を")],
                         self.errors(revealing))
        self.assertEqual([f"{SET}: e2/0: kept word link card line 2 contains {f}" for f in ("学校へ", "校へ")],
                         self.errors(self.text(SCHOOL, "学校です", "学校へ")))
        self.assertEqual([f"{SET}: registered scan hit no longer occurs"],
                         self.errors(self.text(GO, "海に行く", "海へ")))
        self.assertEqual([], self.errors(self.text(BOOK, "本を読む", "本を読む本を")))
        self.assertEqual([f"{SET}: e1/1: word card {READ} missing"],
                         self.errors({p: d for p, d in self.current.items() if p != READ},
                                     base={p: d for p, d in self.base.items() if p != READ}))
        twice = self.set_current(lambda s: s["exercises"][1].update(prompt="学校____行く____"))
        source = self.source_set(lambda s: s["exercises"][1].update(prompt="学校____行く____"))
        self.assertEqual([f"{SET}: e2: prompt has no single blank"], self.errors(twice, source=source))

    def test_article_links_and_structure(self):
        def article(old, new):
            return self.errors(self.text(ARTICLE, old, new))
        self.assertEqual([f"{ARTICLE}: broken link articles/absent.md",
                          f"{ARTICLE}: links not in the target: ['articles/absent.md']"],
                         article("; темы", "; [темы](absent.md)"))
        self.assertEqual([f"{ARTICLE}: anchor on link to {VERB}"],
                         article("foundations.md)", "foundations.md#te)"))
        self.assertEqual([f"{ARTICLE}: link label is not Russian: verbs"], article("[глаголы]", "[verbs]"))
        self.assertEqual([], article("[книга]", "[本]"))
        self.assertEqual([], article("; темы", "; [словарь](https://jisho.org/word/本), [почта](mailto:a@b.c), темы"))
        self.assertEqual([f"{ARTICLE}: omitted links differ from the register: "
                          "['../words/本.md', 'wa-ga-mo-topic-and-inclusion.md']",
                          f"{ARTICLE}: available target link omitted: {BOOK}"],
                         article(" и [книга](../words/本.md)", " и книга"))
        self.assertEqual([f"{ARTICLE}: omitted links differ from the register: ['wa-ga-mo-topic-and-inclusion.md']"],
                         self.errors(ARTICLE_OMITTED=[]))
        topic = {**self.current, "articles/wa-ga-mo-topic-and-inclusion.md": b"# x\n"}
        self.assertEqual([f"{ARTICLE}: available target link omitted: articles/wa-ga-mo-topic-and-inclusion.md"],
                         self.errors(topic))
        self.assertEqual([f"{ARTICLE}: Japanese dropped ['本を読む']"], article("本を読む", "читать"))
        for mark, old, new in (("#", "\n\n|", "\n## Ещё\n|"), ("|", "| 本 | книга |", "本 — книга"),
                               (">", "> Заметка", "Заметка")):
            self.assertEqual([f"{ARTICLE}: line count starting with {mark!r} differs"], article(old, new))

    def test_inbound_restorations(self):
        linked = f"[{FLAT}](japanese-nouns-and-basic-particles.md)"
        self.assertEqual([f"{ADJ}: changed lines [], expected [2]",
                          f"{ADJ}: restored links []"], self.errors(self.text(ADJ, linked, FLAT)))
        self.assertEqual([f"{ADJ}: line 2 is not the registered link restoration",
                          f"{ADJ}: restored links [('when', '{ARTICLE}')]"],
                         self.errors(self.text(ADJ, "particles.md)", "particles.md#when)")))
        self.assertEqual([f"{ADJ}: line 2 is not the registered link restoration"],
                         self.errors(self.text(ADJ, "Подробнее", "Ещё")))
        self.assertEqual([f"{VERB}: changed lines [1, 2], expected [1]"],
                         self.errors(self.text(VERB, "# Глаголы", "# Глагол")))
        self.assertEqual([f"{NUM}: changed lines [2, 3, 4], expected [3]"],
                         self.errors(self.text(NUM, "\n", "\nПролог.\n")))
        base = self.text(VERB, FLAT, f"{FLAT} и {FLAT}", self.base)
        current = {**self.current, VERB: base[VERB].decode().replace(FLAT, linked, 1).encode()}
        self.assertEqual([f"{VERB}: line 1 is not the registered link restoration"], self.errors(current, base=base))
        source = {**self.source, VERB: self.source[VERB].replace(b"particles.md", b"x.md")}
        self.assertEqual([f"{VERB}: source revision links the article 0 times"], self.errors(source=source))
        prior = {NUM: self.prior[NUM] * 2}
        self.assertEqual([f"{NUM}: source revision links the article 2 times"], self.errors(prior=prior))

    def test_ledger_rules(self):
        evidence = self.check["EVIDENCE"]

        def broken(path, **changes):
            records = deepcopy(self.records)
            records[path].update(changes)
            return self.errors(records=records, ledger=True)
        for p in (ARTICLE, ADJ, NUM):
            self.assertEqual([f"{p}: ledger ruRawSha256 differs"], broken(p, ruRawSha256="0"))
            self.assertEqual([f"{p}: ledger ruGitRawSha256 differs"], broken(p, ruGitRawSha256="0"))
            self.assertEqual([f"{p}: ledger LF Russian hash differs"], broken(p, ruSha256="0"))
            self.assertEqual([f"{p}: ledger record is not accepted and complete"], broken(p, reviewStatus="pending"))
            self.assertEqual([f"{p}: ledger record is not accepted and complete"], broken(p, coverage="partial"))
            self.assertEqual([f"{p}: W21 evidence missing"],
                             broken(p, reviewEvidence=self.records[p]["reviewEvidence"][:-1] + ["other"]))
            self.assertEqual([f"{p}: ledger source commit differs"], broken(p, sourceCommit="other"))
            self.assertEqual([f"{p}: ledger raw source hash differs"], broken(p, sourceRawSha256="0"))
            self.assertEqual([f"{p}: ledger LF source hash differs"], broken(p, sourceSha256="0"))
        self.assertEqual([f"{SET}: W21 adaptation missing"], broken(SET, adaptations=["authored"]))
        self.assertEqual([f"{SET}: omittedOptionalLinks differ from the audited omissions"],
                         broken(SET, omittedOptionalLinks=["x.md"]))
        self.assertEqual([f"{ARTICLE}: omittedOptionalLinks differ from the audited omissions"],
                         broken(ARTICLE, omittedOptionalLinks=[]))
        self.assertEqual([f"{ADJ}: base adaptations not preserved as a prefix"],
                         broken(ADJ, adaptations=["W19: changed", "W21: restored"]))
        self.assertEqual([f"{ADJ}: base reviewEvidence not preserved as a prefix"],
                         broken(ADJ, reviewEvidence=["other", evidence]))
        self.assertEqual([f"{ADJ}: one W21 adaptation expected"], broken(ADJ, adaptations=["W19: a", "restored"]))
        self.assertEqual([f"{VERB}: one W21 adaptation expected"], broken(VERB, adaptations=["W19: v", "W21: a", "W21: b"]))
        self.assertEqual([f"{ADJ}: omittedOptionalLinks is not the base list without the restored article"],
                         broken(ADJ, omittedOptionalLinks=["x.md", "japanese-nouns-and-basic-particles.md"]))
        self.assertEqual([f"{VERB}: omittedOptionalLinks is not the base list without the restored article"],
                         broken(VERB, omittedOptionalLinks=[]))
        base_records = deepcopy(self.base_records)
        base_records[ADJ]["omittedOptionalLinks"] = ["x.md"]
        self.assertEqual([f"{ADJ}: omittedOptionalLinks is not the base list without the restored article"],
                         self.errors(base_records=base_records, ledger=True))
        self.assertEqual([f"{NUM}: adaptation is not the batch-168 wording"], broken(NUM, adaptations=["old", "W21: x"]))
        self.assertEqual([f"{NUM}: omittedOptionalLinks changed"], broken(NUM, omittedOptionalLinks=[]))
        self.assertEqual([f"{ADJ}: other ledger fields changed"], broken(ADJ, note="x"))
        base_records = deepcopy(self.base_records)
        base_records[NUM].update(sourceRawSha256="0")
        self.assertEqual([f"{NUM}: ledger raw source hash differs"], self.errors(base_records=base_records, ledger=True))
        records = {p: r for p, r in self.records.items() if p != VERB}
        self.assertEqual([f"{VERB}: ledger record missing"], self.errors(records=records, ledger=True))
        self.assertEqual([f"{ARTICLE}: base ledger status differs from the W21 scope"],
                         self.errors(base_records={**self.base_records, ARTICLE: self.records[ARTICLE]}, ledger=True))
        base_records = {p: r for p, r in self.base_records.items() if p != NUM}
        self.assertEqual([f"{NUM}: base ledger status differs from the W21 scope"],
                         self.errors(base_records=base_records, ledger=True))
        records = deepcopy(self.records)
        records[BOOK]["reviewStatus"] = "pending"
        self.assertEqual([f"{BOOK}: ledger record outside W21 changed"], self.errors(records=records, ledger=True))
        records = {**self.records, "words/新.md": {"path": "words/新.md"}}
        self.assertEqual(["words/新.md: ledger record outside W21 changed"], self.errors(records=records, ledger=True))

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
        evidence = self.check["EVIDENCE"]
        base = self.check["BASE"]
        current = {**self.current, "manifest.json": b"{}", evidence: js(self.scope)}
        trees = {base: self.base, self.check["SOURCE"]: self.source, self.check["PRIOR_SOURCE"]: self.prior,
                 "resolved": current}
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
            self.assertIn(("resolved", (SCHOOL, GO, READ)), requests)
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "report.json"
                self.assertEqual((0, True, []), invoke("--ledger", "--output", str(output)))
                report = json.loads(output.read_text(encoding="utf8"))
            self.assertEqual(("resolved", True, "author", "inbound-link"),
                             (report["revision"], report["verifiedLedger"], report["records"][SET]["decision"],
                              report["records"][NUM]["decision"]))
            trees["resolved"] = {**current, BOOK: b"x"}
            self.assertEqual((1, False, [f"{BOOK}: change outside the W21 scope"]), invoke())
            trees["resolved"] = {**current, GO: "# 行く\nへ行く。\n".encode()}
            self.assertEqual((1, False, [f"{GO}: change outside the W21 scope"]), invoke())
            trees[base] = {**self.base, GO: "# 行く\nへ行く。\n".encode()}
            self.assertEqual((1, False, [f"{SET}: e2/1: kept word link card line 2 contains へ行",
                                         f"{SET}: e2/1: kept word link card line 2 contains へ行く",
                                         f"{SET}: registered scan hit no longer occurs"]), invoke())
            trees[base] = self.base
            trees["resolved"] = {**current, evidence: js({})}
            self.assertEqual((1, False, [f"{evidence}: word omissions differ from the checker register"]), invoke())
            trees["resolved"] = current
            records = deepcopy(self.records)
            records[BOOK]["reviewStatus"] = "pending"
            objects[tracking] = ledger(records)
            self.assertEqual((1, False, [f"{BOOK}: ledger record outside W21 changed"]), invoke("--ledger"))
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
        self.assertEqual([f"{p}: missing W21 file" for p in (ADJ, ARTICLE, VERB, NUM, SET)], summary["errors"])


if __name__ == "__main__":
    unittest.main()
