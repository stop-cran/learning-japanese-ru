"""W51 operation, spelling, exact navigation and independent-adoption boundaries."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/translation-batches/w51-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}
HONORIFIC = "grammar/honorific-humble.json"
PLANS = "grammar/plans-goals.json"
HONORIFIC_ARTICLE = "articles/honorifics-humble-and-polite-language.md"
PLANS_ARTICLE = "articles/volition-plans-and-goals.md"
NEW = (HONORIFIC_ARTICLE, PLANS_ARTICLE, HONORIFIC, PLANS)
WRAPPERS = {
    "articles/benefactive-actions.md": [
        ("уважительной и скромной речи", "honorifics-humble-and-polite-language.md")],
    "articles/japanese-requests-permission-and-rules.md": [
        ("уважительной и скромной речи", "honorifics-humble-and-polite-language.md")],
    "articles/sentence-composition-and-text-grammar.md": [
        ("Намерение, планы и цели", "volition-plans-and-goals.md"),
        ("Намерение, планы и цели", "volition-plans-and-goals.md")],
}
OWNERS = tuple(WRAPPERS)
POST_W49 = (OWNERS[-1],)
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
SCOPE = "docs/translation-batches/w51-grammar-scope.json"
CHANGES = "docs/translation-batches/w51-span-changes.json"
ACCEPTED = "docs/translation-batches/w51-grammar-reviewed-source.json"
SPELLING_EN = (" Keep auxiliary なる/する in kana; 御 may replace the prefix. "
               "Use only the requested simple polite tense, without an extra modal or honorific verb.")
SPELLING_RU = (" Вспомогательные なる/する пишите каной; приставку можно записать как 御. "
               "Используйте только заданную простую вежливую форму времени, без дополнительных "
               "модальных или почтительных глаголов.")


def invoke(test, name, *args):
    test.assertIn(name, CHECK, f"W51 {name} behavior has not been implemented")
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
    if path == HONORIFIC:
        prefix = "honorific-humble-"
        rows = [
            ("register-roles", ["n5-giving-receiving-past-formation", "benefactive-requests-roles",
                                "honorific-humble-respect-forms"]),
            ("respect-forms", ["honorific-humble-special-respect", "honorific-humble-humble-forms"]),
            ("special-respect", []),
            ("humble-forms", ["honorific-humble-formal-doing"]),
            ("formal-doing", ["honorific-humble-formal-state"]),
            ("formal-state", ["honorific-humble-courteous-requests"]),
            ("courteous-requests", ["n5-requests-rules-messages", "benefactive-requests-requests",
                                   "honorific-humble-service-viewpoint"]),
            ("service-viewpoint", ["honorific-humble-register-roles"]),
        ]
    else:
        prefix = "plans-goals-"
        rows = [
            ("plain-volition", ["plans-goals-volitional-thought", "n5-wants-plans-polite-forms"]),
            ("volitional-thought", ["plans-goals-arrangements", "judgment-expectation-quoted-thought"]),
            ("arrangements", ["n5-existing-intentions", "n4-existing-you-goals",
                              "n4-existing-ability-habit-change", "n4-existing-maintained-practice",
                              "n4-existing-routine-perspectives", "desire-comparisons-wish-kind",
                              "desire-comparisons-thing-outcome"]),
        ]
    return {"exercises": [], "introductionGroups": [
        {"id": prefix + name, "next": [
            {"groupId": target, "importance": 2, "reason": "Next"} for target in targets]}
        for name, targets in rows]}


def available_groups():
    return {g["id"] for p in (HONORIFIC, PLANS) for g in next_fixture(p)["introductionGroups"]} | {
        "benefactive-requests-roles", "benefactive-requests-requests", "n5-requests-rules-messages",
        "n5-verb-foundations-te", "ability-perception-polarity"}


class W51Cues(unittest.TestCase):
    def assert_mutations_rejected(self, path, rows, mutations):
        source, russian = cue_rows(rows)
        self.assertEqual(invoke(self, "cue_problems", path, source, russian), [])
        for index, old, new in mutations:
            changed = deepcopy(russian)
            self.assertIn(old, changed["exercises"][index]["translation"])
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(index=index, old=old, new=new):
                self.assertTrue(invoke(self, "cue_problems", path, source, changed))

    def test_mechanism_is_not_the_masu_ending_and_labels_keep_actor_target_listener(self):
        self.assert_mutations_rejected(HONORIFIC, [
            ("mechanism", "register-roles",
             "Classify the predicate's mechanism, not merely its accompanying ます ending. "
             "Labels: 尊敬語（そんけいご） raises the actor; 謙譲語I（けんじょうごいち） presents an action humbly "
             "in relation to its respected target; 丁寧語（ていねいご） is listener-directed politeness without "
             "that predicate raising an actor or action target. Use one displayed label or its reading. "
             "These mechanisms can coexist in a longer sentence.",
             "Определите механизм сказуемого, а не только сопровождающее его окончание ます. "
             "Метки: 尊敬語（そんけいご） возвышает исполнителя; 謙譲語I（けんじょうごいち） скромно представляет "
             "действие по отношению к уважаемому адресату; 丁寧語（ていねいご） выражает вежливость к слушателю, "
             "не возвышая исполнителя или адресата действия. Используйте метку или её чтение. "
             "Эти механизмы могут сочетаться в более длинном предложении.",
             ["尊敬語", "謙譲語I", "丁寧語"]),
        ], [(0, "Определите", "Образуйте"), (0, "не только", "только"),
            (0, "исполнителя", "персонажа"), (0, "адресату", "предмету"),
            (0, "адресата", "предмет"), (0, "слушателю", "учителю"),
            (0, "могут сочетаться", "не сочетаются")])

    def test_productive_forms_preserve_simple_tense_auxiliary_kana_and_prefix_variants(self):
        self.assert_mutations_rejected(HONORIFIC, [
            ("respect", "respect-forms",
             "Base: 読む（よむ）, read. Build the conventional productive お/ご...になる respectful expression. "
             "Report the completed reading in simple polite past." + SPELLING_EN,
             "Образуйте от 読む（よむ）, читать, обычное продуктивное почтительное выражение お/ご...になる. "
             "Сообщите о завершённом чтении в простой вежливой форме прошедшего времени." + SPELLING_RU,
             ["お読みになりました", "お読みしました"]),
            ("humble", "humble-forms",
             "Base: 持つ（もつ）, carry. Build the conventional target-respecting お/ご...する expression. "
             "You are a porter offering to carry the guest's luggage; use simple polite nonpast." + SPELLING_EN,
             "Образуйте от 持つ（もつ）, нести, скромное выражение お/ご...する с уважением к адресату действия. "
             "Вы носильщик и предлагаете нести багаж гостя; используйте простую вежливую форму непрошедшего времени."
             + SPELLING_RU, ["お持ちします", "お持ちになります"]),
        ], [(0, "прошедшего времени", "непрошедшего времени"),
            (1, "непрошедшего", "прошедшего"), (0, "пишите каной", "пишите кандзи"),
            (0, "без дополнительных", "с дополнительными"), (0, "как 御", "как お"),
            (1, "скромное", "почтительное")])

    def test_special_respect_and_formal_state_keep_polarity_and_existence_copula_distinction(self):
        self.assert_mutations_rejected(HONORIFIC, [
            ("negative", "special-respect",
             "Base: 行かない（いかない）, will not go. For this drill, choose between なさる and いらっしゃる, "
             "then conjugate it in the ます family for negative nonpast. Enter only the converted predicate, "
             "without an extra modal or explanatory ending.",
             "Образуйте от 行かない（いかない）, не пойдёт, нужную форму: выберите между なさる и いらっしゃる, "
             "затем используйте семейство ます, отрицательную форму непрошедшего времени. "
             "Введите только преобразованное сказуемое, без дополнительного модального или пояснительного окончания.",
             ["いらっしゃいません", "なさいません"]),
            ("exists", "formal-state",
             "Base: ない, not exist / not be available. A shop has no blue bag available. "
             "Convert the negative existence base to formal polite nonpast. Enter only the converted predicate, "
             "without a modal or explanatory expansion.",
             "Образуйте от ない, не существовать или отсутствовать, формально-вежливую отрицательную форму "
             "непрошедшего времени: в магазине нет синей сумки. Введите только преобразованное сказуемое, "
             "без модального или пояснительного расширения.", ["ございません", "でございます"]),
            ("copula", "formal-state",
             "Base: だった, was. State yesterday's meeting time. Convert the nominal copula to formal polite "
             "affirmative past. Enter only the converted predicate, without a modal or explanatory expansion.",
             "Образуйте от だった, было, формально-вежливую утвердительную форму прошедшего времени "
             "именной связки: сообщите время вчерашней встречи. Введите только преобразованное сказуемое, "
             "без модального или пояснительного расширения.", ["でございました", "ございました"]),
        ], [(0, "отрицательную", "утвердительную"), (0, "непрошедшего", "прошедшего"),
            (0, "выберите", "повторите"), (1, "отрицательную", "утвердительную"),
            (2, "связки", "глагола"), (2, "прошедшего", "непрошедшего")])

    def test_bare_and_combined_itasu_are_different_operations_not_spelling_variants(self):
        self.assert_mutations_rejected(HONORIFIC, [
            ("bare", "formal-doing",
             "Base: 案内する（あんないする）, guide. Replace する with its formal counterpart いたす, "
             "without adding an お/ご prefix. Retain the speaker's offer in simple polite nonpast. "
             "Enter the complete converted predicate, without another modal or honorific verb.",
             "Образуйте от 案内する（あんないする）, проводить, формальное сказуемое: замените する на いたす, "
             "не добавляйте приставку お/ご. Сохраните предложение говорящего в простой вежливой форме "
             "непрошедшего времени. Введите полное преобразованное сказуемое, без другого модального "
             "или почтительного глагола.", ["案内いたします", "御案内いたします"]),
            ("combined", "formal-doing",
             "Base: 待つ（まつ）, wait. Build the conventional お/ご action pattern with いたす as its endpoint. "
             "A staff member promises to wait for the guest; use simple polite nonpast. "
             "御 and 致 spellings are also accepted; do not add another modal or honorific verb.",
             "Образуйте от 待つ（まつ）, ждать, обычную конструкцию действия с приставкой お/ご и окончанием いたす. "
             "Сотрудник обещает подождать гостя; используйте простую вежливую форму непрошедшего времени. "
             "Написания 御 и 致 также допустимы; не добавляйте другой модальный или почтительный глагол.",
             ["お待ちいたします", "待ちいたします"]),
        ], [(0, "не добавляйте", "добавляйте"), (0, "непрошедшего", "прошедшего"),
            (1, "допустимы", "запрещены"), (1, "не добавляйте", "добавляйте")])

    def test_compact_requests_and_negative_potential_receiving_questions_keep_their_boundaries(self):
        self.assert_mutations_rejected(HONORIFIC, [
            ("compact", "courteous-requests",
             "Base: 待つ（まつ）, wait. Convert the dictionary verb to the compact respectful request with a prefix, "
             "verb stem and ください. Enter the whole phrase; 御 and 下さい spellings are accepted. "
             "Do not turn it into a question or add another honorific verb.",
             "Образуйте от словарного глагола 待つ（まつ）, ждать, компактную почтительную просьбу с приставкой, "
             "основой глагола и ください. Введите всю фразу; написания 御 и 下さい допустимы. "
             "Не превращайте просьбу в вопрос и не добавляйте другой почтительный глагол.",
             ["お待ちください", "待ってください"]),
            ("receiving", "courteous-requests",
             "Base: 見せる（みせる）, show. A staff member asks a passenger to show their ticket. "
             "Build the full て-expression with the negative-potential question of いただく. "
             "Use its simple ます-family question ending, not an added modal. "
             "For this drill, spell the receiving auxiliary in kana or with 頂.",
             "Образуйте от 見せる（みせる）, показать, просьбу сотрудника к пассажиру показать билет. "
             "Постройте полное выражение с て и отрицательной потенциальной формой いただく в вопросе. "
             "Используйте простое вопросительное окончание семейства ます, без добавленного модального выражения. "
             "Вспомогательный глагол получения пишите каной или с 頂.", ["見せていただけませんか", "見せてください"]),
        ], [(0, "Не превращайте", "Превратите"), (0, "допустимы", "запрещены"),
            (1, "отрицательной", "утвердительной"), (1, "потенциальной", "обычной"),
            (1, "каной или", "только"), (1, "без добавленного", "с добавленным")])

    def test_service_viewpoint_is_ordinary_narration_and_preserves_own_shop_boundary(self):
        self.assert_mutations_rejected(HONORIFIC, [
            ("staff", "service-viewpoint",
             "Base: 待つ（まつ）, wait. The employee then promises the guest to wait for them at the entrance. "
             "Speak as the employee in ordinary customer-service language, not role-play or a quotation; use "
             "simple polite nonpast. Choose between the productive お/ご...になる and お/ご...する frames, "
             "and build the complete predicate." + SPELLING_EN,
             "Образуйте от 待つ（まつ）, ждать, обещание сотрудника подождать гостя у входа. "
             "Говорите от лица сотрудника на обычном языке обслуживания, не в ролевой игре и не в цитате; "
             "используйте простую вежливую форму непрошедшего времени. Выберите продуктивную рамку "
             "お/ご...になる или お/ご...する и постройте полное сказуемое." + SPELLING_RU,
             ["お待ちします", "お待ちになります"]),
            ("manager", "service-viewpoint",
             "Base: 説明した（せつめいした）, explained. You are an employee speaking to an outside customer "
             "about your own shop manager's completed explanation to that customer. Use the ordinary own-shop "
             "service viewpoint and simple polite past. Choose between the productive お/ご...になる and "
             "お/ご...する frames, and build the complete predicate." + SPELLING_EN,
             "Образуйте от 説明した（せつめいした）, объяснил, сообщение сотрудника внешнему клиенту "
             "о завершённом объяснении руководителя своего магазина этому клиенту. Используйте обычную "
             "точку зрения своего магазина при обслуживании и простую вежливую форму прошедшего времени. "
             "Выберите продуктивную рамку お/ご...になる или お/ご...する и постройте полное сказуемое."
             + SPELLING_RU, ["ご説明しました", "ご説明になりました"]),
        ], [(0, "не в ролевой игре", "в ролевой игре"), (0, "не в цитате", "в цитате"),
            (1, "своего магазина", "чужого магазина"), (1, "внешнему клиенту", "коллеге")])

    def test_volitional_conversion_preserves_full_plain_form_and_does_not_classify_intention(self):
        self.assert_mutations_rejected(PLANS, [
            ("volition", "plain-volition",
             "Base verb: 買う（かう）, buy. Convert this same verb to its full modern plain affirmative volitional. "
             "Enter only the converted verb, not a polite form, shortened ending, added particle or paraphrase. "
             "This is form practice; the ending alone need not distinguish a private intention from a shared invitation.",
             "Образуйте от того же глагола 買う（かう）, покупать, полный современный простой утвердительный волитив. "
             "Введите только преобразованный глагол; не используйте вежливую форму, сокращённое окончание, "
             "добавленную частицу или пересказ. Это упражнение на форму: окончание само по себе не обязано "
             "различать личное намерение и совместное приглашение.", ["買おう", "買いましょう"]),
            ("thought", "volitional-thought",
             "The speaker is presenting their own intended action. Base verb: 書く（かく）, write. "
             "Convert it to its full plain affirmative volitional before the already printed thought frame. "
             "Enter only that verb; do not repeat と or 思います／思っています, use a polite volitional, or add words.",
             "Образуйте форму собственного намерения говорящего. Исходный глагол 書く（かく）, писать, "
             "преобразуйте в полный простой утвердительный волитив перед уже напечатанной рамкой мысли. "
             "Введите только этот глагол; не повторяйте と или 思います／思っています, не используйте "
             "вежливый волитив и не добавляйте слова.", ["書こう", "書こうと思います"]),
        ], [(0, "полный", "сокращённый"), (0, "современный", "классический"),
            (0, "не обязано", "обязано"), (1, "Образуйте", "Определите"),
            (1, "не повторяйте", "повторяйте"), (1, "уже напечатанной", "новой")])

    def test_plan_noun_attachment_keeps_nonpast_verb_and_separate_event_noun(self):
        self.assert_mutations_rejected(PLANS, [
            ("verb", "arrangements",
             "Base predicate: 行きます（いきます）, go. Turn it into a planned-activity predicate using 予定（よてい）. "
             "Keep the verb nonpast affirmative and use the full ordinary polite ending です after the plan noun. "
             "Enter converted verb plus plan noun and ending; do not add explanatory の or other words.",
             "Образуйте от 行きます（いきます）, идти, сказуемое запланированного действия с 予定（よてい）. "
             "Сохраните утвердительный глагол в непрошедшем времени; используйте полное обычное вежливое окончание "
             "です после существительного плана. Введите преобразованный глагол, существительное и окончание; "
             "не добавляйте пояснительное の или другие слова.", ["行く予定です", "行きます予定です"]),
            ("noun", "arrangements",
             "Base event predicate: 旅行でした（りょこうでした）, was a trip. Turn it into a planned-event predicate "
             "using 予定（よてい）. Keep the event as a separate noun modifying the plan noun, not a compound "
             "or a new する verb. Preserve the supplied copula's tense with a full ordinary polite ending after "
             "the plan noun; enter the whole predicate without extra words.",
             "Образуйте от 旅行でした（りょこうでした）, была поездка, сказуемое запланированного события "
             "с 予定（よてい）. Событие оставьте отдельным существительным, которое определяет существительное плана, "
             "а не сложным словом и не новым глаголом с する. Сохраните время данной связки, используя полное обычное "
             "вежливое окончание после существительного плана; введите всё сказуемое без дополнительных слов.",
             ["旅行の予定でした", "旅行予定でした"]),
        ], [(0, "непрошедшем", "прошедшем"), (0, "после", "перед"),
            (0, "не добавляйте", "добавляйте"), (1, "отдельным", "составным"),
            (1, "не сложным", "сложным"), (1, "Сохраните время", "Измените время")])

    def test_interpretation_preserves_explicit_thought_and_quoted_not_narrator_scope(self):
        self.assert_mutations_rejected(PLANS, [
            ("thought", "volitional-thought",
             "Classify the thought explicitly presented, not every private motive that might coexist with it. "
             "Labels: 意図（いと） = presents an action someone intends to take; 予測（よそく） = presents an "
             "expectation about what will happen. These are task labels, not certainty scores. Kana labels are accepted.",
             "Определите явно представленную мысль, а не все личные мотивы, которые могут с ней сочетаться. "
             "Метки: 意図（いと） — намерение выполнить действие; 予測（よそく） — ожидание того, что произойдёт. "
             "Это метки задания, а не оценки уверенности. Можно отвечать каной.", ["意図", "予測"]),
            ("quote", "arrangements",
             "Classify ONLY the presentation inside 「」, not the narrator's separate sentence. "
             "Both presentations occur in the prompt. Labels: 意図（いと） = someone's intention to take an action; "
             "計画（けいかく） = an activity or event presented as planned. The same event can have both descriptions; "
             "do not infer bookings, certainty or the absence of the other attitude. Kana labels are accepted.",
             "Определите только представление внутри 「」, а не в отдельном предложении рассказчика. "
             "В задании встречаются оба способа представления. Метки: 意図（いと） — намерение выполнить действие; "
             "計画（けいかく） — действие или событие, представленное как план. Одно событие может иметь оба "
             "описания; не делайте выводов о бронировании, уверенности или отсутствии другого отношения. "
             "Можно отвечать каной.", ["意図", "計画"]),
        ], [(0, "явно", "косвенно"), (0, "не все личные мотивы", "все личные мотивы"),
            (0, "не оценки уверенности", "оценки уверенности"),
            (1, "только представление внутри 「」", "всё предложение"),
            (1, "не в отдельном предложении рассказчика", "в отдельном предложении рассказчика"),
            (1, "не делайте", "делайте")])

    def test_transfer_instructions_protect_the_requested_sentence_not_the_other_stage(self):
        self.assert_mutations_rejected(PLANS, [
            ("transfer-cancelled-tour-intention", "arrangements",
             "Classify what the FINAL sentence foregrounds, not the cancelled school's arrangement. "
             "Do not infer a booking, certainty or actual completion. Labels: 意図（いと） = the person's own "
             "intention is foregrounded; 計画（けいかく） = an activity is presented as planned. "
             "Use only a printed label or its given kana reading.",
             "Определите, что выделено в последнем предложении, а не в отменённом школьном плане. "
             "Не делайте выводов о бронировании, уверенности или фактическом завершении. "
             "Метки: 意図（いと） — собственное намерение человека; 計画（けいかく） — действие представлено "
             "как план. Используйте только напечатанную метку или её чтение каной.", ["意図", "計画"]),
            ("transfer-weather-dependent-festival", "arrangements",
             "Classify how the FIRST sentence presents the event. The second sentence supplies a contingency, "
             "not evidence that nothing is planned. Labels: 意図（いと） = the person's own intention is foregrounded; "
             "計画（けいかく） = an activity is presented as planned. Use only a printed label or its given kana reading.",
             "Определите, как первое предложение, а не второе, представляет событие. "
             "Метки: 意図（いと） — собственное намерение человека; 計画（けいかく） — действие представлено "
             "как план. Используйте только напечатанную метку или её чтение каной.", ["意図", "計画"]),
        ], [(0, "последнем", "первом"), (0, "не в отменённом", "в отменённом"),
            (0, "Не делайте", "Делайте"), (1, "первое", "последнее"),
            (1, "а не второе", "и второе")])

    def test_weather_interpretation_rejects_preanswer_reasoning_even_with_neutral_scope_added(self):
        source, russian = cue_rows([
            ("transfer-weather-dependent-festival", "arrangements",
             "Classify how the FIRST sentence presents the event. The second sentence supplies a contingency, "
             "not evidence that nothing is planned. Labels: 意図（いと） = the person's own intention is foregrounded; "
             "計画（けいかく） = an activity is presented as planned. Use only a printed label or its given kana reading.",
             "Определите, как первое предложение представляет событие. "
             "Во втором предложении указано условие, а не свидетельство того, что ничего не запланировано. "
             "Метки: 意図（いと） — собственное намерение человека; 計画（けいかく） — действие представлено "
             "как план. Используйте только напечатанную метку или её чтение каной.", ["意図", "計画"]),
        ])
        self.assertTrue(invoke(self, "cue_problems", PLANS, source, russian))
        russian["exercises"][0]["translation"] += " Классифицируйте первое предложение, а не второе."
        self.assertTrue(invoke(self, "cue_problems", PLANS, source, russian))

    def test_partition_registry_rejects_collapsed_singletons_and_changed_reviewed_cues(self):
        source, russian = cue_rows([
            ("one", "plain-volition", "EN one", "Образуйте первую форму.", []),
            ("two", "plain-volition", "EN two", "Образуйте вторую форму.", []),
            ("paired-a", "arrangements", "EN pair", "Определите общий смысл.", []),
            ("paired-b", "arrangements", "EN pair", "Определите общий смысл.", []),
        ])
        registry = [
            {"exerciseIds": ["one"], "cueSha256": sha256("Образуйте первую форму.".encode()).hexdigest()},
            {"exerciseIds": ["two"], "cueSha256": sha256("Образуйте вторую форму.".encode()).hexdigest()},
            {"exerciseIds": ["paired-a", "paired-b"], "cueSha256": sha256("Определите общий смысл.".encode()).hexdigest()},
        ]
        self.assertEqual(invoke(self, "accepted_cue_errors", russian, registry), [])
        for mutate in (lambda d: d["exercises"][1].update(translation="Образуйте первую форму."),
                       lambda d: d["exercises"][-1].update(translation="Определите другой смысл.")):
            changed = deepcopy(russian)
            mutate(changed)
            self.assertTrue(invoke(self, "accepted_cue_errors", changed, registry))
        self.assertTrue(invoke(self, "accepted_cue_errors", russian, registry[:-1]))


class W51Projection(unittest.TestCase):
    def test_only_ten_exact_absent_next_entries_are_removed_and_available_targets_are_kept(self):
        for path, count in ((HONORIFIC, 11), (PLANS, 2)):
            source = next_fixture(path)
            adjusted, errors = invoke(self, "adjusted_source", path, source, [], available_groups())
            self.assertEqual(errors, [])
            self.assertEqual(source, next_fixture(path))
            self.assertEqual(sum(len(g["next"]) for g in adjusted["introductionGroups"]), count)
        source = next_fixture(PLANS)
        source["introductionGroups"][0]["next"].reverse()
        self.assertTrue(invoke(self, "adjusted_source", PLANS, source, [], available_groups())[1])
        self.assertTrue(invoke(self, "adjusted_source", PLANS, next_fixture(PLANS), [],
                               available_groups() | {"n5-existing-intentions"})[1])
        self.assertTrue(invoke(self, "adjusted_source", HONORIFIC, next_fixture(HONORIFIC), [],
                               available_groups() - {"benefactive-requests-roles"})[1])

    def test_disclosure_pointers_are_not_permission_to_remove_a_hint_or_add_a_card_button(self):
        span = {"start": 6, "end": 8, "text": "中止", "reading": "ちゅうし", "headword": "中止", "gloss": "cancelled"}
        change = {"exerciseId": "transfer-cancelled-tour-intention", "op": "remove", "span": span,
                  "finding": "intake pointer", "reason": "Not yet accepted"}
        self.assertEqual(invoke(self, "span_change_errors", {HONORIFIC: [], PLANS: []}, True), [])
        self.assertTrue(invoke(self, "span_change_errors", {PLANS: [change]}, False))
        source = next_fixture(PLANS)
        source["exercises"] = [{"id": change["exerciseId"], "vocabulary": {"spans": [span]}}]
        self.assertTrue(invoke(self, "adjusted_source", PLANS, source, [change], available_groups())[1])
        russian = deepcopy(source)
        russian["exercises"][0]["vocabulary"]["spans"][0]["word"] = "中止"
        self.assertTrue(invoke(self, "projection_errors", source, russian))

    def test_registered_exceptions_are_exact_occurrences_and_cannot_substitute_reading_or_neighbor(self):
        span = {"start": 6, "end": 8, "text": "中止", "reading": "ちゅうし", "headword": "中止", "gloss": "cancelled"}
        other = {"start": 15, "end": 19, "text": "それでも", "reading": "それでも", "headword": "それでも", "gloss": "even so"}
        change = {"exerciseId": "transfer-cancelled-tour-intention", "op": "remove", "span": span,
                  "finding": "test-only decision", "reason": "Test a registered occurrence"}
        source = next_fixture(PLANS)
        source["exercises"] = [{"id": change["exerciseId"], "vocabulary": {"spans": [span, other]}}]
        self.assertIn("span_change_errors", CHECK)
        allowed = {PLANS: (("transfer-cancelled-tour-intention", "remove", 6, 8, "中止"),)}
        with patch.dict(CHECK["span_change_errors"].__globals__, {"SPAN_EXCEPTIONS": allowed}):
            self.assertEqual(invoke(self, "span_change_errors", {PLANS: [change]}, True), [])
            adjusted, errors = invoke(self, "adjusted_source", PLANS, source, [change], available_groups())
            self.assertEqual(errors, [])
            self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"], [other])
            for changes in ([], [change, change], [{**change, "exerciseId": "transfer-weather-dependent-festival"}],
                            [{**change, "span": other}], [{**change, "span": {**span, "start": 5}}]):
                self.assertTrue(invoke(self, "span_change_errors", {PLANS: changes}, True))
            self.assertTrue(invoke(self, "adjusted_source", PLANS, source,
                                   [{**change, "span": {**span, "reading": "ちゅう"}}], available_groups())[1])

    def test_projection_preserves_full_honorific_variants_and_every_grading_field(self):
        source = {"foundationRequirements": {"requires": {"requests": ["ability-perception-polarity"]}},
                  "exercises": [{"id": "request", "prompt": "切符を____。",
                                 "translation": "Form the requested phrase.",
                                 "acceptedAnswers": ["見せていただけませんか", "見せて頂けませんか", "みせていただけませんか"],
                                 "options": [{"id": "right", "label": "見せていただけませんか", "rationale": "A request"}],
                                 "additionalCorrectOptions": []}]}
        russian = deepcopy(source)
        russian["exercises"][0]["translation"] = "Образуйте нужную просьбу."
        russian["exercises"][0]["options"][0]["rationale"] = "Просьба."
        self.assertEqual(invoke(self, "projection_errors", source, russian), [])
        for mutate in (lambda d: d["exercises"][0]["acceptedAnswers"].pop(1),
                       lambda d: d["exercises"][0]["options"][0].update(label="見せてください"),
                       lambda d: d["exercises"][0].update(prompt="切符____。"),
                       lambda d: d["foundationRequirements"]["requires"]["requests"].clear()):
            changed = deepcopy(russian)
            mutate(changed)
            self.assertTrue(invoke(self, "projection_errors", source, changed))

    def test_article_omissions_anchor_rebinding_and_pinned_dossiers_preserve_all_card_links(self):
        cases = [
            (HONORIFIC_ARTICLE,
             ["giving-receiving-and-viewpoint.md#form-the-requested-verb-then-keep-the-roles",
              "written-register-and-casual-markers.md#1-である-the-plain-written-copula"],
             [("../words/読む.md", "../words/読む.md"),
              ("benefactive-actions.md#indirect-questions-locate-the-negative", "benefactive-actions.md")]),
            (PLANS_ARTICLE,
             ["wants-plans-and-invitations.md", "thinking-possibility-and-expectation.md",
              "wants-plans-and-invitations.md", "explanations-quotations-and-endings.md#と-and-って-mark-quoted-content",
              "koto-wake-and-formal-nouns.md", "desire-actions-and-outcomes.md",
              "koto-wake-and-formal-nouns.md", "attempts-compulsion-and-pretence.md"],
             [("japanese-verb-foundations.md", "japanese-verb-foundations.md"),
              ("https://github.com/stop-cran/learning-japanese/blob/main/docs/grammar-plans-goals-sources.json",
               f"https://github.com/stop-cran/learning-japanese/blob/{SOURCE}/docs/grammar-plans-goals-sources.json"),
              ("https://github.com/stop-cran/learning-japanese/blob/main/docs/grammar-hopes-wishes-sources.json",
               f"https://github.com/stop-cran/learning-japanese/blob/{SOURCE}/docs/grammar-hopes-wishes-sources.json")]),
        ]
        for path, dropped, kept in cases:
            source = ("# Lesson\r\n読む\r\n" + "\r\n".join(f"[later]({url})" for url in dropped) + "\r\n" +
                      "\r\n".join(f"[existing]({a})" for a, _ in kept) + "\r\n[source](https://example.com/source)\r\n")
            russian = ("# Урок\n読む\nДругие темы.\n" + "\n".join(f"[статья]({b})" for _, b in kept) +
                       "\n[источник](https://example.com/source)\n")
            present = {"articles/japanese-verb-foundations.md", "articles/benefactive-actions.md", "words/読む.md"}
            self.assertEqual(invoke(self, "article_errors", path, source, russian, present), [])
            for wrong in (russian.replace("読む\n", "読んだ\n"), russian.replace("# Урок", "## Урок"),
                          russian.replace("https://example.com/source", "https://example.com/other"),
                          russian.replace(kept[-1][1] + ")", kept[-1][0] + ")"),
                          russian.replace("[статья](" + kept[0][1] + ")", "статья")):
                self.assertTrue(invoke(self, "article_errors", path, source, wrong, present))
            self.assertTrue(invoke(self, "article_errors", path, source, russian,
                                   present | {"articles/" + dropped[0].split("#")[0]}))

    def test_four_owner_wrappers_reverse_to_exact_prior_raw_bytes(self):
        for path, pairs in WRAPPERS.items():
            base = ("\n".join(f"См. «{label}»." for label, _ in pairs) + "\n").encode()
            final = ("\n".join(f"См. «[{label}]({target})»." for label, target in pairs) + "\n").encode()
            self.assertEqual(invoke(self, "owner_errors", path, b"", base, final), [])
            for wrong in (base, final.replace(b"\n", b"\r\n"),
                          final.replace(b".md)", b".md#invented)", 1),
                          final.replace("См.".encode(), "Читайте".encode(), 1)):
                self.assertTrue(invoke(self, "owner_errors", path, b"", base, wrong))


class W51Adoption(unittest.TestCase):
    def test_changed_published_w49_owner_requires_same_reviewers_exact_byte_recheck(self):
        owner, report = POST_W49[0], "docs/translation-batches/w51-owner-replay-recheck.md"
        accepted, prior = {owner: b"accepted\r\n"}, {owner: b"accepted\n"}
        comparison = invoke(self, "w49_baseline_comparison", accepted, prior)
        self.assertFalse(comparison[owner]["rawEqual"])
        self.assertEqual(comparison[owner]["acceptedRawSha256"], sha256(b"accepted\r\n").hexdigest())
        self.assertEqual(comparison[owner]["baselineRawSha256"], sha256(b"accepted\n").hexdigest())
        self.assertTrue(invoke(self, "predecessor_review_errors", comparison, {}, None, {}, None))
        raw = b"Same reviewer checked only the replayed owner delta.\n"
        replay = {"reviewer": "same-reviewer", "reviewedRevision": "a" * 40,
                  "ownerRawSha256": {owner: sha256(prior[owner]).hexdigest()},
                  "reviewEvidence": report, "reviewEvidenceRawSha256": sha256(raw).hexdigest()}
        args = [comparison, {"postW49OwnerReplay": deepcopy(replay)}, {"reviewer": "same-reviewer"},
                {report: raw}, {"reviewer": "same-reviewer", "revision": "a" * 40,
                               "postW49OwnerReplay": deepcopy(replay)}]
        self.assertEqual(invoke(self, "predecessor_review_errors", *args), [])
        for mutate in (lambda a: a[1]["postW49OwnerReplay"].update(reviewer="other-reviewer"),
                       lambda a: a[4].pop("postW49OwnerReplay"), lambda a: a[3].clear(),
                       lambda a: a[0][owner].update(baselineRawSha256=sha256(b"newer").hexdigest()),
                       lambda a: a[1]["postW49OwnerReplay"]["ownerRawSha256"].clear()):
            changed = deepcopy(args)
            mutate(changed)
            self.assertTrue(invoke(self, "predecessor_review_errors", *changed))

    def test_adoption_stops_before_draft_ledger_reads_when_publication_baseline_is_missing(self):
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
        self.assertEqual(result["errors"], ["adoption requires an actual post-W49-merge publication baseline"])
        self.assertFalse(result["verifiedLedger"])

    def test_scope_rejects_card_paths_other_wave_runtime_and_historical_checkers(self):
        forbidden = ["kanji/訳.md", "words/翻訳.md", "grammar/passive-participants.json",
                     "docs/translation-batches/w49-closure-check.py", "tools/test_w47_closure.py"]
        self.assertEqual(invoke(self, "outside_scope",
                                [*NEW, *OWNERS, SCOPE, CHANGES, "tools/test_w51_closure.py", *forbidden]),
                         sorted(forbidden))

    def test_ledger_preserves_owner_history_and_adds_only_four_new_objects_with_raw_and_lf_hashes(self):
        source, russian = b"source\r\n", "текст\n".encode()
        fields = {"coverage": "complete", "reviewStatus": "accepted", "sourceCommit": SOURCE,
                  "sourceRawSha256": sha256(source).hexdigest(), "sourceSha256": sha256(b"source\n").hexdigest()}
        old = {"checkpoint": None, "records": [{"path": "words/本.md", "reviewStatus": "accepted"}] + [
            {**fields, "path": path, "sourceCommit": "old-source", "adaptations": ["old"],
             "reviewEvidence": ["old"], "omittedOptionalLinks": ["retained.md"]} for path in OWNERS]}
        new = deepcopy(old)
        for row in new["records"][1:]:
            row["adaptations"].append("W51 navigation")
            row["reviewEvidence"].append(ACCEPTED)
        for path in NEW:
            new["records"].append({**fields, "path": path, "adaptations": ["W51"],
                                   "reviewEvidence": [ACCEPTED], "omittedOptionalLinks": []})
        inputs = {}
        for row in new["records"][1:]:
            row.update(ruRawSha256=sha256(russian).hexdigest(), ruGitRawSha256=sha256(russian).hexdigest(),
                       ruSha256=sha256(russian).hexdigest())
            inputs[row["path"]] = (source, russian, list(row["omittedOptionalLinks"]))
        self.assertEqual(invoke(self, "ledger_errors", old, new, inputs), [])
        for mutate in (lambda d: d["records"].reverse(), lambda d: d["records"][0].update(reviewStatus="pending"),
                       lambda d: d["records"][1].update(sourceCommit=SOURCE),
                       lambda d: d["records"][3].update(reviewEvidence=[ACCEPTED]),
                       lambda d: d["records"][-1].update(sourceRawSha256=sha256(b"source\n").hexdigest())):
            changed = deepcopy(new)
            mutate(changed)
            self.assertTrue(invoke(self, "ledger_errors", old, changed, inputs))

    def test_acceptance_binds_exactly_seven_paths_without_normalizing_crlf_source_hashes(self):
        records = {p: {"sourceCommit": SOURCE, "sourceRawSha256": sha256(b"en\r\n").hexdigest(),
                       "sourceSha256": sha256(b"en\n").hexdigest(), "ruRawSha256": "raw",
                       "ruGitRawSha256": "raw", "ruSha256": "lf",
                       "baseReviewedRawSha256": "prior" if p in OWNERS else None,
                       "omittedOptionalLinks": []} for p in NEW + OWNERS}
        receipt = {"records": deepcopy(records)}
        self.assertEqual(invoke(self, "acceptance_errors", receipt, records), [])
        for mutate in (lambda d: d["records"].pop(OWNERS[0]),
                       lambda d: d["records"][PLANS_ARTICLE].update(sourceRawSha256=sha256(b"en\n").hexdigest()),
                       lambda d: d["records"][OWNERS[-1]].update(baseReviewedRawSha256="other")):
            changed = deepcopy(receipt)
            mutate(changed)
            self.assertTrue(invoke(self, "acceptance_errors", changed, records))

    def test_independent_proposal_registry_reviewer_and_learner_bytes_cannot_be_self_resealed(self):
        revision, tree = "a" * 40, "b" * 40
        report = "docs/translation-batches/w51-learner-review-001.md"
        registry_path = "docs/translation-batches/w51-reviewer-cues-001.json"
        proposal_path = "docs/translation-batches/w51-vocabulary-proposal-001.json"
        registry = {"reviewer": "independent", "reviewedRevision": revision, "sets": {HONORIFIC: [
            {"exerciseIds": ["one"], "cueSha256": sha256("Определите.".encode()).hexdigest()}]}}
        registry_raw, proposal_raw = encoded(registry), b'{"reviewer":"independent","exercises":[]}\n'
        artifacts = {report: b"bounded review\n", registry_path: registry_raw, proposal_path: proposal_raw}
        receipt = {"status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE,
                   "cueReview": "docs/translation-batches/w51-cue-review.json", "reviewedRevision": revision,
                   "reviewedTree": tree, "reviewEvidence": [report], "controllerResolution": report,
                   "proposal": {"path": proposal_path, "rawBytes": len(proposal_raw),
                                "rawSha256": sha256(proposal_raw).hexdigest()}}
        cues = {"reviewer": "independent", "reviewedRevision": revision, "reviewEvidence": [report, registry_path],
                "derivedFrom": {"path": registry_path, "rawSha256": sha256(registry_raw).hexdigest()},
                "sets": deepcopy(registry["sets"])}
        russian = {p: b"reviewed\n" for p in NEW + OWNERS}
        reviewed = {"revision": revision, "tree": tree, "ancestor": True, "files": deepcopy(russian)}
        pin = {"reviewer": "independent", "revision": revision, "tree": tree,
               "proposalSha256": sha256(proposal_raw).hexdigest(), "cueRegistrySha256": sha256(registry_raw).hexdigest()}
        args = [receipt, cues, artifacts, reviewed, russian, pin]
        self.assertEqual(invoke(self, "provenance_errors", *args), [])
        for mutate in (lambda a: a.__setitem__(5, None), lambda a: a[3].update(ancestor=False),
                       lambda a: a[4].update({OWNERS[-1]: b"unreviewed wrapper\n"}),
                       lambda a: a[0].update(reviewEvidence=[]), lambda a: a[2].clear(),
                       lambda a: a[1].update(reviewer="self")):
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
