"""W47 operation, exact navigation and staged independent-adoption boundaries."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/translation-batches/w47-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}
REQUESTS = "grammar/n5-requests-rules.json"
ABILITY = "grammar/ability-perception.json"
REQUESTS_ARTICLE = "articles/japanese-requests-permission-and-rules.md"
ABILITY_ARTICLE = "articles/ability-and-perception.md"
BENEFIT_OWNER = "articles/benefactive-actions.md"
STATE_OWNER = "articles/japanese-actions-states-and-time.md"
EASE_OWNER = "articles/ease-methods-and-descriptive-forms.md"
VERB_OWNER = "articles/japanese-verb-foundations.md"
SET_OWNER = "grammar/n5-adjective-foundations.json"
NEW = (REQUESTS_ARTICLE, ABILITY_ARTICLE, REQUESTS, ABILITY)
OWNERS = (BENEFIT_OWNER, STATE_OWNER, EASE_OWNER, VERB_OWNER, SET_OWNER)
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
ACCEPTED = "docs/translation-batches/w47-grammar-reviewed-source.json"


def invoke(test, name, *args):
    test.assertTrue(name in CHECK, f"W47 {name} behavior has not been implemented")
    return CHECK[name](*args)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def cue_rows(rows):
    source = {"exercises": [
        {"id": identity, "relationship": relation, "translation": en,
         "options": [{"label": label} for label in labels]}
        for identity, relation, en, ru, labels in rows
    ]}
    russian = deepcopy(source)
    for exercise, row in zip(russian["exercises"], rows):
        exercise["translation"] = row[3]
    return source, russian


def next_fixture(path):
    if path == REQUESTS:
        prefix = "n5-requests-rules-"
        groups = [("messages", [("n5-existing-advice", 1)]), ("acceptability", []),
                  ("contractions", []), ("register", [])]
    else:
        prefix = "ability-perception-"
        groups = [
            ("formation", [("ability-perception-polarity", 2)]),
            ("polarity", [("ability-perception-basis", 2), ("n4-existing-ability-habit-change", 2),
                          ("n4-existing-you-goals", 2)]),
            ("basis", [("n4-existing-ability-experience", 2), ("ability-perception-perception", 2)]),
            ("perception", [("ability-perception-sensory", 2)]), ("sensory", []),
        ]
    return {"exercises": [], "introductionGroups": [
        {"id": prefix + name, "next": [
            {"groupId": target, "importance": importance, "reason": "Next"}
            for target, importance in entries]} for name, entries in groups]}


def reviewed_hint_fixture():
    # Bounded F1/F2 fields; the closure CLI checks the complete immutable files.
    source, changes = next_fixture(ABILITY), []
    rows = [
        ("ability-perception-swim-training", "弟は水泳を習ったので、長い距離を泳げます。→____", [
            (2, "水泳", "すいえい", "水泳", "swimming", False),
            (5, "習った", "ならった", "習う", "learned", True),
            (11, "長い", "ながい", "長い", "long", False),
            (13, "距離", "きょり", "距離", "distance", False),
        ]),
        ("ability-perception-play-training", "兄は毎日練習したので、難しい曲も弾けます。→____", [
            (2, "毎日", "まいにち", "毎日", "every day", False),
            (4, "練習", "れんしゅう", "練習", "practice", True),
        ]),
        ("ability-perception-room-reservation", "この予約で、夕方まで会議室を使えます。→____", [
            (2, "予約", "よやく", "予約", "reservation", True),
            (6, "夕方", "ゆうがた", "夕方", "evening", False),
            (10, "会議室", "かいぎしつ", "会議室", "meeting room", False),
        ]),
        ("ability-perception-airport-ticket", "この切符で、空港まで行けます。→____", [
            (2, "切符", "きっぷ", "切符", "ticket", True),
            (6, "空港", "くうこう", "空港", "airport", False),
        ]),
        ("ability-perception-recording-machine", "この機械で昔の録音が聞けます。→____", [
            (2, "機械", "きかい", "機械", "machine", True),
            (5, "昔", "むかし", "昔", "the past", False),
            (7, "録音", "ろくおん", "録音", "recording", False),
        ]),
        ("transfer-piano-training", "練習場所は前から使えました。練習を続けたので、今は両手で弾けます。\n____", [
            (0, "練習場所", "れんしゅうばしょ", "練習場所", "practice place", False),
            (14, "練習", "れんしゅう", "練習", "practice", True),
            (17, "続けた", "つづけた", "続ける", "continued", True),
        ]),
        ("transfer-road-access", "運転は前からできました。新しい道ができたので、今は村まで車で行けます。\n____", [
            (0, "運転", "うんてん", "運転", "driving", False),
            (12, "新しい", "あたらしい", "新しい", "new", True),
            (15, "道", "みち", "道", "road", True),
            (17, "できた", "できた", "できる", "was built", True),
        ]),
        ("ability-perception-buy-ticket", "この店で切符が____。", [
            (4, "切符", "きっぷ", "切符", "ticket", False),
        ]),
        ("ability-perception-buy-negative", "この店で切符が____。", [
            (4, "切符", "きっぷ", "切符", "ticket", False),
        ]),
    ]
    for identity, prompt, entries in rows:
        spans = []
        for start, text, reading, headword, gloss, removed in entries:
            span = {"start": start, "end": start + len(text), "text": text,
                    "reading": reading, "headword": headword, "gloss": gloss}
            spans.append(span)
            if removed:
                changes.append({"exerciseId": identity, "op": "remove", "span": deepcopy(span),
                                "finding": "F2" if text == "機械" else "F1",
                                "reason": "Exact answer-bearing occurrence independently identified."})
        source["exercises"].append({
            "id": identity, "prompt": prompt,
            "vocabulary": {"schemaVersion": 1, "promptSha256": sha256(prompt.encode()).hexdigest(),
                           "spans": spans},
        })
    return source, changes


class W47Cues(unittest.TestCase):
    def assert_rejected_mutations(self, path, source, russian, mutations):
        self.assertEqual(invoke(self, "cue_problems", path, source, russian), [])
        for index, old, new in mutations:
            changed = deepcopy(russian)
            self.assertIn(old, changed["exercises"][index]["translation"])
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(index=index, removed=old):
                self.assertTrue(invoke(self, "cue_problems", path, source, changed))

    def test_requested_message_scaffolding_is_preserved_not_reclassified_as_interpretation(self):
        source, russian = cue_rows([
            ("request", "messages",
             "Please do not write your name here. Use 書く (かく) with ないでください; fill the whole verb phrase.",
             "Образуйте просьбу не писать здесь имя: 書く (かく) с ないでください; заполните всю глагольную группу.",
             ["書かないでください", "書いてください"]),
            ("accept", "acceptability",
             "It is fine if the room is quiet. Formation: use 静か (しずか, quiet) with the plain acceptability "
             "pattern ending in てもいい／でもいい. Fill the whole predicate; no final です.",
             "Образуйте простое сказуемое со смыслом «тихая комната тоже подходит»: 静か (しずか, тихий), "
             "окончание てもいい／でもいい. Заполните всё сказуемое; не добавляйте в конце です.",
             ["静かでもいい", "静かくてもいい"]),
        ])
        self.assert_rejected_mutations(REQUESTS, source, russian, [
            (0, "Образуйте", "Определите"), (0, "всю глагольную группу", "часть слова"),
            (0, "(かく)", ""), (1, "простое", "вежливое"),
            (1, "не добавляйте", "добавляйте"), (1, "てもいい／でもいい", "てもいい"),
        ])

    def test_contractions_are_interpretation_and_register_keeps_usage_boundary(self):
        source, russian = cue_rows([
            ("short", "contractions",
             "I have to go now (an ordinary standalone obligation in this scene). Interpret the complete utterance: "
             "禁止 (きんし, must not do) or 義務 (ぎむ, must do).",
             "Определите смысл полного самостоятельного высказывания в данной ситуации: "
             "禁止 (きんし, запрет) или 義務 (ぎむ, обязанность).",
             ["禁止", "義務"]),
            ("register", "register",
             "A forceful warning says: Do not touch. 触る is さわる. Identify the form used: 強い禁止 "
             "(つよいきんし, strong prohibition) or 丁寧な依頼 (ていねいないらい, polite request). "
             "This is recognition, not advice to use the forceful form.",
             "Определите использованную форму: 触る читается さわる. Метки: 強い禁止 "
             "(つよいきんし, резкий запрет) или 丁寧な依頼 (ていねいないらい, вежливая просьба). "
             "Это распознавание, а не рекомендация использовать резкую форму.",
             ["強い禁止", "丁寧な依頼"]),
        ])
        self.assert_rejected_mutations(REQUESTS, source, russian, [
            (0, "Определите", "Разверните"), (0, "самостоятельного", "незавершённого"),
            (0, "義務 (ぎむ, обязанность)", "обязанность"), (1, "не рекомендация", "рекомендация"),
            (1, "触る читается さわる.", ""),
        ])

    def test_potential_formation_and_reverse_action_do_not_collapse_into_one_operation(self):
        source, russian = cue_rows([
            ("potential", "polarity",
             "Form the negative past potential of 待つ（まつ）. Use the unshortened standard potential when one "
             "is requested (retain ら for ichidan and 来る). Supply only the requested plain verb form, "
             "without an added particle or explanation.",
             "Образуйте отрицательную потенциальную форму прошедшего времени от 待つ（まつ）. "
             "Используйте стандартную несокращённую форму: сохраняйте ら у глаголов второго спряжения и 来る. "
             "Дайте только простую глагольную форму, без частицы и объяснения.",
             ["待てなかった", "待たなかった"]),
            ("reverse", "formation",
             "Recover the underlying ordinary dictionary action verb from the potential 買えます（かえます）. "
             "Remove the potential meaning as well as the polite ending; do not merely make it plain.",
             "Восстановите исходный глагол действия в словарной форме из потенциальной формы 買えます（かえます）. "
             "Уберите и значение возможности, и вежливое окончание; недостаточно сделать форму простой.",
             ["買う", "買える"]),
        ])
        self.assert_rejected_mutations(ABILITY, source, russian, [
            (0, "отрицательную", "утвердительную"), (0, "прошедшего", "непрошедшего"),
            (0, "несокращённую", "сокращённую"), (0, "простую", "вежливую"),
            (0, "без частицы и объяснения", "с частицей и объяснением"),
            (1, "Восстановите", "Образуйте"), (1, "словарной", "прошедшей"),
            (1, "Уберите и значение возможности", "Сохраните значение возможности"),
        ])

    def test_basis_perception_and_sensory_constraints_are_operation_specific(self):
        source, russian = cue_rows([
            ("transfer-piano-training", "basis",
             "Which basis does the FINAL sentence explicitly supply? Other enabling facts can coexist. "
             "Lexical bases: 使う（つかう）, use; 弾く（ひく）, play an instrument; 行く（いく）, go. "
             "Labels: 技能（ぎのう） = learned skill; 条件（じょうけん） = available access or arrangement. "
             "Use only a printed label or its given kana reading.",
             "Определите основание, явно названное в последнем предложении. Другие условия могут сосуществовать. "
             "Глаголы: 使う（つかう）, использовать; 弾く（ひく）, играть; 行く（いく）, идти. "
             "Метки: 技能（ぎのう） — освоенный навык; 条件（じょうけん） — доступ или договорённость. "
             "Используйте только метку или данное чтение каной.",
             ["技能", "条件"]),
            ("sense", "perception",
             "Classify the referenced statement, not every other fact that might hold. "
             "Lexical base: 聞く（きく）, hear/listen. Labels: 知覚（ちかく） = a sound is audible; "
             "機会（きかい） = listening is available. Use only a printed label or its given kana reading.",
             "Определите смысл указанного высказывания, а не все факты ситуации. "
             "Глагол: 聞く（きく）, слышать/слушать. Метки: 知覚（ちかく） — звук слышен; "
             "機会（きかい） — есть возможность слушать. Используйте метку или данное чтение каной.",
             ["知覚", "機会"]),
            ("sensory", "sensory",
             "Assemble the sensory noun + particle + する construction. The sensory noun is supplied; "
             "fill the blank with its particle and affirmative nonpast polite ます-series ending. "
             "Do not replace the requested construction with a different perception verb.",
             "Соберите конструкцию: существительное ощущения + частица + する. Существительное дано; "
             "впишите частицу и утвердительное вежливое окончание непрошедшего времени ряда ます. "
             "Не заменяйте конструкцию другим глаголом восприятия.",
             ["がします", "をします"]),
        ])
        self.assert_rejected_mutations(ABILITY, source, russian, [
            (0, "последнем", "первом"), (0, "сосуществовать", "исчезнуть"),
            (1, "а не все факты ситуации", "и все факты ситуации"),
            (1, "機会（きかい）", "機会"),
            (2, "Соберите", "Определите"), (2, "непрошедшего", "прошедшего"),
            (2, "вежливое", "простое"), (2, "Не заменяйте", "Заменяйте"),
        ])
        revealed = deepcopy(russian)
        revealed["exercises"][2]["translation"] += " Частица: が."
        self.assertTrue(invoke(self, "cue_problems", ABILITY, source, revealed))


class W47ProjectionAndNavigation(unittest.TestCase):
    def test_only_four_absent_next_edges_are_removed_at_their_source_indexes(self):
        for path, kept in ((REQUESTS, 0), (ABILITY, 4)):
            source = next_fixture(path)
            available = {g["id"] for g in source["introductionGroups"]}
            adjusted, errors = invoke(self, "adjusted_source", path, source, [], available)
            self.assertEqual(errors, [])
            self.assertEqual(sum(len(g["next"]) for g in adjusted["introductionGroups"]), kept)
            self.assertEqual(source, next_fixture(path))
            for group in source["introductionGroups"]:
                for entry in group["next"]:
                    if entry["groupId"] not in available:
                        self.assertTrue(invoke(self, "adjusted_source", path, source, [],
                                               available | {entry["groupId"]})[1])
        moved = next_fixture(ABILITY)
        moved["introductionGroups"][2]["next"].reverse()
        self.assertTrue(invoke(self, "adjusted_source", ABILITY, moved, [],
                               {g["id"] for g in moved["introductionGroups"]})[1])

    def test_reviewed_hint_exceptions_require_all_ten_exact_occurrences(self):
        _, changes = reviewed_hint_fixture()
        self.assertEqual(invoke(self, "span_change_errors", {ABILITY: changes}, True), [])
        self.assertEqual(invoke(self, "span_change_errors", {REQUESTS: [], ABILITY: []}, False), [])
        self.assertTrue(invoke(self, "span_change_errors", {REQUESTS: [], ABILITY: []}, True))
        self.assertTrue(invoke(self, "span_change_errors", {REQUESTS: changes}, True))
        for index, change in enumerate(changes):
            for altered in (
                changes[:index] + changes[index + 1:],
                changes + [change],
                changes[:index] + [{**change, "op": "add"}] + changes[index + 1:],
                changes[:index] + [{**change, "exerciseId": "unregistered"}] + changes[index + 1:],
                changes[:index] + [{**change, "span": {**change["span"], "start": 1}}] + changes[index + 1:],
                changes[:index] + [{**change, "span": {**change["span"], "text": "別"}}] + changes[index + 1:],
            ):
                with self.subTest(exercise=change["exerciseId"], span=change["span"]["text"]):
                    self.assertTrue(invoke(self, "span_change_errors", {ABILITY: altered}, True))

    def test_registered_removals_preserve_scene_help_and_other_uses_of_the_same_word(self):
        source, changes = reviewed_hint_fixture()
        available = {g["id"] for g in source["introductionGroups"]}
        adjusted, errors = invoke(self, "adjusted_source", ABILITY, source, changes, available)
        self.assertEqual(errors, [])
        self.assertEqual([[s["text"] for s in e["vocabulary"]["spans"]] for e in adjusted["exercises"]],
                         [["水泳", "長い", "距離"], ["毎日"], ["夕方", "会議室"], ["空港"],
                          ["昔", "録音"], ["練習場所"], ["運転"], ["切符"], ["切符"]])
        self.assertEqual(source, reviewed_hint_fixture()[0])
        russian = deepcopy(adjusted)
        for group in russian["introductionGroups"]:
            for entry in group["next"]:
                entry["reason"] = "Следующая тема."
        for exercise in russian["exercises"]:
            for span in exercise["vocabulary"]["spans"]:
                span["gloss"] = "Лексическая подсказка."
        self.assertEqual(invoke(self, "projection_errors", adjusted, russian), [])
        for exercise_index, exercise in enumerate(russian["exercises"]):
            for span_index, span in enumerate(exercise["vocabulary"]["spans"]):
                with self.subTest(exercise=exercise["id"], protected=span["text"]):
                    extra = {"exerciseId": exercise["id"], "op": "remove", "span": span,
                             "finding": "unreviewed", "reason": "Unregistered extra removal"}
                    self.assertTrue(invoke(self, "span_change_errors", {ABILITY: changes + [extra]}, True))
                    changed = deepcopy(russian)
                    changed["exercises"][exercise_index]["vocabulary"]["spans"].pop(span_index)
                    self.assertTrue(invoke(self, "projection_errors", adjusted, changed))
                    for field, replacement in (("start", span["start"] + 1), ("end", span["end"] + 1),
                                               ("text", "別"), ("reading", "べつ"), ("headword", "別")):
                        changed = deepcopy(russian)
                        changed["exercises"][exercise_index]["vocabulary"]["spans"][span_index][field] = replacement
                        self.assertTrue(invoke(self, "projection_errors", adjusted, changed))
        wrong = deepcopy(changes)
        wrong[0]["span"]["reading"] = "べつ"
        self.assertTrue(invoke(self, "adjusted_source", ABILITY, source, wrong, available)[1])

    def test_two_article_omission_lists_preserve_repeated_links_and_raw_visible_japanese(self):
        omissions = {
            REQUESTS_ARTICLE: ["honorifics-humble-and-polite-language.md#courteous-requests-who-will-do-the-action",
                              "only-and-unexpected-inclusion.md",
                              "koto-wake-and-formal-nouns.md#ほうがいい-recommend-doing-or-not-doing",
                              "necessity-advice-and-instructions.md",
                              "koto-wake-and-formal-nouns.md#ほか-exclusion-and-no-other-option"],
            ABILITY_ARTICLE: ["passive-and-affected-participants.md#shared-られる-passive-or-potential",
                             "adverbs-with-negative-endings.md#とてもない-there-is-no-way",
                             "koto-wake-and-formal-nouns.md", "koto-wake-and-formal-nouns.md",
                             "desire-actions-and-outcomes.md"],
        }
        for path, dropped in omissions.items():
            source = ("# Lesson\r\n読む\r\n[existing](japanese-verb-foundations.md)\r\n"
                      + "\r\n".join(f"[later]({url})" for url in dropped)
                      + "\r\n[source](https://example.com/first)\r\n")
            russian = "# Урок\n読む\n[основа](japanese-verb-foundations.md)\nДругие темы.\n[источник](https://example.com/first)\n"
            present = {"articles/japanese-verb-foundations.md"}
            self.assertEqual(invoke(self, "article_errors", path, source, russian, present), [])
            for wrong in (russian.replace("読む", "読んだ"),
                          russian.replace("# Урок", "## Урок"),
                          russian.replace("first)", "changed)")):
                self.assertTrue(invoke(self, "article_errors", path, source, wrong, present))
            self.assertTrue(invoke(self, "article_errors", path, source, russian,
                                   present | {"articles/" + dropped[0].split("#")[0]}))
            self.assertTrue(invoke(self, "article_errors", path,
                                   source.replace(f"[later]({dropped[0]})", "", 1), russian, present))

    def test_six_wrappers_reverse_to_exact_bytes_including_multiple_targets_per_owner(self):
        wrappers = {
            BENEFIT_OWNER: [("просьб и правил", "japanese-requests-permission-and-rules.md"),
                            ("способности и возможности", "ability-and-perception.md")],
            STATE_OWNER: [("Отрицательные просьбы", "japanese-requests-permission-and-rules.md")],
            EASE_OWNER: [("способности и восприятия", "ability-and-perception.md")],
            VERB_OWNER: [("Просьбы, разрешение и правила", "japanese-requests-permission-and-rules.md"),
                         ("Возможность, доступность и восприятие", "ability-and-perception.md")],
        }
        for path, pairs in wrappers.items():
            base = ("\n".join(f"См. «{label}»." for label, _ in pairs) + "\n").encode()
            final = base
            for label, target in pairs:
                final = final.replace(label.encode(), f"[{label}]({target})".encode())
            self.assertEqual(invoke(self, "owner_errors", path, b"", base, final), [])
            for wrong in (base, final.replace(b"\n", b"\r\n"),
                          final.replace(b".md)", b".md#invented)", 1),
                          final.replace("См.".encode(), "Читайте".encode(), 1)):
                self.assertTrue(invoke(self, "owner_errors", path, b"", base, wrong))

    def test_draft_w45_wrappers_are_allowed_but_unrelated_edits_are_rejected_in_both_phases(self):
        old = {
            BENEFIT_OWNER: "См. просьб и правил; способности и возможности.\n".encode(),
            STATE_OWNER: "Отрицательные просьбы.\n".encode(),
        }
        final = {
            BENEFIT_OWNER: ("См. [просьб и правил](japanese-requests-permission-and-rules.md); "
                            "[способности и возможности](ability-and-perception.md).\n").encode(),
            STATE_OWNER: "[Отрицательные просьбы](japanese-requests-permission-and-rules.md).\n".encode(),
        }
        for baseline in (None, "a" * 40):
            self.assertEqual(invoke(self, "post_w45_errors", old, final, baseline), [])
            for path in old:
                for wrong in (old[path], final[path] + b"unrelated\n",
                              final[path].replace(b"\n", b"\r\n")):
                    changed = {**final, path: wrong}
                    self.assertTrue(invoke(self, "post_w45_errors", old, changed, baseline))

    def test_w45_publication_comparison_does_not_hide_raw_newline_or_content_changes(self):
        accepted = {BENEFIT_OWNER: b"accepted\r\n", STATE_OWNER: b"unchanged\n"}
        for replacement in (accepted[BENEFIT_OWNER], b"accepted\n", b"revised\r\n"):
            prior = {**accepted, BENEFIT_OWNER: replacement}
            comparison = invoke(self, "w45_baseline_comparison", accepted, prior)
            self.assertEqual(set(comparison), {BENEFIT_OWNER, STATE_OWNER})
            self.assertEqual(comparison[BENEFIT_OWNER], {
                "acceptedRawSha256": sha256(b"accepted\r\n").hexdigest(),
                "baselineRawSha256": sha256(replacement).hexdigest(),
                "rawEqual": replacement == b"accepted\r\n",
            })
            self.assertTrue(comparison[STATE_OWNER]["rawEqual"])

    def test_empty_next_restoration_keeps_source_index_zero_and_all_other_bytes(self):
        group = "n5-adjective-foundations-forms"
        added = {"groupId": "n5-requests-rules-acceptability", "importance": 1,
                 "reason": "Примените окончания для допустимых условий."}
        source = {"introductionGroups": [{"id": group, "next": [{**added, "reason": "Apply endings"}]}]}
        base = {"exercises": [{"id": "old", "explanation": "Сохранить."}],
                "introductionGroups": [{"id": group, "next": []}]}
        final = deepcopy(base)
        final["introductionGroups"][0]["next"].append(added)
        self.assertEqual(invoke(self, "owner_errors", SET_OWNER, encoded(source), encoded(base), encoded(final)), [])
        for mutate in (lambda r: r["exercises"][0].update(explanation="Изменено."),
                       lambda r: r["introductionGroups"][0]["next"][0].update(importance=2),
                       lambda r: r["introductionGroups"][0]["next"].append(added)):
            changed = deepcopy(final)
            mutate(changed)
            self.assertTrue(invoke(self, "owner_errors", SET_OWNER, encoded(source), encoded(base), encoded(changed)))


class W47Adoption(unittest.TestCase):
    def test_missing_publication_baseline_returns_a_rejection_before_reading_draft_ledger_rows(self):
        revision = "a" * 40
        scope = json.loads((ROOT / CHECK["SCOPE"]).read_text(encoding="utf-8"))
        scope["publicationBaselineCommit"] = None
        replies = {
            ("rev-parse", "--verify", revision + "^{commit}"): (revision + "\n").encode(),
            ("ls-tree", "-r", "--name-only", "-z", revision):
                ("\0".join((*NEW, *OWNERS, CHECK["SCOPE"], CHECK["CHANGES"])) + "\0").encode(),
            ("show", f"{revision}:{CHECK['SCOPE']}"): encoded(scope),
        }

        def snapshot_input(*args):
            if args not in replies:
                self.fail(f"Snapshot accessed {args!r} after detecting the missing publication baseline")
            return replies[args]

        with patch.dict(CHECK["snapshot"].__globals__, {"git": snapshot_input}):
            result = invoke(self, "snapshot", revision, True)
        self.assertEqual(result["errors"], ["adoption requires an actual post-W45-merge publication baseline"])
        self.assertFalse(result["verifiedLedger"])
        self.assertFalse(result["publicationBaselineRecorded"])

    def test_scope_cannot_expand_to_cards_other_waves_or_historical_tools(self):
        allowed = [*NEW, *OWNERS, "docs/translation-batches/w47-cue-review.json", "tools/test_w47_closure.py"]
        forbidden = ["kanji/丹.md", "words/条件.md", "grammar/try-prepare-complete.json",
                     "docs/translation-batches/w45-closure-check.py", "tools/test_w45_closure.py"]
        self.assertEqual(invoke(self, "outside_scope", allowed + forbidden), sorted(forbidden))

    def test_ledger_preserves_all_five_owner_histories_and_appends_only_four_objects(self):
        source, russian = b"source\r\n", "текст\n".encode()
        fields = {"coverage": "complete", "reviewStatus": "accepted", "sourceCommit": SOURCE,
                  "sourceRawSha256": sha256(source).hexdigest(), "sourceSha256": sha256(b"source\n").hexdigest()}
        old = {"checkpoint": None, "records": [{"path": "words/本.md", "reviewStatus": "accepted"}] + [
            {**fields, "path": path, "sourceCommit": "old-source", "adaptations": ["old"],
             "reviewEvidence": ["old"], "omittedOptionalLinks": ["retained.md"]} for path in OWNERS]}
        new = deepcopy(old)
        for row in new["records"][1:]:
            row["adaptations"].append("W47 navigation")
            row["reviewEvidence"].append(ACCEPTED)
        for path in NEW:
            new["records"].append({**fields, "path": path, "adaptations": ["W47"],
                                   "reviewEvidence": [ACCEPTED], "omittedOptionalLinks": []})
        inputs = {}
        for row in new["records"][1:]:
            row.update(ruRawSha256=sha256(russian).hexdigest(), ruGitRawSha256=sha256(russian).hexdigest(),
                       ruSha256=sha256(russian).hexdigest())
            inputs[row["path"]] = (source, russian, list(row["omittedOptionalLinks"]))
        self.assertEqual(invoke(self, "ledger_errors", old, new, inputs), [])
        for mutate in (lambda r: r["records"].reverse(),
                       lambda r: r["records"][0].update(reviewStatus="pending"),
                       lambda r: r["records"][1].update(sourceCommit=SOURCE),
                       lambda r: r["records"][4].update(reviewEvidence=[ACCEPTED]),
                       lambda r: r["records"][-1].update(sourceRawSha256=sha256(b"source\n").hexdigest())):
            changed = deepcopy(new)
            mutate(changed)
            self.assertTrue(invoke(self, "ledger_errors", old, changed, inputs))

    def test_acceptance_binds_nine_paths_and_cannot_substitute_lf_for_raw_source(self):
        records = {p: {"sourceCommit": SOURCE, "sourceRawSha256": sha256(b"en\r\n").hexdigest(),
                       "sourceSha256": sha256(b"en\n").hexdigest(), "ruRawSha256": "raw",
                       "ruGitRawSha256": "raw", "ruSha256": "lf",
                       "baseReviewedRawSha256": "prior" if p in OWNERS else None,
                       "omittedOptionalLinks": []} for p in NEW + OWNERS}
        receipt = {"records": deepcopy(records)}
        self.assertEqual(invoke(self, "acceptance_errors", receipt, records), [])
        for mutate in (lambda r: r["records"].pop(BENEFIT_OWNER),
                       lambda r: r["records"][ABILITY_ARTICLE].update(sourceRawSha256=sha256(b"en\n").hexdigest()),
                       lambda r: r["records"][SET_OWNER].update(baseReviewedRawSha256="other")):
            changed = deepcopy(receipt)
            mutate(changed)
            self.assertTrue(invoke(self, "acceptance_errors", changed, records))

    def test_adoption_requires_independently_pinned_registry_proposal_and_current_learner_bytes(self):
        revision, tree = "a" * 40, "b" * 40
        report = "docs/translation-batches/w47-learner-review-001.md"
        registry_path = "docs/translation-batches/w47-reviewer-cues-001.json"
        proposal_path = "docs/translation-batches/w47-vocabulary-proposal-001.json"
        registry = {"reviewedRevision": revision, "sets": {REQUESTS: [
            {"exerciseIds": ["one"], "cueSha256": sha256("Определите.".encode()).hexdigest()}]}}
        registry_raw, proposal_raw = encoded(registry), b'{"reviewer":"independent","exercises":[]}\n'
        artifacts = {report: b"bounded review\n", registry_path: registry_raw, proposal_path: proposal_raw}
        receipt = {"status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE,
                   "cueReview": "docs/translation-batches/w47-cue-review.json", "reviewedRevision": revision,
                   "reviewedTree": tree, "reviewEvidence": [report], "controllerResolution": report,
                   "proposal": {"path": proposal_path, "rawBytes": len(proposal_raw),
                                "rawSha256": sha256(proposal_raw).hexdigest()}}
        cues = {"reviewer": "independent", "reviewedRevision": revision, "reviewEvidence": [report, registry_path],
                "derivedFrom": {"path": registry_path, "rawSha256": sha256(registry_raw).hexdigest()},
                "sets": deepcopy(registry["sets"])}
        russian = {p: b"reviewed\n" for p in NEW + OWNERS}
        reviewed = {"revision": revision, "tree": tree, "ancestor": True, "files": deepcopy(russian)}
        pin = {"revision": revision, "tree": tree, "proposalSha256": sha256(proposal_raw).hexdigest(),
               "cueRegistrySha256": sha256(registry_raw).hexdigest()}
        args = [receipt, cues, artifacts, reviewed, russian, pin]
        self.assertEqual(invoke(self, "provenance_errors", *args), [])
        for mutate in (lambda a: a.__setitem__(5, None), lambda a: a[3].update(ancestor=False),
                       lambda a: a[4].update({SET_OWNER: b"unreviewed reason\n"}),
                       lambda a: a[0].update(reviewEvidence=[]),
                       lambda a: a[2].clear()):
            changed = deepcopy(args)
            mutate(changed)
            self.assertTrue(invoke(self, "provenance_errors", *changed))
        substituted = deepcopy(args)
        raw = b'{"reviewer":"self","exercises":[]}\n'
        substituted[2][proposal_path] = raw
        substituted[0]["proposal"].update(rawBytes=len(raw), rawSha256=sha256(raw).hexdigest())
        self.assertTrue(invoke(self, "provenance_errors", *substituted))


if __name__ == "__main__":
    unittest.main()
