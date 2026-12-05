"""W8 proof regressions; synthetic fixtures are not content-review evidence."""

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
    "w8_closure_check", REPO / "docs" / "translation-batches" / "w8-closure-check.py")
assert SPEC is not None and SPEC.loader is not None
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)

LESSON = """---
kanji: 央
title: center
strokes: 5
onyomi: [オウ]
kunyomi: []
distractors: [犬]
quiz_exclusions: [中, 無]
---
# 央
[中](中.md)、[無](無.md)。
""".encode()
RUSSIAN = (LESSON.replace(b"center", "центр".encode())
           .replace("[中, 無]".encode(), "[中]".encode())
           .replace("[無](無.md)".encode(), "無".encode()))
WRAPPER_BASE = "См. [央](央.md); компонент 央.\n".encode()
WRAPPER_CURRENT = WRAPPER_BASE.replace(
    "компонент 央".encode(), "компонент [央](../kanji/央.md)".encode())
RECONCILED = "# 央\n[央](../kanji/央.md)\n\n- 中央です。\n(ちゅうおうです。)\n".encode()
DEFERRED = "Прежнее объяснение 央.\n".encode()


class W8ClosureTests(unittest.TestCase):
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
                "words/央.md": "Старое объяснение.\n".encode(),
                "words/中央線.md": DEFERRED,
                "kanji/中.md": "# 中\n".encode(),
                "kanji/犬.md": "# 犬\n".encode(),
            }
            for path, data in base.items():
                self.write(root, path, data)
            ledger = {"records": [{"path": p, "omittedOptionalLinks": []} for p in base]}
            progress = {"entries": [
                {"path": p, "status": status if p == "words/中央.md" else
                 "source-changed" if p in {"words/央.md", "words/中央線.md"} else
                 "reviewed-current"} for p in base]}
            self.write(root, "docs/translation-tracking.json", json.dumps(ledger).encode())
            self.write(root, "docs/translation-progress.json", json.dumps(progress).encode())
            git("add", ".")
            git("commit", "--quiet", "-m", "base fixture")
            base_revision = git("rev-parse", "HEAD").decode().strip()
            stroke = (REPO / "strokes" / "央.json").read_bytes()
            source = {
                "words/中央.md": WRAPPER_CURRENT,
                "words/央.md": RECONCILED,
                "words/中央線.md": DEFERRED.replace(
                    "央".encode(), "[央](../kanji/央.md)".encode()),
                "kanji/央.md": LESSON,
                "strokes/央.json": stroke,
            }
            for path, data in source.items():
                self.write(root, path, data)
            git("add", ".")
            git("commit", "--quiet", "-m", "source fixture")
            source_revision = git("rev-parse", "HEAD").decode().strip()
            self.write(root, "words/中央線.md", DEFERRED)
            self.write(root, "kanji/央.md", RUSSIAN)
            with patch.multiple(CHECKER, ROOT=root, BASE=base_revision,
                                SOURCE=source_revision, COHORT="央",
                                RECONCILED={"words/央.md"}):
                yield root

    def assert_rejected(self, root, path, data, error):
        destination = root / path
        original = destination.read_bytes()
        try:
            if data is None:
                destination.unlink()
            else:
                destination.write_bytes(data)
            report = CHECKER.check()
            self.assertIn(error, report["errors"])
            self.assertGreater(report["summary"]["errorCount"], 0)
        finally:
            destination.write_bytes(original)

    def test_valid_snapshot_proves_wrappers_and_keeps_sibling_word_links(self):
        with self.fixture():
            report = CHECKER.check()
        self.assertEqual([], report["errors"])
        self.assertEqual(1, report["summary"]["addedLinkOccurrences"])
        self.assertEqual(1, report["summary"]["reconciledCardLinkOccurrences"])
        self.assertEqual(1, report["summary"]["deferredSourceChangedCards"])
        wrapper = next(r for r in report["inbound"] if r["path"] == "words/中央.md")
        self.assertTrue(wrapper["wrapperOnly"])
        self.assertEqual({}, wrapper["baseLinks"])
        self.assertEqual({"kanji/央.md": 1}, wrapper["currentLinks"])
        lesson = report["newLessons"][0]
        self.assertTrue(lesson["strokeByteIdentical"])
        self.assertEqual(["中"], lesson["keptSourceQuizExclusions"])
        self.assertEqual(["無"], lesson["omittedQuizExclusions"])
        self.assertEqual(["無.md"], lesson["omittedOptionalLinks"])

    def test_lesson_proof_rejects_raw_metadata_exclusion_and_link_drift(self):
        with self.fixture() as root:
            cases = [
                ("kanji/央.md", None, "kanji/央.md: not authored"),
                ("strokes/央.json", (root / "strokes/央.json").read_bytes() + b"\r\n",
                 "kanji/央.md: stroke differs"),
                ("kanji/央.md", RUSSIAN.replace(b"strokes: 5", b"strokes: 6"),
                 "kanji/央.md: Japanese metadata differs"),
                ("kanji/央.md", RUSSIAN.replace(
                    "quiz_exclusions: [中]".encode(), b"quiz_exclusions: []"),
                 "kanji/央.md: retained source exclusions differ"),
                ("kanji/央.md", RUSSIAN.replace("[中](中.md)".encode(), "中".encode()),
                 "kanji/央.md: available source links omitted: ['kanji/中.md']"),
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
                ("words/央.md", RECONCILED.replace(
                    "[央](../kanji/央.md)".encode(), "央".encode()),
                 "words/央.md: reconciliation links or examples differ"),
                ("words/央.md", RECONCILED.replace(
                    "。\n(".encode(), "。 (".encode()),
                 "words/央.md: reconciliation links or examples differ"),
                ("words/中央線.md", DEFERRED + b"changed prose\n",
                 "words/中央線.md: deferred source-changed card was edited"),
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
