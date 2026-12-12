"""W44 regressions for frozen wrapper sites, explicit omissions and review binding."""
from copy import deepcopy
from pathlib import Path
import runpy
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w44-closure-check.py"


class W44Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "missing W44 closure implementation")
        self.check = runpy.run_path(str(SCRIPT))

    def test_exact_sites_preserve_alternative_spelling_place_name_and_repeated_character(self):
        cases = (
            ("words/漬ける.md", "浸ける — другое написание для замачивания.\n", 1,
             "[浸](../kanji/浸.md)ける — другое написание для замачивания.\n", "浸"),
            ("words/瀬戸物.md", "瀬戸（せと）— название места.\n", 1,
             "[瀬](../kanji/瀬.md)戸（せと）— название места.\n", "瀬"),
            ("words/相撲.md", "撲 — с ударом; не делите чтение как 撲 = もう.\n", 1,
             "[撲](../kanji/撲.md) — с ударом; не делите чтение как 撲 = もう.\n", "撲"),
        )
        for path, text, column, expected, character in cases:
            with self.subTest(path=path):
                site = {"baseLine": 1, "columnOneBased": column, "character": character,
                        "baseLineText": text.rstrip("\n")}
                replay = self.check["word_replay"](path, text.encode(), [site])
                self.assertEqual(replay, expected.encode())
                self.assertEqual(self.check["word_errors"](path, text.encode(), replay, [site]), [])
                self.assertTrue(self.check["word_errors"](
                    path, text.encode(), replay.replace(b"\n", b"\r\n"), [site]))
                self.assertTrue(self.check["word_errors"](path, text.encode(), replay + b"\n", [site]))

    def test_two_sites_on_one_line_are_anchored_to_original_columns(self):
        base = "浸 или 漬.\n"
        sites = [{"baseLine": 1, "columnOneBased": col, "character": char, "baseLineText": base[:-1]}
                 for col, char in ((1, "浸"), (7, "漬"))]
        expected = "[浸](../kanji/浸.md) или [漬](../kanji/漬.md).\n".encode()
        self.assertEqual(self.check["word_replay"]("words/漬ける.md", base.encode(), sites), expected)

    def test_word_proof_accepts_preserved_labeled_readings_without_ignoring_reading_mutations(self):
        accepted = ("---\nword: 漬ける\ntitle: pickle\n---\n"
                    "- 野菜を塩水に漬けます。\n  やさいをしおみずにつけます。\n"
                    "- 豆を水に浸けておきます。\n  まめをみずにつけておきます。\n"
                    "浸ける is another spelling.\n").encode()
        target = accepted.replace("浸ける is".encode(), "[浸](../kanji/浸.md)ける is".encode())
        base = ("---\nword: 漬ける\ntitle: мариновать\n---\n"
                "- 野菜を塩水に漬けます。\n  - Чтение: やさいをしおみずにつけます。\n"
                "- 豆を水に浸けておきます。\n  - Чтение: まめをみずにつけておきます。\n"
                "浸ける — другое написание.\n").encode()
        sites = [{"baseLine": 9, "columnOneBased": 1, "character": "浸",
                  "baseLineText": "浸ける — другое написание."}]
        candidate = base.replace("浸ける —".encode(), "[浸](../kanji/浸.md)ける —".encode())
        check = lambda raw: self.check["check_word"](
            "words/漬ける.md", accepted, target, base, raw, {"words/漬ける.md", "kanji/浸.md"}, sites)
        errors, row = check(candidate)
        self.assertEqual(errors, [])
        self.assertEqual(row["examplePairs"], 2)
        self.assertEqual(row["ruRawSha256"], self.check["digest"](candidate))
        self.assertTrue(any("example/reading" in error
                            for error in check(candidate.replace("やさい".encode(), "やさ".encode()))[0]))

    def test_sites_reject_stale_context_duplicate_offsets_links_code_and_wrong_column(self):
        for text, column in (("[浸](../kanji/浸.md)\n", 2), ("`浸`\n", 2), ("浸ける\n", 2)):
            with self.subTest(text=text):
                site = {"baseLine": 1, "columnOneBased": column, "character": "浸",
                        "baseLineText": text[:-1]}
                with self.assertRaises(ValueError):
                    self.check["word_replay"]("words/漬ける.md", text.encode(), [site])
        site = {"baseLine": 1, "columnOneBased": 1, "character": "浸", "baseLineText": "浸ける"}
        with self.assertRaises(ValueError):
            self.check["word_replay"]("words/漬ける.md", "浸す\n".encode(), [site])
        with self.assertRaises(ValueError):
            self.check["word_replay"]("words/漬ける.md", "浸ける\n".encode(), [site, site])

    def test_two_missing_kun_values_produce_two_omissions_and_explicit_empty_lists(self):
        self.check["GUARD_AMENDMENTS"].clear()
        source = ("---\nkanji: 浸\ntitle: soak\nonyomi: [シン]\nkunyomi: [ひた.す, ひた.る, つ.かる]\n"
                  "quizOnyomi: []\nquizKunyomi: [ひた.す, ひた.る]\n---\n## Readings\n"
                  "| ひた.す | kun | [浸す](../words/浸す.md) ひたす |\n"
                  "| ひた.る | kun | [浸る](../words/浸る.md) ひたる |\n"
                  "| つ.かる | kun | 浸かる つかる |\n").encode()
        good = source.replace(b"title: soak", "title: замачивать".encode()).replace(
            "quizKunyomi: [ひた.す, ひた.る]".encode(), b"quizKunyomi: []").replace(
            "[浸す](../words/浸す.md)".encode(), "浸す".encode()).replace(
            "[浸る](../words/浸る.md)".encode(), "浸る".encode()).replace(
            b"## Readings", "## Чтения".encode()).replace(b"| kun |", "| кунное |".encode())
        present = {"kanji/浸.md", "words/漬ける.md"}
        check = lambda raw: self.check["new_card"]("kanji/浸.md", source, raw, present)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizReadings"], {"quizKunyomi": ["ひた.す", "ひた.る"]})
        self.assertEqual(row["omittedOptionalLinks"], ["../words/浸す.md", "../words/浸る.md"])
        for before, after in ((b"quizOnyomi: []\n", b""), (b"quizKunyomi: []\n", b""),
                              (b"quizKunyomi: []", "quizKunyomi: [ひた.す]".encode()),
                              ("[シン]".encode(), b"[]"), ("ひたる |".encode(), "ひる |".encode())):
            self.assertTrue(check(good.replace(before, after))[0])
        self.assertTrue(self.check["new_card"](
            "kanji/浸.md", source, good, present | {"words/浸す.md"})[0])

    def test_crlf_source_lesson_accepts_lf_translation_but_raw_strokes_must_match(self):
        source = "---\r\nkanji: 滝\r\ntitle: waterfall\r\n---\r\n滝 たき\r\n".encode()
        good = "---\nkanji: 滝\ntitle: водопад\n---\n滝 たき\n".encode()
        errors, row = self.check["new_card"]("kanji/滝.md", source, good, {"kanji/滝.md"})
        self.assertEqual(errors, [])
        self.assertNotEqual(row["sourceRawSha256"], row["sourceSha256"])
        self.assertEqual(row["ruRawSha256"], row["ruSha256"])
        raw = '{"kanji":"滝","strokes":[]}\r\n'.encode()
        self.assertEqual(self.check["stroke"]("strokes/滝.json", raw, raw)[0], [])
        self.assertTrue(self.check["stroke"]("strokes/滝.json", raw, raw.replace(b"\r\n", b"\n"))[0])

    def test_new_card_retains_guard_order_and_rejects_ru_extras_or_presence_prose(self):
        self.check["GUARD_AMENDMENTS"].clear()
        source = ("---\nkanji: 丹\ntitle: cinnabar\nquiz_exclusions: [赤, 紅, 允, 薬, 剤]\n"
                  "distractors: [舟, 円]\n---\n丹 [赤](赤.md) [允](允.md) [剤](剤.md)。\n").encode()
        good = source.replace(b"title: cinnabar", "title: киноварь".encode()).replace(
            "[赤, 紅, 允, 薬, 剤]".encode(), "[赤, 紅, 薬]".encode()).replace(
            "[允](允.md)".encode(), "允".encode()).replace("[剤](剤.md)".encode(), "剤".encode())
        present = {f"kanji/{c}.md" for c in "丹赤紅薬舟円消"}
        check = lambda raw: self.check["new_card"]("kanji/丹.md", source, raw, present)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["允", "剤"])
        for guards in ("[紅, 赤, 薬]", "[赤, 紅]", "[赤, 紅, 薬, 消]", "[赤, 紅, 允, 薬]"):
            self.assertTrue(check(good.replace("[赤, 紅, 薬]".encode(), guards.encode()))[0])
        self.assertTrue(check(good + "Карточка 允 пока недоступна.\n".encode())[0])
        self.assertTrue(self.check["new_card"]("kanji/丹.md", source, good, present - {"kanji/舟.md"})[0])

    def test_registered_guard_requires_exact_position_present_target_and_bound_evidence(self):
        source = ("---\nkanji: 旦\ntitle: dawn\nquiz_exclusions: [朝, 允, 日]\n"
                  "distractors: [且, 但]\n---\n旦\n").encode()
        good = source.replace(b"title: dawn", "title: рассвет".encode()).replace(
            "[朝, 允, 日]".encode(), "[朝, 日, 明]".encode())
        present = {f"kanji/{c}.md" for c in "旦朝日明且但星"}
        review = {"review": "docs/translation-batches/review.json", "reviewRawSha256": "e" * 64}
        self.check["GUARD_AMENDMENTS"].clear()
        self.check["GUARD_AMENDMENTS"]["kanji/旦.md"] = [
            review | {"value": "明", "position": 2, "reason": "Risk: рассвет fits 明ける."}]
        check = lambda raw, inventory=present, target=source: self.check["new_card"](
            "kanji/旦.md", target, raw, inventory)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["允"])
        self.assertEqual([a["value"] for a in row["activeRussianGuardAmendments"]], ["明"])
        for guards in ("[朝, 日]", "[明, 朝, 日]", "[朝, 日, 明, 明]", "[朝, 日, 明, 星]"):
            self.assertTrue(check(good.replace("[朝, 日, 明]".encode(), guards.encode()))[0])
        self.assertTrue(check(good, present - {"kanji/明.md"})[0])
        conflict = ("distractors: [且, 但]".encode(), "distractors: [且, 明]".encode())
        self.assertTrue(check(good.replace(*conflict), present, source.replace(*conflict))[0])
        evidence = self.check["guard_evidence_errors"]
        self.assertEqual(evidence(lambda path: b"x" if path == review["review"] else None,
                                  digest=lambda data: "e" * 64), [])
        self.assertTrue(evidence(lambda path: b"x", digest=lambda data: "f" * 64))

    def test_exact_guard_amendments_require_each_value_after_filtered_source_guards(self):
        cases = (
            ("懸", "掛垂努勉依悩", "掲"),
            ("挿", "入植苗挟刺", "閉"),
            ("揺", "震動乱", "迷"),
            ("揮", "令命将導掲示操", "呈司"),
            ("操", "扱営徳", "御治局政"),
            ("旦", "朝日", "明"),
            ("条", "件個筋線状態候部章列並", "枝画"),
            ("渇", "乾干枯燥欲恋求", "願"),
            ("源", "元原泉根本因緒初起由創資", "始序"),
            ("瀬", "浅滝流川河位", "所場機能際"),
            ("憲", "法律規則制準官公禁例式格度程約定章理令命管治御統政警訓守体質性構権任係数", "司"),
            ("浸", "漬湿", "沈"),
            ("丹", "赤紅薬", "真"),
            ("淡", "薄微涼軽弱清白温", "明"),
            ("狂", "乱荒暴激騒熱変異", "凝"),
        )
        registry = self.check["GUARD_AMENDMENTS"]
        self.assertEqual({f"kanji/{owner}.md": additions for owner, _, additions in cases},
                         {path: "".join(a["value"] for a in values) for path, values in registry.items()})
        self.assertEqual(sum(map(len, registry.values())), 25)
        self.assertNotIn("kanji/明.md", registry)
        for path, values in registry.items():
            for amendment in values:
                self.assertEqual(len(amendment["value"]), 1)
                self.assertEqual(amendment["review"], "docs/translation-batches/w44-learner-result-001.json")
                self.assertEqual(amendment["reviewRawSha256"],
                                 "5fb5a89a33e4bcf5133b455ce4f1f0829fe4aecb83b7479982dfdecc7395a102")
                self.assertTrue(amendment["reason"].startswith("Risk: "))
        for owner, original, additions in cases:
            with self.subTest(owner=owner):
                self.assertEqual([a["position"] for a in registry[f"kanji/{owner}.md"]],
                                 list(range(len(original), len(original) + len(additions))))

                def card(title, guards):
                    return (f"---\nkanji: {owner}\ntitle: {title}\nquiz_exclusions: [{', '.join(guards)}]\n"
                            f"distractors: [舟, 円]\n---\n{owner}\n").encode()

                source = card("source", ["未", *original])
                expected = [*original, *additions]
                good = card("значение", expected)
                present = {f"kanji/{value}.md" for value in owner + original + additions + "舟円語"}
                check = lambda data, inventory=present, target=source: self.check["new_card"](
                    f"kanji/{owner}.md", target, data, inventory)
                errors, row = check(good)
                self.assertEqual(errors, [])
                self.assertEqual(row["omittedQuizExclusions"], ["未"])
                for offset, value in enumerate(additions, len(original)):
                    with self.subTest(value=value):
                        self.assertTrue(check(card("значение", expected[:offset] + expected[offset + 1:]))[0])
                        self.assertTrue(check(good, present - {f"kanji/{value}.md"})[0])
                        before, after = "distractors: [舟, 円]".encode(), f"distractors: [舟, {value}]".encode()
                        self.assertTrue(check(good.replace(before, after), present, source.replace(before, after))[0])
                self.assertTrue(check(card("значение", [*expected, "語"]))[0])
                self.assertTrue(check(card("значение", [*expected, additions[0]]))[0])
                self.assertTrue(check(card("значение", list(reversed(expected))))[0])

    def test_reading_totals_count_values_not_fields_or_consumed_iterators(self):
        records = iter([{"omittedQuizReadings": {"quizKunyomi": ["ひた.す", "ひた.る"]}}, {},
                        {"omittedQuizReadings": {"quizOnyomi": ["タン"]}}])
        self.assertEqual(self.check["I"]["totals"](records, "omittedQuizReadings"), [3, 2])
        optional = iter([{"omittedOptionalLinks": ["a", "b"]}, {}, {"omittedOptionalLinks": ["c"]}])
        self.assertEqual(self.check["I"]["totals"](optional, "omittedOptionalLinks"), [3, 2])

    def test_author_disposition_requires_title_self_check_only_for_new_lesson(self):
        hunks = [{"op": "insert", "acceptedRange": [0, 0], "targetRange": [0, 3]}]
        decision = {"disposition": "Переведён новый урок.", "presenceDisposition": "Сравнения сохранены.",
                    "sourceHunks": [hunks[0] | {"reason": "Полный перевод."}]}
        check = lambda value, new: self.check["disposition_errors"]("kanji/丹.md", hunks, value, new)
        self.assertTrue(check(decision, True))
        self.assertEqual(check(decision | {"titleSelfCheck": "Сопоставлено с точным пулом и 赤/紅."}, True), [])
        self.assertEqual(check(decision, False), [])
        self.assertTrue(check(decision | {"titleSelfCheck": " "}, True))

    def test_ledger_preserves_other_lanes_and_exact_omissions(self):
        path = "kanji/浸.md"
        rows = {path: {k: "h" for k in self.check["HASHES"]} |
                {"omittedOptionalLinks": ["../words/浸す.md", "../words/浸る.md"],
                 "omittedQuizExclusions": [], "omittedQuizReadings": {"quizKunyomi": ["ひた.す", "ひた.る"]}}}
        base = {"records": [{"path": "kanji/志.md", "adaptations": ["W42: accepted"]},
                            {"path": "grammar/descriptive-contexts.json", "adaptations": ["W43: accepted"]}]}
        receipt = {"reviewEvidence": ["review"], "records": {path: {"adaptations": ["W44: new lesson"]}}}
        current = self.check["expected_ledger"](base, rows, receipt)
        self.assertEqual(self.check["ledger_errors"](base, current, rows, receipt), [])
        records = {r["path"]: r for r in current["records"]}
        self.assertEqual(records["kanji/志.md"], base["records"][0])
        self.assertEqual(records[path]["omittedQuizReadings"], {"quizKunyomi": ["ひた.す", "ひた.る"]})
        bad = deepcopy(current)
        next(r for r in bad["records"] if r["path"] == "kanji/志.md")["adaptations"] = []
        self.assertTrue(self.check["ledger_errors"](base, bad, rows, receipt))
        bad = deepcopy(current)
        next(r for r in bad["records"] if r["path"] == path)["omittedQuizReadings"] = {}
        self.assertTrue(self.check["ledger_errors"](base, bad, rows, receipt))

    def test_scope_rejects_other_lanes_and_unadopted_generated_records(self):
        for path in ("kanji/志.md", "strokes/企.json", "words/批評.md",
                     "grammar/productive-descriptions.json", "grammar/descriptive-contexts.json",
                     "articles/ease-methods-and-descriptive-forms.md",
                     "articles/japanese-adjective-foundations.md",
                     "docs/translation-batches/w42-closure-check.py", ".github/copilot-instructions.md"):
            self.assertFalse(self.check["allowed"](path, True))
        for path in ("manifest.json", "docs/translation-tracking.json", "docs/translation-progress.json"):
            self.assertFalse(self.check["allowed"](path, False))

    def test_acceptance_binds_exact_reviewed_paths_assets_and_no_extra_authority(self):
        path, asset = "kanji/丹.md", "strokes/丹.json"
        rows = {p: {k: "h" for k in self.check["HASHES"]} for p in (path, asset)}
        acc = {"acceptedRevision": "a" * 40, "decisionsRevision": "d" * 40,
               "reviewerSessionId": "independent-reviewer", "reviewedPaths": [path],
               "verifiedAssets": {asset: "h"}, "verdict": "accepted-qualified",
               "verdicts": {"correctness": "CLEAN", "coverage": "CLEAN", "Russian": "CLEAN"},
               "findingDispositions": [], "qualifications": ["No device test."]}
        receipt = {"sourceCommit": self.check["SOURCE"], "publishedBaseline": "b" * 40,
                   "acceptanceRevision": "a" * 40, "decisionsRevision": "d" * 40,
                   "reviewerSessionId": "independent-reviewer", "verdict": "accepted-qualified",
                   "learnerFacets": acc["verdicts"], "findingDispositions": [],
                   "qualifications": acc["qualifications"], "records": rows,
                   "reviewEvidence": [self.check["RECEIPT"], self.check["ACCEPTANCE"]],
                   "authority": {"checkpointReady": False, "checkpointAuthority": None,
                                 "deviceMediaReleaseOrOrdinaryActivationApproval": False}}
        check = lambda r, a: self.check["acceptance_errors"]("b" * 40, rows, r, a, acc)
        self.assertEqual(check(receipt, acc), [])
        for key, value in (("acceptedRevision", "c" * 40), ("reviewedPaths", []),
                           ("verifiedAssets", {}), ("qualifications", [])):
            self.assertTrue(check(receipt, acc | {key: value}))
        for key, value in (("decisionsRevision", "c" * 40), ("verdict", "accepted"),
                           ("qualifications", [])):
            self.assertTrue(check(receipt | {key: value}, acc))
        for key, value in (("checkpointReady", True), ("checkpointAuthority", "granted"),
                           ("deviceMediaReleaseOrOrdinaryActivationApproval", True)):
            self.assertTrue(check(receipt | {"authority": receipt["authority"] | {key: value}}, acc))


if __name__ == "__main__":
    unittest.main()
