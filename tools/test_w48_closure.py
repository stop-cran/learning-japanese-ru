"""W48 controls for exact wrappers, raw domains and independent adoption."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import runpy
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w48-closure-check.py"


class W48Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "missing W48 closure implementation")
        self.check = runpy.run_path(str(SCRIPT))

    def test_same_line_wrappers_use_original_positions_and_keep_other_bytes(self):
        text = "豪 — величие, 華 — пышность; [花](花.md).\n"
        sites = [{"baseLine": 1, "columnOneBased": col, "character": char, "baseLineText": text[:-1]}
                 for col, char in ((1, "豪"), (14, "華"))]
        expected = "[豪](../kanji/豪.md) — величие, [華](../kanji/華.md) — пышность; [花](花.md).\n".encode()
        self.assertEqual(self.check["word_replay"]("words/豪華.md", text.encode(), sites), expected)
        check = lambda raw: self.check["word_errors"]("words/豪華.md", text.encode(), raw, sites)
        self.assertEqual(check(expected), [])
        for bad in (expected.replace(b"\n", b"\r\n"), expected + b"\n",
                    expected.replace("величие".encode(), "богатство".encode())):
            self.assertTrue(check(bad))

    def test_plant_unit_and_transcription_wrappers_preserve_visible_text(self):
        cases = (
            ("words/茉莉花.md", "**茉莉** — одно название.\n莉 даёт リ.\n",
             ((1, 3, "茉"), (2, 1, "莉")),
             "**[茉](../kanji/茉.md)莉** — одно название.\n[莉](../kanji/莉.md) даёт リ.\n"),
            ("words/鉢.md", "Запись 鉢多羅（はったら）.\n", ((1, 8, "鉢"),),
             "Запись [鉢](../kanji/鉢.md)多羅（はったら）.\n"),
        )
        for path, text, anchors, expected in cases:
            sites = [{"baseLine": line, "columnOneBased": col, "character": char,
                      "baseLineText": text.splitlines()[line - 1]} for line, col, char in anchors]
            with self.subTest(path=path):
                self.assertEqual(self.check["word_replay"](path, text.encode(), sites), expected.encode())

    def test_stale_positions_duplicate_sites_and_existing_markup_are_rejected(self):
        for text, col in (("[隣](隣.md)\n", 2), ("`隣`\n", 2), ("![隣](image.png)\n", 3), ("隣人\n", 2)):
            site = {"baseLine": 1, "columnOneBased": col, "character": "隣", "baseLineText": text[:-1]}
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.check["word_replay"]("words/隣.md", text.encode(), [site])
        site = {"baseLine": 1, "columnOneBased": 1, "character": "隣", "baseLineText": "隣 — соседний."}
        with self.assertRaises(ValueError):
            self.check["word_replay"]("words/隣.md", "隣 — близкий.\n".encode(), [site])
        with self.assertRaises(ValueError):
            self.check["word_replay"]("words/隣.md", "隣 — соседний.\n".encode(), [site, site])

    def test_old_unrecorded_link_is_restored_alongside_new_source_growth(self):
        accepted = ("---\nword: 茉莉花\ntitle: jasmine\n---\n"
                    "茉 is part of 茉莉.\n[莉](../kanji/莉.md) gives リ.\n").encode()
        target = accepted.replace("茉 is".encode(), "[茉](../kanji/茉.md) is".encode())
        base = ("---\nword: 茉莉花\ntitle: жасмин\n---\n"
                "茉 входит в 茉莉.\n莉 даёт リ.\n").encode()
        sites = [
            {"baseLine": 5, "columnOneBased": 1, "character": "茉", "baseLineText": "茉 входит в 茉莉."},
            {"baseLine": 6, "columnOneBased": 1, "character": "莉", "baseLineText": "莉 даёт リ."},
        ]
        candidate = ("---\nword: 茉莉花\ntitle: жасмин\n---\n"
                     "[茉](../kanji/茉.md) входит в 茉莉.\n[莉](../kanji/莉.md) даёт リ.\n").encode()
        present = {"words/茉莉花.md", "kanji/茉.md", "kanji/莉.md"}
        check = lambda raw: self.check["check_word"]("words/茉莉花.md", accepted, target, base, raw, present, sites)
        self.assertEqual(check(candidate)[0], [])
        self.assertTrue(check(candidate.replace("[莉](../kanji/莉.md)".encode(), "莉".encode()))[0])
        links = self.check["I"]["W36"]["expected_links"]("words/茉莉花.md", accepted, target, base, present)
        self.assertEqual(links["kanji/莉.md"], {"accepted": 1, "target": 1, "base": 0, "expected": 1})
        self.assertEqual(links["kanji/茉.md"], {"accepted": 0, "target": 1, "base": 0, "expected": 1})

    def test_historical_crlf_binding_is_path_and_byte_specific(self):
        intake = self.check["I"]
        accepted, base = b"source\n", "隣 — соседний.\n".encode()
        digest = lambda data: sha256(data).hexdigest()
        qualification = {"gitRawSha256": digest(base), "historicalRawSha256": digest(base.replace(b"\n", b"\r\n"))}
        intake["RAW_DOMAIN_QUALIFICATIONS"]["words/隣.md"] = qualification
        record = {"sourceCommit": intake["PRIOR"], "sourceRawSha256": digest(accepted),
                  "sourceSha256": digest(accepted), "ruSha256": digest(base),
                  "ruRawSha256": qualification["historicalRawSha256"]}
        saved = deepcopy(record)
        check = lambda row, path="words/隣.md", data=base: intake["base_binding_errors"](path, row, accepted, data)
        self.assertEqual(check(record), [])
        self.assertEqual(record, saved)
        self.assertTrue(check(record, "words/霧.md"))
        self.assertTrue(check(record, data=base + b"\n"))
        for key in ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruSha256", "ruRawSha256", "ruGitRawSha256"):
            self.assertTrue(check(record | {key: "wrong"}))
        self.assertEqual(check(record | {"ruGitRawSha256": digest(base)}), [])
        self.assertEqual(check(record | {"ruRawSha256": digest(base)}, "words/霧.md"), [])

    def test_crlf_source_prose_normalizes_but_stroke_identity_does_not(self):
        source = "---\r\nkanji: 莉\r\ntitle: jasmine\r\n---\r\n莉 リ\r\n".encode()
        good = "---\nkanji: 莉\ntitle: жасмин\n---\n莉 リ\n".encode()
        errors, row = self.check["new_card"]("kanji/莉.md", source, good, {"kanji/莉.md"})
        self.assertEqual(errors, [])
        self.assertNotEqual(row["sourceRawSha256"], row["sourceSha256"])
        self.assertEqual(row["ruRawSha256"], row["ruSha256"])
        raw = '{"kanji":"莉","strokes":[]}\r\n'.encode()
        self.assertEqual(self.check["stroke"]("strokes/莉.json", raw, raw)[0], [])
        self.assertTrue(self.check["stroke"]("strokes/莉.json", raw, raw.replace(b"\r\n", b"\n"))[0])

    def test_ordered_source_guards_and_required_distractors_survive_omission(self):
        source = ("---\nkanji: 茉\ntitle: jasmine\nquiz_exclusions: [莉, 茅, 花]\n"
                  "distractors: [末, 未]\n---\n茉 [莉](莉.md) [茅](茅.md) [花](花.md)。\n").encode()
        good = source.replace(b"title: jasmine", "title: жасмин".encode()).replace(
            "[莉, 茅, 花]".encode(), "[莉, 花]".encode()).replace("[茅](茅.md)".encode(), "茅".encode())
        present = {f"kanji/{char}.md" for char in "茉莉花末未茶"}
        check = lambda raw: self.check["new_card"]("kanji/茉.md", source, raw, present)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["茅"])
        self.assertEqual(row["omittedOptionalLinks"], ["茅.md"])
        for guards in ("[花, 莉]", "[莉]", "[莉, 花, 茶]", "[莉, 茅, 花]"):
            self.assertTrue(check(good.replace("[莉, 花]".encode(), guards.encode()))[0])
        self.assertTrue(check(good + "Карточка 茅 пока недоступна.\n".encode())[0])
        self.assertTrue(self.check["new_card"]("kanji/茉.md", source, good, present - {"kanji/未.md"})[0])

    def test_false_example_parse_is_exact_and_keeps_japanese_on_the_line(self):
        source = ("---\nkanji: 躍\ntitle: leap\n---\n- [跳](跳.md) (“hop; spring up”): Kanjipedia gives 跳 the "
                  "second sense おどる。おどりあがる。 (with おどる outside the Joyo table) and gives 躍 おどる。\n").encode()
        good = ("---\nkanji: 躍\ntitle: прыжок\n---\n- [跳](跳.md) («скакать»): Kanjipedia даёт 跳 второе значение "
                "おどる。おどりあがる。 (おどる вне таблицы дзёё) и даёт 躍 おどる。\n").encode()
        present = {"kanji/躍.md", "kanji/跳.md"}
        check = lambda raw, path="kanji/躍.md", target=source: self.check["new_card"](path, target, raw, present)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["overrides"], [])
        self.assertEqual(row["exampleParseQualifications"], [{
            "sentence": "跳 (“hop; spring up”): Kanjipedia gives 跳 the second sense おどる。おどりあがる。",
            "reading": "with おどる outside the Joyo table"}])
        self.assertTrue(check(good.replace("おどりあがる。 (".encode(), "\nおどりあがる。 (".encode()))[0])
        self.assertTrue(check(good.replace(" (おどる вне".encode(), " (вне".encode()))[0])
        self.assertTrue(check(good, target=source.replace(b"Joyo table", b"Joyo list"))[0])
        self.assertTrue(self.check["new_card"]("kanji/輝.md", source.replace("躍\ntitle".encode(), "輝\ntitle".encode()),
                                               good.replace("躍\ntitle".encode(), "輝\ntitle".encode()),
                                               present | {"kanji/輝.md"})[0])

    def test_supported_selected_reading_cannot_be_dropped_or_changed(self):
        source = ("---\nkanji: 舌\ntitle: tongue\nonyomi: [ゼツ]\nkunyomi: [した]\n"
                  "quizOnyomi: []\nquizKunyomi: [した]\n---\n## Readings\n"
                  "| した | kun | [舌](../words/舌.md) した |\n").encode()
        good = source.replace(b"title: tongue", "title: язык".encode()).replace(
            b"## Readings", "## Чтения".encode()).replace(b"| kun |", "| кунное |".encode())
        check = lambda raw: self.check["new_card"]("kanji/舌.md", source, raw, {"kanji/舌.md", "words/舌.md"})
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizReadings"], {})
        for before, after in ((b"quizOnyomi: []\n", b""),
                              ("quizKunyomi: [した]".encode(), b"quizKunyomi: []"),
                              ("onyomi: [ゼツ]".encode(), b"onyomi: []"),
                              (" した |".encode(), " しだ |".encode())):
            self.assertTrue(check(good.replace(before, after))[0])

    def test_registered_guard_needs_exact_value_position_target_and_evidence(self):
        source = ("---\nkanji: 蓄\ntitle: amass\nquiz_exclusions: [貯, 儲, 蔵]\n"
                  "distractors: [畜, 茂]\n---\n蓄\n").encode()
        good = source.replace(b"title: amass", "title: накапливать".encode()).replace(
            "[貯, 儲, 蔵]".encode(), "[貯, 蔵, 保]".encode())
        present = {f"kanji/{char}.md" for char in "蓄貯蔵保畜茂拾"}
        check = lambda raw, inventory=present, target=source: self.check["new_card"](
            "kanji/蓄.md", target, raw, inventory)
        self.assertTrue(check(good)[0])
        self.check["GUARD_AMENDMENTS"].clear()
        review = {"review": "docs/translation-batches/review.json", "reviewRawSha256": sha256(b"review").hexdigest()}
        self.check["GUARD_AMENDMENTS"]["kanji/蓄.md"] = [
            review | {"value": "保", "position": 2, "reason": "Synthetic approval fixture, not a real W48 ruling."}]
        self.assertEqual(check(good)[0], [])
        for guards in ("[貯, 蔵]", "[保, 貯, 蔵]", "[貯, 蔵, 保, 保]", "[貯, 蔵, 保, 拾]"):
            self.assertTrue(check(good.replace("[貯, 蔵, 保]".encode(), guards.encode()))[0])
        self.assertTrue(check(good, present - {"kanji/保.md"})[0])
        before, after = "distractors: [畜, 茂]".encode(), "distractors: [畜, 保]".encode()
        self.assertTrue(check(good.replace(before, after), present, source.replace(before, after))[0])
        evidence = self.check["guard_evidence_errors"]
        self.assertEqual(evidence(lambda path: b"review" if path == review["review"] else None), [])
        self.assertTrue(evidence(lambda path: b"changed"))
        self.assertTrue(evidence(lambda path: None))

    def test_approved_jou_guard_appends_only_watasu_after_fourteen_retained_values(self):
        source = ("---\nkanji: 譲\ntitle: hand over; yield\n"
                  "quiz_exclusions: [屈, 与, 移, 伝, 輸, 贈, 授, 施, 返, 売, 販, 延, 謙, 委, 退, 責]\n"
                  "distractors: [買, 話, 読]\n---\n譲\n").encode()
        guards = "[与, 移, 伝, 輸, 贈, 授, 施, 返, 売, 販, 延, 委, 退, 責, 渡]"
        good = source.replace(b"title: hand over; yield", "title: передавать другому; уступать".encode()).replace(
            "[屈, 与, 移, 伝, 輸, 贈, 授, 施, 返, 売, 販, 延, 謙, 委, 退, 責]".encode(), guards.encode())
        present = {f"kanji/{char}.md" for char in "譲与移伝輸贈授施返売販延委退責渡買話読貸"}
        check = lambda raw, inventory=present: self.check["new_card"]("kanji/譲.md", source, raw, inventory)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["屈", "謙"])
        self.assertEqual([entry["value"] for entry in row["activeRussianGuardAmendments"]], ["渡"])
        for bad in ("[与, 移, 伝, 輸, 贈, 授, 施, 返, 売, 販, 延, 委, 退, 責]",
                    "[渡, 与, 移, 伝, 輸, 贈, 授, 施, 返, 売, 販, 延, 委, 退, 責]",
                    "[与, 移, 伝, 輸, 贈, 授, 施, 返, 売, 販, 延, 委, 退, 責, 渡, 渡]",
                    "[与, 移, 伝, 輸, 贈, 授, 施, 返, 売, 販, 延, 委, 退, 責, 渡, 貸]",
                    "[与, 移, 伝, 輸, 贈, 授, 施, 返, 売, 販, 延, 委, 退, 責, 貸]"):
            with self.subTest(guards=bad):
                self.assertTrue(check(good.replace(guards.encode(), bad.encode()))[0])
        self.assertTrue(check(good, present - {"kanji/渡.md"})[0])
        self.assertFalse(self.check["allowed"]("kanji/渡.md", True))

    def test_approved_gou_guards_append_ei_then_yuu_after_nine_retained_values(self):
        source = ("---\nkanji: 豪\ntitle: powerful; excelling\n"
                  "quiz_exclusions: [偉, 傑, 秀, 強, 力, 勇, 剛, 華, 富, 奇, 甚, 盛]\n"
                  "distractors: [弱, 静, 暗]\n---\n豪\n").encode()
        guards = "[偉, 傑, 秀, 強, 力, 勇, 華, 富, 盛, 英, 優]"
        good = source.replace(b"title: powerful; excelling", "title: мощный; незаурядный".encode()).replace(
            "[偉, 傑, 秀, 強, 力, 勇, 剛, 華, 富, 奇, 甚, 盛]".encode(), guards.encode())
        present = {f"kanji/{char}.md" for char in "豪偉傑秀強力勇華富盛英優弱静暗勝"}
        check = lambda raw, inventory=present: self.check["new_card"]("kanji/豪.md", source, raw, inventory)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["剛", "奇", "甚"])
        self.assertEqual([entry["value"] for entry in row["activeRussianGuardAmendments"]], ["英", "優"])
        for bad in ("[偉, 傑, 秀, 強, 力, 勇, 華, 富, 盛]",
                    "[偉, 傑, 秀, 強, 力, 勇, 華, 富, 盛, 英]",
                    "[偉, 傑, 秀, 強, 力, 勇, 華, 富, 盛, 優, 英]",
                    "[偉, 傑, 秀, 強, 力, 勇, 華, 富, 盛, 英, 優, 勝]"):
            with self.subTest(guards=bad):
                self.assertTrue(check(good.replace(guards.encode(), bad.encode()))[0])
        for absent in ("英", "優"):
            self.assertTrue(check(good, present - {f"kanji/{absent}.md"})[0])
            self.assertFalse(self.check["allowed"](f"kanji/{absent}.md", True))

    def test_approved_guards_require_the_unchanged_independent_finding(self):
        path = "docs/translation-batches/w48-learner-result-001.json"
        raw = (SCRIPT.parents[2] / path).read_bytes()
        evidence = self.check["guard_evidence_errors"]
        self.assertEqual(evidence(lambda requested: raw if requested == path else None), [])
        self.assertTrue(evidence(lambda requested: raw + b"\n" if requested == path else None))
        self.assertTrue(evidence(lambda requested: None))

    def test_author_dispositions_require_hunks_presence_and_title_check(self):
        hunks = [{"op": "insert", "acceptedRange": [0, 0], "targetRange": [0, 3]}]
        good = {"disposition": "Переведён полный урок.", "presenceDisposition": "Смысл сохранён.",
                "titleSelfCheck": "Сверено с точным пулом и соседними значениями.",
                "sourceHunks": [hunks[0] | {"reason": "Полный перевод."}]}
        check = lambda row: self.check["disposition_errors"]("kanji/興.md", hunks, row, True)
        self.assertEqual(check(good), [])
        for key, value in (("sourceHunks", []), ("presenceDisposition", ""), ("titleSelfCheck", " ")):
            self.assertTrue(check(good | {key: value}))

    def test_ledger_preserves_other_lanes_history_and_exact_omissions(self):
        path = "words/隣.md"
        rows = {path: {key: "new" for key in self.check["HASHES"]} |
                {"omittedOptionalLinks": [], "omittedQuizExclusions": [], "omittedQuizReadings": {}}}
        base = {"records": [{"path": "kanji/乏.md", "adaptations": ["W46: accepted"]},
                            {"path": "grammar/ability-perception.json", "adaptations": ["W47: accepted"]},
                            {"path": "grammar/passive-participants.json", "adaptations": ["W49: accepted"]},
                            {"path": path, "ruRawSha256": "historical-crlf", "ruSha256": "historical-lf",
                             "adaptations": ["original"], "reviewEvidence": ["baseline-receipt"]}]}
        saved = deepcopy(base)
        receipt = {"reviewEvidence": ["review"], "records": {path: {"adaptations": ["W48: exact wrapper"]}}}
        current = self.check["expected_ledger"](base, rows, receipt)
        self.assertEqual(self.check["ledger_errors"](base, current, rows, receipt), [])
        self.assertEqual(base, saved)
        self.assertEqual(current["records"][:3], base["records"][:3])
        self.assertEqual(current["records"][3]["adaptations"], ["original", "W48: exact wrapper"])
        self.assertEqual(current["records"][3]["reviewEvidence"], ["baseline-receipt", "review"])
        for offset, key in ((0, "adaptations"), (3, "reviewEvidence")):
            bad = deepcopy(current)
            bad["records"][offset][key] = []
            self.assertTrue(self.check["ledger_errors"](base, bad, rows, receipt))

    def test_scope_rejects_concurrent_lanes_reservations_and_early_ledger(self):
        for path in ("kanji/乏.md", "strokes/乏.json", "words/縄.md", "kanji/事.md", "kanji/程.md",
                     "words/訳.md", "words/かぎり.md", "grammar/n5-requests-rules.json",
                     "grammar/passive-participants.json", "articles/actions-events-and-results.md",
                     "docs/translation-batches/w46-closure-check.py", ".github/copilot-instructions.md"):
            self.assertFalse(self.check["allowed"](path, True))
        for path in ("manifest.json", "docs/translation-tracking.json", "docs/translation-progress.json"):
            self.assertFalse(self.check["allowed"](path, False))

    def test_acceptance_binds_reviewed_bytes_dispositions_and_no_authority(self):
        path, asset = "kanji/莉.md", "strokes/莉.json"
        rows = {name: {key: "h" for key in self.check["HASHES"]} for name in (path, asset)}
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
        check = lambda value, result: self.check["acceptance_errors"]("b" * 40, rows, value, result, acceptance)
        self.assertEqual(check(receipt, acceptance), [])
        for key, value in (("acceptedRevision", "c" * 40), ("reviewedPaths", []), ("verifiedAssets", {}),
                           ("qualifications", []), ("findingDispositions", ["invented"])):
            self.assertTrue(check(receipt, acceptance | {key: value}))
        self.assertTrue(check(receipt | {"decisionsRevision": "c" * 40}, acceptance))
        for key, value in (("checkpointReady", True), ("checkpointAuthority", "granted"),
                           ("deviceMediaReleaseOrOrdinaryActivationApproval", True)):
            self.assertTrue(check(receipt | {"authority": receipt["authority"] | {key: value}}, acceptance))

    def test_scope_rejects_unregistered_w48_prefixed_artifacts(self):
        for ledger in (False, True):
            for path in ("docs/translation-batches/w48-unexpected.json",
                         "docs/translation-batches/w48-unreviewed.py",
                         "docs/translation-batches/w48-technical-review-999.md",
                         "docs/translation-batches/w48-author-decisions.json.bak"):
                with self.subTest(path=path, ledger=ledger):
                    self.assertFalse(self.check["allowed"](path, ledger))


if __name__ == "__main__":
    unittest.main()
