"""W9 proof regressions; synthetic fixtures are not content-review evidence."""

from contextlib import contextmanager
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch


REPO = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "w9_closure_check", REPO / "docs" / "translation-batches" / "w9-closure-check.py")
assert SPEC is not None and SPEC.loader is not None
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)

LESSON = """---
word: 新語
reading: しんご
title: new word
quiz_exclusions: [中, 無]
---
# 新語 (しんご) - new word
[中](中.md)、[無](無.md)。

- 新語を覚えます。 (しんごをおぼえます。) - I learn a new word.
""".encode()
RUSSIAN = (LESSON.replace(b"new word", "новое слово".encode())
           .replace("[中, 無]".encode(), "[中]".encode())
           .replace("[無](無.md)".encode(), "無".encode())
           .replace(b" - I learn a new word.", " — Я учу новое слово.".encode()))
WRAPPER_BASE = "См. 中; слово 新語.\n".encode()
WRAPPER_CURRENT = WRAPPER_BASE.replace(
    "слово 新語".encode(), "слово [新語](新語.md)".encode())
RECONCILED = ("# 菓\n[新語](新語.md)、[中](中.md)\n\n- 菓子を食べます。  \n"
              "  かしをたべます。  \n  \"I eat sweets.\"\n").encode()
DEFERRED = "Прежнее объяснение 新語.\n".encode()
DROPPED_INBOUND = "Прежнее объяснение 旧語.\n".encode()


class W9ClosureTests(unittest.TestCase):
    def write(self, root, path, data):
        destination = root / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)

    @contextmanager
    def fixture(self, status="reviewed-current", prelinked=False):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            def git(*args):
                return subprocess.check_output(
                    ["git", "-C", str(root), "-c", "commit.gpgsign=false", *args],
                    stderr=subprocess.PIPE)

            git("init", "--quiet")
            git("config", "user.name", "Fixture")
            git("config", "user.email", "fixture@example.invalid")
            self.write(root, ".gitattributes", b"* -text\n")
            base = {
                "words/中央.md": WRAPPER_CURRENT if prelinked else WRAPPER_BASE,
                "words/菓.md": "Старое объяснение.\n".encode(),
                "words/旧.md": DEFERRED,
                "words/わざ.md": DROPPED_INBOUND,
                "words/中.md": "# 中\n".encode(),
            }
            for path, data in base.items():
                self.write(root, path, data)
            ledger = {"records": [{"path": p, "sourceCommit": "0" * 40,
                                   "omittedOptionalLinks": []} for p in base]}
            progress = {"entries": [
                {"path": p, "status": status if p == "words/中央.md" else
                 "source-changed" if p in {"words/菓.md", "words/旧.md", "words/わざ.md"}
                 else "reviewed-current"} for p in base]}
            self.write(root, "docs/translation-tracking.json", json.dumps(ledger).encode())
            self.write(root, "docs/translation-progress.json", json.dumps(progress).encode())
            git("add", ".")
            git("commit", "--quiet", "-m", "base fixture")
            base_revision = git("rev-parse", "HEAD").decode().strip()
            source = {
                "words/中央.md": WRAPPER_CURRENT,
                "words/菓.md": RECONCILED,
                "words/旧.md": DEFERRED.replace("新語".encode(), "[新語](新語.md)".encode()),
                "words/わざ.md": DROPPED_INBOUND.replace(
                    "旧語".encode(), "[旧語](旧語.md)".encode()),
                "words/新語.md": LESSON,
                "words/旧語.md": "# 旧語\n".encode(),
            }
            for path, data in source.items():
                self.write(root, path, data)
            git("add", ".")
            git("commit", "--quiet", "-m", "source fixture")
            source_revision = git("rev-parse", "HEAD").decode().strip()
            self.write(root, "words/旧.md", DEFERRED)
            self.write(root, "words/わざ.md", DROPPED_INBOUND)
            self.write(root, "words/新語.md", RUSSIAN)
            (root / "words/旧語.md").unlink()
            with patch.multiple(CHECKER, ROOT=root, BASE=base_revision,
                                SOURCE=source_revision, COHORT=("新語",),
                                DROPPED=("旧語",), RECONCILED={"words/菓.md"}):
                yield root

    def assert_rejected(self, root, path, data, error):
        destination = root / path
        original = destination.read_bytes() if destination.exists() else None
        try:
            if data is None:
                destination.unlink()
            else:
                destination.write_bytes(data)
            report = CHECKER.check()
            self.assertIn(error, report["errors"])
            self.assertGreater(report["summary"]["errorCount"], 0)
        finally:
            if original is None:
                destination.unlink(missing_ok=True)
            else:
                destination.write_bytes(original)

    def test_valid_snapshot_proves_wrappers_examples_and_deferrals(self):
        with self.fixture():
            report = CHECKER.check()
        self.assertEqual([], report["errors"])
        summary = report["summary"]
        self.assertEqual(1, summary["addedLinkOccurrences"])
        self.assertEqual(1, summary["reconciledCardLinkOccurrences"])
        self.assertEqual(1, summary["deferredSourceChangedCards"])
        self.assertEqual(1, summary["deferredInboundLinks"])
        self.assertEqual(1, summary["newLessonSourceExamples"])
        wrapper = next(r for r in report["inbound"] if r["path"] == "words/中央.md")
        self.assertTrue(wrapper["wrapperOnly"])
        self.assertEqual({"words/新語.md": 1}, wrapper["addedWrappers"])
        reconciled = next(r for r in report["inbound"] if r["path"] == "words/菓.md")
        self.assertEqual(1, reconciled["sourceExampleCount"])
        self.assertEqual([{
            "path": "words/わざ.md", "target": "words/旧語.md", "link": "旧語.md",
            "baseStatus": "source-changed", "recordSourceCommit": "0" * 40,
            "unchanged": True,
            "reason": "dropped cohort word: target quiz_exclusions name an absent RU word",
        }], report["deferredInboundLinks"])
        lesson = report["newLessons"][0]
        self.assertEqual(["中"], lesson["keptSourceQuizExclusions"])
        self.assertEqual(["無"], lesson["omittedQuizExclusions"])
        self.assertEqual(["無.md"], lesson["omittedOptionalLinks"])

    def test_main_writes_report_and_exits_nonzero_on_errors(self):
        with (self.fixture() as root, tempfile.TemporaryDirectory() as directory,
              patch("builtins.print")):
            output = Path(directory) / "intake.json"
            self.assertEqual(0, CHECKER.main(["--output", str(output)]))
            self.assertEqual([], json.loads(output.read_text(encoding="utf-8"))["errors"])
            (root / "words/新語.md").unlink()
            self.assertEqual(1, CHECKER.main(["--output", str(output)]))
            self.assertIn("words/新語.md: not authored",
                          json.loads(output.read_text(encoding="utf-8"))["errors"])

    def test_examples_accept_fullwidth_reading_layout(self):
        with self.fixture() as root:
            self.write(root, "words/新語.md", RUSSIAN.replace(
                "。 (しんごをおぼえます。)".encode(), "。（しんごをおぼえます。）".encode()))
            self.assertEqual([], CHECKER.check()["errors"])

    def test_lesson_proof_rejects_metadata_exclusion_link_and_example_drift(self):
        with self.fixture() as root:
            cases = [
                ("words/新語.md", None, "words/新語.md: not authored"),
                ("words/新語.md", RUSSIAN.replace(
                    "reading: しんご".encode(), "reading: しんごう".encode()),
                 "words/新語.md: Japanese metadata differs"),
                ("words/新語.md", RUSSIAN.replace(
                    "reading: しんご\n".encode(), "reading: しんご\njlpt: 5\n".encode()),
                 "words/新語.md: Japanese metadata differs"),
                ("words/新語.md", RUSSIAN.replace(
                    "quiz_exclusions: [中]".encode(), b"quiz_exclusions: []"),
                 "words/新語.md: retained source exclusions differ"),
                ("words/新語.md", RUSSIAN.replace("[中](中.md)".encode(), "中".encode()),
                 "words/新語.md: available source links omitted: ['words/中.md']"),
                ("words/新語.md", RUSSIAN.replace(
                    "(しんごをおぼえます。)".encode(), "(しんごをおぼえる。)".encode()),
                 "words/新語.md: source examples missing: ['新語を覚えます。']"),
            ]
            for path, data, error in cases:
                with self.subTest(error=error):
                    self.assert_rejected(root, path, data, error)

    def test_inbound_proof_rejects_content_counts_examples_and_deferred_edits(self):
        with self.fixture() as root:
            cases = [
                ("words/中央.md", WRAPPER_CURRENT + b"changed prose\n",
                 "words/中央.md: wrapper or target-count mismatch"),
                ("words/中央.md", WRAPPER_BASE,
                 "words/中央.md: wrapper or target-count mismatch"),
                ("words/中央.md", WRAPPER_CURRENT.replace(
                    "См. 中".encode(), "См. [中](中.md)".encode()),
                 "words/中央.md: wrapper or target-count mismatch"),
                ("words/菓.md", RECONCILED.replace(
                    "[新語](新語.md)".encode(), "[新語](新語.md)、[新語](新語.md)".encode()),
                 "words/菓.md: reconciliation links or examples differ"),
                ("words/菓.md", RECONCILED.replace("[中](中.md)".encode(), "中".encode()),
                 "words/菓.md: reconciliation links or examples differ"),
                ("words/菓.md", RECONCILED.replace(
                    "かしをたべます。".encode(), "おかしをたべます。".encode()),
                 "words/菓.md: reconciliation links or examples differ"),
                ("words/旧.md", DEFERRED + b"changed prose\n",
                 "words/旧.md: deferred source-changed card was edited"),
            ]
            for path, data, error in cases:
                with self.subTest(error=error):
                    self.assert_rejected(root, path, data, error)

    def test_dropped_word_stays_absent_and_its_inbound_card_unchanged(self):
        with self.fixture() as root:
            cases = [
                ("words/旧語.md", "# 旧語\n".encode(),
                 "words/旧語.md: dropped cohort word was authored"),
                ("words/わざ.md", DROPPED_INBOUND.replace(
                    "旧語".encode(), "[旧語](旧語.md)".encode()),
                 "words/わざ.md: card linking a dropped word was edited"),
            ]
            for path, data, error in cases:
                with self.subTest(error=error):
                    self.assert_rejected(root, path, data, error)

    def test_wrapper_proof_rejects_an_unexpected_baseline(self):
        for status, prelinked in [("pending", False), ("reviewed-current", True)]:
            with self.subTest(status=status, prelinked=prelinked):
                with self.fixture(status=status, prelinked=prelinked):
                    report = CHECKER.check()
                self.assertIn("words/中央.md: unexpected baseline status or cohort link",
                              report["errors"])


if __name__ == "__main__":
    unittest.main()
