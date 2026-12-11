"""Mutation controls for the W32 closure and its deliberately deferred sources."""

from hashlib import sha256
from contextlib import redirect_stdout
import io
import json
import runpy
from tempfile import TemporaryDirectory
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w32-closure-check.py"
P = "kanji/准.md"
C = {"kanji/冶.md", "kanji/冴.md", "kanji/隼.md"}


class W32Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "the W32 closure proof is missing")
        self.proof = runpy.run_path(str(SCRIPT))
        self.check = self.proof["check_existing"]
        self.old = ("---\r\ntitle: ранг\r\ndistractors: [集, 進, 難]\r\n---\r\n"
                    "冶 и 冴; ещё раз 冴.\r\nСравните со знаком 集.\r\nЕщё одна строка.\r\n")
        self.new = self.old.replace("[集, 進, 難]", "[冴, 冶, 隼]").replace(
            "冶 и 冴; ещё раз 冴.", "[冶](冶.md) и [冴](冴.md); ещё раз [冴](冴.md).").replace(
            "Сравните со знаком 集.", "Сравните с [隼](隼.md).\r\nЗдесь важна правая часть.")
        self.en = ("---\ntitle: quasi\ndistractors: [冴, 冶, 隼]\n---\n"
                   "[冶](冶.md) [冴](冴.md) [冴](冴.md) [隼](隼.md)\n").encode()
        self.exceptions = {
            "3": {"before": "distractors: [集, 進, 難]\r\n", "after": "distractors: [冴, 冶, 隼]\r\n"},
            "6": {"before": "Сравните со знаком 集.\r\n",
                  "after": "Сравните с [隼](隼.md).\r\nЗдесь важна правая часть.\r\n"},
        }

    def test_cli_preserves_unicode_diagnostics_and_utf8_report_on_cp1252(self):
        main = self.proof["main"]
        for errors in ([], [f"{P}: ledger differs; проверка 乃"]):
            for save in (False, True):
                with self.subTest(errors=errors, save=save), TemporaryDirectory() as tmp:
                    report = {
                        "revision": "candidate", "base": "base", "source": "source",
                        "decisionsRevision": "reviewed",
                        "records": {P: {"decision": "author"}, "words/乃.md": {"decision": "author"},
                                    "kanji/停.md": {"decision": "defer"}},
                        "verifiedLedger": not errors, "errors": errors,
                    }
                    def audit(revision, decisions_revision, ledger):
                        self.assertEqual((revision, decisions_revision, ledger),
                                         ("candidate", "reviewed", True))
                        return report
                    saved = Path(tmp) / "report.json"
                    argv = [str(SCRIPT), "--revision", "candidate",
                            "--decisions-revision", "reviewed", "--ledger"]
                    if save:
                        argv += ["--output", str(saved)]
                    with io.TextIOWrapper(io.BytesIO(), encoding="cp1252", errors="strict",
                                          newline="\n", write_through=True) as output:
                        with patch.dict(main.__globals__, audit=audit), patch("sys.argv", argv), \
                                redirect_stdout(output), self.assertRaises(SystemExit) as raised:
                            main()
                        self.assertEqual(raised.exception.code, 1 if errors else 0)
                        console = output.buffer.getvalue().decode("ascii")
                    self.assertEqual(json.loads(console), {
                        "revision": "candidate", "base": "base", "source": "source",
                        "decisionsRevision": "reviewed", "verifiedLedger": not errors,
                        "errors": errors, "decisions": {"author": 2, "defer": 1},
                    })
                    if save:
                        self.assertEqual(saved.read_bytes(),
                                         (json.dumps(report, ensure_ascii=False, sort_keys=True,
                                                     indent=1) + "\n").encode("utf-8"))
                    else:
                        self.assertFalse(saved.exists())

    def errors(self, candidate=None, *, deferred=False):
        return self.check(P, self.old.encode(), self.en,
                          (self.new if candidate is None else candidate).encode(),
                          C, self.exceptions if not deferred else {}, deferred, {6})

    def test_reverse_projection_preserves_every_unregistered_byte(self):
        self.assertEqual(self.errors(), [])
        for candidate in (self.new.replace("Ещё одна", "Другая"), self.new.rstrip("\r\n"),
                          self.new + "\r\n",
                          self.new.replace("Здесь важна", "Здесь другая")):
            with self.subTest(candidate=candidate):
                self.assertTrue(any("projection" in e for e in self.errors(candidate)))

    def test_same_total_with_a_wrong_target_cannot_pass_even_if_wrappers_reverse(self):
        candidate = self.new.replace("ещё раз [冴](冴.md)", "ещё раз [冴](冶.md)")
        self.assertTrue(any("multiplicities" in e for e in self.errors(candidate)))

    def test_registered_wrong_metadata_order_is_not_an_authorization(self):
        self.new = self.new.replace("[冴, 冶, 隼]", "[冶, 冴, 隼]")
        self.exceptions["3"]["after"] = "distractors: [冶, 冴, 隼]\r\n"
        self.assertTrue(any("metadata" in e for e in self.errors()))

    def test_deferred_source_cannot_receive_even_an_otherwise_valid_wrapper(self):
        self.assertEqual(self.errors(self.old, deferred=True), [])
        self.assertTrue(self.errors(self.old.replace("冶 и", "[冶](冶.md) и"), deferred=True))

    def test_registered_line_outside_the_authorized_comparison_is_rejected(self):
        self.new = self.new.replace("Ещё одна строка.", "Иное правило.")
        self.exceptions["7"] = {"before": "Ещё одна строка.\r\n", "after": "Иное правило.\r\n"}
        self.assertTrue(any("unauthorized" in e for e in self.errors()))

    def test_existing_source_order_keeps_an_absent_position_and_russian_only_exclusions(self):
        old = "---\ndistractors: [割, 刻, 験]\nquiz_exclusions: [家, 庫]\n---\n倹\n"
        en = "---\ndistractors: [剣, 倹, 験]\nquiz_exclusions: [家, 亭, 厳]\n---\n[倹](倹.md)\n"
        new = old.replace("刻", "倹").replace("家, 庫", "家, 亭, 庫").replace("\n倹\n", "\n[倹](倹.md)\n")
        exceptions = {str(i + 1): {"before": old.splitlines(True)[i], "after": new.splitlines(True)[i]}
                      for i in (1, 2)}
        def verify(text):
            return self.check("kanji/創.md", old.encode(), en.encode(), text.encode(),
                              {"kanji/倹.md", "kanji/亭.md"}, exceptions, False)
        self.assertEqual(verify(new), [])
        for wrong in (new.replace("割", "剣"), new.replace("亭, 庫", "亭"), new.replace("家, 亭", "亭, 家")):
            self.assertTrue(any("metadata" in e for e in verify(wrong)))

    def test_new_card_requires_source_reading_links_in_the_correct_row(self):
        self.assertIn("check_new", self.proof, "new-card closure is not implemented")
        src = ("---\nkanji: 冶\ntitle: smelt\nquizOnyomi: [ヤ]\n"
               "distractors: [冷, 氷, 密]\nquiz_exclusions: [溶, 勁]\n---\n"
               "| ヤ | on | [冶金](../words/冶金.md) |\n[冷](冷.md)\n").encode()
        text = src.decode().replace("smelt", "плавить").replace("氷, 密", "氷, 准").replace(
            "溶, 勁", "溶, 融").replace("| on |", "| онное |")
        present = {f"kanji/{k}.md" for k in "冶冷氷准溶融"} | {"words/冶金.md"}
        def verify(card):
            return self.proof["check_new"]("kanji/冶.md", src, card.encode(), present, ["融"], {"密": "准"})[0]
        self.assertEqual(verify(text), [])
        wrong = text.replace("[冶金](../words/冶金.md)", "冶金") + "[冶金](../words/冶金.md)\n"
        self.assertTrue(any("reading" in e for e in verify(wrong)))
        for bad in (text.replace("氷, 准", "氷, 密"), text.replace("溶, 融", "溶, 勁"), text.replace("[ヤ]", "[]")):
            self.assertTrue(verify(bad))

    def test_substitute_inherits_only_its_source_foil_link_occurrences(self):
        source = "---\nkanji: 崎\ntitle: cape\ndistractors: [奇, 岩, 密]\n---\n[奇](奇.md) [岩](岩.md) 密\n"
        card = source.replace("cape", "мыс").replace("[奇, 岩, 密]", "[峠, 岩, 理]").replace(
            "[奇](奇.md)", "奇; [峠](峠.md)")
        present = {f"kanji/{k}.md" for k in "崎峠岩理"}
        def verify(text):
            return self.proof["check_new"]("kanji/崎.md", source.encode(), text.encode(),
                                           present, [], {"奇": "峠", "密": "理"})
        errors, omissions = verify(card)
        self.assertEqual(errors, [])
        self.assertEqual(omissions, {"omittedOptionalLinks": ["奇.md"]})
        for bad in (card.replace("[峠](峠.md)", "峠"), card + "[峠](峠.md)\n",
                    card.replace("[峠](峠.md)", "[理](理.md)")):
            with self.subTest(candidate=bad):
                self.assertTrue(any("multiplicities" in e for e in verify(bad)[0]))

    def test_review_guard_amendment_requires_the_recorded_predecessor(self):
        controls = {"guards": {"words/贈呈.md": ["賞"]}, "exceptions": {}, "substitutions": {}}
        amendment = {"changes": {"words/贈呈.md": {"before": ["賞"], "after": []},
                                 "kanji/冶.md": {"before": [], "after": ["処"]}}}
        self.assertIn("amend_guards", self.proof, "review corrections need a separate, bound guard record")
        amended = self.proof["amend_guards"](controls, amendment)
        self.assertEqual(amended["guards"], {"kanji/冶.md": ["処"]})
        self.assertEqual(controls["guards"], {"words/贈呈.md": ["賞"]})
        with self.assertRaisesRegex(ValueError, "predecessor"):
            self.proof["amend_guards"](amended, amendment)

    def test_followup_guards_cannot_skip_or_substitute_the_first_review(self):
        original = b'{"guards":{}}'
        first = json.dumps({"originalDecisionsSha256": sha256(original).hexdigest(),
                            "changes": {P: {"before": [], "after": ["冶"]}}}).encode()
        second = json.dumps({"previousAmendmentSha256": sha256(first).hexdigest(),
                             "changes": {P: {"before": ["冶"], "after": ["冶", "冴"]}}}).encode()
        apply = self.proof["reviewed_decisions"]
        self.assertEqual(apply(original, first, second)["guards"][P], ["冶", "冴"])
        self.assertEqual(apply(original, first, None)["guards"][P], ["冶"])
        for earlier in (None, first + b"\n"):
            with self.subTest(earlier=earlier), self.assertRaises(ValueError):
                apply(original, earlier, second)

    def test_ledger_keeps_deferred_bytes_and_only_closes_cohort_omissions(self):
        self.assertIn("check_ledger", self.proof, "ledger closure is not implemented")
        r = {"path": P, "sourceCommit": "old", "sourceSha256": "en", "sourceRawSha256": "enraw",
             "ruSha256": "oldru", "ruRawSha256": "oldru", "ruGitRawSha256": "oldru",
             "reviewStatus": "accepted", "coverage": "complete", "reviewEvidence": ["old-receipt"],
             "adaptations": ["old-decision"], "omittedOptionalLinks": ["冶.md", "密.md"],
             "omittedQuizExclusions": ["冶", "勁"]}
        hashes = {"sourceSha256": "en", "sourceRawSha256": "enraw", "ruSha256": "newru",
                  "ruRawSha256": "newru", "ruGitRawSha256": "newru"}
        next_r = dict(r, **hashes, sourceCommit=self.proof["SOURCE"], omittedOptionalLinks=["密.md"],
                      omittedQuizExclusions=["勁"], reviewEvidence=["old-receipt", self.proof["EVIDENCE"]],
                      adaptations=["old-decision", "W32: restore"])
        other = "kanji/停.md"
        base = {P: r, other: {"path": other, "sourceCommit": "earlier"}}
        def verify(row, deferred):
            return self.proof["check_ledger"](base, {P: row, other: deferred},
                        {P: {"decision": "restore", **hashes}, other: {"decision": "defer"}}, C)
        self.assertEqual(verify(next_r, base[other]), [])
        for mutation in ({"omittedOptionalLinks":[]}, {"omittedQuizExclusions":["冶", "勁"]},
                         {"ruRawSha256":"oldru"}, {"reviewEvidence":[self.proof["EVIDENCE"]]}):
            self.assertTrue(verify(next_r | mutation, base[other]))
        self.assertTrue(verify(next_r, base[other] | {"sourceCommit": self.proof["SOURCE"]}))
