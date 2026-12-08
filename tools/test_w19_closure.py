"""Exercise the W19 proof on small source/base/current blob maps."""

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


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w19-closure-check.py"
ADJ, VERB = "articles/japanese-adjective-foundations.md", "articles/japanese-verb-foundations.md"
LISTING = "articles/japanese-listing-and-examples.md"
ADJ_SET, VERB_SET, OTHER_SET = ("grammar/n5-adjective-foundations.json", "grammar/n5-verb-foundations.json",
                                "grammar/n5-foundation-connections.json")
WORD = "words/例.md"
NOUNS = "articles/japanese-nouns-and-basic-particles.md"
ADAPTED = "exercises/0/explanation"


def h(data):
    return sha256(data).hexdigest()


def js(value):
    return json.dumps(value, ensure_ascii=False).encode()


class W19ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.check = runpy.run_path(str(SCRIPT))
        cls.globals = cls.check["audit"].__globals__

    def setUp(self):
        en_adj = {"id": "adj", "title": "Adjectives", "introductionGroups": [
            {"id": "adj-forms", "title": "Forms", "next": [{"groupId": "later", "importance": 1, "reason": "Later."}]}],
            "exercises": [
                {"id": "a1", "prompt": "高い", "explanation": "高い means high.",
                 "options": [{"text": "高い", "label": "高い", "rationale": "Right."}]},
                {"id": "a2", "prompt": "安い", "explanation": "安い means cheap.", "options": []}]}
        ru_adj = {"id": "adj", "title": "Прилагательные", "introductionGroups": [
            {"id": "adj-forms", "title": "Формы", "next": []}],
            "exercises": [
                {"id": "a1", "prompt": "高い", "explanation": "高い значит «высокий».",
                 "options": [{"text": "高い", "label": "高い", "rationale": "Верно."}]},
                {"id": "a2", "prompt": "安い", "explanation": "安い значит «дешёвый».", "options": []}]}
        en_verb = {"id": "verb", "title": "Verbs", "introductionGroups": [
            {"id": "verb-a", "title": "A", "next": [{"groupId": "verb-b", "importance": 1, "reason": "Go on."}]},
            {"id": "verb-b", "title": "B", "next": []}],
            "exercises": [{"id": "v1", "prompt": "来て", "explanation": "来て is read with き-."}]}
        ru_verb = {"id": "verb", "title": "Глаголы", "introductionGroups": [
            {"id": "verb-a", "title": "А", "next": [{"groupId": "verb-b", "importance": 1, "reason": "Дальше."}]},
            {"id": "verb-b", "title": "Б", "next": []}],
            "exercises": [{"id": "v1", "prompt": "来て", "explanation": "来て читается きて."}]}
        self.en_sets, self.ru_sets = {ADJ_SET: en_adj, VERB_SET: en_verb}, {ADJ_SET: ru_adj, VERB_SET: ru_verb}
        listing_line = "См. [прилагательные](japanese-adjective-foundations.md): 高い.\n"
        self.prior = {LISTING: b"# Listing\r\nFirst.\r\nSecond.\r\n"}
        self.source = {
            ADJ: "# Adjectives\r\n\r\n| 高い | high |\r\n> Note 高い.\r\nSee [listing](japanese-listing-and-examples.md)"
                 " and [nouns](japanese-nouns-and-basic-particles.md).\r\n".encode(),
            VERB: "# Verbs\r\n\r\nSee [listing](japanese-listing-and-examples.md#te) and [word](../words/来る.md).\r\n来て is read きて.\r\n".encode(),
            LISTING: "# Listing\r\nFirst.\r\nSee [adjectives](japanese-adjective-foundations.md): 高い.\r\n"
                     "Second.\r\n".encode(),
            ADJ_SET: js(en_adj), VERB_SET: js(en_verb)}
        self.base = {LISTING: "# Перечисление\nПервая.\nВторая.\n".encode(),
                     OTHER_SET: js({"introductionGroups": [{"id": "conn", "next": []}]})}
        self.current = {**self.base,
            ADJ: "# Прилагательные\n\n| 高い | высокий |\n> Заметка 高い.\nСм. [перечисление]"
                 "(japanese-listing-and-examples.md).\n".encode(),
            VERB: "# Глаголы\n\nСм. [перечисление](japanese-listing-and-examples.md).\n来て читается きて.\n".encode(),
            LISTING: ("# Перечисление\nПервая.\n" + listing_line + "Вторая.\n").encode(),
            ADJ_SET: js(ru_adj), VERB_SET: js(ru_verb)}
        self.edits = [{"path": LISTING, "line": "2", "sourceLine": "3", "operation": "insert-after",
                       "before": "", "after": listing_line}]
        self.changed = {ADJ, VERB, LISTING, ADJ_SET, VERB_SET, "manifest.json", "docs/translation-tracking.json",
                        "docs/translation-batches/w19-grammar-scope.json"}
        evidence = self.check["EVIDENCE"]
        self.base_records = {
            LISTING: {"path": LISTING, "sourceCommit": "prior", "adaptations": ["old"], "reviewEvidence": ["006"],
                      "reviewStatus": "accepted", "coverage": "complete"},
            WORD: {"path": WORD, "reviewStatus": "accepted"}}
        omitted = {ADJ: ["japanese-nouns-and-basic-particles.md"], VERB: ["../words/来る.md"]}
        self.records = {WORD: dict(self.base_records[WORD])}
        for p in self.check["PATHS"]:
            src, ru = self.source[p], self.current[p]
            old = self.base_records.get(p, {})
            self.records[p] = {
                "path": p, "sourceCommit": self.check["SOURCE"], "sourceRawSha256": h(src),
                "sourceSha256": h(src.replace(b"\r\n", b"\n")), "ruRawSha256": h(ru), "ruGitRawSha256": h(ru),
                "ruSha256": h(ru), "reviewStatus": "accepted", "coverage": "complete",
                "adaptations": old.get("adaptations", []) + ["W19: adapted"],
                "reviewEvidence": old.get("reviewEvidence", []) + [evidence]}
            if p in omitted:
                self.records[p]["omittedOptionalLinks"] = omitted[p]
        self.declared = {"SETS": {ADJ_SET: 2, VERB_SET: 1}, "LISTING_SOURCE_ADDITIONS": {3},
                         "DROPPED_NEXT": {ADJ_SET: {"adj-forms": "later"}},
                         "JAPANESE_ADAPTATIONS": {VERB_SET: {ADAPTED: {"き"}}}}

    def audit(self, current=None, *, base=None, source=None, prior=None, paths=None, changed=None, edits=None,
              records=None, base_records=None, ledger=False, **declared):
        current = self.current if current is None else current
        with patch.dict(self.globals, {**self.declared, **declared}):
            return self.check["audit"](
                self.base if base is None else base, self.source if source is None else source,
                self.prior if prior is None else prior, current, set(current) if paths is None else paths,
                self.changed if changed is None else changed, self.edits if edits is None else edits,
                (self.records if records is None else records) if ledger else None,
                (self.base_records if base_records is None else base_records) if ledger else None)

    def errors(self, *args, **kwargs):
        return self.audit(*args, **kwargs)["errors"]

    def set_current(self, path, mutate):
        value = deepcopy(self.ru_sets[path])
        mutate(value)
        return {**self.current, path: js(value)}

    def text_current(self, path, old, new):
        text = self.current[path].decode()
        self.assertIn(old, text)
        return {**self.current, path: text.replace(old, new, 1).encode()}

    def assertError(self, expected, errors):
        self.assertTrue(any(expected in e for e in errors), f"{expected!r} not in {errors}")

    def test_fixture_passes_with_and_without_ledger(self):
        report = self.audit()
        self.assertEqual([], report["errors"])
        self.assertEqual([], self.errors(ledger=True))
        rows = report["records"]
        self.assertEqual(["japanese-nouns-and-basic-particles.md"], rows[ADJ]["omittedOptionalLinks"])
        self.assertEqual(["../words/来る.md"], rows[VERB]["omittedOptionalLinks"])
        self.assertEqual(["japanese-adjective-foundations.md"], rows[LISTING]["links"])
        self.assertEqual(("whole", 1), (rows[LISTING]["decision"], rows[LISTING]["edits"]))
        self.assertEqual({"adj-forms": "later"}, rows[ADJ_SET]["droppedNext"])
        self.assertEqual(["verb-a->verb-b"], rows[VERB_SET]["keptNext"])
        self.assertEqual((2, 5, 5), (rows[ADJ_SET]["exercises"], rows[ADJ_SET]["translatedStrings"],
                                     rows[VERB_SET]["translatedStrings"]))

    def test_scope_and_file_status(self):
        self.assertEqual([f"{WORD}: change outside the W19 scope"], self.errors(changed=self.changed | {WORD}))
        missing = {p: d for p, d in self.current.items() if p != VERB_SET}
        self.assertEqual([f"{VERB_SET}: missing W19 file"], self.errors(missing))
        self.assertEqual([f"{ADJ}: missing target file"],
                         self.errors(source={p: d for p, d in self.source.items() if p != ADJ}))
        other_wave = "docs/translation-batches/w18-closure-final.json"
        self.assertEqual([f"{other_wave}: change outside the W19 scope"], self.errors(changed=self.changed | {other_wave}))
        crlf = {**self.current, ADJ: self.current[ADJ].replace(b"\n", b"\r\n")}
        self.assertEqual([f"{ADJ}: Russian file is not LF-only"], self.errors(crlf))
        self.assertEqual([f"{ADJ}: new/existing status differs from the W19 scope"],
                         self.errors(base={**self.base, ADJ: b"old"}))

    def test_set_projection(self):
        untranslated = self.set_current(ADJ_SET, lambda v: v["exercises"][1].update(explanation="安い means cheap."))
        self.assertEqual([f"{ADJ_SET}: exercises/1/explanation: learner text is not Russian"],
                         self.errors(untranslated))
        for value in ("安い。", None):
            with self.subTest(value=value):
                bare = self.set_current(ADJ_SET, lambda v: v["exercises"][1].update(explanation=value))
                self.assertEqual([f"{ADJ_SET}: exercises/1/explanation: learner text is not Russian"],
                                 self.errors(bare))
        for key in sorted(self.check["LEARNER"] | {"note"}):
            with self.subTest(key=key):
                en = deepcopy(self.en_sets[ADJ_SET])
                en["exercises"][1][key] = "Text."
                extra = self.set_current(ADJ_SET, lambda v: v["exercises"][1].update({key: "Текст."}))
                expected = [] if key != "note" else [f"{ADJ_SET}: exercises/1/note: non-learner value differs"]
                self.assertEqual(expected, self.errors(extra, source={**self.source, ADJ_SET: js(en)}))
        label = self.set_current(ADJ_SET, lambda v: v["exercises"][0]["options"][0].update(label="Высокий"))
        self.assertEqual([f"{ADJ_SET}: exercises/0/options/0/label: non-learner value differs"], self.errors(label))
        latin = self.set_current(ADJ_SET, lambda v: v["exercises"][0]["options"][0].update(rationale="Верно, high."))
        self.assertEqual([f"{ADJ_SET}: exercises/0/options/0/rationale: learner text is not Russian"],
                         self.errors(latin))
        prompt = self.set_current(ADJ_SET, lambda v: v["exercises"][0].update(prompt="高く"))
        self.assertEqual([f"{ADJ_SET}: exercises/0/prompt: non-learner value differs"], self.errors(prompt))
        typed = self.set_current(VERB_SET, lambda v: v["introductionGroups"][0]["next"][0].update(importance=True))
        self.assertEqual([f"{VERB_SET}: introductionGroups/0/next/0/importance: non-learner value differs"],
                         self.errors(typed))
        keys = self.set_current(ADJ_SET, lambda v: v["exercises"][0].update(extra=1))
        self.assertEqual([f"{ADJ_SET}: exercises/0: keys differ"], self.errors(keys))
        order = self.set_current(ADJ_SET, lambda v: v["exercises"].__setitem__(
            0, dict(reversed(list(v["exercises"][0].items())))))
        self.assertEqual([f"{ADJ_SET}: exercises/0: keys differ"], self.errors(order))
        lists = self.set_current(ADJ_SET, lambda v: v["exercises"][0]["options"].append({}))
        self.assertEqual([f"{ADJ_SET}: exercises/0/options: list differs"], self.errors(lists))
        dropped = self.set_current(ADJ_SET, lambda v: v["exercises"][0].update(explanation="Значит «высокий»."))
        self.assertEqual([f"{ADJ_SET}: exercises/0/explanation: Japanese dropped ['高い']"], self.errors(dropped))
        self.assertEqual([f"{ADJ_SET}: exercise count is not 3"], self.errors(SETS={ADJ_SET: 3, VERB_SET: 1}))

    def test_next_drops_and_kept_edges(self):
        kept = self.set_current(ADJ_SET, lambda v: v["introductionGroups"][0].update(
            next=[{"groupId": "later", "importance": 1, "reason": "Позже."}]))
        errors = self.errors(kept)
        self.assertError("introductionGroups/0/next: list differs", errors)
        self.assertError("adj-forms: next later is not available", errors)
        available = {**self.current, OTHER_SET: js({"introductionGroups": [{"id": "later", "next": []}]})}
        self.assertEqual([f"{ADJ_SET}: adj-forms: dropped next later is available"], self.errors(available))
        self.assertEqual([f"{ADJ_SET}: adj-forms: target next differs from the registered drop"],
                         self.errors(DROPPED_NEXT={ADJ_SET: {"adj-forms": "other"}}))
        self.assertEqual([f"{ADJ_SET}: registered group missing"],
                         self.errors(DROPPED_NEXT={ADJ_SET: {"adj-forms": "later", "absent": "x"}}))
        undropped = self.errors(DROPPED_NEXT={})
        self.assertError(f"{ADJ_SET}: introductionGroups/0/next: list differs", undropped)

        def lone(v):
            v["introductionGroups"].pop()
        source = {**self.source, VERB_SET: js(dict(self.en_sets[VERB_SET], introductionGroups=[
            self.en_sets[VERB_SET]["introductionGroups"][0]]))}
        self.assertEqual([f"{VERB_SET}: verb-a: next verb-b is not available"],
                         self.errors(self.set_current(VERB_SET, lone), source=source))

    def test_japanese_adaptation_register(self):
        self.assertEqual([f"{VERB_SET}: {ADAPTED}: Japanese dropped ['き']"], self.errors(JAPANESE_ADAPTATIONS={}))
        kept = self.set_current(VERB_SET, lambda v: v["exercises"][0].update(explanation="来て читается き-: きて."))
        self.assertEqual([f"{VERB_SET}: registered Japanese adaptation unused or changed"], self.errors(kept))
        extra = self.errors(JAPANESE_ADAPTATIONS={VERB_SET: {ADAPTED: {"き"}, "exercises/0/prompt": {"x"}}})
        self.assertEqual([f"{VERB_SET}: registered Japanese adaptation unused or changed"], extra)
        narrower = self.errors(JAPANESE_ADAPTATIONS={VERB_SET: {ADAPTED: {"き", "くる"}}})
        self.assertEqual([f"{VERB_SET}: registered Japanese adaptation unused or changed"], narrower)
        wider = self.set_current(VERB_SET, lambda v: v["exercises"][0].update(explanation="Читается きて."))
        self.assertEqual([f"{VERB_SET}: {ADAPTED}: Japanese dropped ['来て']",
                          f"{VERB_SET}: registered Japanese adaptation unused or changed"], self.errors(wider))

    def test_grammar_duplicate_japanese_occurrence_is_rejected(self):
        source_set = deepcopy(self.en_sets[ADJ_SET])
        source_set["exercises"][0]["explanation"] = "高い and 高い mean high."
        source = {**self.source, ADJ_SET: js(source_set)}
        current = self.set_current(
            ADJ_SET, lambda value: value["exercises"][0].update(explanation="Высокий: 高い."))
        self.assertEqual([f"{ADJ_SET}: exercises/0/explanation: Japanese dropped ['高い']"],
                         self.errors(current, source=source))

    def test_listing_register_replay(self):
        other = [dict(self.edits[0], path=ADJ)]
        self.assertEqual([f"{LISTING}: edit register names another path"], self.errors(edits=other))
        changed = self.text_current(LISTING, "Вторая.", "Вторая!")
        self.assertEqual([f"{LISTING}: registered edits do not reproduce the Russian file"], self.errors(changed))
        for edit, message in (
                (dict(self.edits[0], before="x"), "malformed insert-after at 2"),
                (dict(self.edits[0], after=self.edits[0]["after"][:-1]), "malformed insert-after at 2"),
                (dict(self.edits[0], operation="delete"), "unknown operation delete"),
                (dict(self.edits[0], operation="replace-line", before="Другая."),
                 "replace-line anchor differs at 2")):
            with self.subTest(message=message):
                errors = self.errors(edits=[edit])
                self.assertEqual([f"{LISTING}: {message}",
                                  f"{LISTING}: registered edits do not reproduce the Russian file"], errors)
        replace = [{"path": LISTING, "line": "3", "sourceLine": "3-4", "operation": "replace-line",
                    "before": "Вторая.", "after": "См. [прилагательные](japanese-adjective-foundations.md): 高い.\n"
                                                    "Вторая."}]
        self.assertEqual([], self.errors(edits=replace))
        reverse = [dict(self.edits[0], line="1", after="Первая.\n"),
                   {"path": LISTING, "line": "2", "sourceLine": "3", "operation": "replace-line",
                    "before": "Первая.", "after": "См. [прилагательные](japanese-adjective-foundations.md): 高い."}]
        self.assertEqual([], self.errors(edits=reverse))

    def test_listing_source_additions(self):
        self.assertEqual([f"{LISTING}: target additions differ: [3]"],
                         self.errors(LISTING_SOURCE_ADDITIONS={4}) [:1])
        self.assertEqual([f"{LISTING}: a target addition has no registered edit"],
                         self.errors(edits=[dict(self.edits[0], sourceLine="2")]))
        two = {LISTING: b"# Listing\r\nFirst.\r\n"}
        self.assertEqual([], self.errors(prior=two, LISTING_SOURCE_ADDITIONS={3, 4},
                                         edits=[dict(self.edits[0], sourceLine="3-4")]))
        self.assertEqual([f"{LISTING}: a target addition has no registered edit"],
                         self.errors(prior=two, LISTING_SOURCE_ADDITIONS={3, 4}))
        deleted = {LISTING: b"# Listing\r\nFirst.\r\nSecond.\r\nGone.\r\n"}
        self.assertEqual([f"{LISTING}: target additions differ: [-1, 3]"], self.errors(prior=deleted))
        replaced = {LISTING: b"# Listing\r\nFirst.\r\nOld.\r\nSecond.\r\n"}
        self.assertEqual([f"{LISTING}: target additions differ: [-1, 3]"], self.errors(prior=replaced))

    def test_article_links(self):
        broken = self.text_current(ADJ, "(japanese-listing-and-examples.md)", "(missing.md)")
        errors = self.errors(broken)
        self.assertError(f"{ADJ}: broken link articles/missing.md", errors)
        self.assertError(f"{ADJ}: links not in the target: ['articles/missing.md']", errors)
        anchor = self.text_current(ADJ, "examples.md)", "examples.md#te)")
        self.assertEqual([f"{ADJ}: anchor on link to {LISTING}"], self.errors(anchor))
        latin = self.text_current(ADJ, "[перечисление]", "[listing]")
        self.assertEqual([f"{ADJ}: link label is not Russian: listing"], self.errors(latin))
        extra = self.text_current(VERB, "きて.", "きて, [прилагательные](japanese-adjective-foundations.md).")
        self.assertEqual([f"{VERB}: links not in the target: ['{ADJ}']"], self.errors(extra))
        self.assertEqual([f"{ADJ}: available target link omitted: {NOUNS}"],
                         self.errors(paths=set(self.current) | {NOUNS}))
        external = self.text_current(VERB, "きて.", "きて, [сайт](https://example.org/x.md), [почта](mailto:a@b.md).")
        self.assertEqual([], self.errors(external))

    def test_article_text(self):
        dropped = self.text_current(ADJ, "> Заметка 高い.", "> Заметка.")
        self.assertEqual([f"{ADJ}: Japanese dropped ['高い']"], self.errors(dropped))
        dropped = self.text_current(ADJ, "| 高い | высокий |", "| — | высокий |")
        self.assertEqual([f"{ADJ}: Japanese dropped ['高い']"], self.errors(dropped))
        both = self.text_current(ADJ, "| 高い | высокий |\n> Заметка 高い.", "| — | высокий |\n> Заметка.")
        self.assertEqual([f"{ADJ}: Japanese dropped ['高い', '高い']"], self.errors(both))
        listing = self.text_current(LISTING, "Первая.", "Первая 高い.")
        self.assertError(f"{LISTING}: registered edits do not reproduce", self.errors(listing))
        label = {**self.source, ADJ: self.source[ADJ].replace(b"[nouns]", "[名詞]".encode())}
        self.assertEqual([f"{ADJ}: Japanese dropped ['名詞']"], self.errors(source=label))
        for old, new, mark in (("# Прилагательные\n", "Прилагательные\n", "#"),
                               ("| 高い | высокий |\n", "高い — высокий\n", "|"),
                               ("> Заметка 高い.\n", "Заметка 高い.\n", ">")):
            with self.subTest(mark=mark):
                self.assertEqual([f"{ADJ}: line count starting with {mark!r} differs"],
                                 self.errors(self.text_current(ADJ, old, new)))
        heading = self.text_current(LISTING, "# Перечисление\n", "Перечисление\n")
        self.assertNotIn(f"{LISTING}: line count starting with '#' differs", self.errors(heading))

    def test_ledger_records(self):
        def broken(path, **changes):
            records = deepcopy(self.records)
            for key, value in changes.items():
                if value is None:
                    records[path].pop(key)
                else:
                    records[path][key] = value
            return self.errors(records=records, ledger=True)
        for key, message in (("sourceCommit", "ledger source commit differs"),
                             ("sourceRawSha256", "ledger raw source hash differs"),
                             ("sourceSha256", "ledger LF source hash differs"),
                             ("ruRawSha256", "ledger ruRawSha256 differs"),
                             ("ruGitRawSha256", "ledger ruGitRawSha256 differs"),
                             ("ruSha256", "ledger LF Russian hash differs"),
                             ("reviewStatus", "ledger record is not accepted and complete"),
                             ("coverage", "ledger record is not accepted and complete")):
            with self.subTest(key=key):
                self.assertEqual([f"{VERB}: {message}"], broken(VERB, **{key: "x"}))
        self.assertEqual([f"{VERB}: W19 evidence missing"], broken(VERB, reviewEvidence=["other"]))
        self.assertEqual([f"{VERB}: W19 adaptation missing"], broken(VERB, adaptations=["W18: old"]))
        self.assertEqual([f"{ADJ}: omittedOptionalLinks differ from the audited omissions"],
                         broken(ADJ, omittedOptionalLinks=None))
        self.assertEqual([f"{ADJ_SET}: omittedOptionalLinks differ from the audited omissions"],
                         broken(ADJ_SET, omittedOptionalLinks=["x.md"]))
        self.assertEqual([f"{LISTING}: base adaptations not preserved as a prefix"],
                         broken(LISTING, adaptations=["W19: only"]))
        self.assertEqual([f"{LISTING}: base reviewEvidence not preserved as a prefix"],
                         broken(LISTING, reviewEvidence=[self.check["EVIDENCE"]]))
        records = {p: r for p, r in self.records.items() if p != VERB}
        self.assertEqual([f"{VERB}: ledger record missing"], self.errors(records=records, ledger=True))
        base_records = {**self.base_records, ADJ: {"path": ADJ}}
        self.assertEqual([f"{ADJ}: base ledger status differs from the W19 scope"],
                         self.errors(base_records=base_records, ledger=True))
        base_records = {p: r for p, r in self.base_records.items() if p != LISTING}
        self.assertEqual([f"{LISTING}: base ledger status differs from the W19 scope"],
                         self.errors(base_records=base_records, ledger=True))
        records = deepcopy(self.records)
        records[WORD]["reviewStatus"] = "pending"
        self.assertEqual([f"{WORD}: ledger record outside W19 changed"], self.errors(records=records, ledger=True))
        records = {**self.records, "words/新.md": {"path": "words/新.md"}}
        self.assertEqual(["words/新.md: ledger record outside W19 changed"],
                         self.errors(records=records, ledger=True))

    def test_tree_reads_wanted_blobs(self):
        calls = []

        def output(command, **kwargs):
            calls.append((command, kwargs.get("input")))
            if command[1:4] == ["-c", "core.quotePath=false", "ls-tree"]:
                return (b"100644 blob aaa\tgrammar/x.json\x00100644 blob bbb\tarticles/a.md\x00"
                        b"160000 commit ccc\tsub\x00")
            return b"aaa blob 3\nabc\nbbb blob 2\nde\n" if b"bbb" in kwargs["input"] else b"aaa blob 3\nabc\n"
        with patch("subprocess.check_output", output):
            oids, blobs = self.check["tree"]("rev", ["grammar/", "articles/a.md"])
        self.assertEqual(({"grammar/x.json": "aaa", "articles/a.md": "bbb"}, {"grammar/x.json": b"abc", "articles/a.md": b"de"}),
                         (oids, blobs))
        self.assertEqual(b"aaa\nbbb\n", calls[1][1])
        with patch("subprocess.check_output", output):
            calls.clear()
            self.assertEqual({}, self.check["tree"]("rev", ["kanji/"])[1])
        self.assertEqual(1, len(calls))

    def test_revision_and_ledger_mode(self):
        base_oids = {p: h(d) for p, d in self.base.items()}
        current = {**self.current, "manifest.json": b"{}"}
        trees = {self.check["BASE"]: self.base, self.check["SOURCE"]: self.source,
                 self.check["PRIOR_SOURCE"]: self.prior, "resolved": current}
        register = ("show", f"resolved:{self.check['EDITS']}")
        tracking = ("show", "resolved:docs/translation-tracking.json")
        base_tracking = ("show", f"{self.check['BASE']}:docs/translation-tracking.json")

        def ledger(records):
            return json.dumps({"records": list(records.values())}).encode()
        objects = {("rev-parse", "--verify", "candidate^{commit}"): b"resolved\n",
                   register: json.dumps({"edits": self.edits}).encode(),
                   tracking: ledger(self.records), base_tracking: ledger(self.base_records)}

        def lookup(table, key):
            if key not in table:
                self.fail(f"unexpected object request: {key}")
            return table[key]

        def tree(revision, wanted=None):
            blobs = lookup(trees, revision)
            oids = base_oids if revision == self.check["BASE"] else {p: h(d) for p, d in blobs.items()}
            return oids, {p: d for p, d in blobs.items() if any(p == w or p.startswith(w) for w in wanted)}

        def invoke(*flags):
            with redirect_stdout(io.StringIO()) as output:
                rc = self.check["main"](["--revision", "candidate", *flags])
            summary = json.loads(output.getvalue())
            self.assertEqual("resolved", summary["revision"])
            return rc, summary["verifiedLedger"], summary["errors"]

        with patch.dict(self.globals, EDITS_SHA256=h(objects[register]), tree=tree,
                        git=lambda *args: lookup(objects, args), **self.declared):
            self.assertEqual((0, False, []), invoke())
            with tempfile.TemporaryDirectory() as folder:
                output = Path(folder) / "report.json"
                self.assertEqual((0, True, []), invoke("--ledger", "--output", str(output)))
                report = json.loads(output.read_text(encoding="utf8"))
            self.assertEqual(("resolved", True, "author", "whole"),
                             (report["revision"], report["verifiedLedger"], report["records"][ADJ]["decision"],
                              report["records"][LISTING]["decision"]))
            trees["resolved"] = {**current, WORD: b"x"}
            self.assertEqual((1, False, [f"{WORD}: change outside the W19 scope"]), invoke())
            trees["resolved"] = current
            records = deepcopy(self.records)
            records[WORD]["reviewStatus"] = "pending"
            objects[tracking] = ledger(records)
            self.assertEqual((1, False, [f"{WORD}: ledger record outside W19 changed"]), invoke("--ledger"))
            self.assertEqual((0, False, []), invoke())
            objects[register] = json.dumps({"edits": []}).encode()
            self.assertEqual((1, False, ["listing edit register differs from the reviewed bytes"]), invoke())

    def test_script_entry_point_exits_with_audit_status(self):
        def git(command, **_):
            self.assertEqual("git", command[0])
            if command[1:3] == ["rev-parse", "--verify"]:
                return b"resolved\n"
            if command[1:] == ["show", f"resolved:{self.check['EDITS']}"]:
                return b'{"edits": []}'
            self.fail(f"unexpected Git call: {command}")
        with patch("subprocess.check_output", git), redirect_stdout(io.StringIO()) as output, \
             patch("sys.argv", [str(SCRIPT), "--revision", "candidate"]), self.assertRaises(SystemExit) as raised:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual((1, ["listing edit register differs from the reviewed bytes"]),
                         (raised.exception.code, json.loads(output.getvalue())["errors"]))


if __name__ == "__main__":
    unittest.main()
