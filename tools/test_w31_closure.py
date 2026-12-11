"""Small release-independent fixtures for the W31 projection, cue and navigation checks."""

from contextlib import redirect_stdout
from copy import deepcopy
from hashlib import sha256
from io import StringIO
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w31-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT))


def pair(closing=False):
    name = "connected-text-grammar" if closing else "sentence-composition"
    texts = ("読む", "読まない")
    cue = "Choose 読む / 読まない." if closing else "Use each chunk once."
    translated = "Выберите: 読む / 読まない." if closing else "Используйте каждый фрагмент один раз."
    es = []
    for i, subject in enumerate(["花子", "太郎"]):
        prompt = subject + "は本を____。"
        es.append({"id": f"ex-{i}", "answer": str(i), "relationship": "reading", "prompt": prompt,
                   "translation": cue, "explanation": "Read the passage.", "evidence": "In the text.",
                   "acceptedAnswers": [texts[i]], "options": [
                       {"id": str(j), "label": t, "rationale": "Compare the context."} for j, t in enumerate(texts)],
                   "vocabulary": {"schemaVersion": 1, "promptSha256": sha256(prompt.encode()).hexdigest(),
                                  "spans": [{"start": 3, "end": 4, "text": "本", "reading": "ほん",
                                             "headword": "本", "gloss": "book"}]}})
    src = {"id": name, "title": "Reading", "exercises": es}
    ru = deepcopy(src)
    ru["title"] = "Чтение"
    for e in ru["exercises"]:
        e.update(translation=translated, explanation="Прочитайте отрывок.", evidence="По тексту.")
        for option in e["options"]:
            option["rationale"] = "Сопоставьте с контекстом."
        e["vocabulary"]["spans"][0]["gloss"] = "книга"
    return src, ru


def errors(src, ru, changes=()):
    return CHECK["check_set"](src, ru, changes)[1]


class Closure(unittest.TestCase):
    def test_project_preserves_option_labels_metadata_and_structure(self):
        src, ru = pair()
        self.assertEqual(errors(src, ru), [])
        for edit in [
            lambda e: e["options"][0].update(label="読むよ"),
            lambda e: e["acceptedAnswers"].append("読みます"),
            lambda e: e.update(newField="другое"),
            lambda e: e.pop("explanation"),
            lambda e: e["vocabulary"]["spans"][0].update(reading="もと"),
        ]:
            altered = deepcopy(ru)
            edit(altered["exercises"][0])
            with self.subTest(edit=edit):
                self.assertIn("non-learner projection", " ".join(errors(src, altered)))

    def test_reports_distinct_source_and_russian_projection_digests(self):
        src, ru = pair()
        result, _ = CHECK["check_set"](src, ru, [])
        self.assertRegex(result.get("sourceProjectionSha256", ""), r"^[0-9a-f]{64}$")
        self.assertEqual(result["sourceProjectionSha256"], result["russianProjectionSha256"])
        ru["exercises"][0]["options"].reverse()
        changed, _ = CHECK["check_set"](src, ru, [])
        self.assertNotEqual(changed["sourceProjectionSha256"], changed["russianProjectionSha256"])

    def test_unknown_exercise_id_reports_projection_drift(self):
        src, ru = pair()
        ru["exercises"][1]["id"] = "mistyped-id"
        try:
            diagnostics = errors(src, ru)
        except KeyError as exc:
            self.fail(f"Unknown exercise ID aborted the report: {exc}")
        self.assertIn("non-learner projection differs from the adjusted source", diagnostics)

    def test_requires_russian_on_all_learner_paths_including_evidence(self):
        src, ru = pair()
        for path, leaf in [(ru, "title"), (ru["exercises"][0], "evidence"),
                           (ru["exercises"][1]["options"][0], "rationale"),
                           (ru["exercises"][1]["vocabulary"]["spans"][0], "gloss")]:
            before = path[leaf]
            path[leaf] = "English only."
            with self.subTest(leaf=leaf):
                self.assertIn("Russian", " ".join(errors(src, ru)))
            path[leaf] = before

    def test_requires_each_closed_cue_to_name_all_options(self):
        src, ru = pair(True)
        self.assertFalse(errors(src, ru))
        for e in ru["exercises"]:
            e["translation"] = "Выберите: 読む."
        self.assertIn("option", " ".join(errors(src, ru)))

    def test_cues_retain_source_partitions_and_opposing_keys(self):
        src, ru = pair(True)
        ru["exercises"][1]["translation"] += " Прочитайте ещё раз."
        self.assertIn("cue", " ".join(errors(src, ru)))
        for collection in (src, ru):
            collection["exercises"][1]["answer"] = "0"
        ru["exercises"][1]["translation"] = ru["exercises"][0]["translation"]
        self.assertIn("distinct keys", " ".join(errors(src, ru)))

    def test_multiple_closing_pairs_share_relationship_but_not_cues(self):
        src, ru = pair(True)
        for data in (src, ru):
            extra = deepcopy(data["exercises"])
            for e in extra:
                e["id"] += "-extra"
                e["translation"] += " 2."
            data["exercises"] += extra
        self.assertFalse(errors(src, ru))
        for e in ru["exercises"]:
            e["translation"] = ru["exercises"][0]["translation"]
        self.assertIn("cue", " ".join(errors(src, ru)))

    def test_ordering_cue_never_prints_a_sentence_option(self):
        src, ru = pair()
        for e in ru["exercises"]:
            e["translation"] += " 読む."
        self.assertIn("option", " ".join(errors(src, ru)))

    def test_ordering_has_one_cue_per_relationship(self):
        src, ru = pair()
        for data in (src, ru):
            extra = deepcopy(data["exercises"])
            for e in extra:
                e["id"] += "-extra"
                e["translation"] += " 2."
            data["exercises"] += extra
        self.assertIn("relationship", " ".join(errors(src, ru)))

    def test_invalid_spans_and_hashes_fail_even_if_identical_to_source(self):
        for change in (lambda v: v.update(promptSha256="0" * 64),
                       lambda v: v["spans"][0].update(start=2),
                       lambda v: v["spans"][0].update(word="本")):
            src, ru = pair()
            for data in (src, ru):
                change(data["exercises"][0]["vocabulary"])
            with self.subTest(change=change):
                self.assertTrue(errors(src, ru))

    def test_only_exact_documented_span_changes_allowed(self):
        src, ru = pair()
        old = src["exercises"][0]["vocabulary"]["spans"][0]
        ru["exercises"][0]["vocabulary"]["spans"].clear()
        remove = {"exerciseId": "ex-0", "op": "remove", "span": old, "reason": "Reveals the contrast."}
        self.assertIn("projection", " ".join(errors(src, ru)))
        self.assertFalse(errors(src, ru, [remove]))
        for invalid in [remove | {"op": "replace"}, remove | {"reason": ""},
                        remove | {"exerciseId": "missing"}, remove | {"span": old | {"start": 1}}]:
            with self.subTest(invalid=invalid):
                self.assertTrue(errors(src, ru, [invalid]))
        for change in (remove | {"reason": "  "}, remove | {"exerciseId": "missing"}):
            self.assertIn("unknown exercise or missing reason", " ".join(errors(src, ru, [change])))
        self.assertIn("invalid span change", " ".join(errors(src, ru, [remove | {"span": old | {"end": 5}}])))
        self.assertTrue(errors(src, ru, [remove, remove]))
        new = {"start": 0, "end": 2, "text": "花子", "reading": "はなこ", "headword": "花子", "gloss": "Ханако"}
        ru["exercises"][0]["vocabulary"]["spans"].append(new)
        add = {"exerciseId": "ex-0", "op": "add", "span": new, "reason": "Unprotected name."}
        self.assertFalse(errors(src, ru, [remove, add]))
        self.assertTrue(errors(src, ru, [remove, add, add]))
        self.assertIn("invalid span change", " ".join(errors(src, ru, [remove, add, add])))

    def test_article_keeps_absolute_and_materialized_links_in_order_only(self):
        en = "# Text\n## In order\n[a](#in-order) [b](other.md) [c](absent.md) [d](https://jlpt.jp/x)\n"
        ru = "# Текст\n## По порядку\nПо порядку; [б](other.md), в, [г](https://jlpt.jp/x)\n"
        present = {"articles/other.md"}
        row, clean = CHECK["check_links"](en, ru, present)
        self.assertEqual(clean, [])
        self.assertEqual(row.get("omittedOptionalLinks"), ["absent.md"])
        self.assertEqual(row.get("plainSelfReferences"), [{"source": "#in-order", "russian": "#по-порядку"}])
        broken_en = en.replace("](#in-order)", "](#unknown)")
        self.assertIn("self reference has no corresponding heading: #unknown",
                      CHECK["check_links"](broken_en, ru, present)[1])
        for altered in [ru.replace("](other.md)", "](absent.md)"), ru.replace("/x)", "/y)"),
                        ru + "[а](#по-порядку)", ru.replace("## По порядку", "По порядку")]:
            with self.subTest(altered=altered):
                self.assertTrue(CHECK["check_links"](en, altered, present)[1])
        self.assertIn("heading structure differs", CHECK["check_links"](
            en, ru.replace("## По порядку", "### По порядку"), present)[1])

    def test_cli_fails_closed_on_missing_runtime_and_writes_scoped_report(self):
        with tempfile.TemporaryDirectory() as folder:
            subprocess.run(["git", "init", "--quiet", folder], check=True)
            subprocess.run(["git", "-C", folder, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                            "-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty", "-m", "fixture"], check=True)
            output = Path(folder) / "report.json"
            rev = subprocess.check_output(["git", "-C", folder, "rev-parse", "HEAD"], text=True).strip()
            done = subprocess.run([sys.executable, "-B", str(SCRIPT), "--revision", rev, "--output", str(output)],
                                  env={**os.environ, "GIT_DIR": str(Path(folder) / ".git"), "GIT_WORK_TREE": folder},
                                  capture_output=True, cwd=SCRIPT.parents[2])
            self.assertEqual(done.returncode, 1, done.stderr)
            report = json.loads(output.read_bytes())
            self.assertEqual(report["revision"], rev)
            for slug in ("sentence-composition-and-text-grammar.md", "sentence-composition.json",
                         "connected-text-grammar.json", "sentence-composition-intermediate.json"):
                self.assertIn(slug, " ".join(report["errors"]))

    def test_cli_succeeds_without_a_report_file_on_clean_git_input(self):
        main, article = CHECK["main"], CHECK["ARTICLE"]
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            def git(*args):
                return subprocess.check_output(["git", "-C", folder, "-c", "user.name=Fixture",
                                                "-c", "user.email=fixture@example.invalid",
                                                "-c", "commit.gpgsign=false", *args]).decode().strip()
            git("init", "--quiet")
            (root / article).parent.mkdir()
            def commit(text):
                (root / article).write_text(text, encoding="utf-8")
                git("add", "--", article)
                git("commit", "-qm", "fixture")
                return git("rev-parse", "HEAD")
            source, russian = commit("# Lesson\n"), commit("# Урок\n")
            output = StringIO()
            with patch.dict(main.__globals__, {"ROOT": root, "SETS": [], "BASE": source, "SOURCE": source}), redirect_stdout(output):
                try:
                    status = main(["--revision", russian])
                except AttributeError as exc:
                    self.fail(f"A report file must not be required: {exc}")
            self.assertEqual(status, 0)
            self.assertEqual(json.loads(output.getvalue()), {"revision": russian, "errors": []})

    def test_intake_shared_context_screen_uses_normalized_boundary(self):
        shared = runpy.run_path(str(SCRIPT.with_name("w31-intake.py")))["shared"]
        text = "あいうえおかきくけこさしすせそた"
        prompts = [{"id": "first", "prompt": "A " + text[:8] + "、" + text[8:]},
                   {"id": "same", "prompt": "B " + text + "。"},
                   {"id": "short", "prompt": text[:-1] + "別"}]
        self.assertEqual(shared(prompts), [{"first": "first", "second": "same", "length": 16, "shared": text}])

    def test_self_reference_keeps_section_name_in_the_introduction(self):
        source = "# Lesson\nSee [Order](#order) and [Passages](#passages).\n## Order\nA.\n## Passages\nB."
        good = "# Урок\nСм. «Порядок» и «Тексты».\n## Порядок\nА.\n## Тексты\nБ."
        self.assertEqual(CHECK["check_links"](source, good, set())[1], [])
        missing = good.replace(" и «Тексты»", "") + "\nВ разделе «Тексты»."
        self.assertIn("plain section reference missing from its source section: Тексты",
                      CHECK["check_links"](source, missing, set())[1])

    def test_change_boundary_forbids_unrelated_and_private_byproducts(self):
        legit = [*CHECK["SETS"], CHECK["ARTICLE"], "docs/translation-batches/w31-intake.json",
                 "docs/translation-batches/w31-closure-check.py", "docs/translation-tracking.json",
                 "docs/translation-progress.json", "docs/grammar-vocabulary-review.json", "manifest.json",
                 "tools/test_w31_closure.py"]
        other = ["grammar/connected-text-grammar-intermediate.json", "words/私.md", "curriculum/grammar.json",
                 "docs/translation-batches/w29-closure-final-001.json", "docs/translation-batches/w31-helper.pyc",
                 "docs/translation-batches/w31-scratch/note.json"]
        self.assertIn("outside_scope", CHECK)
        self.assertEqual(CHECK["outside_scope"](legit + other), sorted(other))

    def test_ledger_binds_only_four_rows_and_source_omissions(self):
        self.assertIn("ledger_errors", CHECK)
        check = CHECK["ledger_errors"]
        old = {"records": [{"path": "words/本.md", "coverage": "complete"}], "checkpoint": None}
        data = {"x": (b"a\r\nb\r\n", b"r\n", ["absent.md"])}
        s = sha256(b"a\r\nb\r\n").hexdigest()
        r = sha256(b"r\n").hexdigest()
        row = {"path": "x", "sourceCommit": CHECK["SOURCE"], "sourceRawSha256": s,
               "sourceSha256": sha256(b"a\nb\n").hexdigest(), "ruGitRawSha256": r, "ruRawSha256": r, "ruSha256": r,
               "coverage": "complete", "reviewStatus": "accepted", "omittedOptionalLinks": ["absent.md"],
               "reviewEvidence": ["docs/translation-batches/w31-grammar-reviewed-source.json"]}
        new = deepcopy(old)
        new["records"].append(row)
        self.assertFalse(check(old, new, data))
        for field in ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruGitRawSha256", "ruRawSha256",
                      "ruSha256", "coverage", "reviewStatus", "omittedOptionalLinks", "reviewEvidence"):
            altered = deepcopy(new)
            altered["records"][1][field] = "incorrect"
            with self.subTest(field=field):
                self.assertTrue(check(old, altered, data))
        for edit in [lambda d: d["records"].pop(), lambda d: d["records"].append(row),
                     lambda d: d["records"][0].update(coverage="partial"),
                     lambda d: d.update(checkpoint="approved")]:
            altered = deepcopy(new)
            edit(altered)
            self.assertTrue(check(old, altered, data))

    def test_snapshot_rejects_unknown_span_register_and_out_of_scope_change(self):
        src, ru = pair()
        ru["title"] = "English only"
        path = CHECK["SETS"][0]
        extra = "grammar/unassigned.json"
        objects = {
            ("rev-parse", "--verify", "HEAD^{commit}"): b"abc\n",
            ("ls-tree", "-r", "--name-only", "-z", "abc"): f"{path}\0{CHECK['CHANGES']}\0".encode(),
            ("show", "abc:" + CHECK["CHANGES"]): json.dumps({extra: []}).encode(),
            ("show", "abc:" + path): json.dumps(ru).encode(),
            ("show", CHECK["SOURCE"] + ":" + path): json.dumps(src).encode(),
            ("diff", "--no-renames", "--name-only", "-z", CHECK["BASE"], "abc"): f"{extra}\0{path}\0".encode(),
            ("show", CHECK["BASE"] + ":" + CHECK["TRACKING"]): b'{"records":[]}',
            ("show", "abc:" + CHECK["TRACKING"]): b'{"records":[]}',
        }
        inputs = CHECK["snapshot"].__globals__
        with patch.dict(inputs, {"git": lambda *args: objects[args]}):
            result = CHECK["snapshot"]("HEAD", ledger=True)
        self.assertFalse(result["verifiedLedger"])
        self.assertIn(f"{extra}: outside W31 scope", result["errors"])
        self.assertIn(f"{extra}: unknown span change set", result["errors"])
        self.assertIn(f"{path}: expected one new tracking record", result["errors"])
        self.assertIn(f"{path}: title: no Russian text in 'English only'", result["errors"])
        self.assertEqual(result["records"][path]["exercises"], 2)

    def test_clean_snapshot_certifies_only_a_checked_ledger(self):
        path, tracking = CHECK["ARTICLE"], CHECK["TRACKING"]
        src, ru = b"# Lesson\n", "# Урок\n".encode()
        s, r = sha256(src).hexdigest(), sha256(ru).hexdigest()
        row = {"path": path, "coverage": "complete", "reviewStatus": "accepted",
               "sourceCommit": CHECK["SOURCE"], "sourceRawSha256": s, "sourceSha256": s,
               "ruGitRawSha256": r, "ruRawSha256": r, "ruSha256": r, "reviewEvidence": [CHECK["ACCEPTED"]]}
        objects = {
            ("rev-parse", "--verify", "HEAD^{commit}"): b"abc\n",
            ("ls-tree", "-r", "--name-only", "-z", "abc"): f"{path}\0{tracking}\0{CHECK['ACCEPTED']}\0".encode(),
            ("show", CHECK["SOURCE"] + ":" + path): src,
            ("show", "abc:" + path): ru,
            ("diff", "--no-renames", "--name-only", "-z", CHECK["BASE"], "abc"): f"{path}\0".encode(),
            ("show", CHECK["BASE"] + ":" + tracking): b'{"records":[]}',
            ("show", "abc:" + tracking): json.dumps({"records": [row]}).encode(),
        }
        snapshot = CHECK["snapshot"]
        with patch.dict(snapshot.__globals__, {"git": lambda *args: objects[args], "SETS": []}):
            for check_ledger in (False, True):
                with self.subTest(check_ledger=check_ledger):
                    report = snapshot("HEAD", ledger=check_ledger)
                    self.assertEqual(report["errors"], [])
                    self.assertIs(report["verifiedLedger"], check_ledger)
