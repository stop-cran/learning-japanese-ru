"""W46 mutation controls for exact wrappers, omissions and immutable adoption evidence."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import runpy
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w46-closure-check.py"


class W46Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "missing W46 closure implementation")
        self.check = runpy.run_path(str(SCRIPT))

    def test_exact_wrapper_preserves_prose_prior_links_and_line_endings(self):
        text = "Слово [縄](縄.md): 縄 — верёвка; не меняйте другое 縄.\n"
        site = {"baseLine": 1, "columnOneBased": 18, "character": "縄", "baseLineText": text[:-1]}
        expected = "Слово [縄](縄.md): [縄](../kanji/縄.md) — верёвка; не меняйте другое 縄.\n".encode()
        self.assertEqual(self.check["word_replay"]("words/縄.md", text.encode(), [site]), expected)
        check = lambda raw: self.check["word_errors"]("words/縄.md", text.encode(), raw, [site])
        self.assertEqual(check(expected), [])
        for bad in (expected.replace(b"\n", b"\r\n"), expected + b"\n",
                    expected.replace("верёвка".encode(), "нить".encode())):
            self.assertTrue(check(bad))

    def test_stale_offsets_duplicate_sites_and_existing_markup_are_rejected(self):
        for text, column in (("[縄](縄.md)\n", 2), ("`縄`\n", 2), ("![縄](image.png)\n", 3),
                             ("縄文字\n", 2)):
            site = {"baseLine": 1, "columnOneBased": column, "character": "縄", "baseLineText": text[:-1]}
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.check["word_replay"]("words/縄.md", text.encode(), [site])
        site = {"baseLine": 1, "columnOneBased": 1, "character": "縄", "baseLineText": "縄 — верёвка."}
        with self.assertRaises(ValueError):
            self.check["word_replay"]("words/縄.md", "縄 — нить.\n".encode(), [site])
        with self.assertRaises(ValueError):
            self.check["word_replay"]("words/縄.md", "縄 — верёвка.\n".encode(), [site, site])

    def test_historical_crlf_binding_is_narrow_and_does_not_rewrite_receipt(self):
        intake = self.check["I"]
        accepted, base = b"accepted source\n", "縄 — верёвка.\n".encode()
        digest = lambda data: sha256(data).hexdigest()
        qualification = {"gitRawSha256": digest(base), "historicalRawSha256": digest(base.replace(b"\n", b"\r\n"))}
        intake["RAW_DOMAIN_QUALIFICATIONS"]["words/縄.md"] = qualification
        record = {"sourceCommit": intake["PRIOR"], "sourceRawSha256": digest(accepted),
                  "sourceSha256": digest(accepted), "ruSha256": digest(base),
                  "ruRawSha256": qualification["historicalRawSha256"]}
        saved = deepcopy(record)
        check = lambda r, p="words/縄.md", b=base: intake["base_binding_errors"](p, r, accepted, b)
        self.assertEqual(check(record), [])
        self.assertEqual(record, saved)
        self.assertTrue(check(record, "words/綱.md"))
        self.assertTrue(check(record, b=base + b"\n"))
        for key in ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruSha256", "ruRawSha256"):
            self.assertTrue(check(record | {key: "wrong"}))
        self.assertTrue(check(record | {"ruGitRawSha256": "wrong"}))
        self.assertEqual(check(record | {"ruGitRawSha256": digest(base)}), [])
        ordinary = record | {"ruRawSha256": digest(base)}
        self.assertEqual(check(ordinary, "words/綱.md"), [])

    def test_missing_on_and_kun_support_requires_both_explicit_empty_selected_lists(self):
        source = ("---\nkanji: 乏\ntitle: lacking\nonyomi: [ボウ]\nkunyomi: [とぼ.しい, とも.しい]\n"
                  "quizOnyomi: [ボウ]\nquizKunyomi: [とぼ.しい]\n---\n## Readings\n"
                  "| ボウ | on | [貧乏](../words/貧乏.md) びんぼう |\n"
                  "| とぼ.しい | kun | [乏しい](../words/乏しい.md) とぼしい |\n"
                  "| とも.しい | kun | 乏しい ともしい |\n").encode()
        good = source.replace(b"title: lacking", "title: недостаток".encode()).replace(
            "quizOnyomi: [ボウ]".encode(), b"quizOnyomi: []").replace(
            "quizKunyomi: [とぼ.しい]".encode(), b"quizKunyomi: []").replace(
            "[貧乏](../words/貧乏.md)".encode(), "貧乏".encode()).replace(
            "[乏しい](../words/乏しい.md)".encode(), "乏しい".encode()).replace(
            b"## Readings", "## Чтения".encode()).replace(
            b"| on |", "| онное |".encode()).replace(b"| kun |", "| кунное |".encode())
        present = {"kanji/乏.md"}
        check = lambda raw: self.check["new_card"]("kanji/乏.md", source, raw, present)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizReadings"], {"quizOnyomi": ["ボウ"], "quizKunyomi": ["とぼ.しい"]})
        self.assertEqual(row["omittedOptionalLinks"], ["../words/乏しい.md", "../words/貧乏.md"])
        for before, after in ((b"quizOnyomi: []\n", b""), (b"quizKunyomi: []\n", b""),
                              (b"quizOnyomi: []", "quizOnyomi: [ボウ]".encode()),
                              ("onyomi: [ボウ]".encode(), b"onyomi: []"),
                              ("ともしい |".encode(), "ともし |".encode())):
            self.assertTrue(check(good.replace(before, after))[0])
        self.assertTrue(self.check["new_card"]("kanji/乏.md", source, good, present | {"words/貧乏.md"})[0])

    def test_crlf_prose_and_raw_strokes_remain_distinct_hash_domains(self):
        source = "---\r\nkanji: 乏\r\ntitle: lacking\r\n---\r\n乏 とぼしい\r\n".encode()
        good = "---\nkanji: 乏\ntitle: недостаток\n---\n乏 とぼしい\n".encode()
        errors, row = self.check["new_card"]("kanji/乏.md", source, good, {"kanji/乏.md"})
        self.assertEqual(errors, [])
        self.assertNotEqual(row["sourceRawSha256"], row["sourceSha256"])
        self.assertEqual(row["ruRawSha256"], row["ruSha256"])
        raw = '{"kanji":"乏","strokes":[]}\r\n'.encode()
        self.assertEqual(self.check["stroke"]("strokes/乏.json", raw, raw)[0], [])
        self.assertTrue(self.check["stroke"]("strokes/乏.json", raw, raw.replace(b"\r\n", b"\n"))[0])

    def test_guard_filter_preserves_order_w44_targets_and_required_distractors(self):
        source = ("---\nkanji: 礎\ntitle: foundation\nquiz_exclusions: [元, 基, 源]\n"
                  "distractors: [楚, 疎]\n---\n礎 [元](元.md) [基](基.md) [源](源.md)。\n").encode()
        good = source.replace(b"title: foundation", "title: фундамент".encode()).replace(
            "[元, 基, 源]".encode(), "[元, 源]".encode()).replace("[基](基.md)".encode(), "基".encode())
        present = {f"kanji/{c}.md" for c in "礎元源楚疎由"}
        check = lambda raw: self.check["new_card"]("kanji/礎.md", source, raw, present)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["基"])
        for guards in ("[源, 元]", "[元]", "[元, 源, 由]", "[元, 基, 源]"):
            self.assertTrue(check(good.replace("[元, 源]".encode(), guards.encode()))[0])
        self.assertTrue(check(good + "Карточка 基 пока недоступна.\n".encode())[0])
        self.assertTrue(self.check["new_card"]("kanji/礎.md", source, good, present - {"kanji/楚.md"})[0])
        self.assertTrue(self.check["new_card"]("kanji/礎.md", source, good, present - {"kanji/源.md"})[0])

    def test_exact_guard_registry_rejects_unapproved_values_positions_and_evidence(self):
        source = ("---\nkanji: 秀\ntitle: outstanding\nquiz_exclusions: [優, 卓, 傑]\n"
                  "distractors: [季, 禿]\n---\n秀\n").encode()
        good = source.replace(b"title: outstanding", "title: выдающийся".encode()).replace(
            "[優, 卓, 傑]".encode(), "[優, 傑, 勝]".encode())
        present = {f"kanji/{c}.md" for c in "秀優傑勝季禿才"}
        review = {"review": "docs/translation-batches/review.json", "reviewRawSha256": sha256(b"review").hexdigest()}
        self.check["GUARD_AMENDMENTS"]["kanji/秀.md"] = [
            review | {"value": "勝", "position": 2, "reason": "Synthetic approved value for mutation control."}]
        check = lambda raw, inventory=present: self.check["new_card"]("kanji/秀.md", source, raw, inventory)
        self.assertEqual(check(good)[0], [])
        for guards in ("[優, 傑]", "[勝, 優, 傑]", "[優, 傑, 勝, 勝]", "[優, 傑, 勝, 才]"):
            self.assertTrue(check(good.replace("[優, 傑, 勝]".encode(), guards.encode()))[0])
        self.assertTrue(check(good, present - {"kanji/勝.md"})[0])
        evidence = self.check["guard_evidence_errors"]
        self.assertEqual(evidence(lambda path: b"review" if path == review["review"] else None), [])
        self.assertTrue(evidence(lambda path: b"changed"))
        self.assertTrue(evidence(lambda path: None))

    def test_approved_shu_guard_requires_only_katsu_after_the_eight_retained_values(self):
        source = ("---\nkanji: 秀\ntitle: excel; outstanding\n"
                  "quiz_exclusions: [優, 傑, 英, 卓, 凌, 超, 越, 才, 最]\n"
                  "distractors: [木, 私, 秒]\n---\n秀\n").encode()
        guards = "[優, 傑, 英, 凌, 超, 越, 才, 最, 勝]"
        good = source.replace(b"title: excel; outstanding", "title: выдающийся; превосходный".encode()).replace(
            "[優, 傑, 英, 卓, 凌, 超, 越, 才, 最]".encode(), guards.encode())
        present = {f"kanji/{char}.md" for char in "秀優傑英凌超越才最勝木私秒少"}
        check = lambda raw, inventory=present: self.check["new_card"]("kanji/秀.md", source, raw, inventory)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["卓"])
        for bad in (
                "[優, 傑, 英, 凌, 超, 越, 才, 最]",
                "[優, 傑, 英, 凌, 超, 越, 才, 勝, 最]",
                "[優, 傑, 英, 凌, 超, 越, 才, 最, 勝, 勝]",
                "[優, 傑, 英, 凌, 超, 越, 才, 最, 勝, 少]",
                "[優, 傑, 英, 凌, 超, 越, 才, 最, 少]",
                "[優, 傑, 英, 卓, 凌, 超, 越, 才, 最, 勝]"):
            with self.subTest(guards=bad):
                self.assertTrue(check(good.replace(guards.encode(), bad.encode()))[0])
        self.assertTrue(check(good, present - {"kanji/勝.md"})[0])
        self.assertFalse(self.check["allowed"]("kanji/勝.md", True))

    def test_approved_shu_guard_requires_the_unchanged_independent_finding(self):
        path = "docs/translation-batches/w46-learner-result-001.json"
        raw = (SCRIPT.parents[2] / path).read_bytes()
        evidence = self.check["guard_evidence_errors"]
        self.assertEqual(evidence(lambda requested: raw if requested == path else None), [])
        self.assertTrue(evidence(lambda requested: raw + b"\n" if requested == path else None))
        self.assertTrue(evidence(lambda requested: None))

    def test_exact_word_proof_preserves_labeled_reading_layout_and_rejects_changed_readings(self):
        accepted = ("---\nword: 紺\ntitle: navy blue\n---\n"
                    "- 紺色です。\n  こんいろです。\n紺 is the character.\n").encode()
        target = accepted.replace("紺 is".encode(), "[紺](../kanji/紺.md) is".encode())
        base = ("---\nword: 紺\ntitle: тёмно-синий\n---\n"
                "- 紺色です。\n  - Чтение: こんいろです。\n紺 — один знак.\n").encode()
        sites = [{"baseLine": 7, "columnOneBased": 1, "character": "紺", "baseLineText": "紺 — один знак."}]
        candidate = base.replace("紺 —".encode(), "[紺](../kanji/紺.md) —".encode())
        check = lambda raw: self.check["check_word"](
            "words/紺.md", accepted, target, base, raw, {"words/紺.md", "kanji/紺.md"}, sites)
        errors, row = check(candidate)
        self.assertEqual(errors, [])
        self.assertEqual(row["examplePairs"], 1)
        self.assertEqual(row["ruRawSha256"], sha256(candidate).hexdigest())
        self.assertTrue(check(candidate.replace("こんいろ".encode(), "こいろ".encode()))[0])

    def test_author_decisions_require_hunk_reasons_presence_and_title_self_check(self):
        hunks = [{"op": "insert", "acceptedRange": [0, 0], "targetRange": [0, 3]}]
        decision = {"disposition": "Переведён полный урок.", "presenceDisposition": "Смысл сохранён.",
                    "sourceHunks": [hunks[0] | {"reason": "Полный перевод."}]}
        check = lambda row: self.check["disposition_errors"]("kanji/秀.md", hunks, row, True)
        self.assertTrue(check(decision))
        good = decision | {"titleSelfCheck": "Сверено с полным зафиксированным пулом и 優/傑."}
        self.assertEqual(check(good), [])
        self.assertTrue(check(good | {"sourceHunks": []}))
        self.assertTrue(check(good | {"presenceDisposition": ""}))
        self.assertTrue(check(good | {"titleSelfCheck": " "}))

    def test_ledger_preserves_other_lanes_and_historical_raw_domain(self):
        path = "words/縄.md"
        rows = {path: {k: "new" for k in self.check["HASHES"]} |
                {"omittedOptionalLinks": [], "omittedQuizExclusions": [], "omittedQuizReadings": {}}}
        base = {"records": [{"path": "kanji/源.md", "adaptations": ["W44: accepted"]},
                            {"path": "grammar/descriptive-contexts.json", "adaptations": ["W43: accepted"]},
                            {"path": "grammar/benefactive-requests.json", "adaptations": ["W45: accepted"]},
                            {"path": path, "ruRawSha256": "historical-crlf", "ruSha256": "historical-lf",
                             "adaptations": ["original"], "reviewEvidence": ["baseline-receipt"]}]}
        saved = deepcopy(base)
        receipt = {"reviewEvidence": ["review"], "records": {path: {"adaptations": ["W46: exact wrapper"]}}}
        current = self.check["expected_ledger"](base, rows, receipt)
        self.assertEqual(self.check["ledger_errors"](base, current, rows, receipt), [])
        self.assertEqual(current["records"][:3], base["records"][:3])
        self.assertEqual(base, saved)
        self.assertEqual(current["records"][3]["adaptations"], ["original", "W46: exact wrapper"])
        self.assertEqual(current["records"][3]["reviewEvidence"], ["baseline-receipt", "review"])
        bad = deepcopy(current)
        bad["records"][0]["adaptations"] = []
        self.assertTrue(self.check["ledger_errors"](base, bad, rows, receipt))
        bad = deepcopy(current)
        bad["records"][3]["reviewEvidence"].remove("baseline-receipt")
        self.assertTrue(self.check["ledger_errors"](base, bad, rows, receipt))

    def test_scope_rejects_concurrent_lanes_and_premature_generated_records(self):
        for path in ("kanji/源.md", "strokes/丹.json", "words/柄.md", "grammar/productive-descriptions.json",
                     "articles/ease-methods-and-descriptive-forms.md", "grammar/benefactive-requests.json",
                     "articles/benefactive-actions.md", "grammar/connected-text-grammar-intermediate.json",
                     "docs/translation-batches/w44-closure-check.py", ".github/copilot-instructions.md"):
            self.assertFalse(self.check["allowed"](path, True))
        for path in ("manifest.json", "docs/translation-tracking.json", "docs/translation-progress.json"):
            self.assertFalse(self.check["allowed"](path, False))

    def test_scope_rejects_unregistered_w46_prefixed_artifacts(self):
        for ledger in (False, True):
            for path in ("docs/translation-batches/w46-unexpected.json",
                         "docs/translation-batches/w46-unreviewed.py",
                         "docs/translation-batches/w46-technical-review-999.md",
                         "docs/translation-batches/w46-author-decisions.json.bak"):
                with self.subTest(path=path, ledger=ledger):
                    self.assertFalse(self.check["allowed"](path, ledger))

    def test_acceptance_binds_reviewed_scope_hashes_dispositions_and_no_authority(self):
        path, asset = "kanji/乏.md", "strokes/乏.json"
        rows = {p: {k: "h" for k in self.check["HASHES"]} for p in (path, asset)}
        acceptance = {"acceptedRevision": "a" * 40, "decisionsRevision": "d" * 40,
                      "reviewerSessionId": "independent-reviewer", "reviewedPaths": [path],
                      "verifiedAssets": {asset: "h"}, "verdict": "accepted-qualified",
                      "verdicts": {"correctness": "CLEAN", "coverage": "CLEAN", "Russian": "CLEAN"},
                      "findingDispositions": [], "qualifications": ["No device test."]}
        receipt = {"sourceCommit": self.check["SOURCE"], "publishedBaseline": "b" * 40,
                   "acceptanceRevision": "a" * 40, "decisionsRevision": "d" * 40,
                   "reviewerSessionId": "independent-reviewer", "verdict": "accepted-qualified",
                   "learnerFacets": acceptance["verdicts"], "findingDispositions": [],
                   "qualifications": acceptance["qualifications"], "records": rows,
                   "reviewEvidence": [self.check["RECEIPT"], self.check["ACCEPTANCE"]],
                   "authority": {"checkpointReady": False, "checkpointAuthority": None,
                                 "deviceMediaReleaseOrOrdinaryActivationApproval": False}}
        check = lambda r, a: self.check["acceptance_errors"]("b" * 40, rows, r, a, acceptance)
        self.assertEqual(check(receipt, acceptance), [])
        for key, value in (("acceptedRevision", "c" * 40), ("reviewedPaths", []), ("verifiedAssets", {}),
                           ("qualifications", []), ("findingDispositions", ["invented"])):
            self.assertTrue(check(receipt, acceptance | {key: value}))
        self.assertTrue(check(receipt | {"decisionsRevision": "c" * 40}, acceptance))
        for key, value in (("checkpointReady", True), ("checkpointAuthority", "granted"),
                           ("deviceMediaReleaseOrOrdinaryActivationApproval", True)):
            self.assertTrue(check(receipt | {"authority": receipt["authority"] | {key: value}}, acceptance))

    def test_omission_totals_count_reading_values_and_owners_from_iterators(self):
        records = iter([{"omittedQuizReadings": {"quizOnyomi": ["ボウ"], "quizKunyomi": ["とぼ.しい"]}},
                        {}, {"omittedQuizReadings": {"quizOnyomi": ["ア"]}}])
        self.assertEqual(self.check["I"]["totals"](records, "omittedQuizReadings"), [3, 2])


if __name__ == "__main__":
    unittest.main()
