"""Focused fixtures for the W33 cue, alternate-answer, next-drop, article and ledger checks."""

from contextlib import ExitStack, redirect_stdout
from copy import deepcopy
from hashlib import sha256
import io
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w33-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT))
EN_CUE = ("Read the whole passage, including the sentences after the blank, and fill the blank with one of: {}. "
          "Type one candidate as printed (or in kana), without punctuation.")
RU_CUE = "Прочитайте весь текст, включая предложения после пропуска, и вставьте одно из: {}. Введите вариант без знаков."
REGISTRY = {"SINGLETON_CUES": frozenset({"e3"}), "DROPPED_NEXT": {"g1": [("x-ext", "grammar/x.json")]}}


def exercise(identity, answer, labels, extra=(), prompt="窓が____。"):
    cue = " / ".join([*labels, *extra])
    return {"id": identity, "relationship": "r", "prompt": prompt, "translation": EN_CUE.format(cue),
            "evidence": "The passage says so.", "explanation": "Because of the passage.", "answer": answer,
            "acceptedAnswers": [labels[int(answer)]], "options": [
                {"id": str(i), "label": label, "rationale": "Compare the passage."} for i, label in enumerate(labels)],
            **({"additionalCorrectOptions": [{"id": "alt", "label": label, "rationale": "Also fits the passage."}
                                             for label in extra]} if extra else {}),
            "vocabulary": {"schemaVersion": 1, "promptSha256": sha256(prompt.encode()).hexdigest(),
                           "spans": [{"start": 0, "end": 1, "text": "窓", "reading": "まど",
                                      "headword": "窓", "gloss": "window"}]}}


def fixture():
    src = {"id": "set", "title": "Passages", "constructions": [], "relationships": [], "exercises": [
        exercise("e1", "0", ["すると", "その結果"]), exercise("e2", "1", ["すると", "その結果"]),
        exercise("e3", "1", ["開けてあった", "開けておいた"], ["開いていた"])],
        "introductionGroups": [
            {"id": "g1", "label": "One", "facets": [], "members": [], "requires": [], "next": [
                {"groupId": "g2", "importance": 2, "reason": "Continue."},
                {"groupId": "x-ext", "importance": 1, "reason": "Revisit elsewhere."}]},
            {"id": "g2", "label": "Two", "facets": [], "members": [], "requires": [], "next": [
                {"groupId": "g1", "importance": 1, "reason": "Return to the start."}]}]}
    src["exercises"][2]["translation"] = EN_CUE.format("開いていた / 開けてあった / 開けておいた")
    ru = deepcopy(src)
    ru["title"] = "Тексты"
    for g in ru["introductionGroups"]:
        g["label"] = "Группа"
        g["next"] = [dict(n, reason="Продолжите.") for n in g["next"] if n["groupId"] != "x-ext"]
    for e, en in zip(ru["exercises"], src["exercises"]):
        listed = en["translation"].split("one of: ")[1].split(". Type")[0]
        e.update(translation=RU_CUE.format(listed), evidence="Так сказано в тексте.", explanation="Из-за текста.")
        for option in e["options"] + e.get("additionalCorrectOptions", []):
            option["rationale"] = "Сравните с текстом."
        e["vocabulary"]["spans"][0]["gloss"] = "окно"
    return src, ru


def run(src, ru, changes=(), available=frozenset({"g1", "g2"}), **override):
    with patch.dict(CHECK["check_set"].__globals__, {**REGISTRY, **override}):
        return CHECK["check_set"](src, ru, list(changes), set(available))[1]


def text(errors):
    return " | ".join(errors)


class W33Closure(unittest.TestCase):
    def test_clean_fixture_keeps_internal_next_and_drops_the_registered_external_entry(self):
        src, ru = fixture()
        self.assertEqual(run(src, ru), [])
        with patch.dict(CHECK["check_set"].__globals__, REGISTRY):
            result = CHECK["check_set"](src, ru, [], {"g1", "g2"})[0]
        self.assertEqual(result["keptNext"], ["g1->g2", "g2->g1"])
        self.assertEqual(result["droppedNext"], ["g1->x-ext (grammar/x.json)"])
        self.assertEqual(result["cueTemplates"], 1)

    def test_additional_correct_options_keep_identity_and_translate_only_rationale(self):
        src, ru = fixture()
        for edit in [lambda e: e["additionalCorrectOptions"][0].update(label="開けた"),
                     lambda e: e["additionalCorrectOptions"][0].update(id="other"),
                     lambda e: e["additionalCorrectOptions"].pop(),
                     lambda e: e["additionalCorrectOptions"].append(dict(e["additionalCorrectOptions"][0]))]:
            altered = deepcopy(ru)
            edit(altered["exercises"][2])
            with self.subTest(edit=edit):
                self.assertIn("non-learner projection differs", text(run(src, altered)))
        ru["exercises"][2]["additionalCorrectOptions"][0]["rationale"] = "Also fits."
        self.assertIn("additionalCorrectOptions/*/rationale: no Russian text", text(run(src, ru)))

    def test_cue_prints_every_candidate_once_in_source_order(self):
        src, ru = fixture()
        cue = ru["exercises"][2]["translation"]
        for altered, message in [
                (cue.replace("開いていた / ", ""), "cue omits candidate 開いていた"),
                (cue.replace("開いていた / 開けてあった", "開けてあった / 開いていた"), "source candidate list once"),
                (cue + " (開いていた / 開けてあった / 開けておいた)", "source candidate list once")]:
            ru["exercises"][2]["translation"] = altered
            with self.subTest(altered=altered):
                self.assertIn(message, text(run(src, ru)))

    def test_cue_wording_cannot_vary_with_the_exercise(self):
        src, ru = fixture()
        ru["exercises"][2]["translation"] = ru["exercises"][2]["translation"].replace("весь текст", "текст")
        self.assertIn("cue wording varies beyond the candidate list", text(run(src, ru)))

    def test_singleton_cues_are_an_exact_registry_not_a_global_waiver(self):
        src, ru = fixture()
        self.assertIn("single-use cues differ", text(run(src, ru, SINGLETON_CUES=frozenset())))
        self.assertIn("single-use cues differ", text(run(src, ru, SINGLETON_CUES=frozenset({"e2", "e3"}))))
        for data in (src, ru):
            data["exercises"][1]["answer"] = "0"
        self.assertIn("repeated cue group does not have two distinct keys", text(run(src, ru)))
        src, ru = fixture()
        ru["exercises"][1]["translation"] = ru["exercises"][1]["translation"].replace("すると", "すると ")
        self.assertIn("no longer serves the same exercises", text(run(src, ru)))

    def test_only_registered_absent_next_entries_may_be_dropped(self):
        src, ru = fixture()
        kept = deepcopy(ru)
        kept["introductionGroups"][0]["next"].append({"groupId": "x-ext", "importance": 1, "reason": "Повторите."})
        self.assertIn("g1: next x-ext is not available", text(run(src, kept)))
        self.assertIn("dropped next x-ext is available; restore it",
                      text(run(src, kept, available={"g1", "g2", "x-ext"})))
        internal = deepcopy(ru)
        internal["introductionGroups"][1]["next"] = []
        self.assertIn("non-learner projection differs", text(run(src, internal)))
        extra = deepcopy(src)
        extra["introductionGroups"][1]["next"].append({"groupId": "y-ext", "importance": 1, "reason": "Elsewhere."})
        self.assertIn("g2: unregistered external next y-ext", text(run(extra, ru)))
        self.assertIn("g1: registered next drops differ", text(run(src, ru, DROPPED_NEXT={
            "g1": [("z-ext", "grammar/z.json")]})))

    def test_span_membership_changes_require_reason_finding_and_no_word(self):
        src, ru = fixture()
        span = src["exercises"][0]["vocabulary"]["spans"][0]
        removed = deepcopy(ru)
        removed["exercises"][0]["vocabulary"]["spans"] = []
        self.assertIn("non-learner projection differs", text(run(src, removed)))
        change = {"exerciseId": "e1", "op": "remove", "span": span, "reason": "answer-bearing", "finding": "F1"}
        self.assertEqual(run(src, removed, [change]), [])
        self.assertIn("missing reason/finding", text(run(src, removed, [dict(change, finding="")])))
        added = {"start": 1, "end": 2, "text": "が", "reading": "が", "headword": "が", "gloss": "subject"}
        for bad in [dict(added, word="窓"), dict(added, start=0)]:
            change = {"exerciseId": "e1", "op": "add", "span": bad, "reason": "lexical", "finding": "F2"}
            with self.subTest(bad=bad):
                self.assertIn("invalid span change", text(run(src, ru, [change])))

    def test_article_changes_only_inside_registered_restorations(self):
        base = "\n".join(["# Урок", "a", "b", "c", "## Раздел", "d", "[x](https://example.org)", "e"]) + "\n"
        ranges = {"RESTORATIONS": {"1": (2, 3), "2": (6, 6)}}
        check = CHECK["check_article"]

        def errors(final):
            with patch.dict(check.__globals__, ranges):
                return check(base, final)[1]
        good = base.replace("a\nb\n", "a2\nb2\nb3\n").replace("d\n", "d2\n")
        self.assertEqual(errors(good), [])
        self.assertEqual(errors(base.replace("c\n", "new\nc\n").replace("d\n", "d2\n")), [])
        self.assertIn("changed outside", text(errors(good.replace("e\n", "e2\n"))))
        self.assertIn("restoration 2 was not applied", text(errors(base.replace("a\n", "a2\n"))))
        self.assertIn("links differ", text(errors(good.replace("d2", "d2 [y](https://example.org)"))))
        with patch.dict(check.__globals__, {"RESTORATIONS": {"1": (2, 5)}}):
            self.assertIn("headings differ", text(check(base, base.replace("## Раздел", "Раздел"))[1]))

    def test_ledger_updates_the_article_in_place_and_appends_only_the_set(self):
        article, path = CHECK["ARTICLE"], CHECK["SET"]
        source, ru, art = b"{}\n", b'{"ru":1}\n', "# Урок\n".encode()

        def h(b):
            return sha256(b).hexdigest()
        prior = {"path": article, "coverage": "complete", "reviewStatus": "accepted", "sourceCommit": CHECK["SOURCE"],
                 "sourceRawSha256": h(b"# Lesson\n"), "sourceSha256": h(b"# Lesson\n"), "omittedOptionalLinks": ["a.md"],
                 "adaptations": ["W31: old"], "reviewEvidence": ["w31"], "ruRawSha256": "old"}
        old = {"records": [{"path": "words/本.md"}, prior, {"path": "words/私.md"}], "checkpoint": None}
        new = deepcopy(old)
        new["records"][1].update(adaptations=["W31: old", "W33: restored"],
                                 reviewEvidence=["w31", CHECK["ACCEPTED"]],
                                 ruGitRawSha256=h(art), ruRawSha256=h(art), ruSha256=h(art))
        new["records"].append({"path": path, "coverage": "complete", "reviewStatus": "accepted",
                               "sourceCommit": CHECK["SOURCE"], "sourceRawSha256": h(source),
                               "sourceSha256": h(source), "ruGitRawSha256": h(ru), "ruRawSha256": h(ru),
                               "ruSha256": h(ru), "reviewEvidence": [CHECK["ACCEPTED"]]})
        inputs = {article: (b"# Lesson\n", art, ["a.md"]), path: (source, ru, [])}
        check = CHECK["ledger_errors"]
        self.assertEqual(check(old, new, inputs), [])
        for edit, message in [
                (lambda d: d["records"].insert(0, d["records"].pop()), "append only the new set"),
                (lambda d: d["records"][0].update(coverage="partial"), "unrelated tracking records changed"),
                (lambda d: d["records"][1].update(adaptations=["W33: restored"]), "were not preserved"),
                (lambda d: d["records"][1].update(sourceSha256="x"), "tracking sourceSha256 changed"),
                (lambda d: d["records"][1].update(omittedOptionalLinks=[]), "omittedOptionalLinks changed"),
                (lambda d: d["records"][-1].update(omittedOptionalLinks=["x.md"]), "omissions or review evidence"),
                (lambda d: d.update(checkpoint="approved"), "tracking envelope changed")]:
            altered = deepcopy(new)
            edit(altered)
            with self.subTest(message=message):
                self.assertIn(message, text(check(old, altered, inputs)))

    def test_change_boundary_forbids_unrelated_files(self):
        legit = [CHECK["SET"], CHECK["ARTICLE"], "docs/translation-batches/w33-intake.json", "manifest.json",
                 "docs/translation-tracking.json", "docs/translation-progress.json",
                 "docs/grammar-vocabulary-review.json", "tools/test_w33_closure.py"]
        other = ["grammar/result-topic-connectives.json", "articles/benefactive-actions.md",
                 "docs/translation-batches/w31-author-decisions.json", "docs/translation-batches/w33-x.pyc"]
        self.assertEqual(CHECK["outside_scope"](legit + other), sorted(other))

    def test_cli_console_is_lossless_ascii_on_cp1252_and_report_stays_utf8(self):
        main = CHECK["main"]
        for errors in ([], ["grammar/x.json: 開いていた — нет"]):
            with self.subTest(errors=errors), TemporaryDirectory() as tmp, ExitStack() as stack:
                report = {"revision": "abc", "records": {}, "errors": errors, "verifiedLedger": False}
                saved = Path(tmp) / "report.json"
                output = stack.enter_context(io.TextIOWrapper(io.BytesIO(), encoding="cp1252", errors="strict",
                                                              newline="\n", write_through=True))
                stack.enter_context(patch.dict(main.__globals__, snapshot=lambda revision, ledger: report))
                stack.enter_context(redirect_stdout(output))
                status = main(["--revision", "abc", "--output", str(saved)])
                self.assertEqual(status, 1 if errors else 0)
                console = output.buffer.getvalue().decode("ascii")
                self.assertEqual(json.loads(console), {"revision": "abc", "errors": errors})
                self.assertEqual(saved.read_bytes(),
                                 (json.dumps(report, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
