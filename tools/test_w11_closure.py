"""W11 closure proof on synthetic Git-blob maps, not a semantic review."""

import importlib.util
import io
import json
from contextlib import redirect_stdout
from pathlib import Path
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w11-closure-check.py"
X, Y = "words/X.md", "words/Y.md"


class W11ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location("w11_checker", SCRIPT)
        cls.checker = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.checker)

    def run_case(self, path, original, target, candidate, **changes):
        base = {path: original.encode()}
        source = {path: target.encode(), X: b"new", Y: b"new"}
        current = {path: candidate.encode(), X: b"new", Y: b"new"}
        current.update(changes)
        return self.checker.audit(base, source, current, {X, Y})

    def test_counts_by_destination_and_reversible_bytes(self):
        path = "words/old.md"
        base = "X X Y [Z](Z.md)\r\n"
        new = "[X](X.md) [X](X.md) [Y](Y.md) [Z](Z.md)\r\n"
        valid = self.run_case(path, base, new, new)
        self.assertEqual([], valid["errors"])
        self.assertEqual({X: 2, Y: 1}, valid["inbound"][path]["actual"])
        for wrong in (new.replace("[X](X.md)", "X", 1), new.replace("](X.md)", "](Y.md)", 1),
                      new.replace("Z.md", "other.md"), new.replace("\r\n", "\n")):
            with self.subTest(wrong=wrong):
                self.assertTrue(self.run_case(path, base, new, wrong)["errors"])

    def test_whole_reconciliation_still_requires_link_occurrences(self):
        path = "words/わざと.md"
        self.assertFalse(self.run_case(path, "old", "[X](X.md)", "новый [X](X.md)")["errors"])
        self.assertTrue(self.run_case(path, "old", "[X](X.md)", "новый X")["errors"])

    def test_only_selected_readings_and_status_passage_may_change(self):
        path = "kanji/阪.md"
        old = ("---\nquizOnyomi: []\nquizKunyomi: []\ndistractors: [降]\n---\n"
               "X\n\nВопросы на ハン и さか в русской редакции пока отключены: статей 阪神 и 大阪 здесь ещё нет.\n\nДалее.\n")
        source = ("---\r\nquizOnyomi: [ハン]\r\nquizKunyomi: [さか]\r\n---\r\n"
                  "[X](../words/X.md)\r\n")
        new = ("---\nquizOnyomi: [ハン]\nquizKunyomi: [さか]\ndistractors: [降]\n---\n"
               "[X](../words/X.md)\n\nДалее.\n")
        self.assertFalse(self.run_case(path, old, source, new)["errors"])
        for wrong in (new.replace("[ハン]", "[]"), new.replace("[さか]", "[さか, さ]"),
                      new.replace("[降]", "[阪]"), new.replace("Далее.", "Далее!"),
                      new.replace("Далее.", old.split("\n\n", 1)[1])):
            with self.subTest(wrong=wrong):
                self.assertTrue(self.run_case(path, old, source, wrong)["errors"])

    def test_missing_word_or_card_or_link_back_to_absent_word_fails(self):
        path = "words/old.md"
        source = {X: b"[Z](Z.md)", path: b"[X](X.md)"}
        base = {path: b"X"}
        valid = {**source, "words/Z.md": b"Z"}
        for missing, diagnostic in ((X, f"{X}: cohort card missing"),
                                    (path, f"{path}: inbound card missing"),
                                    ("words/Z.md", f"{X}: required source Markdown target absent: words/Z.md")):
            with self.subTest(missing=missing):
                current = {p: data for p, data in valid.items() if p != missing}
                self.assertEqual([diagnostic], self.checker.audit(base, source, current, {X})["errors"])
        self.assertFalse(self.checker.audit(base, source, valid, {X})["errors"])

    def test_sai_restores_selected_kun_without_changing_on_or_surrounding_text(self):
        old = ("---\nquizOnyomi: [サイ]\nquizKunyomi: []\n---\nX\n"
               "Для вопросов выбрано только サイ; полный список источника сохраняет также もよう.す и もよお.す. "
               "Вопросы на もよお.す в русской редакции пока отключены: статьи 催し здесь ещё нет. Далее.\n")
        target = "---\r\nquizKunyomi: [もよお.す]\r\n---\r\n[X](../words/X.md)\r\n"
        new = ("---\nquizOnyomi: [サイ]\nquizKunyomi: [もよお.す]\n---\n[X](../words/X.md)\n"
               "Для вопросов выбраны サイ и もよお.す; в полном списке чтений есть также もよう.す. Далее.\n")
        for data, ok in ((new, True), (new.replace("[サイ]", "[]"), False),
                         (new.replace("[もよお.す]", "[]"), False), (new.replace("Далее.", ""), False)):
            with self.subTest(data=data):
                self.assertEqual(ok, not self.run_case("kanji/催.md", old, target, data)["errors"])

    def test_checker_exit_reports_nonzero_on_proof_failure(self):
        for candidate, rc in (("[X](X.md)", 0), ("X", 1)):
            report = self.run_case("words/old.md", "X", "[X](X.md)", candidate)
            with patch.object(self.checker, "snapshot", return_value=report), redirect_stdout(io.StringIO()) as output:
                self.assertEqual(rc, self.checker.main([]))
                self.assertEqual(report, json.loads(output.getvalue()))
