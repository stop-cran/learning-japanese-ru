"""W49 operation, immutable-source, restoration and adoption boundaries."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/translation-batches/w49-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}
PASSIVE = "grammar/passive-participants.json"
RESULTS = "grammar/transitivity-results.json"
RESULT_ARTICLE = "articles/actions-events-and-results.md"
PASSIVE_ARTICLE = "articles/passive-and-affected-participants.md"
NEW = (RESULT_ARTICLE, PASSIVE_ARTICLE, PASSIVE, RESULTS)
WRAPPERS = {
    "articles/ability-and-perception.md": [
        ("страдательного залога и затронутых участников", "passive-and-affected-participants.md")],
    "articles/ease-methods-and-descriptive-forms.md": [
        ("о действиях, событиях и результатах", "actions-events-and-results.md")],
    "articles/japanese-actions-states-and-time.md": [
        ("действий, событий и результатов", "actions-events-and-results.md")],
    "articles/japanese-nouns-and-basic-particles.md": [
        ("Страдательный залог и затронутые участники", "passive-and-affected-participants.md")],
    "articles/japanese-verb-foundations.md": [
        ("Страдательный залог и затронутые участники", "passive-and-affected-participants.md")],
    "articles/sentence-composition-and-text-grammar.md": [
        ("Страдательный залог и затронутые участники", "passive-and-affected-participants.md"),
        ("Действия, события и оставшееся состояние", "actions-events-and-results.md")],
    "articles/trying-preparing-and-finishing.md": [
        ("действий, событий и результатов", "actions-events-and-results.md"),
        ("действий, событий и результатов", "actions-events-and-results.md")],
}
NEXT = {
    "grammar/connected-text-grammar-intermediate.json": [
        ("connected-text-grammar-intermediate-voice-in-text", "passive-participants-roles", 1, 1),
        ("connected-text-grammar-intermediate-state-in-narration", "transitivity-results-context", 0, 1)],
    "grammar/productive-descriptions.json": [
        ("productive-descriptions-adverb-forms", "transitivity-results-quality", 1, 2)],
    "grammar/try-prepare-complete.json": [
        ("try-prepare-complete-preparation", "transitivity-results-context", 1, 2)],
}
OWNERS = (*WRAPPERS, *NEXT)
POST_W47 = (OWNERS[0], OWNERS[1], OWNERS[2], OWNERS[4])
ACCEPTED = "docs/translation-batches/w49-grammar-reviewed-source.json"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
SCOPE = "docs/translation-batches/w49-grammar-scope.json"
CHANGES = "docs/translation-batches/w49-span-changes.json"


def invoke(test, name, *args):
    test.assertIn(name, CHECK, f"W49 {name} behavior has not been implemented")
    return CHECK[name](*args)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def cue_rows(rows):
    source = {"exercises": [
        {"id": identity, "relationship": relation, "translation": en,
         "options": [{"label": label} for label in labels]}
        for identity, relation, en, ru, labels in rows]}
    russian = deepcopy(source)
    for exercise, row in zip(russian["exercises"], rows):
        exercise["translation"] = row[3]
    return source, russian


def next_fixture(path):
    if path == PASSIVE:
        prefix = "passive-participants-"
        names = ["formation", "roles", "frames", "shared-forms"]
        edges = [
            [("passive-participants-roles", 2), ("n5-verb-foundations-finite", 2)],
            [("passive-participants-frames", 2)], [("passive-participants-shared-forms", 2)],
            [("ability-perception-formation", 2)]]
    else:
        prefix = "transitivity-results-"
        names = ["roles", "quality", "frames", "context"]
        edges = [
            [("transitivity-results-quality", 2), ("transitivity-results-frames", 2)],
            [("n5-comparisons-change-change-formation", 2), ("n5-comparisons-change-change-meaning", 2)],
            [("transitivity-results-context", 2), ("n5-actions-time-aspect", 2)], []]
    return {"exercises": [], "introductionGroups": [
        {"id": prefix + name, "next": [
            {"groupId": target, "importance": importance, "reason": "Next"}
            for target, importance in targets]}
        for name, targets in zip(names, edges)]}


def available_groups():
    return {g["id"] for p in (PASSIVE, RESULTS) for g in next_fixture(p)["introductionGroups"]} | {
        "n5-verb-foundations-finite", "n5-verb-foundations-te", "ability-perception-formation",
        "n5-actions-time-aspect"}


class W49Cues(unittest.TestCase):
    def assert_mutations_rejected(self, path, rows, mutations):
        source, russian = cue_rows(rows)
        self.assertEqual(invoke(self, "cue_problems", path, source, russian), [])
        for index, old, new in mutations:
            changed = deepcopy(russian)
            self.assertIn(old, changed["exercises"][index]["translation"])
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(index=index, old=old, new=new):
                self.assertTrue(invoke(self, "cue_problems", path, source, changed))

    def test_passive_formation_preserves_polarity_frame_and_inconvenient_visit(self):
        self.assert_mutations_rejected(PASSIVE, [
            ("past", "formation",
             "From 呼ぶ（よぶ）, call out, form the ordinary plain affirmative past passive. "
             "Use the standard なかった ending for a negative; keep the printed frame. "
             "Add no aspect, extra clause or sentence-ending particle.",
             "Образуйте от 呼ぶ（よぶ）, звать, простую утвердительную форму прошедшего времени страдательного залога. "
             "Для отрицания используйте стандартное なかった; сохраните данную рамку. "
             "Не добавляйте аспект, другую часть предложения или конечную частицу.",
             ["呼ばれた", "呼ばれなかった"]),
            ("negative", "formation",
             "From 呼ぶ（よぶ）, call out, form the ordinary plain negative past passive. "
             "Use the standard なかった ending for a negative; keep the printed frame. "
             "Add no aspect, extra clause or sentence-ending particle.",
             "Образуйте от 呼ぶ（よぶ）, звать, простую отрицательную форму прошедшего времени страдательного залога. "
             "Для отрицания используйте стандартное なかった; сохраните данную рамку. "
             "Не добавляйте аспект, другую часть предложения или конечную частицу.",
             ["呼ばれなかった", "呼ばれた"]),
            ("visit", "formation",
             "From 来る（くる）, come, form the ordinary plain affirmative past passive. "
             "Use the printed frame to present an inconvenient visit; add no extra clause or ending.",
             "Образуйте от 来る（くる）, приходить, простую утвердительную форму прошедшего времени страдательного залога. "
             "Сохраните данную рамку и представьте визит как неудобство. Не добавляйте другую часть или окончание.",
             ["来られた", "来た"]),
        ], [(0, "Образуйте", "Выберите"), (0, "утвердительную", "отрицательную"),
            (1, "отрицательную", "утвердительную"), (0, "прошедшего", "непрошедшего"),
            (0, "なかった", "ない"), (0, "рамку", "описание"),
            (0, "Не добавляйте", "Добавляйте"), (2, "неудобство", "удобство")])

    def test_passive_interpretation_keeps_actor_target_local_codes_and_nonhonorific_boundary(self):
        frames_en = (
            "Classify the printed passive frame. Codes: 直接（ちょくせつ） = the topic itself receives the lexical action; "
            "別対象（べつたいしょう） = an affected person with a different explicitly retained を-object; "
            "出来事（できごと） = a person affected by an intransitive event with no ordinary direct object. "
            "These are local response codes, not a universal taxonomy of possessive passives. "
            "Kana labels are accepted. Lexical verb: 食べる（たべる）, eat.")
        frames_ru = (
            "Определите тип данной рамки страдательного залога. Метки: 直接（ちょくせつ） — тема сама получает действие; "
            "別対象（べつたいしょう） — затронутый человек при другом сохранённом объекте с を; "
            "出来事（できごと） — человек, затронутый непереходным событием без прямого объекта. "
            "Это локальные метки, не универсальная классификация посессивного пассива. "
            "Можно отвечать каной. Глагол: 食べる（たべる）, есть.")
        self.assert_mutations_rejected(PASSIVE, [
            ("actor", "roles",
             "Labels: 前者（ぜんしゃ） = first-mentioned participant; 後者（こうしゃ） = second-mentioned participant. "
             "Kana labels are accepted. Lexical verb: 褒める（ほめる）, praise. Which participant performs the lexical action?",
             "Определите, какой участник выполняет действие. Метки: 前者（ぜんしゃ） — первый названный участник; "
             "後者（こうしゃ） — второй названный участник. Можно отвечать каной. Глагол: 褒める（ほめる）, хвалить.",
             ["前者", "後者"]),
            ("target", "roles",
             "Labels: 前者（ぜんしゃ） = first-mentioned participant; 後者（こうしゃ） = second-mentioned participant. "
             "Kana labels are accepted. Lexical verb: 褒める（ほめる）, praise. Which participant is the direct target of that action?",
             "Определите, на какого участника непосредственно направлено действие. Метки: 前者（ぜんしゃ） — первый "
             "названный участник; 後者（こうしゃ） — второй названный участник. Можно отвечать каной. "
             "Глагол: 褒める（ほめる）, хвалить.", ["前者", "後者"]),
            ("frame", "frames", frames_en, frames_ru, ["直接", "別対象", "出来事"]),
            ("shared", "shared-forms",
             "On the ordinary nonhonorific reading in this context, classify the final verb. Labels: 受け身（うけみ） = "
             "passive event or affected experience; 可能（かのう） = ability or available action. "
             "Kana labels are accepted. Lexical verb: 来る（くる）, come.",
             "Определите значение последнего глагола в этом контексте без почтительного значения. Метки: "
             "受け身（うけみ） — страдательное событие или затронутость; 可能（かのう） — способность или доступное действие. "
             "Можно отвечать каной. Глагол: 来る（くる）, приходить.", ["受け身", "可能"]),
        ], [(0, "выполняет", "наблюдает"), (1, "непосредственно направлено", "сопутствует"),
            (2, "не универсальная", "универсальная"), (2, "локальные", "общие"),
            (3, "последнего", "первого"), (3, "без почтительного значения", "в почтительном значении"),
            (3, "（くる）", "")])

    def test_results_formation_retains_role_choice_change_direction_and_supplied_particles(self):
        common_en = (" Use the ordinary polite past ending and keep added grammatical endings in kana; "
                     "do not add an explanatory ending.")
        common_ru = (" Используйте вежливое окончание прошедшего времени, добавленные окончания пишите каной; "
                     "не добавляйте пояснительное окончание.")
        self.assert_mutations_rejected(RESULTS, [
            ("roles", "roles",
             "Report that the window opened. Choose the matching verb from this supplied pair: "
             "開ける（あける）, open something; 開く（あく）, something opens." + common_en +
             " Retain all displayed noun phrases and particles.",
             "Образуйте сообщение о том, что окно открылось. Выберите глагол из пары: 開ける（あける）, открывать что-либо; "
             "開く（あく）, открываться." + common_ru + " Сохраните данные существительные и частицы.",
             ["開きました", "開けました"]),
            ("make", "quality",
             "Say that you made the stated thing shorter. Build the quality/role-change predicate from 短い（みじかい）, short." +
             common_en + " Keep the given noun roles, rather than rewriting the sentence with a different predicate.",
             "Образуйте сообщение о том, что вы сделали названную вещь короче. Постройте сказуемое изменения качества от "
             "短い（みじかい）, короткий." + common_ru + " Сохраните роли существительных, не заменяйте сказуемое другим.",
             ["短くしました", "短くなりました"]),
            ("become", "quality",
             "Say that the stated thing became shorter. Build the quality/role-change predicate from 短い（みじかい）, short." +
             common_en + " Keep the given noun roles, rather than rewriting the sentence with a different predicate.",
             "Образуйте сообщение о том, что названная вещь стала короче. Постройте сказуемое изменения качества от "
             "短い（みじかい）, короткий." + common_ru + " Сохраните роли существительных, не заменяйте сказуемое другим.",
             ["短くなりました", "短くしました"]),
            ("iru", "frames",
             "Form an affirmative nonpast polite ている state report from 開く（あく）, the window opens. "
             "Keep the auxiliary ending in kana and do not add an explanation.",
             "Образуйте утвердительное вежливое сообщение о состоянии в непрошедшем времени с ている от 開く（あく）, "
             "окно открывается. Окончание вспомогательного глагола пишите каной; не добавляйте объяснение.",
             ["開いています", "開いてあります"]),
            ("aru", "frames",
             "Form the affirmative nonpast polite てある construction from 買う（かう）, buy to present the preparation as "
             "already in place. Preserve the supplied particle. Keep the auxiliary ending in kana.",
             "Образуйте утвердительную вежливую конструкцию непрошедшего времени с てある от 買う（かう）, покупать, "
             "чтобы представить уже готовую подготовку. Сохраните данную частицу; окончание пишите каной.",
             ["買ってあります", "買っておきます"]),
        ], [(0, "Образуйте", "Определите"), (0, "частицы", "сведения"),
            (0, "вежливое", "простое"), (1, "сделали", "увидели"), (2, "стала", "была"),
            (1, "роли", "названия"), (3, "непрошедшем", "прошедшем"),
            (4, "данную частицу", "слова"), (4, "каной", "кандзи")])

    def test_context_contrasts_cannot_be_flattened_to_a_generic_choice(self):
        suffix_en = (" Use this supplied pair: 開く（あく）, become open; 開ける（あける）, open the window. "
                     "Fill the blank with the particle and affirmative nonpast polite predicate; "
                     "keep the auxiliary ending in kana and add no explanatory clause.")
        suffix_ru = (" Используйте пару: 開く（あく）, открываться; 開ける（あける）, открывать окно. "
                     "Впишите частицу и утвердительное вежливое сказуемое непрошедшего времени; "
                     "окончание вспомогательного глагола пишите каной, не добавляйте пояснительную часть.")
        self.assert_mutations_rejected(RESULTS, [
            ("state", "context",
             "Report only that the thing is currently open, without using a construction that presents a purposeful "
             "arrangement. You do not know its cause; do not claim it was uncaused." + suffix_en,
             "Образуйте сообщение только о текущем открытом состоянии, без конструкции намеренной подготовки. "
             "Причина неизвестна; не утверждайте, что причины не было." + suffix_ru,
             ["が開いています", "が開けてあります"]),
            ("arranged", "context",
             "The action has already been done for ventilation, and the result is still in place. Present it grammatically "
             "as that already-arranged result, not merely as an observed condition." + suffix_en,
             "Образуйте сообщение о том, что действие уже выполнено для проветривания и результат сохраняется. "
             "Представьте подготовленный результат грамматически, а не просто наблюдаемое состояние." + suffix_ru,
             ["が開けてあります", "が開いています"]),
            ("future", "context",
             "The thing is not yet open. You are now announcing that you will open the window as an arrangement for "
             "ventilation. Do not report an action or result as already completed." + suffix_en,
             "Образуйте сообщение: окно ещё не открыто; вы объявляете, что откроете его для проветривания. "
             "Не представляйте действие или результат как уже завершённые." + suffix_ru,
             ["を開けておきます", "が開けてあります"]),
            ("transfer", "context",
             "Classify the referenced item's stage. Lexical bases: 並べる（ならべる）, arrange; 印刷する（いんさつする）, print. "
             "Labels: 配置済み（はいちずみ） = purposefully arranged result is in place; 今後の準備（こんごのじゅんび） = "
             "preparatory action still to be done. Use only a printed label or its given kana reading.",
             "Определите стадию указанного предмета. Глаголы: 並べる（ならべる）, расставлять; 印刷する（いんさつする）, печатать. "
             "Метки: 配置済み（はいちずみ） — подготовленный результат налицо; 今後の準備（こんごのじゅんび） — "
             "подготовка ещё предстоит. Ответьте только указанной меткой или её чтением каной.",
             ["配置済み", "今後の準備"]),
        ], [(0, "Причина неизвестна", "Причина известна"), (0, "не утверждайте", "утверждайте"),
            (1, "уже выполнено", "планируется"), (1, "сохраняется", "утрачен"),
            (2, "ещё не открыто", "открыто"), (2, "Не представляйте", "Представляйте"),
            (3, "указанного предмета", "всего рассказа"), (3, "Определите", "Образуйте")])

    def test_source_pairs_and_singletons_cannot_be_merged_or_split(self):
        en = "From 来る（くる）, come, form the ordinary plain affirmative past passive. Use the printed frame to present an inconvenient visit; add no extra clause or ending."
        ru = "Образуйте от 来る（くる）, приходить, простую утвердительную форму прошедшего времени страдательного залога. Сохраните рамку для неудобного визита; не добавляйте часть или окончание."
        source, russian = cue_rows([("a", "formation", en, ru, []), ("b", "formation", en, ru, [])])
        self.assertEqual(invoke(self, "cue_problems", PASSIVE, source, russian), [])
        russian["exercises"][1]["translation"] += " "
        self.assertTrue(invoke(self, "cue_problems", PASSIVE, source, russian))
        source["exercises"][1]["translation"] += " "
        russian["exercises"][1]["translation"] = ru
        self.assertTrue(invoke(self, "cue_problems", PASSIVE, source, russian))


class W49ProjectionAndNavigation(unittest.TestCase):
    def test_paired_availability_keeps_nine_edges_and_omits_only_two_exact_source_positions(self):
        for path, count in ((PASSIVE, 5), (RESULTS, 4)):
            source = next_fixture(path)
            adjusted, errors = invoke(self, "adjusted_source", path, source, [], available_groups())
            self.assertEqual(errors, [])
            self.assertEqual(source, next_fixture(path))
            self.assertEqual(sum(len(g["next"]) for g in adjusted["introductionGroups"]), count)
        source = next_fixture(RESULTS)
        for target in ("n5-comparisons-change-change-formation", "n5-comparisons-change-change-meaning"):
            self.assertTrue(invoke(self, "adjusted_source", RESULTS, source, [], available_groups() | {target})[1])
        source["introductionGroups"][1]["next"].reverse()
        self.assertTrue(invoke(self, "adjusted_source", RESULTS, source, [], available_groups())[1])
        self.assertTrue(invoke(self, "adjusted_source", PASSIVE, next_fixture(PASSIVE), [],
                               available_groups() - {"ability-perception-formation"})[1])

    def test_disclosure_pointers_cannot_authorize_hint_removal_or_an_extra_word_button(self):
        span = {"start": 18, "end": 20, "text": "もう", "reading": "もう", "headword": "もう", "gloss": "already"}
        candidate = {"exerciseId": "transfer-meeting-chairs", "op": "remove", "span": span,
                     "reason": "Intake pointer, not accepted", "finding": "candidate"}
        source = next_fixture(RESULTS)
        source["exercises"] = [{"id": candidate["exerciseId"], "vocabulary": {"spans": [span]}}]
        with patch.dict(CHECK["span_change_errors"].__globals__, {"SPAN_EXCEPTIONS": {}}):
            self.assertEqual(invoke(self, "span_change_errors", {PASSIVE: [], RESULTS: []}, True), [])
            self.assertTrue(invoke(self, "span_change_errors", {RESULTS: [candidate]}, False))
            self.assertTrue(invoke(self, "adjusted_source", RESULTS, source, [candidate], available_groups())[1])
        russian = deepcopy(source)
        russian["exercises"][0]["vocabulary"]["spans"][0]["word"] = "もう"
        self.assertTrue(invoke(self, "projection_errors", source, russian))

    def test_only_registered_hint_occurrence_may_change_and_its_source_span_must_match(self):
        span = {"start": 18, "end": 20, "text": "もう", "reading": "もう", "headword": "もう", "gloss": "already"}
        other = {"start": 15, "end": 17, "text": "椅子", "reading": "いす", "headword": "椅子", "gloss": "chairs"}
        change = {"exerciseId": "transfer-meeting-chairs", "op": "remove", "span": span,
                  "finding": "test-only decision", "reason": "Test a registered occurrence"}
        source = next_fixture(RESULTS)
        source["exercises"] = [{"id": change["exerciseId"], "vocabulary": {"spans": [other, span]}}]
        allowed = {RESULTS: (("transfer-meeting-chairs", "remove", 18, 20, "もう"),)}
        self.assertIn("span_change_errors", CHECK)
        with patch.dict(CHECK["span_change_errors"].__globals__, {"SPAN_EXCEPTIONS": allowed}):
            self.assertEqual(invoke(self, "span_change_errors", {RESULTS: [change]}, True), [])
            for changes in ([], [change, change], [{**change, "exerciseId": "transfer-meeting-spares"}],
                            [{**change, "span": other}], [{**change, "span": {**span, "start": 17}}]):
                self.assertTrue(invoke(self, "span_change_errors", {RESULTS: changes}, True))
            adjusted, errors = invoke(self, "adjusted_source", RESULTS, source, [change], available_groups())
            self.assertEqual(errors, [])
            self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"], [other])
            wrong = {**change, "span": {**span, "reading": "も"}}
            self.assertTrue(invoke(self, "adjusted_source", RESULTS, source, [wrong], available_groups())[1])

    def test_four_meeting_stage_omissions_leave_every_other_hint_and_answer_protected(self):
        stages = [
            {"start": 18, "end": 20, "text": "もう", "reading": "もう", "headword": "もう", "gloss": "already"},
            {"start": 34, "end": 36, "text": "まだ", "reading": "まだ", "headword": "まだ", "gloss": "not yet"},
        ]
        retained = {"start": 39, "end": 41, "text": "今夜", "reading": "こんや", "headword": "今夜", "gloss": "tonight"}
        source, changes = next_fixture(RESULTS), []
        for identity in ("transfer-meeting-chairs", "transfer-meeting-spares"):
            source["exercises"].append({
                "id": identity,
                "prompt": "明日の会議の準備をしています。椅子はもう並べてあります。予備の資料はまだです。今夜、印刷しておきます。\n____",
                "answer": "stage", "acceptedAnswers": ["配置済み", "はいちずみ"],
                "options": [{"id": "stage", "label": "配置済み", "rationale": "Result"}],
                "vocabulary": {"spans": deepcopy([*stages, retained])},
            })
            changes.extend({"exerciseId": identity, "op": "remove", "span": deepcopy(span),
                            "finding": "F1", "reason": "The stage hint discloses the interpretation."}
                           for span in stages)
        self.assertEqual(invoke(self, "span_change_errors", {RESULTS: changes}, True), [])
        adjusted, errors = invoke(self, "adjusted_source", RESULTS, source, changes, available_groups())
        self.assertEqual(errors, [])
        self.assertEqual([e["vocabulary"]["spans"] for e in adjusted["exercises"]],
                         [[retained], [retained]])
        self.assertEqual([len(e["vocabulary"]["spans"]) for e in source["exercises"]], [3, 3])
        for changed in ([], changes[:-1], changes + [changes[0]],
                        changes + [{**changes[0], "span": retained}]):
            with self.subTest(changes=changed):
                self.assertTrue(invoke(self, "span_change_errors", {RESULTS: changed}, True))
        wrong_offset = deepcopy(changes)
        wrong_offset[0]["span"]["start"] = 17
        self.assertTrue(invoke(self, "span_change_errors", {RESULTS: wrong_offset}, True))
        for mutate in (lambda e: e["vocabulary"]["spans"].clear(),
                       lambda e: e["vocabulary"]["spans"][0].update(start=38),
                       lambda e: e["vocabulary"]["spans"][0].update(word="今夜"),
                       lambda e: e.update(prompt=e["prompt"] + "。"),
                       lambda e: e["acceptedAnswers"].append("追加")):
            changed = deepcopy(adjusted)
            mutate(changed["exercises"][0])
            self.assertTrue(invoke(self, "projection_errors", adjusted, changed))

    def test_projection_preserves_additional_correct_branch_and_every_accepted_string(self):
        source = {"exercises": [{"id": "arranged", "prompt": "窓____。", "translation": "Form the result",
                  "acceptedAnswers": ["が開けてあります", "があけてあります", "を開けてあります", "をあけてあります",
                                      "は開けてあります", "はあけてあります"],
                  "options": [{"id": "arranged", "label": "が開けてあります", "rationale": "Result"}],
                  "additionalCorrectOptions": [{"id": "arranged-wo", "label": "を開けてあります", "rationale": "Also correct"}]}]}
        russian = deepcopy(source)
        russian["exercises"][0]["translation"] = "Образуйте сообщение о результате."
        russian["exercises"][0]["options"][0]["rationale"] = "Результат."
        russian["exercises"][0]["additionalCorrectOptions"][0]["rationale"] = "Также верно."
        self.assertEqual(invoke(self, "projection_errors", source, russian), [])
        for mutate in (lambda e: e["acceptedAnswers"].pop(),
                       lambda e: e["additionalCorrectOptions"].clear(),
                       lambda e: e["additionalCorrectOptions"][0].update(label="を開けています"),
                       lambda e: e.update(prompt="窓は____。")):
            changed = deepcopy(russian)
            mutate(changed["exercises"][0])
            self.assertTrue(invoke(self, "projection_errors", source, changed))

    def test_six_article_omissions_and_three_anchor_rebindings_preserve_all_other_links(self):
        cases = [
            (RESULT_ARTICLE,
             ["compound-verb-endings.md#5-finished-上がる-against-上げる", "wants-plans-and-invitations.md",
              "comparisons-change-and-degree.md", "verb-extensions-direction-and-aspect.md#4-doing-it-beforehand-and-leaving-it-that-way",
              "koto-wake-and-formal-nouns.md#まま-a-state-remains-unchanged"],
             [("ease-methods-and-descriptive-forms.md#3-く-and-に-describe-an-action", "ease-methods-and-descriptive-forms.md"),
              ("trying-preparing-and-finishing.md", "trying-preparing-and-finishing.md")]),
            (PASSIVE_ARTICLE, ["making-letting-and-being-made-to-act.md"],
             [("japanese-nouns-and-basic-particles.md#が-and-を-who-or-what-has-which-role", "japanese-nouns-and-basic-particles.md"),
              ("ability-and-perception.md#form-an-ordinary-potential-verb", "ability-and-perception.md"),
              ("actions-events-and-results.md", "actions-events-and-results.md")]),
        ]
        for path, dropped, kept in cases:
            source = ("# Lesson\r\n読む\r\n" + "\r\n".join(f"[later]({url})" for url in dropped) + "\r\n" +
                      "\r\n".join(f"[existing]({a})" for a, _ in kept) + "\r\n[source](https://example.com/source)\r\n")
            russian = ("# Урок\n読む\nДругие темы.\n" + "\n".join(f"[статья]({b})" for _, b in kept) +
                       "\n[источник](https://example.com/source)\n")
            present = {"articles/" + b for _, b in kept}
            self.assertEqual(invoke(self, "article_errors", path, source, russian, present), [])
            for wrong in (russian.replace("読む", "読んだ"), russian.replace("# Урок", "## Урок"),
                          russian.replace("https://example.com/source", "https://example.com/other"),
                          russian.replace(kept[0][1] + ")", kept[0][0] + ")"),
                          russian.replace("[статья](" + kept[-1][1] + ")", "статья")):
                self.assertTrue(invoke(self, "article_errors", path, source, wrong, present))
            self.assertTrue(invoke(self, "article_errors", path, source, russian,
                                   present | {"articles/" + dropped[0].split("#")[0]}))

    def test_nine_wrappers_reverse_to_exact_prior_bytes_not_merely_equal_markdown(self):
        for path, pairs in WRAPPERS.items():
            base = ("\n".join(f"См. «{label}»." for label, _ in pairs) + "\n").encode()
            final = ("\n".join(f"См. «[{label}]({target})»." for label, target in pairs) + "\n").encode()
            self.assertEqual(invoke(self, "owner_errors", path, b"", base, final), [])
            for wrong in (base, final.replace(b"\n", b"\r\n"),
                          final.replace(b".md)", b".md#invented)", 1),
                          final.replace("См.".encode(), "Читайте".encode(), 1)):
                self.assertTrue(invoke(self, "owner_errors", path, b"", base, wrong))

    def test_four_next_insertions_keep_their_original_positions_and_all_prior_bytes(self):
        for path, entries in NEXT.items():
            source, base, final = {"introductionGroups": []}, {"exercises": [{"id": "old", "explanation": "Сохранить."}],
                                                                  "introductionGroups": []}, {"introductionGroups": []}
            for owner, target, index, importance in entries:
                keep = {"groupId": owner + "-next", "importance": 2, "reason": "Сохранённая причина."}
                added = {"groupId": target, "importance": importance, "reason": "Повторите нужную тему."}
                targets = [keep.copy()]
                targets.insert(index, {**added, "reason": "Revisit"})
                source["introductionGroups"].append({"id": owner, "next": targets})
                base["introductionGroups"].append({"id": owner, "next": [keep]})
            final = deepcopy(base)
            for group, (_, target, index, importance) in zip(final["introductionGroups"], entries):
                group["next"].insert(index, {"groupId": target, "importance": importance, "reason": "Повторите нужную тему."})
            self.assertEqual(invoke(self, "owner_errors", path, encoded(source), encoded(base), encoded(final)), [])
            for mutate in (lambda d: d["exercises"][0].update(explanation="Изменено."),
                           lambda d: d["introductionGroups"][0]["next"].reverse(),
                           lambda d: d["introductionGroups"][0]["next"].append(d["introductionGroups"][0]["next"][0])):
                wrong = deepcopy(final)
                mutate(wrong)
                self.assertTrue(invoke(self, "owner_errors", path, encoded(source), encoded(base), encoded(wrong)))
            self.assertTrue(invoke(self, "owner_errors", path, encoded(source), encoded(base),
                                   encoded(final).replace(b"\n", b"\r\n")))

    def test_post_w47_comparison_detects_raw_newline_changes_even_with_identical_normalized_text(self):
        accepted = {path: b"accepted\r\n" for path in POST_W47}
        prior = {**accepted, POST_W47[0]: b"accepted\n"}
        comparison = invoke(self, "w47_baseline_comparison", accepted, prior)
        self.assertFalse(comparison[POST_W47[0]]["rawEqual"])
        self.assertEqual(comparison[POST_W47[0]]["acceptedRawSha256"], sha256(b"accepted\r\n").hexdigest())
        self.assertEqual(comparison[POST_W47[0]]["baselineRawSha256"], sha256(b"accepted\n").hexdigest())
        self.assertTrue(all(comparison[path]["rawEqual"] for path in POST_W47[1:]))


class W49Adoption(unittest.TestCase):
    def test_changed_published_w47_owners_need_the_same_reviewers_independently_pinned_replay(self):
        path, report = POST_W47[0], "docs/translation-batches/w49-owner-replay-recheck.md"
        comparison = {p: {"rawEqual": True, "baselineRawSha256": sha256(b"same").hexdigest()} for p in POST_W47}
        self.assertEqual(invoke(self, "predecessor_review_errors", comparison, {}, None, {}, None), [])
        comparison[path] = {"rawEqual": False, "baselineRawSha256": sha256(b"published").hexdigest()}
        self.assertTrue(invoke(self, "predecessor_review_errors", comparison, {}, None, {}, None))
        raw = b"Same reviewer checked only the replayed owner delta.\n"
        replay = {"reviewer": "same-reviewer", "reviewedRevision": "a" * 40,
                  "ownerRawSha256": {path: sha256(b"published").hexdigest()},
                  "reviewEvidence": report, "reviewEvidenceRawSha256": sha256(raw).hexdigest()}
        receipt = {"postW47OwnerReplay": deepcopy(replay)}
        cues = {"reviewer": "same-reviewer"}
        pin = {"reviewer": "same-reviewer", "revision": "a" * 40, "postW47OwnerReplay": deepcopy(replay)}
        args = [comparison, receipt, cues, {report: raw}, pin]
        self.assertEqual(invoke(self, "predecessor_review_errors", *args), [])
        for mutate in (lambda a: a[1]["postW47OwnerReplay"].update(reviewer="other-reviewer"),
                       lambda a: a[4].pop("postW47OwnerReplay"), lambda a: a[3].clear(),
                       lambda a: a[0][path].update(baselineRawSha256=sha256(b"newer").hexdigest()),
                       lambda a: a[1]["postW47OwnerReplay"]["ownerRawSha256"].clear()):
            changed = deepcopy(args)
            mutate(changed)
            self.assertTrue(invoke(self, "predecessor_review_errors", *changed))

    def test_adoption_stops_before_draft_ledger_access_when_publication_baseline_is_missing(self):
        revision = "a" * 40
        replies = {
            ("rev-parse", "--verify", revision + "^{commit}"): (revision + "\n").encode(),
            ("ls-tree", "-r", "--name-only", "-z", revision):
                ("\0".join((*NEW, *OWNERS, SCOPE, CHANGES)) + "\0").encode(),
            ("show", f"{revision}:{SCOPE}"): encoded({"publicationBaselineCommit": None}),
        }
        self.assertIn("snapshot", CHECK)

        def snapshot_input(*args):
            if args not in replies:
                self.fail(f"Draft ledger/object read after missing publication baseline: {args!r}")
            return replies[args]

        with patch.dict(CHECK["snapshot"].__globals__, {"git": snapshot_input}):
            result = invoke(self, "snapshot", revision, True)
        self.assertEqual(result["errors"], ["adoption requires an actual post-W47-merge publication baseline"])
        self.assertFalse(result["verifiedLedger"])

    def test_scope_rejects_card_paths_other_wave_runtime_and_historical_checkers(self):
        forbidden = ["kanji/丹.md", "words/条件.md", "grammar/ability-perception.json",
                     "docs/translation-batches/w45-closure-check.py", "tools/test_w47_closure.py"]
        allowed = [*NEW, *OWNERS, SCOPE, CHANGES, "tools/test_w49_closure.py"]
        self.assertEqual(invoke(self, "outside_scope", allowed + forbidden), sorted(forbidden))

    def test_ledger_preserves_ten_owner_histories_and_appends_only_four_new_objects(self):
        source, russian = b"source\r\n", "текст\n".encode()
        fields = {"coverage": "complete", "reviewStatus": "accepted", "sourceCommit": SOURCE,
                  "sourceRawSha256": sha256(source).hexdigest(), "sourceSha256": sha256(b"source\n").hexdigest()}
        old = {"checkpoint": None, "records": [{"path": "words/本.md", "reviewStatus": "accepted"}] + [
            {**fields, "path": path, "sourceCommit": "old-source", "adaptations": ["old"],
             "reviewEvidence": ["old"], "omittedOptionalLinks": ["retained.md"]} for path in OWNERS]}
        new = deepcopy(old)
        for row in new["records"][1:]:
            row["adaptations"].append("W49 navigation")
            row["reviewEvidence"].append(ACCEPTED)
        for path in NEW:
            new["records"].append({**fields, "path": path, "adaptations": ["W49"],
                                   "reviewEvidence": [ACCEPTED], "omittedOptionalLinks": []})
        inputs = {}
        for row in new["records"][1:]:
            row.update(ruRawSha256=sha256(russian).hexdigest(), ruGitRawSha256=sha256(russian).hexdigest(),
                       ruSha256=sha256(russian).hexdigest())
            inputs[row["path"]] = (source, russian, list(row["omittedOptionalLinks"]))
        self.assertEqual(invoke(self, "ledger_errors", old, new, inputs), [])
        for mutate in (lambda d: d["records"].reverse(), lambda d: d["records"][0].update(reviewStatus="pending"),
                       lambda d: d["records"][1].update(sourceCommit=SOURCE),
                       lambda d: d["records"][4].update(reviewEvidence=[ACCEPTED]),
                       lambda d: d["records"][-1].update(sourceRawSha256=sha256(b"source\n").hexdigest())):
            changed = deepcopy(new)
            mutate(changed)
            self.assertTrue(invoke(self, "ledger_errors", old, changed, inputs))

    def test_acceptance_binds_fourteen_paths_and_keeps_crlf_source_raw_hash_separate(self):
        records = {p: {"sourceCommit": SOURCE, "sourceRawSha256": sha256(b"en\r\n").hexdigest(),
                       "sourceSha256": sha256(b"en\n").hexdigest(), "ruRawSha256": "raw",
                       "ruGitRawSha256": "raw", "ruSha256": "lf",
                       "baseReviewedRawSha256": "prior" if p in OWNERS else None,
                       "omittedOptionalLinks": []} for p in NEW + OWNERS}
        receipt = {"records": deepcopy(records)}
        self.assertEqual(invoke(self, "acceptance_errors", receipt, records), [])
        for mutate in (lambda d: d["records"].pop(OWNERS[0]),
                       lambda d: d["records"][RESULT_ARTICLE].update(sourceRawSha256=sha256(b"en\n").hexdigest()),
                       lambda d: d["records"][OWNERS[-1]].update(baseReviewedRawSha256="other")):
            changed = deepcopy(receipt)
            mutate(changed)
            self.assertTrue(invoke(self, "acceptance_errors", changed, records))

    def test_adoption_requires_independently_pinned_proposal_registry_and_all_current_learner_bytes(self):
        revision, tree = "a" * 40, "b" * 40
        report = "docs/translation-batches/w49-learner-review-001.md"
        registry_path = "docs/translation-batches/w49-reviewer-cues-001.json"
        proposal_path = "docs/translation-batches/w49-vocabulary-proposal-001.json"
        registry = {"reviewer": "independent", "reviewedRevision": revision, "reviewedTree": tree, "sets": {PASSIVE: [
            {"exerciseIds": ["one"], "cueSha256": sha256("Определите.".encode()).hexdigest()}]}}
        registry_raw, proposal_raw = encoded(registry), b'{"reviewer":"independent","exercises":[]}\n'
        artifacts = {report: b"bounded review\n", registry_path: registry_raw, proposal_path: proposal_raw}
        receipt = {"status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE,
                   "cueReview": "docs/translation-batches/w49-cue-review.json", "reviewedRevision": revision,
                   "reviewedTree": tree, "reviewEvidence": [report], "controllerResolution": report,
                   "proposal": {"path": proposal_path, "rawBytes": len(proposal_raw),
                                "rawSha256": sha256(proposal_raw).hexdigest()}}
        cues = {"reviewer": "independent", "reviewedRevision": revision, "reviewedTree": tree,
                "reviewEvidence": [report, registry_path],
                "derivedFrom": {"path": registry_path, "rawSha256": sha256(registry_raw).hexdigest()},
                "sets": deepcopy(registry["sets"])}
        russian = {p: b"reviewed\n" for p in NEW + OWNERS}
        reviewed = {"revision": revision, "tree": tree, "ancestor": True, "files": deepcopy(russian)}
        pin = {"reviewer": "independent", "revision": revision, "tree": tree,
               "proposalSha256": sha256(proposal_raw).hexdigest(),
               "cueRegistrySha256": sha256(registry_raw).hexdigest()}
        args = [receipt, cues, artifacts, reviewed, russian, pin]
        self.assertEqual(invoke(self, "provenance_errors", *args), [])
        for field, value in (("reviewer", "other-reviewer"), ("reviewer", None),
                             ("reviewedTree", "c" * 40), ("reviewedTree", None)):
            changed = deepcopy(args)
            if value is None:
                changed[1].pop(field)
            else:
                changed[1][field] = value
            with self.subTest(field=field, value=value):
                self.assertTrue(invoke(self, "provenance_errors", *changed))
        for mutate in (lambda a: a.__setitem__(5, None), lambda a: a[3].update(ancestor=False),
                       lambda a: a[4].update({OWNERS[-1]: b"unreviewed reason\n"}),
                       lambda a: a[0].update(reviewEvidence=[]), lambda a: a[2].clear()):
            changed = deepcopy(args)
            mutate(changed)
            self.assertTrue(invoke(self, "provenance_errors", *changed))
        changed = deepcopy(args)
        raw = b'{"reviewer":"self","exercises":[]}\n'
        changed[2][proposal_path] = raw
        changed[0]["proposal"].update(rawBytes=len(raw), rawSha256=sha256(raw).hexdigest())
        self.assertTrue(invoke(self, "provenance_errors", *changed))


if __name__ == "__main__":
    unittest.main()
