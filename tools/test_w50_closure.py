"""W50 controls for text-site wrappers, prose owners, new words and independent adoption."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import runpy
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w50-closure-check.py"


def card(meta, body):
    return ("---\n" + "".join(f"{key}: {value}\n" for key, value in meta) + "---\n" + body).encode()


class W50Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "missing W50 closure implementation")
        self.check = runpy.run_path(str(SCRIPT))

    def test_text_sites_wrap_kanji_and_word_links_and_keep_other_bytes(self):
        line = "浪費（ろうひ）— расточительство; есть запись 煩い."
        accepted = card((("word", "消費"), ("title", "consumption")), "浪費 adds waste. 煩い is a spelling.\n")
        target = card((("word", "消費"), ("title", "consumption")),
                      "[浪費](浪費.md) adds waste. [煩](../kanji/煩.md)い is a spelling.\n")
        base = card((("word", "消費"), ("title", "потребление")), line + "\n")
        sites = [{"baseLine": 5, "columnOneBased": col, "text": text, "href": href, "baseLineText": line}
                 for col, text, href in ((1, "浪費", "浪費.md"), (line.index("煩") + 1, "煩", "../kanji/煩.md"))]
        expected = base.replace("浪費（".encode(), "[浪費](浪費.md)（".encode()).replace(
            "煩い".encode(), "[煩](../kanji/煩.md)い".encode())
        self.assertEqual(self.check["replay"]("words/消費.md", base, sites), expected)
        present = {"words/消費.md", "words/浪費.md", "kanji/煩.md"}
        check = lambda raw: self.check["check_link_only"]("words/消費.md", accepted, target, base, raw, present, sites)
        self.assertEqual(check(expected)[0], [])
        for bad in (expected.replace(b"\n", b"\r\n"), expected + b"\n",
                    expected.replace("расточительство".encode(), "трата".encode()), base):
            self.assertTrue(check(bad)[0])

    def test_stale_overlapping_and_protected_sites_are_rejected(self):
        replay = self.check["replay"]
        site = lambda text, col, value: {"baseLine": 1, "columnOneBased": col, "text": value,
                                         "href": "浪費.md", "baseLineText": text}
        for text, col in (("[浪費](浪費.md)", 2), ("`浪費`", 2), ("![浪費](a.png)", 3), ("浪", 1)):
            with self.subTest(text=text), self.assertRaises(ValueError):
                replay("words/消費.md", (text + "\n").encode(), [site(text, col, "浪費")])
        with self.assertRaises(ValueError):
            replay("words/消費.md", "浪費 — трата.\n".encode(), [site("浪費 — расход.", 1, "浪費")])
        for sites in ([site("浪費.", 1, "浪費"), site("浪費.", 1, "浪費")],
                      [site("浪費.", 1, "浪費"), site("浪費.", 2, "費")]):
            with self.assertRaises(ValueError):
                replay("words/消費.md", "浪費.\n".encode(), sites)

    def test_zero_site_rebind_keeps_every_russian_byte_and_records_the_omission(self):
        accepted = card((("word", "およそ"), ("title", "about")), "凡そ is a spelling.\n")
        target = card((("word", "およそ"), ("title", "about")), "[凡](../kanji/凡.md)そ is a spelling.\n")
        base = card((("word", "およそ"), ("title", "около")), "凡そ — признанное написание.\n")
        check = lambda raw: self.check["check_link_only"]("words/およそ.md", accepted, target, base, raw,
                                                          {"words/およそ.md"}, [])
        errors, row = check(base)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedOptionalLinks"], ["../kanji/凡.md"])
        self.assertFalse(row["changed"])
        for bad in (base.replace("凡そ".encode(), "[凡](../kanji/凡.md)そ".encode()),
                    base.replace("признанное".encode(), "известное".encode())):
            self.assertTrue(check(bad)[0])

    def test_prose_owner_restores_unrecorded_link_and_omits_absent_targets(self):
        meta = (("kanji", "勇"), ("title", "courage"))
        accepted = card(meta, "- 勇敢 ゆうかん - brave\n- [勇ましい](../words/勇ましい.md) いさましい - rousing\n")
        target = card(meta, "- [勇敢](../words/勇敢.md) ゆうかん - brave\n"
                            "- [勇ましい](../words/勇ましい.md) いさましい - rousing\n"
                            "- [蛮勇](../words/蛮勇.md) ばんゆう — recklessness\n")
        ru = (("kanji", "勇"), ("title", "храбрость"))
        base = card(ru, "- 勇敢（ゆうかん）— храбрый\n- 勇ましい（いさましい）— воодушевляющий\n")
        good = card(ru, "- 勇敢（ゆうかん）— храбрый\n- [勇ましい](../words/勇ましい.md)（いさましい）— воодушевляющий\n"
                        "- 蛮勇（ばんゆう）— безрассудная храбрость\n")
        present = {"kanji/勇.md", "words/勇ましい.md"}
        check = lambda raw: self.check["check_owner"]("kanji/勇.md", accepted, target, base, raw, present)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedOptionalLinks"], ["../words/勇敢.md", "../words/蛮勇.md"])
        links = self.check["I"]["W36"]["expected_links"]("kanji/勇.md", accepted, target, base, present)
        self.assertEqual(links["words/勇ましい.md"], {"accepted": 1, "target": 1, "base": 0, "expected": 1})
        for bad in (good.replace("[勇ましい](../words/勇ましい.md)".encode(), "勇ましい".encode()),
                    good.replace("- 勇敢（".encode(), "- [勇敢](../words/勇敢.md)（".encode()),
                    good.replace("- 蛮勇（ばんゆう）— безрассудная храбрость\n".encode(), b""), base):
            self.assertTrue(check(bad)[0])

    def test_prose_owner_preserves_russian_only_links_guards_and_title(self):
        meta = (("word", "おばあさん"), ("title", "grandmother"), ("quiz_exclusions", "[祖母]"))
        accepted = card(meta, "お婆さん is an elderly woman.\n")
        target = card(meta, "お婆さん is an elderly woman. The [婆](../kanji/婆.md) is read ばあ.\n")
        ru = (("word", "おばあさん"), ("title", "бабушка"), ("quiz_exclusions", "[祖母, 女]"))
        base = card(ru, "お婆さん — пожилая женщина. Ср. [おじいさん](おじいさん.md).\n")
        good = card(ru, "お婆さん — пожилая женщина. Ср. [おじいさん](おじいさん.md).\n"
                        "[婆](../kanji/婆.md) в этом написании читается ばあ.\n")
        present = {f"words/{word}.md" for word in ("おばあさん", "祖母", "女", "おじいさん")} | {"kanji/婆.md"}
        check = lambda raw: self.check["check_owner"]("words/おばあさん.md", accepted, target, base, raw, present)
        self.assertEqual(check(good)[0], [])
        for before, after in (("[祖母, 女]", "[祖母]"), ("[おじいさん](おじいさん.md)", "おじいさん"),
                              ("title: бабушка", "title: старушка"), ("[婆](../kanji/婆.md)", "婆")):
            with self.subTest(before=before):
                self.assertTrue(check(good.replace(before.encode(), after.encode()))[0])

    def test_false_presence_sentence_and_new_availability_wording_are_rejected(self):
        path = "words/宴会.md"
        sentence = self.check["FALSE_PRESENCE"][path][1]
        base = ("Кандзи 宴 вносит значение «пир».\n" + sentence + "\n").encode()
        errors = lambda raw: self.check["presence_errors"](path, base, raw)
        self.assertTrue(errors(base + "Онные чтения — エン + カイ.\n".encode()))
        self.assertEqual(errors("Кандзи [宴](../kanji/宴.md) вносит значение «пир».\n".encode()), [])
        for added in ("Теперь у 宴 есть карточка.", "Кандзи 宴 добавлен в коллекцию.",
                      "Подробнее — в статье о кандзи.", "See the linked card above."):
            with self.subTest(added=added):
                self.assertTrue(errors(("Кандзи 宴.\n" + added + "\n").encode()))
        cited = "Источник: [Digital Daijisen](https://www.weblio.jp/content/x), статья о числительном.\n"
        self.assertEqual(self.check["presence_errors"]("words/二.md", b"", cited.encode()), [])

    def test_russian_delta_map_and_dispositions_are_exact(self):
        base = "Строка.\nСтарое.\n".encode()
        data = "Строка.\nНовое.\nДобавлено.\n".encode()
        ru = self.check["ru_hunks"](base, data)
        self.assertEqual(ru, [{"op": "replace", "baseRange": [1, 2], "candidateRange": [1, 3]}])
        hunks = [{"op": "replace", "acceptedRange": [4, 5], "targetRange": [4, 6]}]
        good = {"disposition": "Переведена исходная правка.", "presenceDisposition": "Ложная фраза удалена.",
                "sourceHunks": [hunks[0] | {"reason": "Новое предложение."}],
                "ruHunks": [ru[0] | {"reason": "Перевод исходной правки."}]}
        check = lambda row, kind="presence-edit", presence=True: self.check["disposition_errors"](
            "words/往復.md", hunks, row, kind, ru, presence)
        self.assertEqual(check(good), [])
        for key, value in (("ruHunks", []), ("ruHunks", [ru[0] | {"candidateRange": [1, 2], "reason": "x"}]),
                           ("ruHunks", [ru[0] | {"reason": " "}]), ("presenceDisposition", ""),
                           ("titleSelfCheck", "Сверено.")):
            with self.subTest(key=key, value=value):
                self.assertTrue(check(good | {key: value}))
        link_only = {key: good[key] for key in ("disposition", "sourceHunks")}
        self.assertEqual(check(link_only, "link-only", False), [])
        self.assertTrue(check(link_only | {"ruHunks": good["ruHunks"]}, "link-only", False))
        new = {key: good[key] for key in ("disposition", "sourceHunks", "presenceDisposition")}
        self.assertTrue(check(new, "new"))
        self.assertEqual(check(new | {"titleSelfCheck": "Сверено с пулом."}, "new"), [])

    def test_new_word_filters_word_guards_and_keeps_its_kanji(self):
        meta = [("word", "浪費"), ("reading", "ろうひ"), ("title", "waste"), ("kanji", "[浪, 費]"),
                ("quiz_exclusions", "[無駄, 潰す]")]
        source = card(meta, "浪費（ろうひ）\n")
        good = source.replace(b"title: waste", "title: расточительство".encode()).replace(
            "[無駄, 潰す]".encode(), "[無駄]".encode())
        present = {"words/浪費.md", "words/無駄.md", "kanji/浪.md", "kanji/費.md"}
        check = lambda raw, inventory=present: self.check["new_card"]("words/浪費.md", source, raw, inventory)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["潰す"])
        for before, after in (("[無駄]", "[無駄, 潰す]"), ("[浪, 費]", "[浪]"),
                              ("title: расточительство", "title: waste")):
            with self.subTest(before=before):
                self.assertTrue(check(good.replace(before.encode(), after.encode()))[0])
        self.assertTrue(check(good, present - {"kanji/浪.md"})[0])
        self.assertTrue(check(good + "Карточка 潰す пока недоступна.\n".encode())[0])

    def test_absent_supporting_word_drops_only_its_selected_reading(self):
        source = card((("kanji", "桟"), ("title", "crosspiece"), ("onyomi", "[サン]"), ("quizOnyomi", "[サン]"),
                       ("quizKunyomi", "[]"), ("quiz_exclusions", "[橋, 架]")),
                      "## Readings\n| サン | on | [桟橋](../words/桟橋.md) さんばし |\n")
        good = source.replace(b"title: crosspiece", "title: перекладина".encode()).replace(
            "quizOnyomi: [サン]".encode(), b"quizOnyomi: []").replace("[橋, 架]".encode(), "[橋]".encode()).replace(
            "[桟橋](../words/桟橋.md)".encode(), "桟橋".encode())
        present = {"kanji/桟.md", "kanji/橋.md"}
        errors, row = self.check["new_card"]("kanji/桟.md", source, good, present)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizReadings"], {"quizOnyomi": ["サン"]})
        self.assertEqual(row["omittedQuizExclusions"], ["架"])
        for before, after in (("quizOnyomi: []", "quizOnyomi: [サン]"), ("onyomi: [サン]", "onyomi: []")):
            with self.subTest(before=before):
                self.assertTrue(self.check["new_card"]("kanji/桟.md", source,
                                                       good.replace(before.encode(), after.encode()), present)[0])

    def test_new_kanji_title_may_not_repeat_and_word_repeats_are_pointers(self):
        errors, duplicates = self.check["title_errors"], self.check["title_duplicates"]
        index = self.check["title_index"]({
            "kanji/棺.md": card((("kanji", "棺"), ("title", "Ёлка  гроб"), ("quiz_exclusions", "[柩]")), ""),
            "kanji/柩.md": card((("kanji", "柩"), ("title", "елка гроб")), ""),
            "words/棺.md": card((("word", "棺"), ("title", "елка гроб")), ""),
            "words/柩.md": card((("word", "柩"), ("title", "ЕЛКА ГРОБ")), "")})
        self.assertEqual(errors("kanji/棺.md", index), ["kanji/棺.md: Russian kanji title duplicates kanji/柩.md"])
        self.assertEqual(errors("words/棺.md", index), [])
        self.assertEqual(duplicates("words/棺.md", index), ["words/柩.md"])
        self.assertEqual(errors("kanji/棺.md", index | {"kanji/柩.md": "гроб для праха"}), [])

    def test_historical_crlf_binding_is_path_and_byte_specific(self):
        intake = self.check["I"]
        accepted, base = b"source\n", "бабушка\n".encode()
        digest = lambda data: sha256(data).hexdigest()
        qualification = {"gitRawSha256": digest(base), "historicalRawSha256": digest(base.replace(b"\n", b"\r\n"))}
        intake["RAW_DOMAIN_QUALIFICATIONS"]["words/おばあさん.md"] = qualification
        record = {"sourceCommit": intake["PRIOR"], "sourceRawSha256": digest(accepted),
                  "sourceSha256": digest(accepted), "ruSha256": digest(base),
                  "ruRawSha256": qualification["historicalRawSha256"]}
        saved = deepcopy(record)
        check = lambda row, path="words/おばあさん.md", data=base: intake["base_binding_errors"](path, row, accepted, data)
        self.assertEqual(check(record), [])
        self.assertEqual(record, saved)
        self.assertTrue(check(record, "words/二.md"))
        self.assertTrue(check(record, data=base + b"\n"))
        for key in ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruSha256", "ruRawSha256", "ruGitRawSha256"):
            self.assertTrue(check(record | {key: "wrong"}))
        self.assertEqual(check(record | {"ruGitRawSha256": digest(base)}), [])

    def test_registered_guard_needs_exact_value_position_target_and_evidence(self):
        source = card((("kanji", "趣"), ("title", "elegance"), ("quiz_exclusions", "[旨, 味]"),
                       ("distractors", "[嫌, 誇]")), "趣\n")
        good = source.replace(b"title: elegance", "title: изящество".encode()).replace(
            "[旨, 味]".encode(), "[味, 品]".encode())
        present = {f"kanji/{char}.md" for char in "趣味品嫌誇拾"}
        check = lambda raw, inventory=present: self.check["new_card"]("kanji/趣.md", source, raw, inventory)
        self.check["GUARD_AMENDMENTS"].clear()
        self.assertTrue(check(good)[0])
        review = {"review": "docs/translation-batches/review.json", "reviewRawSha256": sha256(b"review").hexdigest()}
        self.check["GUARD_AMENDMENTS"]["kanji/趣.md"] = [
            review | {"value": "品", "position": 1, "reason": "Synthetic approval fixture, not a real W50 ruling."}]
        self.assertEqual(check(good)[0], [])
        for guards in ("[味]", "[品, 味]", "[味, 品, 品]", "[味, 品, 拾]"):
            self.assertTrue(check(good.replace("[味, 品]".encode(), guards.encode()))[0])
        self.assertTrue(check(good, present - {"kanji/品.md"})[0])
        evidence = self.check["guard_evidence_errors"]
        self.assertEqual(evidence(lambda path: b"review" if path == review["review"] else None), [])
        self.assertTrue(evidence(lambda path: b"changed"))
        self.assertTrue(evidence(lambda path: None))

    def test_approved_guards_append_exact_values_after_the_retained_source_guards(self):
        # Pinned EN source guard lists; 憂, 旨 and 粋 have no Russian card, so W8 omits them.
        cases = {"kanji/弐.md": (None, "二"), "kanji/嗣.md": ("継", "紹"), "kanji/煩.md": ("悩 憂 患 困 労", "悔"),
                 "kanji/趣.md": ("旨 味 興 意 志 況 姿 容 粋", "品 要"), "kanji/坪.md": ("", "畝"),
                 "words/叙情.md": ("感情 気持ち 表現", "現れ"),
                 "words/壇.md": ("台 舞台 プラットホーム ステージ", "スタンド")}
        absent = {"憂", "旨", "粋"}
        registry = self.check["GUARD_AMENDMENTS"]
        self.assertEqual(sorted(registry), sorted(cases))
        listed = lambda values: "[" + ", ".join(values) + "]"
        for path, (source_guards, values) in cases.items():
            group, owner = path[:-3].split("/")
            approved, source_list = values.split(), None if source_guards is None else source_guards.split()
            retained = [value for value in source_list or [] if value not in absent]
            meta = [("kanji", owner), ("title", "source")] if group == "kanji" else [
                ("word", owner), ("reading", "よみ"), ("title", "source"), ("kanji", listed(owner))]
            source = card(meta + ([] if source_list is None else [("quiz_exclusions", listed(source_list))]), "本文\n")
            russian = lambda guards: card([(key, "русский" if key == "title" else value) for key, value in meta] +
                                          ([] if guards is None else [("quiz_exclusions", listed(guards))]), "本文\n")
            support = {f"kanji/{char}.md" for char in owner} | {path, f"{group}/拾.md"}
            present = support | {f"{group}/{value}.md" for value in retained + approved}
            check = lambda raw, inventory=present: self.check["new_card"](path, source, raw, inventory)
            with self.subTest(path=path):
                errors, row = check(russian(retained + approved))
                self.assertEqual(errors, [])
                self.assertEqual(row["omittedQuizExclusions"], [value for value in source_list or [] if value in absent])
                self.assertEqual([entry["value"] for entry in row["activeRussianGuardAmendments"]], approved)
                self.assertEqual([entry["position"] for entry in registry[path]],
                                 list(range(len(retained), len(retained) + len(approved))))
                final = retained + approved
                for guards in (None, retained, approved + retained, final + approved[-1:], final + ["拾"],
                               retained + approved[::-1]):
                    if guards == final:
                        continue
                    with self.subTest(path=path, guards=guards):
                        self.assertTrue(check(russian(guards))[0])
                for value in approved:
                    self.assertTrue(check(russian(final), present - {f"{group}/{value}.md"})[0])
                    self.assertFalse(self.check["allowed"](f"{group}/{value}.md", True))

    def test_approved_guards_require_the_unchanged_independent_finding(self):
        path = "docs/translation-batches/w50-learner-result-001.json"
        raw = (SCRIPT.parents[2] / path).read_bytes()
        evidence = self.check["guard_evidence_errors"]
        self.assertEqual(evidence(lambda requested: raw if requested == path else None), [])
        self.assertTrue(evidence(lambda requested: raw + b"\n" if requested == path else None))
        self.assertTrue(evidence(lambda requested: None))

    def test_ledger_preserves_other_lanes_history_and_drops_the_stale_omission(self):
        path = "words/うるさい.md"
        rows = {path: {key: "new" for key in self.check["HASHES"]} |
                {"omittedOptionalLinks": [], "omittedQuizExclusions": [], "omittedQuizReadings": {}}}
        base = {"records": [{"path": "kanji/隣.md", "adaptations": ["W48: accepted"]},
                            {"path": "grammar/plans-goals.json", "adaptations": ["W51: accepted"]},
                            {"path": path, "omittedOptionalLinks": ["静か.md"], "adaptations": ["original"],
                             "reviewEvidence": ["baseline-receipt"]}]}
        saved = deepcopy(base)
        receipt = {"reviewEvidence": ["review"], "records": {path: {"adaptations": ["W50: exact wrapper"]}}}
        current = self.check["expected_ledger"](base, rows, receipt)
        self.assertEqual(self.check["ledger_errors"](base, current, rows, receipt), [])
        self.assertEqual(base, saved)
        self.assertEqual(current["records"][:2], base["records"][:2])
        self.assertNotIn("omittedOptionalLinks", current["records"][2])
        self.assertEqual(current["records"][2]["reviewEvidence"], ["baseline-receipt", "review"])
        stale = deepcopy(current)
        stale["records"][2]["omittedOptionalLinks"] = ["静か.md"]
        self.assertTrue(self.check["ledger_errors"](base, stale, rows, receipt))
        for offset, key in ((0, "adaptations"), (2, "adaptations")):
            bad = deepcopy(current)
            bad["records"][offset][key] = []
            self.assertTrue(self.check["ledger_errors"](base, bad, rows, receipt))
        self.assertTrue(self.check["ledger_errors"](base, current, rows, {"reviewEvidence": ["review"], "records": {
            path: {"adaptations": ["W48: wrong lane"]}}}))

    def test_scope_is_an_exact_inventory_and_rejects_other_lanes(self):
        allowed = self.check["allowed"]
        for path in ("kanji/乏.md", "words/縄.md", "kanji/隣.md", "strokes/隣.json", "words/豪華.md",
                     "grammar/passive-participants.json", "grammar/plans-goals.json",
                     "articles/volition-plans-and-goals.md", "kanji/事.md", "words/訳.md", "words/ため.md",
                     "docs/translation-batches/w48-closure-check.py", "docs/translation-batches/w50-unexpected.json",
                     "docs/translation-batches/w50-learner-review-004.md",
                     "docs/translation-batches/w50-author-decisions.json.bak", ".github/copilot-instructions.md"):
            for ledger in (False, True):
                with self.subTest(path=path, ledger=ledger):
                    self.assertFalse(allowed(path, ledger))
        for path in ("manifest.json", "docs/translation-tracking.json", "docs/translation-progress.json"):
            self.assertFalse(allowed(path, False))
            self.assertTrue(allowed(path, True))
        for path in ("kanji/煩.md", "strokes/煩.json", "words/浪費.md", "words/往復.md", "tools/test_w50_closure.py",
                     "docs/translation-batches/w50-author-decisions.json",
                     "docs/translation-batches/w50-learner-recheck-002.md"):
            self.assertTrue(allowed(path, False))

    def test_acceptance_binds_reviewed_bytes_scope_and_no_authority(self):
        path, asset = "kanji/煩.md", "strokes/煩.json"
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


if __name__ == "__main__":
    unittest.main()
