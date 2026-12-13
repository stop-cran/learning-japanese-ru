"""W52 controls for text-site wrappers, prose owners, new lessons, review pins and independent adoption."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w52-closure-check.py"


def card(meta, body):
    return ("---\n" + "".join(f"{key}: {value}\n" for key, value in meta) + "---\n" + body).encode()


def digest(data):
    return sha256(data).hexdigest()


class W52Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "missing W52 closure implementation")
        self.check = runpy.run_path(str(SCRIPT))

    def test_text_sites_wrap_a_later_kanji_occurrence_and_a_word_and_keep_other_bytes(self):
        first = "В 尻尾 знак 尻 подсказывает «зад», а 尾 значит «хвост»."
        second = "尾（お）тоже значит «хвост»."
        meta = (("word", "しっぽ"), ("title", "tail"))
        accepted = card(meta, "In 尻尾, 尻 is the rear and 尾 means a tail.\n\n尾 (お) also means a tail.\n")
        target = card(meta, "In 尻尾, 尻 is the rear and [尾](../kanji/尾.md) means a tail.\n\n"
                            "[尾](尾.md) (お) also means a tail.\n")
        base = card((("word", "しっぽ"), ("title", "хвост")), first + "\n\n" + second + "\n")
        sites = [{"baseLine": 5, "columnOneBased": first.rindex("尾") + 1, "text": "尾", "href": "../kanji/尾.md",
                  "baseLineText": first},
                 {"baseLine": 7, "columnOneBased": 1, "text": "尾", "href": "尾.md", "baseLineText": second}]
        expected = base.replace("а 尾 значит".encode(), "а [尾](../kanji/尾.md) значит".encode()).replace(
            "\n尾（お）".encode(), "\n[尾](尾.md)（お）".encode())
        self.assertEqual(self.check["replay"]("words/しっぽ.md", base, sites), expected)
        self.assertIn("В 尻尾 знак".encode(), expected)
        present = {"words/しっぽ.md", "words/尾.md", "kanji/尾.md"}
        check = lambda raw: self.check["check_link_only"]("words/しっぽ.md", accepted, target, base, raw, present,
                                                          sites)
        self.assertEqual(check(expected)[0], [])
        for bad in (expected.replace(b"\n", b"\r\n"), expected + b"\n",
                    expected.replace("а [尾](../kanji/尾.md) значит".encode(), "а 尾 значит".encode()).replace(
                        "В 尻尾".encode(), "В 尻[尾](../kanji/尾.md)".encode()),
                    expected.replace("«зад»".encode(), "«тыл»".encode()), base):
            self.assertTrue(check(bad)[0])

    def test_stale_overlapping_and_protected_sites_are_rejected(self):
        replay = self.check["replay"]
        site = lambda text, col, value: {"baseLine": 1, "columnOneBased": col, "text": value,
                                         "href": "江戸.md", "baseLineText": text}
        for text, col in (("[江戸](江戸.md)", 2), ("`江戸`", 2), ("![江戸](a.png)", 3), ("江", 1)):
            with self.subTest(text=text), self.assertRaises(ValueError):
                replay("words/東京.md", (text + "\n").encode(), [site(text, col, "江戸")])
        with self.assertRaises(ValueError):
            replay("words/東京.md", "- Прежнее название: 江戸（えど）.\n".encode(),
                   [site("- Прежнее имя: 江戸（えど）.", 21, "江戸")])
        for sites in ([site("江戸.", 1, "江戸"), site("江戸.", 1, "江戸")],
                      [site("江戸.", 1, "江戸"), site("江戸.", 2, "戸")]):
            with self.assertRaises(ValueError):
                replay("words/東京.md", "江戸.\n".encode(), sites)

    def test_zero_site_rebind_keeps_every_russian_byte_and_records_the_omission(self):
        accepted = card((("word", "価値"), ("title", "value")), "価 contributes price.\n")
        target = card((("word", "価値"), ("title", "value")), "[価](../kanji/価.md) contributes price.\n")
        base = card((("word", "価値"), ("title", "ценность")), "価 вносит значение «цена».\n")
        check = lambda raw: self.check["check_link_only"]("words/価値.md", accepted, target, base, raw,
                                                          {"words/価値.md"}, [])
        errors, row = check(base)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedOptionalLinks"], ["../kanji/価.md"])
        self.assertFalse(row["changed"])
        for bad in (base.replace("価 вносит".encode(), "[価](../kanji/価.md) вносит".encode()),
                    base.replace("«цена»".encode(), "«стоимость»".encode())):
            self.assertTrue(check(bad)[0])

    def test_prose_owner_adds_new_word_link_keeps_absent_example_prose_and_russian_only_link(self):
        meta = (("kanji", "戸"), ("title", "door"))
        accepted = card(meta, "- 戸棚 とだな - cupboard\n")
        target = card(meta, "- 戸棚 とだな - cupboard\n- [江戸](../words/江戸.md) えど - Edo\n"
                            "- [網戸](../words/網戸.md) あみど - window screen\n")
        ru = (("kanji", "戸"), ("title", "дверь"))
        base = card(ru, "- 戸棚（とだな）— шкаф; ср. [戸](../words/戸.md)\n")
        good = card(ru, "- 戸棚（とだな）— шкаф; ср. [戸](../words/戸.md)\n- [江戸](../words/江戸.md)（えど）— Эдо\n"
                        "- 網戸（あみど）— москитная сетка\n")
        present = {"kanji/戸.md", "words/戸.md", "words/江戸.md"}
        check = lambda raw: self.check["check_owner"]("kanji/戸.md", accepted, target, base, raw, present)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedOptionalLinks"], ["../words/網戸.md"])
        links = self.check["I"]["W36"]["expected_links"]("kanji/戸.md", accepted, target, base, present)
        self.assertEqual(links["words/戸.md"], {"accepted": 0, "target": 0, "base": 1, "expected": 1})
        for bad in (good.replace("[江戸](../words/江戸.md)".encode(), "江戸".encode()),
                    good.replace("- 網戸（".encode(), "- [網戸](../words/網戸.md)（".encode()),
                    good.replace("- 網戸（あみど）— москитная сетка\n".encode(), b""),
                    good.replace("[戸](../words/戸.md)".encode(), "戸".encode()), base):
            self.assertTrue(check(bad)[0])

    def test_prose_owner_preserves_russian_only_guard_and_title_while_adding_the_formal_spelling(self):
        meta = (("word", "一"), ("reading", "いち"), ("title", "one"), ("kanji", "[一]"))
        accepted = card(meta, "一 is the number one.\n")
        target = card(meta, "一 is the number one. Documents use the formal [壱](../kanji/壱.md).\n")
        ru = (("word", "一"), ("reading", "いち"), ("title", "один"), ("kanji", "[一]"), ("quiz_exclusions", "[一つ]"))
        base = card(ru, "一 — число «один».\n")
        good = card(ru, "一 — число «один». В документах пишут официальное [壱](../kanji/壱.md).\n")
        present = {"words/一.md", "words/一つ.md", "kanji/一.md", "kanji/壱.md"}
        check = lambda raw: self.check["check_owner"]("words/一.md", accepted, target, base, raw, present)
        self.assertEqual(check(good)[0], [])
        for before, after in (("quiz_exclusions: [一つ]\n", ""), ("title: один", "title: единица"),
                              ("[壱](../kanji/壱.md)", "壱"), ("[一つ]", "[一つ, 一]")):
            with self.subTest(before=before):
                self.assertTrue(check(good.replace(before.encode(), after.encode()))[0])

    def test_false_presence_sentence_and_new_availability_wording_are_rejected(self):
        path = "words/透明.md"
        sentence = self.check["FALSE_PRESENCE"][path][1]
        self.assertEqual(sentence, "Отдельной карточки 透 в этой коллекции нет.")
        base = ("透 вносит значение «проходить насквозь».\n" + sentence + "\n").encode()
        errors = lambda raw: self.check["presence_errors"](path, base, raw)
        self.assertTrue(errors(base.replace("透 вносит".encode(), "[透](../kanji/透.md) вносит".encode())))
        self.assertEqual(errors("[透](../kanji/透.md) вносит значение «проходить насквозь».\n".encode()), [])
        for added in ("Теперь у 透 есть карточка.", "Кандзи 透 добавлен в коллекцию.",
                      "Подробнее — в статье о кандзи.", "See the linked card above."):
            with self.subTest(added=added):
                self.assertTrue(errors(("[透](../kanji/透.md).\n" + added + "\n").encode()))

    def test_russian_delta_map_and_dispositions_are_exact(self):
        base = "Строка.\nСтарое.\nУдалить.\n".encode()
        data = "Строка.\nНовое.\n".encode()
        ru = self.check["ru_hunks"](base, data)
        self.assertEqual(ru, [{"op": "replace", "baseRange": [1, 3], "candidateRange": [1, 2]}])
        hunks = [{"op": "replace", "acceptedRange": [29, 32], "targetRange": [29, 31]}]
        good = {"disposition": "Переведена исходная правка.", "presenceDisposition": "Ложная фраза удалена.",
                "sourceHunks": [hunks[0] | {"reason": "Обёртка 透 и удаление фразы."}],
                "ruHunks": [ru[0] | {"reason": "Перевод исходной правки."}]}
        check = lambda row, kind="presence-edit", presence=True: self.check["disposition_errors"](
            "words/透明.md", hunks, row, kind, ru, presence)
        self.assertEqual(check(good), [])
        for key, value in (("ruHunks", []), ("ruHunks", [ru[0] | {"candidateRange": [1, 3], "reason": "x"}]),
                           ("ruHunks", [ru[0] | {"reason": " "}]), ("presenceDisposition", ""),
                           ("titleSelfCheck", "Сверено."), ("sourceHunks", [hunks[0] | {"reason": ""}]),
                           ("disposition", " ")):
            with self.subTest(key=key, value=value):
                self.assertTrue(check(good | {key: value}))
        link_only = {key: good[key] for key in ("disposition", "sourceHunks")}
        self.assertEqual(check(link_only, "link-only", False), [])
        self.assertTrue(check(link_only | {"ruHunks": good["ruHunks"]}, "link-only", False))
        new = {key: good[key] for key in ("disposition", "sourceHunks", "presenceDisposition")}
        self.assertTrue(check(new, "new"))
        self.assertEqual(check(new | {"titleSelfCheck": "Сверено с пулом."}, "new"), [])

    def test_new_word_filters_absent_word_guards_and_keeps_its_kanji(self):
        meta = [("word", "交渉"), ("reading", "こうしょう"), ("title", "negotiation"), ("kanji", "[交, 渉]"),
                ("quiz_exclusions", "[相談, 談判]")]
        source = card(meta, "交渉（こうしょう）\n")
        good = source.replace(b"title: negotiation", "title: переговоры".encode()).replace(
            "[相談, 談判]".encode(), "[相談]".encode())
        present = {"words/交渉.md", "words/相談.md", "kanji/交.md", "kanji/渉.md"}
        check = lambda raw, inventory=present: self.check["new_card"]("words/交渉.md", source, raw, inventory)
        self.check["GUARD_AMENDMENTS"].clear()
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["談判"])
        for before, after in (("[相談]", "[相談, 談判]"), ("[交, 渉]", "[交]"), ("title: переговоры", "title: talks"),
                              ("quiz_exclusions: [相談]\n", "")):
            with self.subTest(before=before):
                self.assertTrue(check(good.replace(before.encode(), after.encode()))[0])
        self.assertTrue(check(good, present - {"kanji/渉.md"})[0])
        self.assertTrue(check(good + "Карточка 談判 пока недоступна.\n".encode())[0])

    def test_absent_supporting_words_drop_both_selected_readings_and_keep_full_readings(self):
        source = card((("kanji", "渦"), ("title", "whirlpool"), ("onyomi", "[カ]"), ("kunyomi", "[うず]"),
                       ("quizOnyomi", "[カ]"), ("quizKunyomi", "[うず]")),
                      "## Readings\n| カ | on | [渦中](../words/渦中.md) かちゅう |\n"
                      "| うず | kun | [渦](../words/渦.md) うず |\n")
        good = source.replace(b"title: whirlpool", "title: водоворот".encode()).replace(
            "quizOnyomi: [カ]".encode(), b"quizOnyomi: []").replace("quizKunyomi: [うず]".encode(), b"quizKunyomi: []").replace(
            "[渦中](../words/渦中.md)".encode(), "渦中".encode()).replace("[渦](../words/渦.md)".encode(), "渦".encode())
        check = lambda raw: self.check["new_card"]("kanji/渦.md", source, raw, {"kanji/渦.md"})
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizReadings"], {"quizOnyomi": ["カ"], "quizKunyomi": ["うず"]})
        self.assertEqual(row["omittedOptionalLinks"], ["../words/渦.md", "../words/渦中.md"])
        for before, after in (("quizOnyomi: []", "quizOnyomi: [カ]"), ("quizKunyomi: []", "quizKunyomi: [うず]"),
                              ("onyomi: [カ]", "onyomi: []"), ("kunyomi: [うず]", "kunyomi: []")):
            with self.subTest(before=before):
                self.assertTrue(check(good.replace(before.encode(), after.encode(), 1))[0])

    def test_w50_dependent_target_is_kept_only_when_present(self):
        source = card((("kanji", "累"), ("title", "accumulate"), ("quiz_exclusions", "[積, 煩]")),
                      "Compare [煩](煩.md).\n")
        good = source.replace(b"title: accumulate", "title: накапливать".encode())
        present = {"kanji/累.md", "kanji/積.md", "kanji/煩.md"}
        check = lambda raw, inventory=present: self.check["new_card"]("kanji/累.md", source, raw, inventory)
        self.assertEqual(check(good)[0], [])
        without = present - {"kanji/煩.md"}
        self.assertTrue(check(good, without)[0])
        errors, row = check(good.replace("[積, 煩]".encode(), "[積]".encode()).replace(
            "[煩](煩.md)".encode(), "煩".encode()), without)
        self.assertEqual(errors, [])
        self.assertEqual((row["omittedQuizExclusions"], row["omittedOptionalLinks"]), (["煩"], ["煩.md"]))

    def test_new_kanji_title_may_not_repeat_and_word_repeats_are_pointers(self):
        errors, duplicates = self.check["title_errors"], self.check["title_duplicates"]
        index = self.check["title_index"]({
            "kanji/渓.md": card((("kanji", "渓"), ("title", "Горный  поток; ущелье"), ("quiz_exclusions", "[谷]")), ""),
            "kanji/谷.md": card((("kanji", "谷"), ("title", "горный поток; ущелье")), ""),
            "words/尾.md": card((("word", "尾"), ("title", "хвост")), ""),
            "words/しっぽ.md": card((("word", "しっぽ"), ("title", "ХВОСТ")), "")})
        self.assertEqual(errors("kanji/渓.md", index), ["kanji/渓.md: Russian kanji title duplicates kanji/谷.md"])
        self.assertEqual(errors("words/尾.md", index), [])
        self.assertEqual(duplicates("words/尾.md", index), ["words/しっぽ.md"])
        self.assertEqual(errors("kanji/渓.md", index | {"kanji/谷.md": "долина"}), [])

    def test_crlf_source_binds_raw_and_lf_domains_and_qualifications_are_path_and_byte_specific(self):
        intake = self.check["I"]
        self.assertEqual(sorted(intake["RAW_DOMAIN_QUALIFICATIONS"]), ["kanji/入.md", "words/人口.md"])
        self.assertEqual(intake["ACCEPTED_COMMITS"], {"words/人口.md": "3196c3a273b9db8375bb79bede01ab8db5bce0d0"})
        accepted, base = "入 enter\r\n".encode(), "入 — входить\n".encode()
        record = {"sourceCommit": intake["PRIOR"], "sourceRawSha256": digest(accepted),
                  "sourceSha256": digest(accepted.replace(b"\r\n", b"\n")), "ruSha256": digest(base),
                  "ruGitRawSha256": digest(base)}
        saved = deepcopy(record)
        check = lambda row, path="kanji/乗.md", data=base: intake["base_binding_errors"](path, row, accepted, data)
        self.assertEqual(check(record), [])
        self.assertEqual(record, saved)
        self.assertTrue(check(record | {"sourceSha256": digest(accepted)}))
        self.assertTrue(check(record, data=base.replace(b"\n", b"\r\n")))
        for key in ("sourceCommit", "sourceRawSha256", "ruSha256", "ruGitRawSha256"):
            self.assertTrue(check(record | {key: "wrong"}))
        historical = {key: value for key, value in record.items() if key != "ruGitRawSha256"} | {
            "ruRawSha256": digest(base.replace(b"\n", b"\r\n"))}
        self.assertTrue(check(historical))
        intake["RAW_DOMAIN_QUALIFICATIONS"]["kanji/入.md"] = {
            "gitRawSha256": digest(base), "historicalRawSha256": digest(base.replace(b"\n", b"\r\n"))}
        self.assertEqual(check(historical, "kanji/入.md"), [])
        self.assertTrue(check(historical, "kanji/入.md", base + b"\n"))
        self.assertTrue(check(historical | {"ruRawSha256": digest(base + b"\r\n")}, "kanji/入.md"))
        self.assertEqual(check(historical | {"ruGitRawSha256": digest(base)}, "kanji/入.md"), [])
        self.assertTrue(check(historical | {"ruGitRawSha256": "wrong"}, "kanji/入.md"))
        intake["RAW_DOMAIN_QUALIFICATIONS"]["words/人口.md"] = intake["RAW_DOMAIN_QUALIFICATIONS"]["kanji/入.md"]
        legacy = historical | {"sourceCommit": intake["ACCEPTED_COMMITS"]["words/人口.md"]}
        self.assertEqual(check(legacy, "words/人口.md"), [])
        self.assertTrue(check(historical, "words/人口.md"))
        self.assertTrue(check(legacy, "kanji/入.md"))

    def test_russian_only_guard_needs_an_exact_registered_value_position_target_and_evidence(self):
        source = card((("kanji", "圏"), ("title", "sphere"), ("quiz_exclusions", "[域]")), "圏\n")
        good = source.replace(b"title: sphere", "title: сфера".encode()).replace("[域]".encode(), "[域, 帯]".encode())
        present = {f"kanji/{char}.md" for char in "圏域帯円"}
        check = lambda raw, inventory=present: self.check["new_card"]("kanji/圏.md", source, raw, inventory)
        self.check["GUARD_AMENDMENTS"].clear()
        self.assertTrue(check(good)[0])
        self.assertEqual(check(source.replace(b"title: sphere", "title: сфера".encode()))[0], [])
        review = {"review": "docs/translation-batches/review.json", "reviewRawSha256": digest(b"review")}
        self.check["GUARD_AMENDMENTS"]["kanji/圏.md"] = [
            review | {"value": "帯", "position": 1, "reason": "Synthetic approval fixture, not a real W52 ruling."}]
        self.assertEqual(check(good)[0], [])
        for guards in ("[域]", "[帯, 域]", "[域, 帯, 帯]", "[域, 帯, 円]"):
            self.assertTrue(check(good.replace("[域, 帯]".encode(), guards.encode()))[0])
        self.assertTrue(check(good, present - {"kanji/帯.md"})[0])
        entry = self.check["GUARD_AMENDMENTS"]["kanji/圏.md"][0]
        for position in (0, 2):
            entry["position"] = position
            self.assertTrue(check(good)[0])
        entry["position"] = 2
        repeated = source.replace("[域]".encode(), "[域, 帯]".encode())
        self.assertTrue(self.check["new_card"]("kanji/圏.md", repeated,
                                               good.replace("[域, 帯]".encode(), "[域, 帯, 帯]".encode()), present)[0])
        entry["position"] = 1
        evidence = self.check["guard_evidence_errors"]
        self.assertEqual(evidence(lambda path: b"review" if path == review["review"] else None), [])
        self.assertTrue(evidence(lambda path: b"changed"))
        self.assertTrue(evidence(lambda path: None))

    def test_approved_guards_append_exact_values_after_the_retained_source_guards(self):
        # Pinned EN source guard lists; 徹 and 我 have no Russian card, so W8 omits them.
        cases = {"kanji/庶.md": ("民 衆", "多"), "kanji/昭.md": ("明 照 輝 光", "冴 鮮"), "kanji/圏.md": ("域", "限"),
                 "kanji/奉.md": ("供 献 仕", "呈"), "kanji/渉.md": ("渡 関 交 絡", "越"),
                 "kanji/透.md": ("通 経 徹 明", "過"), "kanji/朕.md": ("私 我 余 帝", "僕"),
                 "words/交渉.md": ("相談 関係 交流 関連 議論", "付き合い 交際 仲"),
                 "words/奉仕.md": ("サービス 援助 勤め", "特売"), "words/欠如.md": ("不足 欠ける 欠席", "無し")}
        absent = {"徹", "我"}
        registry = self.check["GUARD_AMENDMENTS"]
        self.assertEqual(sorted(registry), sorted(cases))
        self.assertEqual(sum(map(len, registry.values())), 13)
        listed = lambda values: "[" + ", ".join(values) + "]"
        others = {path: next(other for other in list(cases)[index + 1:] + list(cases)[:index]
                             if other[:5] == path[:5]) for index, path in enumerate(cases)}
        for path, (source_guards, values) in cases.items():
            group, owner = path[:-3].split("/")
            approved, source_list = values.split(), source_guards.split()
            retained = [value for value in source_list if value not in absent]
            wrong = cases[others[path]][1].split()
            meta = [("kanji", owner), ("title", "source")] if group == "kanji" else [
                ("word", owner), ("reading", "よみ"), ("title", "source"), ("kanji", listed(owner))]
            source = card(meta + [("quiz_exclusions", listed(source_list))], "本文\n")
            russian = lambda guards: card([(key, "русский" if key == "title" else value) for key, value in meta] +
                                          ([] if guards is None else [("quiz_exclusions", listed(guards))]), "本文\n")
            support = {f"kanji/{char}.md" for char in owner} | {path, f"{group}/拾.md"}
            present = support | {f"{group}/{value}.md" for value in retained + approved + wrong}
            check = lambda raw, inventory=present: self.check["new_card"](path, source, raw, inventory)
            final = retained + approved
            with self.subTest(path=path):
                errors, row = check(russian(final))
                self.assertEqual(errors, [])
                self.assertEqual(row["omittedQuizExclusions"], [value for value in source_list if value in absent])
                self.assertEqual([entry["value"] for entry in row["activeRussianGuardAmendments"]], approved)
                self.assertEqual([entry["position"] for entry in registry[path]],
                                 list(range(len(retained), len(retained) + len(approved))))
                missing = [None, retained] + [[value for value in final if value != drop] for drop in approved]
                extra = [final + approved[-1:], final + ["拾"]]
                for guards in missing + extra + [approved + retained, retained + approved[::-1],
                                                 retained + wrong, final + wrong]:
                    if guards == final:
                        continue
                    with self.subTest(path=path, guards=guards):
                        self.assertTrue(check(russian(guards))[0])
                saved, registry[path] = registry[path], registry[others[path]]
                self.assertTrue(check(russian(final))[0])
                registry[path] = saved
                for value in approved:
                    self.assertTrue(check(russian(final), present - {f"{group}/{value}.md"})[0])
                    self.assertFalse(self.check["allowed"](f"{group}/{value}.md", True))

    def test_approved_guards_require_the_unchanged_independent_finding_and_report(self):
        root = SCRIPT.parents[2]
        result = "docs/translation-batches/w52-learner-result-001.json"
        report = "docs/translation-batches/w52-learner-review-001.md"
        raw = {path: (root / path).read_bytes() for path in (result, report)}
        findings = {item["id"]: item for item in json.loads(raw[result])["findings"]}
        for path, entries in self.check["GUARD_AMENDMENTS"].items():
            for entry in entries:
                with self.subTest(path=path, value=entry["value"]):
                    self.assertEqual((entry["review"], entry["report"]), (result, report))
                    finding = findings[entry["finding"]]
                    self.assertEqual((finding["path"], finding["confidence"]), (path, entry["confidence"]))
        evidence = self.check["guard_evidence_errors"]
        self.assertEqual(evidence(raw.get), [])
        for changed in (result, report):
            self.assertTrue(evidence(lambda path: raw[path] + b"\n" if path == changed else raw.get(path)))
            self.assertTrue(evidence(lambda path: None if path == changed else raw.get(path)))

    def test_ledger_preserves_other_lanes_history_and_drops_only_the_stale_omission(self):
        path = "words/お弁当.md"
        rows = {path: {key: "new" for key in self.check["HASHES"]} |
                {"omittedOptionalLinks": ["../kanji/弁.md"], "omittedQuizExclusions": [], "omittedQuizReadings": {}}}
        base = {"records": [{"path": "kanji/煩.md", "adaptations": ["W50: accepted"]},
                            {"path": "grammar/plans-goals.json", "adaptations": ["W51: accepted"]},
                            {"path": path, "omittedOptionalLinks": ["../kanji/当.md"], "adaptations": ["original"],
                             "reviewEvidence": ["baseline-receipt"]}]}
        saved = deepcopy(base)
        receipt = {"reviewEvidence": ["review"], "records": {path: {"adaptations": ["W52: rebind without change"]}}}
        current = self.check["expected_ledger"](base, rows, receipt)
        self.assertEqual(self.check["ledger_errors"](base, current, rows, receipt), [])
        self.assertEqual(base, saved)
        self.assertEqual(current["records"][:2], base["records"][:2])
        self.assertEqual(current["records"][2]["omittedOptionalLinks"], ["../kanji/弁.md"])
        self.assertEqual(current["records"][2]["reviewEvidence"], ["baseline-receipt", "review"])
        stale = deepcopy(current)
        stale["records"][2]["omittedOptionalLinks"] = ["../kanji/当.md", "../kanji/弁.md"]
        self.assertTrue(self.check["ledger_errors"](base, stale, rows, receipt))
        for offset in (0, 2):
            bad = deepcopy(current)
            bad["records"][offset]["adaptations"] = []
            self.assertTrue(self.check["ledger_errors"](base, bad, rows, receipt))
        self.assertTrue(self.check["ledger_errors"](base, current, rows, {"reviewEvidence": ["review"], "records": {
            path: {"adaptations": ["W50: wrong lane"]}}}))

    def test_scope_is_an_exact_inventory_and_rejects_other_lanes_and_the_deferred_closure(self):
        allowed = self.check["allowed"]
        for path in ("kanji/煩.md", "strokes/煩.json", "words/浪費.md", "kanji/母.md", "words/およそ.md",
                     "grammar/plans-goals.json", "grammar/hopes-wishes.json", "articles/volition-plans-and-goals.md",
                     "articles/sentence-composition-and-text-grammar.md", "kanji/事.md", "words/訳.md",
                     "words/ため.md", "kanji/訳.md", "strokes/訳.json", "kanji/釈.md", "words/翻訳.md",
                     "docs/translation-batches/w50-closure-check.py", "docs/translation-batches/w52-unexpected.json",
                     "docs/translation-batches/w52-learner-review-004.md", "tools/test_w50_closure.py",
                     "docs/translation-batches/w52-author-decisions.json.bak", ".github/copilot-instructions.md"):
            for ledger in (False, True):
                with self.subTest(path=path, ledger=ledger):
                    self.assertFalse(allowed(path, ledger))
        for path in ("manifest.json", "docs/translation-tracking.json", "docs/translation-progress.json"):
            self.assertFalse(allowed(path, False))
            self.assertTrue(allowed(path, True))
        for path in ("kanji/魔.md", "strokes/魔.json", "words/購入.md", "words/透明.md", "words/価値.md",
                     "tools/test_w52_closure.py", "docs/translation-batches/w52-author-decisions.json",
                     "docs/translation-batches/w52-learner-recheck-002.md"):
            self.assertTrue(allowed(path, False))

    def test_acceptance_binds_reviewed_bytes_scope_and_no_authority(self):
        path, asset = "kanji/魔.md", "strokes/魔.json"
        rows = {name: {key: "h" for key in self.check["HASHES"]} for name in (path, asset)}
        acceptance = {"acceptedRevision": "a" * 40, "decisionsRevision": "d" * 40, "reviewedTree": "e" * 40,
                      "reviewerSessionId": "independent-reviewer", "reviewedPaths": [path],
                      "verifiedAssets": {asset: "h"}, "verdict": "accepted-qualified",
                      "verdicts": {"correctness": "CLEAN", "coverage": "CLEAN", "Russian": "CLEAN"},
                      "findingDispositions": [], "qualifications": ["No device test."]}
        receipt = {"sourceCommit": self.check["SOURCE"], "publishedBaseline": "b" * 40,
                   "acceptanceRevision": "a" * 40, "decisionsRevision": "d" * 40, "reviewedTree": "e" * 40,
                   "reviewerSessionId": "independent-reviewer", "verdict": "accepted-qualified",
                   "learnerFacets": acceptance["verdicts"], "findingDispositions": [],
                   "qualifications": acceptance["qualifications"], "records": rows,
                   "reviewEvidence": [self.check["RECEIPT"], self.check["ACCEPTANCE"]],
                   "authority": {"checkpointReady": False, "checkpointAuthority": None,
                                 "deviceMediaReleaseOrOrdinaryActivationApproval": False}}
        check = lambda value, result: self.check["acceptance_errors"]("b" * 40, rows, value, result, acceptance)
        self.assertEqual(check(receipt, acceptance), [])
        for key, value in (("acceptedRevision", "c" * 40), ("reviewedPaths", []), ("verifiedAssets", {}),
                           ("qualifications", []), ("findingDispositions", ["invented"]), ("reviewedTree", "f" * 40)):
            with self.subTest(key=key):
                self.assertTrue(check(receipt, acceptance | {key: value}))
        for key in ("decisionsRevision", "reviewedTree"):
            self.assertTrue(check(receipt | {key: "c" * 40}, acceptance))
        for key, value in (("checkpointReady", True), ("checkpointAuthority", "granted"),
                           ("deviceMediaReleaseOrOrdinaryActivationApproval", True)):
            self.assertTrue(check(receipt | {"authority": receipt["authority"] | {key: value}}, acceptance))

    def test_review_pin_compares_derived_reviewer_revision_and_tree(self):
        pin = {"reportCommit": "c" * 40, "reviewerSessionId": "independent-reviewer",
               "acceptedRevision": "a" * 40, "reviewedTree": "e" * 40}
        independent = {"reviewerSessionId": "independent-reviewer", "acceptedRevision": "a" * 40,
                       "reviewedTree": "e" * 40}
        errors = self.check["pin_errors"]
        self.assertEqual(errors(pin, independent, "e" * 40), [])
        self.assertTrue(errors(None, independent, "e" * 40))
        cases = (({"reviewerSessionId": "wrong-reviewer"}, {}, "e" * 40),
                 ({"reviewerSessionId": None}, {}, "e" * 40),
                 ({}, {"reviewerSessionId": "wrong-reviewer"}, "e" * 40),
                 ({}, {"reviewerSessionId": None}, "e" * 40),
                 ({"reviewedTree": "0" * 40}, {}, "e" * 40),
                 ({"reviewedTree": None}, {}, "e" * 40),
                 ({}, {"reviewedTree": "0" * 40}, "e" * 40),
                 ({}, {"reviewedTree": None}, "e" * 40),
                 ({}, {}, "0" * 40),
                 ({}, {}, None),
                 ({"acceptedRevision": "b" * 40}, {}, "e" * 40),
                 ({"reportCommit": ""}, {}, "e" * 40))
        for pin_change, review_change, tree in cases:
            with self.subTest(pin=pin_change, review=review_change, tree=tree):
                self.assertTrue(errors(pin | pin_change, independent | review_change, tree))


if __name__ == "__main__":
    unittest.main()
