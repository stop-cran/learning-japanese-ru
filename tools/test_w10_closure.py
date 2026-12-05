"""W10 proof regressions; synthetic fixtures are not content-review evidence."""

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
    "w10_closure_check", REPO / "docs" / "translation-batches" / "w10-closure-check.py")
assert SPEC is not None and SPEC.loader is not None
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)

LESSON = """---
kanji: 央
title: center
strokes: 5
onyomi: [オウ]
kunyomi: []
quizOnyomi: [オウ]
distractors: [犬, 無]
quiz_exclusions: [中, 無]
---
# 央
[中](中.md)、[無](無.md)。
| オウ | on | [央央](../words/央央.md) |
""".encode()
RUSSIAN = (LESSON.replace(b"center", "центр".encode())
           .replace("[中, 無]".encode(), "[中]".encode())
           .replace("[犬, 無]".encode(), "[犬, 猫]".encode())
           .replace("[無](無.md)".encode(), "無".encode())
           .replace("quizOnyomi: [オウ]".encode(), b"quizOnyomi: []")
           .replace("[央央](../words/央央.md)".encode(), "央央".encode()))
RESTORED_BASE = """---
kanji: 甲
title: панцирь
strokes: 5
distractors: [犬, 猫]
quiz_exclusions: [中, 牛]
---
# 甲
央 пока отсутствует.
""".encode()
RESTORED_SOURCE = (RESTORED_BASE.replace("[犬, 猫]".encode(), "[犬, 央, 無]".encode())
                   .replace("[中, 牛]\n".encode(), "[中, 央, 無]\n".encode())
                   .replace("央 пока отсутствует.".encode(), "[央](央.md).".encode()))
RESTORED_CURRENT = (RESTORED_BASE.replace("[犬, 猫]".encode(), "[犬, 央, 猫]".encode())
                    .replace("[中, 牛]\n".encode(), "[中, 牛, 央]\n".encode())
                    .replace("央 пока отсутствует.".encode(), "[央](央.md).".encode()))
WRAPPER_BASE = "См. [央](央.md); компонент 央.\n".encode()
WRAPPER_CURRENT = WRAPPER_BASE.replace(
    "компонент 央".encode(), "компонент [央](../kanji/央.md)".encode())
RECONCILED = "# 央\n[央](../kanji/央.md)、[中](../kanji/中.md)\n\n- 中央です。（ちゅうおうです。）\n".encode()
DEFERRED = "Прежнее объяснение 央.\n".encode()


class W10ClosureTests(unittest.TestCase):
    def write(self, root, path, data):
        destination = root / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)

    @contextmanager
    def fixture(self, lesson=LESSON):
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
                "words/中央.md": WRAPPER_BASE,
                "words/央.md": "Старое объяснение.\n".encode(),
                "words/中央線.md": DEFERRED,
                "kanji/中.md": "# 中\n".encode(),
                "kanji/犬.md": "# 犬\n".encode(),
                "kanji/猫.md": "# 猫\n".encode(),
                "kanji/甲.md": RESTORED_BASE,
            }
            for path, data in base.items():
                self.write(root, path, data)
            ledger = {"records": [{"path": p, "omittedOptionalLinks": []} for p in base]}
            progress = {"entries": [
                {"path": p, "status": "source-changed"
                 if p in {"words/央.md", "words/中央線.md"} else "reviewed-current"}
                for p in base]}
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
                "kanji/央.md": lesson,
                "kanji/甲.md": RESTORED_SOURCE,
                "strokes/央.json": stroke,
            }
            for path, data in source.items():
                self.write(root, path, data)
            git("add", ".")
            git("commit", "--quiet", "-m", "source fixture")
            source_revision = git("rev-parse", "HEAD").decode().strip()
            self.write(root, "words/中央線.md", DEFERRED)
            self.write(root, "kanji/央.md", RUSSIAN)
            self.write(root, "kanji/甲.md", RESTORED_CURRENT)
            with patch.multiple(CHECKER, ROOT=root, BASE=base_revision,
                                SOURCE=source_revision, COHORT="央",
                                RECONCILED={"words/央.md"},
                                RESTORED_EXCLUSIONS={"甲": "央"},
                                RESTORED_DISTRACTORS={"甲": "央"}):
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

    def test_valid_snapshot_proves_lessons_closure_and_restorations(self):
        with self.fixture():
            report = CHECKER.check()
        self.assertEqual([], report["errors"])
        summary = report["summary"]
        self.assertEqual(1, summary["addedLinkOccurrences"])
        self.assertEqual(1, summary["reconciledCardLinkOccurrences"])
        self.assertEqual(1, summary["deferredSourceChangedCards"])
        self.assertEqual(1, summary["restorationInboundLinkOccurrences"])
        self.assertEqual(1, summary["restoredExclusionPairs"])
        self.assertEqual(1, summary["restoredDistractors"])
        self.assertEqual(1, summary["replacedDistractorOccurrences"])
        wrapper = next(r for r in report["inbound"] if r["path"] == "words/中央.md")
        self.assertTrue(wrapper["wrapperOnly"])
        self.assertEqual({"kanji/央.md": 1}, wrapper["currentLinks"])
        reconciled = next(r for r in report["inbound"] if r["path"] == "words/央.md")
        self.assertEqual(1, reconciled["sourceExampleCount"])
        restoration = report["restorations"][0]
        self.assertEqual(["無"], restoration["remainingAbsentExclusions"])
        self.assertTrue(restoration["otherMetadataUnchanged"])
        lesson = report["newLessons"][0]
        self.assertTrue(lesson["strokeByteIdentical"])
        self.assertEqual(["中"], lesson["keptSourceQuizExclusions"])
        self.assertEqual(["無"], lesson["omittedQuizExclusions"])
        self.assertEqual(["../words/央央.md", "無.md"], lesson["omittedOptionalLinks"])
        self.assertEqual({"quizOnyomi": ["オウ"]}, lesson["omittedQuizReadings"])
        self.assertEqual(["無"], lesson["removedDistractors"])
        self.assertEqual(["猫"], lesson["addedDistractors"])

    def test_main_writes_report_and_exits_nonzero_on_errors(self):
        with (self.fixture() as root, tempfile.TemporaryDirectory() as directory,
              patch("builtins.print")):
            output = Path(directory) / "intake.json"
            self.assertEqual(0, CHECKER.main(["--output", str(output)]))
            self.assertEqual([], json.loads(output.read_text(encoding="utf-8"))["errors"])
            (root / "kanji/央.md").unlink()
            self.assertEqual(1, CHECKER.main(["--output", str(output)]))
            self.assertIn("kanji/央.md: not authored",
                          json.loads(output.read_text(encoding="utf-8"))["errors"])

    def test_lesson_proof_rejects_stroke_metadata_exclusion_distractor_and_link_drift(self):
        with self.fixture() as root:
            cases = [
                ("kanji/央.md", None, "kanji/央.md: not authored"),
                ("strokes/央.json", b"{}", "kanji/央.md: stroke differs"),
                ("kanji/央.md", RUSSIAN.replace(b"strokes: 5", b"strokes: 6"),
                 "kanji/央.md: Japanese metadata differs"),
                ("kanji/央.md", RUSSIAN.replace(b"kunyomi: []\n", b""),
                 "kanji/央.md: Japanese metadata differs"),
                ("kanji/央.md", RUSSIAN.replace(
                    "quiz_exclusions: [中]".encode(), b"quiz_exclusions: []"),
                 "kanji/央.md: retained source exclusions differ"),
                ("kanji/央.md", RUSSIAN.replace("[犬, 猫]".encode(), "[猫, 中]".encode()),
                 "kanji/央.md: available source distractors not retained in order"),
                ("kanji/央.md", RUSSIAN.replace("[中](中.md)".encode(), "中".encode()),
                 "kanji/央.md: available source links omitted: ['kanji/中.md']"),
            ]
            for path, data, error in cases:
                with self.subTest(error=error):
                    self.assert_rejected(root, path, data, error)

    def test_quiz_reading_narrowing_requires_subset_and_absent_example(self):
        with self.fixture() as root:
            cases = [
                (RUSSIAN.replace(b"quizOnyomi: []", "quizOnyomi: [ケイ]".encode()),
                 "kanji/央.md: quizOnyomi is not an ordered subset of the source"),
                (RUSSIAN.replace(b"quizOnyomi: []\n", b""),
                 "kanji/央.md: quizOnyomi is not an ordered subset of the source"),
                (RUSSIAN.replace(b"quizOnyomi: []\n", b"quizOnyomi: []\nquizKunyomi: []\n"),
                 "kanji/央.md: quizKunyomi added although the source has none"),
            ]
            for data, error in cases:
                with self.subTest(error=error):
                    self.assert_rejected(root, "kanji/央.md", data, error)
            self.write(root, "words/央央.md", "# 央央\n".encode())
            self.assertIn("kanji/央.md: quizOnyomi オウ dropped although its example exists",
                          CHECKER.check()["errors"])

    def test_quiz_reading_drop_requires_a_linked_source_example(self):
        unlinked = LESSON.replace("[央央](../words/央央.md)".encode(), "央央".encode())
        with self.fixture(unlinked):
            self.assertIn(
                "kanji/央.md: quizOnyomi オウ dropped without a linked source example",
                CHECKER.check()["errors"])

    def test_restoration_without_restored_distractors_keeps_base_distractors(self):
        with self.fixture(), patch.object(CHECKER, "RESTORED_DISTRACTORS", {}):
            self.assertIn("kanji/甲.md: restoration metadata differs", CHECKER.check()["errors"])

    def test_inbound_proof_rejects_wrapper_reconciliation_deferral_and_scope_drift(self):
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
                    "（ちゅうおうです。）".encode(), "（ちゅうおう。）".encode()),
                 "words/央.md: reconciliation links or examples differ"),
                ("words/央.md", RECONCILED + "[央](../kanji/央.md)\n".encode(),
                 "words/央.md: reconciliation links or examples differ"),
                ("words/央.md", RECONCILED.replace(
                    "[中](../kanji/中.md)".encode(), "中".encode()),
                 "words/央.md: reconciliation links or examples differ"),
                ("words/中央線.md", DEFERRED + b"edit\n",
                 "words/中央線.md: deferred source-changed card was edited"),
                ("kanji/猫.md", "# 猫\nправка\n".encode(),
                 "kanji/猫.md: changed outside the W10 scope"),
            ]
            for path, data, error in cases:
                with self.subTest(error=error):
                    self.assert_rejected(root, path, data, error)

    def test_inbound_proof_rejects_unexpected_baseline_status(self):
        original = CHECKER.git

        def git(*args):
            data = original(*args)
            if args[0] == "show" and args[1].endswith("translation-progress.json"):
                progress = json.loads(data)
                for entry in progress["entries"]:
                    if entry["path"] == "words/中央.md":
                        entry["status"] = "pending"
                data = json.dumps(progress).encode()
            return data

        with self.fixture(), patch.object(CHECKER, "git", git):
            self.assertIn("words/中央.md: unexpected baseline status or cohort link",
                          CHECKER.check()["errors"])

    def test_restoration_proof_rejects_missing_misordered_and_extra_changes(self):
        with self.fixture() as root:
            error = "kanji/甲.md: restoration metadata differs"
            cases = [
                (RESTORED_CURRENT.replace("[中, 牛, 央]".encode(), "[中, 牛]".encode()), error),
                (RESTORED_CURRENT.replace("[中, 牛, 央]".encode(), "[央, 牛, 中]".encode()),
                 error),
                (RESTORED_CURRENT.replace("[中, 牛, 央]".encode(), "[中, 牛, 央, 猫]".encode()),
                 error),
                (RESTORED_CURRENT.replace("[中, 牛, 央]".encode(), "[中, 牛, 央, 牛]".encode()),
                 error),
                (RESTORED_CURRENT.replace("[犬, 央, 猫]".encode(), "[犬, 猫]".encode()),
                 error),
                (RESTORED_CURRENT.replace("[犬, 央, 猫]".encode(), "[央, 犬, 猫]".encode()),
                 error),
                (RESTORED_CURRENT.replace(b"strokes: 5", b"strokes: 6"), error),
                (RESTORED_CURRENT.replace("[央](央.md).".encode(), "央.".encode()),
                 "kanji/甲.md: restoration link counts differ"),
            ]
            for data, expected in cases:
                with self.subTest(data=data):
                    self.assert_rejected(root, "kanji/甲.md", data, expected)


if __name__ == "__main__":
    unittest.main()
