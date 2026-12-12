"""W42 proof regressions: exact wrappers, explicit reading omissions and raw assets."""
from copy import deepcopy
from pathlib import Path
import runpy
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w42-closure-check.py"


class W42Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "missing W42 closure implementation")
        self.check = runpy.run_path(str(SCRIPT))

    def test_wrappers_preserve_prose_links_metadata_and_exact_lexical_site(self):
        base = ("---\nword: 健康\nquiz_exclusions: [無事]\n---\n"
                "健康: 健 и 康; [здоровье](健康.md), `健`.\n").encode()
        good = base.replace("健 и 康".encode(), "[健](../kanji/健.md) и [康](../kanji/康.md)".encode())
        replay = self.check["word_replay"]("words/健康.md", base, [(5, "健"), (5, "康")])
        self.assertEqual(replay, good)
        check = lambda data: self.check["word_errors"]("words/健康.md", base, data, [(5, "健"), (5, "康")])
        self.assertEqual(check(good), [])
        for bad in (base, good.replace(b"\n", b"\r\n"), good.replace("[無事]".encode(), b"[]"),
                    good.replace("[здоровье](健康.md)".encode(), "здоровье".encode()),
                    good.replace("健康: [健](../kanji/健.md)".encode(), "[健](../kanji/健.md)康: 健".encode()),
                    good + "[健](../kanji/健.md)\n".encode()):
            self.assertTrue(check(bad))

    def test_whole_word_explanations_are_not_deleted_as_card_absence(self):
        base = "嵐 — цельное слово, делить его на части не нужно.\n".encode()
        good = "[嵐](../kanji/嵐.md) — цельное слово, делить его на части не нужно.\n".encode()
        self.assertEqual(self.check["word_replay"]("words/嵐.md", base, [(1, "嵐")]), good)
        self.assertTrue(self.check["word_errors"]("words/嵐.md", base, "[嵐](../kanji/嵐.md).\n".encode(), [(1, "嵐")]))

    def test_wrappers_reject_ambiguous_existing_link_and_code_sites(self):
        for body in ("[企](../kanji/企.md)\n", "`企`\n", "企業\n", "企 и 企\n"):
            with self.subTest(body=body):
                with self.assertRaises(ValueError):
                    self.check["word_replay"]("words/企業.md", body.encode(), [(1, "企")])

    def test_empty_selected_lists_keep_full_readings_and_explicit_declarations(self):
        source = ("---\nkanji: 伯\ntitle: count\nonyomi: [ハク]\nkunyomi: []\n"
                  "quizOnyomi: [ハク]\nquizKunyomi: []\nquiz_exclusions: [長, 主]\n"
                  "distractors: [白, 拍]\n---\n## Readings\n"
                  "| ハク | on | [伯爵](../words/伯爵.md) はくしゃく |\n").encode()
        good = source.replace(b"title: count", "title: граф".encode()).replace(
            "quizOnyomi: [ハク]".encode(), b"quizOnyomi: []").replace(
            "[伯爵](../words/伯爵.md)".encode(), "伯爵".encode()).replace(
            b"## Readings", "## Чтения".encode()).replace(b"| on |", "| онное |".encode())
        present = {f"kanji/{k}.md" for k in "伯長主白拍"}
        check = lambda data, inventory=present: self.check["new_card"]("kanji/伯.md", source, data, inventory)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizReadings"], {"quizOnyomi": ["ハク"]})
        self.assertEqual(row["omittedOptionalLinks"], ["../words/伯爵.md"])
        mutations = (
            good.replace(b"quizOnyomi: []\n", b""),
            good.replace(b"quizKunyomi: []\n", b""),
            good.replace(b"quizOnyomi: []", "quizOnyomi: [ハク]".encode()),
            good.replace("onyomi: [ハク]".encode(), b"onyomi: []"),
            good.replace("[長, 主]".encode(), "[主, 長]".encode()),
            good.replace("伯爵 はくしゃく".encode(), "伯爵 はくさく".encode()),
        )
        for bad in mutations:
            self.assertTrue(check(bad)[0])
        self.assertTrue(check(good, present | {"words/伯爵.md"})[0])

    def test_omission_requires_absent_source_support_not_an_arbitrary_reading_drop(self):
        source = ("---\nkanji: 企\ntitle: plan\nonyomi: [キ]\nkunyomi: [くわだ.てる]\n"
                  "quizOnyomi: [キ]\nquizKunyomi: [くわだ.てる]\n---\n"
                  "| キ | on | [企業](../words/企業.md) きぎょう |\n"
                  "| くわだ.てる | kun | [企てる](../words/企てる.md) くわだてる |\n").encode()
        good = source.replace(b"title: plan", "title: замышлять".encode()).replace(
            "quizKunyomi: [くわだ.てる]".encode(),
            "quizKunyomi: []\nquiz_exclusions: [計, 図, 想]".encode()).replace(
            "[企てる](../words/企てる.md)".encode(), "企てる".encode())
        present = {"kanji/企.md", "words/企業.md", "kanji/計.md", "kanji/図.md", "kanji/想.md"}
        errors, row = self.check["new_card"]("kanji/企.md", source, good, present)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizReadings"], {"quizKunyomi": ["くわだ.てる"]})
        bad = good.replace("quizOnyomi: [キ]".encode(), b"quizOnyomi: []")
        self.assertTrue(self.check["new_card"]("kanji/企.md", source, bad, present)[0])

    def test_new_card_preserves_order_filters_only_missing_guards_and_rejects_ru_extras(self):
        source = ("---\nkanji: 隠\ntitle: hide\nquiz_exclusions: [秘, 被, 偵]\n"
                  "distractors: [陰, 穏]\ntags: [jlpt-n1, grade-8]\n---\n"
                  "隠 [秘](秘.md) [被](被.md) [偵](偵.md)。\n").encode()
        good = source.replace(b"title: hide", "title: скрывать".encode()).replace(
            "[秘, 被, 偵]".encode(), "[被, 偵]".encode()).replace("[秘](秘.md)".encode(), "秘".encode())
        present = {f"kanji/{k}.md" for k in "隠被偵陰穏包"}
        check = lambda data: self.check["new_card"]("kanji/隠.md", source, data, present)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["秘"])
        for before, after in (
                ("[被, 偵]", "[偵, 被]"), ("[被, 偵]", "[被]"), ("[被, 偵]", "[被, 偵, 包]"),
                ("[被, 偵]", "[秘, 被, 偵]"), ("[陰, 穏]", "[穏, 陰]"),
                ("[jlpt-n1, grade-8]", "[grade-8, jlpt-n1]")):
            self.assertTrue(check(good.replace(before.encode(), after.encode()))[0])
        self.assertTrue(check(good + "Карточка 秘 пока недоступна.\n".encode())[0])
        self.assertTrue(check(good.replace(b"\n", b"\r\n"))[0])

    def test_exact_guard_amendments_require_each_value_after_filtered_source_guards(self):
        cases = (
            ("姿", "形体状象容態構像", "景装服衣様種類"),
            ("驚", "怖恐", "唇"),
            ("博", "広普識医", "度程"),
            ("奏", "演弾楽遊申報告", "執履"),
            ("宗", "信仏派主祖", "校理"),
            ("企", "", "計図想"),
            ("志", "意望希願欲祈決定", "断"),
        )
        for owner, original, additions in cases:
            with self.subTest(owner=owner):
                def card(title, guards):
                    guard_line = "" if guards is None else f"quiz_exclusions: [{', '.join(guards)}]\n"
                    return (f"---\nkanji: {owner}\ntitle: {title}\n{guard_line}"
                            f"distractors: [白, 拍]\n---\n{owner}\n").encode()

                source = card("source", ["未", *original] if original else None)
                expected = [*original, *additions]
                good = card("значение", expected)
                present = {f"kanji/{value}.md" for value in owner + original + additions + "白拍語"}
                check = lambda data, inventory=present, target=source: self.check["new_card"](
                    f"kanji/{owner}.md", target, data, inventory)
                errors, row = check(good)
                self.assertEqual(errors, [])
                self.assertEqual(row["omittedQuizExclusions"], ["未"] if original else [])
                for offset, value in enumerate(additions, len(original)):
                    with self.subTest(value=value):
                        self.assertTrue(check(card("значение", expected[:offset] + expected[offset + 1:]))[0])
                        self.assertTrue(check(good, present - {f"kanji/{value}.md"})[0])
                        before = "distractors: [白, 拍]".encode()
                        after = f"distractors: [白, {value}]".encode()
                        self.assertTrue(check(good.replace(before, after), present, source.replace(before, after))[0])
                self.assertTrue(check(card("значение", [*expected, "語"]))[0])
                self.assertTrue(check(card("значение", [*expected, additions[0]]))[0])
                self.assertTrue(check(card("значение", list(reversed(expected))))[0])

    def test_raw_stroke_keeps_source_crlf_and_rejects_equivalent_normalized_json(self):
        source = '{"kanji":"企","strokes":[]}\r\n'.encode()
        errors, row = self.check["stroke"]("strokes/企.json", source, source)
        self.assertEqual(errors, [])
        self.assertEqual(row["sourceRawSha256"], row["ruRawSha256"])
        self.assertNotEqual(row["ruRawSha256"], row["ruSha256"])
        for bad in (source.replace(b"\r\n", b"\n"), source.replace(b":", b": "), b""):
            self.assertTrue(self.check["stroke"]("strokes/企.json", source, bad)[0])

    def test_historical_crlf_receipt_does_not_redefine_git_raw_identity(self):
        code = self.check["I"]
        source, base = b"source\n", "русский\n".encode()
        rec = {"sourceCommit": code["PRIOR"], "sourceRawSha256": code["digest"](source),
               "sourceSha256": code["digest"](source), "ruSha256": code["digest"](base),
               "ruRawSha256": code["digest"](base.replace(b"\n", b"\r\n"))}
        check = lambda record: code["base_binding_errors"]("words/傘.md", record, source, base)
        self.assertEqual(check(rec), [])
        self.assertTrue(check(rec | {"ruRawSha256": "0" * 64}))
        self.assertTrue(check(rec | {"ruGitRawSha256": rec["ruRawSha256"]}))
        self.assertTrue(code["base_binding_errors"]("words/企業.md", rec, source, base))

    def test_ledger_preserves_other_lanes_history_and_exact_reading_omissions(self):
        path = "kanji/伯.md"
        rows = {path: {k: "h" for k in self.check["HASHES"]} |
                {"omittedOptionalLinks": ["../words/伯爵.md"], "omittedQuizExclusions": [],
                 "omittedQuizReadings": {"quizOnyomi": ["ハク"]}}}
        base = {"records": [{"path": "grammar/time-linking.json", "adaptations": ["W41: accepted"]}]}
        receipt = {"reviewEvidence": ["review"], "records": {path: {"adaptations": ["W42: new"]}}}
        current = self.check["expected_ledger"](base, rows, receipt)
        check = lambda data: self.check["ledger_errors"](base, data, rows, receipt)
        self.assertEqual(check(current), [])
        self.assertEqual(current["records"][0], base["records"][0])
        self.assertEqual(current["records"][1]["omittedQuizReadings"], {"quizOnyomi": ["ハク"]})
        for index, key, value in ((0, "adaptations", []), (1, "omittedQuizReadings", {}),
                                  (1, "ruGitRawSha256", "wrong")):
            bad = deepcopy(current)
            bad["records"][index][key] = value
            self.assertTrue(check(bad))

    def test_identical_earlier_source_bytes_do_not_replace_the_actual_accepted_revision(self):
        code = self.check["I"]
        source, base = b"source\n", "русский\n".encode()
        record = {"sourceCommit": "5f460b85b391404e7da01be0a0cded78243b7538",
                  "sourceRawSha256": code["digest"](source), "sourceSha256": code["digest"](source),
                  "ruSha256": code["digest"](base), "ruRawSha256": code["digest"](base)}
        check = lambda r: code["base_binding_errors"]("words/微笑む.md", r, source, base)
        self.assertEqual(check(record), [])
        self.assertTrue(check(record | {"sourceCommit": code["PRIOR"]}))

    def test_omission_totals_materialize_single_pass_iterators(self):
        records = ({"omittedOptionalLinks": values} for values in (["a", "b"], [], ["c"]))
        self.assertEqual(self.check["I"]["totals"](records, "omittedOptionalLinks"), [3, 2])

    def test_scope_rejects_other_lanes_and_historical_checkers(self):
        for path in ("grammar/time-linking.json", "words/場合.md", "kanji/井.md",
                     "docs/translation-batches/w40-closure-check.py", ".github/copilot-instructions.md"):
            self.assertFalse(self.check["allowed"](path, True))
        self.assertFalse(self.check["allowed"]("manifest.json", False))

    def test_acceptance_binds_reviewed_bytes_coverage_verdict_and_no_extra_authority(self):
        path, asset = "kanji/伯.md", "strokes/伯.json"
        rows = {p: {k: "h" for k in self.check["HASHES"]} for p in (path, asset)}
        acc = {"acceptedRevision": "a" * 40, "decisionsRevision": "d" * 40,
               "reviewerSessionId": "independent-reviewer", "reviewedPaths": [path],
               "verifiedAssets": {asset: "h"}, "verdict": "accepted-qualified",
               "verdicts": {"correctness": "CLEAN", "coverage": "CLEAN", "Russian": "CLEAN"},
               "findingDispositions": [], "qualifications": ["No native/device test."]}
        receipt = {"sourceCommit": self.check["SOURCE"], "publishedBaseline": "b" * 40,
                   "acceptanceRevision": "a" * 40, "decisionsRevision": "d" * 40,
                   "reviewReportCommit": "e" * 40, "reviewerSessionId": "independent-reviewer",
                   "verdict": "accepted-qualified", "learnerFacets": acc["verdicts"],
                   "findingDispositions": [], "qualifications": acc["qualifications"],
                   "records": rows, "reviewEvidence": [self.check["RECEIPT"], self.check["ACCEPTANCE"]],
                   "authority": {"checkpointReady": False, "checkpointAuthority": None,
                                 "deviceMediaReleaseOrOrdinaryActivationApproval": False}}
        check = lambda r, a: self.check["acceptance_errors"]("b" * 40, rows, r, a, acc)
        self.assertEqual(check(receipt, acc), [])
        for key, value in (("acceptedRevision", "c" * 40), ("reviewedPaths", []),
                           ("verifiedAssets", {}), ("verdict", "accepted"), ("qualifications", [])):
            self.assertTrue(check(receipt, acc | {key: value}))
        for key, value in (("acceptanceRevision", "c" * 40), ("decisionsRevision", "c" * 40),
                           ("qualifications", []), ("verdict", "accepted")):
            self.assertTrue(check(receipt | {key: value}, acc))
        for key, value in (("checkpointReady", True), ("checkpointAuthority", "granted"),
                           ("deviceMediaReleaseOrOrdinaryActivationApproval", True)):
            self.assertTrue(check(receipt | {"authority": receipt["authority"] | {key: value}}, acc))


if __name__ == "__main__":
    unittest.main()
