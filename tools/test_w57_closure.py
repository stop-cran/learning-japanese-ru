"""Hermetic controls for W57's operation, omission and exact-review boundaries."""

from copy import deepcopy
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha1, sha256
from io import StringIO
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs" / "translation-batches" / "w57-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
BASE = "b6329de4c0f024fee0f26ffdb5787c43ef8ae842"
SET = "grammar/hearsay-naming-frames.json"
ARTICLE = "articles/hearsay-naming-and-topic-frames.md"
OWNER = "articles/basis-field-and-viewpoint.md"
NEW = (ARTICLE, SET)
RUNTIME = (*NEW, OWNER)
TARGET = "hearsay-naming-and-topic-frames.md"
PHRASE = "Сведения с чужих слов, называние и рамки темы"
ACCEPTED = "docs/translation-batches/w57-grammar-reviewed-source.json"
CUES = "docs/translation-batches/w57-cue-review.json"
PREFIX = "hearsay-naming-frames-"
INSERT_EN = (
    "Insert only によると or について. Decide whether the phrase before the blank is where "
    "the information comes from, or what an action is about. Recognized spellings are accepted.")
INSERT_RU = (
    "Вставьте только によると или について. Определите, обозначает ли выражение перед пропуском "
    "источник сведений или тему действия. Признанные варианты написания принимаются.")


def invoke(test, name, *args):
    test.assertIn(name, CHECK, f"W57 {name} behavior has not been implemented")
    return CHECK[name](*args)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def next_fixture():
    return {"exercises": [], "introductionGroups": [
        {"id": PREFIX + "source", "next": [
            {"groupId": PREFIX + "sou", "importance": 3, "reason": "Next"},
            {"groupId": "reports-questions-reports", "importance": 1, "reason": "Report"}]},
        {"id": PREFIX + "sou", "next": [
            {"groupId": PREFIX + "endings", "importance": 3, "reason": "Next"},
            {"groupId": "appearance-impressions-appearance-forms", "importance": 2, "reason": "Appearance"},
            {"groupId": "appearance-impressions-rashii-uses", "importance": 1, "reason": "Evidence"}]},
        {"id": PREFIX + "endings", "next": [
            {"groupId": PREFIX + "datte", "importance": 2, "reason": "Next"},
            {"groupId": "n5-explanations-endings-quotation-markers", "importance": 1, "reason": "Quotation"}]},
        {"id": PREFIX + "datte", "next": [
            {"groupId": PREFIX + "naming", "importance": 2, "reason": "Next"},
            {"groupId": "conversation-connectors-register", "importance": 1, "reason": "Register"}]},
        {"id": PREFIX + "naming", "next": [
            {"groupId": PREFIX + "topic", "importance": 2, "reason": "Next"},
            {"groupId": "n5-explanations-endings-quotation-markers", "importance": 1, "reason": "Quotation"}]},
        {"id": PREFIX + "topic", "next": [
            {"groupId": PREFIX + "kato", "importance": 2, "reason": "Next"},
            {"groupId": "conversation-connectors-discourse", "importance": 1, "reason": "Discourse"}]},
        {"id": PREFIX + "kato", "next": [
            {"groupId": PREFIX + "cleft", "importance": 2, "reason": "Next"},
            {"groupId": "reports-questions-reports", "importance": 1, "reason": "Question"}]},
        {"id": PREFIX + "cleft", "next": [
            {"groupId": "reports-questions-content-noticing", "importance": 1, "reason": "Noticing"},
            {"groupId": PREFIX + "source", "importance": 1, "reason": "Return"}]},
    ]}


def available_groups():
    return {PREFIX + suffix for suffix in ("source", "sou", "endings", "datte", "naming", "topic", "kato", "cleft")}


def grammar_fixture():
    source = next_fixture()
    source.update(
        schemaVersion=1, id="hearsay-naming-frames", title="Frames", article=ARTICLE,
        constructions=[{"id": "source", "label": "Source"}],
        relationships=[{"id": "source-vs-topic", "label": "Source", "constructions": ["source"]}],
    )
    for group in source["introductionGroups"]:
        group.update(label="Frames", requires=[], facets=[], members=[])
    source["exercises"] = [{
        "id": "one", "jlpt": 3, "target": "source", "relationship": "source-vs-topic",
        "prompt": "私____。", "translation": INSERT_EN, "answer": "source",
        "evidence": "Source", "explanation": "A report",
        "acceptedAnswers": ["によると", "に依ると", "に拠ると"],
        "options": [{"id": "source", "label": "によると", "rationale": "A report"},
                    {"id": "topic", "label": "について", "rationale": "An action"}],
        "vocabulary": {"schemaVersion": 1, "promptSha256": sha256("私____。".encode()).hexdigest(),
                       "spans": [{"start": 0, "end": 1, "text": "私", "reading": "わたし",
                                  "headword": "私", "gloss": "I"}]},
    }]
    russian = deepcopy(source)
    russian.update(title="Рамки", constructions=[{"id": "source", "label": "Источник"}],
                   relationships=[{"id": "source-vs-topic", "label": "Источник", "constructions": ["source"]}])
    for index, group in enumerate(russian["introductionGroups"]):
        group["label"] = "Рамки"
        group["next"] = [group["next"][1 if index == 7 else 0]]
        group["next"][0]["reason"] = "Следующая тема"
    exercise = russian["exercises"][0]
    exercise.update(translation=INSERT_RU, evidence="Источник", explanation="Сообщение")
    exercise["options"][0]["rationale"] = "Сообщение"
    exercise["options"][1]["rationale"] = "Действие"
    exercise["vocabulary"]["spans"][0]["gloss"] = "я"
    return source, russian


def auxiliary_fixture():
    source, russian = grammar_fixture()
    prompt = "「どうしてタクシーで帰らなかったの？」\n「僕が____歩いて帰ってきたかというと、終電がもう出てしまって、お金も足りなかったからだよ。」"
    rows = [
        (1, 5, "どうして", "どうして", "どうして", "why", "почему"),
        (5, 9, "タクシー", "たくしー", "タクシー", "taxi", "такси"),
        (10, 16, "帰らなかった", "かえらなかった", "帰る", "didn't go home", "возвращаться домой; здесь — отрицание, прошедшее время"),
        (21, 22, "僕", "ぼく", "僕", "I (male)", "я (мужская речь)"),
        (27, 30, "歩いて", "あるいて", "歩く", "walk (te-form)", "идти пешком; здесь — て-форма"),
        (30, 33, "帰って", "かえって", "帰る", "go home (te-form)", "возвращаться домой; здесь — て-форма"),
        (33, 35, "きた", "きた", "来る", "came", "прийти; здесь — прошедшее время"),
        (41, 43, "終電", "しゅうでん", "終電", "last train", "последний поезд"),
        (44, 46, "もう", "もう", "もう", "already", "уже"),
        (46, 48, "出て", "でて", "出る", "leave (te-form)", "уйти, отправиться; здесь — て-форма"),
        (48, 52, "しまって", "しまって", "しまう", "end up (te-form)", "в итоге (так вышло); здесь — て-форма"),
        (53, 55, "お金", "おかね", "お金", "money", "деньги"),
        (56, 62, "足りなかった", "たりなかった", "足りる", "wasn't enough", "хватать; здесь — отрицание, прошедшее время"),
    ]
    cues = (
        "Insert only なぜ or どちら to complete the かというと frame. Decide whether the sentence poses "
        "a question and then answers it, or gives a tentative preference or judgment. どうして／なんで and どっち are also accepted.",
        "Вставьте только なぜ или どちら, чтобы завершить рамку かというと. Определите, ставит ли предложение вопрос "
        "и затем отвечает на него или осторожно выражает предпочтение либо суждение. Также засчитываются どうして／なんで и どっち.",
    )
    for index, data in enumerate((source, russian)):
        exercise = data["exercises"][0]
        exercise.update(id=PREFIX + "walked-home", target="kato-reason", relationship="kato-sense",
                        prompt=prompt, translation=cues[index], answer="kato-reason",
                        acceptedAnswers=["なぜ", "どうして", "なんで", "何で", "何故"])
        exercise["options"] = [
            {"id": "kato-reason", "label": "なぜ", "rationale": ("Reason", "Причина")[index]},
            {"id": "kato-rather", "label": "どちら", "rationale": ("Preference", "Предпочтение")[index]},
        ]
        exercise["vocabulary"] = {
            "schemaVersion": 1, "promptSha256": sha256(prompt.encode()).hexdigest(),
            "spans": [{"start": start, "end": end, "text": text, "reading": reading,
                       "headword": headword, "gloss": (en, ru)[index]}
                      for start, end, text, reading, headword, en, ru in rows],
        }
    return source, russian


def cue_rows(rows):
    source = {"exercises": [
        {"id": identity, "relationship": relation, "translation": en,
         "acceptedAnswers": answers, "options": [{"label": value} for value in labels]}
        for identity, relation, en, ru, answers, labels in rows]}
    russian = deepcopy(source)
    for exercise, row in zip(russian["exercises"], rows):
        exercise["translation"] = row[3]
    return source, russian


def disclosure_fixture():
    source, russian = grammar_fixture()
    prompt = "A：「三時に始まって、六時に終わります。」\nB：「じゃあ、三時間もかかるということですね。」→____"
    rows = [
        (3, 5, "三時", "さんじ", "三時", "three o'clock", "три часа (время на часах)"),
        (6, 10, "始まって", "はじまって", "始まる", "start (te-form)", "начинаться; здесь — て-форма"),
        (11, 13, "六時", "ろくじ", "六時", "six o'clock", "шесть часов (время на часах)"),
        (14, 19, "終わります", "おわります", "終わる", "end", "заканчиваться"),
        (25, 28, "じゃあ", "じゃあ", "じゃあ", "then; in that case", "тогда; в таком случае"),
        (29, 32, "三時間", "さんじかん", "三時間", "three hours", "три часа (продолжительность)"),
        (33, 36, "かかる", "かかる", "かかる", "take (time)", "занимать (время)"),
    ]
    cues = (
        "Read the Japanese and type the role of its ということだ／ということです: "
        "伝聞（でんぶん, a report of something heard or read）or 結論（けつろん, what the facts given mean）.",
        "Определите роль ということだ／ということです в японском тексте и введите её название: "
        "伝聞（でんぶん, передача услышанного или прочитанного） или 結論（けつろん, что означают приведённые факты）.",
    )
    for index, data in enumerate((source, russian)):
        exercise = data["exercises"][0]
        exercise.update(id=PREFIX + "three-hours", target="tkd-conclusion", relationship="tkd-sense",
                        prompt=prompt, translation=cues[index], answer="tkd-conclusion",
                        acceptedAnswers=["結論", "けつろん"])
        exercise["options"] = [
            {"id": "tkd-hearsay", "label": "伝聞", "rationale": ("Report", "Пересказ")[index]},
            {"id": "tkd-conclusion", "label": "結論", "rationale": ("Conclusion", "Вывод")[index]},
        ]
        exercise["vocabulary"] = {
            "schemaVersion": 1, "promptSha256": sha256(prompt.encode()).hexdigest(),
            "spans": [{"start": start, "end": end, "text": text, "reading": reading,
                       "headword": headword, "gloss": (en, ru)[index]}
                      for start, end, text, reading, headword, en, ru in rows],
        }
    return source, russian


class W57Cues(unittest.TestCase):
    def test_insertion_preserves_both_operands_and_recognized_variants(self):
        source, russian = grammar_fixture()
        self.assertEqual(invoke(self, "cue_problems", SET, source, russian), [])
        for old, new in (("Вставьте", "Образуйте"), ("перед пропуском", "после пропуска"),
                         ("источник сведений", "место"), ("тему действия", "признак предмета"),
                         ("написания принимаются", "написания запрещены"),
                         ("написания принимаются", "написания не принимаются")):
            changed = deepcopy(russian)
            changed["exercises"][0]["translation"] = INSERT_RU.replace(old, new)
            with self.subTest(old=old, new=new):
                self.assertTrue(invoke(self, "cue_problems", SET, source, changed))

    def test_formation_preserves_time_polarity_and_supplied_ending_operands(self):
        sou_en = ("Base: 寒い（さむい）, cold. Add hearsay そうだ (reported) or appearance そうだ "
                  "(how it looks), plain style, with the tense the context needs. Kana or kanji accepted.")
        sou_ru = ("Образуйте от 寒い（さむい）, холодный. Добавьте そうだ для сообщения с чужих слов "
                  "или そうだ для внешнего впечатления, в простом стиле и во времени, нужном по контексту. "
                  "Принимается запись каной или кандзи.")
        named_en = ("Base: なかった（なかった）, there was none. Turn it into the ということだ hearsay ending, "
                    "plain style, keeping its time and polarity. Kana or kanji accepted.")
        named_ru = ("Образуйте от なかった（なかった）, не было. Используйте окончание передачи с чужих слов "
                    "ということだ в простом стиле, сохранив время и утвердительность или отрицание. "
                    "Принимается запись каной или кандзи.")
        source, russian = cue_rows([
            ("sou", "sou-sense", sou_en, sou_ru, ["寒いそうだ", "さむいそうだ"], ["寒いそうだ", "寒そうだ"]),
            ("named", "hearsay-endings", named_en, named_ru, ["なかったということだ"], ["なかったということだ"]),
        ])
        self.assertEqual(invoke(self, "cue_problems", SET, source, russian), [])
        for index, old, new in (
            (0, "Образуйте", "Вставьте"), (0, "さむい", "さむかった"),
            (0, "в простом стиле", "в вежливом стиле"), (0, "времени", "состоянии"),
            (0, "внешнего впечатления", "правила"), (1, "время", "вид"),
            (1, "утвердительность или отрицание", "слово"), (1, "кандзи", "латиницей"),
            (1, "каной или кандзи", "кандзи"),
        ):
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(index=index, old=old):
                self.assertTrue(invoke(self, "cue_problems", SET, source, changed))
        russian["exercises"][1]["translation"] += " Ответ: なかったということだ."
        self.assertTrue(invoke(self, "cue_problems", SET, source, russian))

    def test_classification_allows_symmetric_labels_but_not_swapped_definitions(self):
        rows = [
            ("tkd", "tkd-sense",
             "Read ということだ／ということです: 伝聞（でんぶん, heard or read）or 結論（けつろん, what facts mean）.",
             "Определите роль ということだ／ということです: 伝聞（でんぶん, услышанное или прочитанное сообщение）"
             " или 結論（けつろん, вывод из данных фактов）.", ["伝聞"], ["伝聞", "結論"]),
            ("datte", "datte-sense",
             "Read だって: 伝聞（でんぶん, they say）, 理由（りゆう, reason or excuse）or 強調（きょうちょう, even）.",
             "Определите роль だって: 伝聞（でんぶん, сообщение с чужих слов）, "
             "理由（りゆう, причина или оправдание） или 強調（きょうちょう, даже）.",
             ["理由"], ["伝聞", "理由", "強調"]),
            ("definition", "toiunowa-sense",
             "Read というのは: 定義（ていぎ, meaning of a word）or 理由（りゆう, reason for what was just said）.",
             "Определите роль というのは: 定義（ていぎ, значение слова） или "
             "理由（りゆう, причина того, что только что сказано）.", ["定義"], ["定義", "理由"]),
            ("judgment", "judgment-vs-saying",
             "Read whose assessment the printed ending presents: 話し手（はなして, speaker's own）or 一般（いっぱん, general or reported）.",
             "Определите, чья оценка выражена напечатанным окончанием: 話し手（はなして, собственная оценка "
             "говорящего） или 一般（いっぱん, общее или переданное мнение）.", ["一般"], ["話し手", "一般"]),
        ]
        source, russian = cue_rows(rows)
        self.assertEqual(invoke(self, "cue_problems", SET, source, russian), [])
        for index, old, new in ((0, "вывод из данных фактов", "услышанное сообщение"),
                                (1, "даже", "потому что"), (2, "значение слова", "причина"),
                                (3, "собственная оценка говорящего", "общее мнение"),
                                (3, "напечатанным окончанием", "ситуацией")):
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(index=index):
                self.assertTrue(invoke(self, "cue_problems", SET, source, changed))

    def test_naming_topic_question_and_cleft_operations_preserve_their_distinctions(self):
        rows = [
            ("naming", "naming-slot", "Insert only という or というのは. Spellings with 言う are accepted; contracted spoken forms are not.",
             "Вставьте только という или というのは: связь названия с существительным или тема дальнейшего объяснения "
             "или оценки. Написания с 言う принимаются; разговорные сокращения не принимаются.",
             ["という", "と言う", "と云う"], ["という", "というのは"]),
            ("association", "association-vs-topic",
             "Insert only といえば or について. Association or action topic. と言えば, というと and といったら are also accepted.",
             "Вставьте только といえば или について: ассоциация с темой или тема действия. "
             "Также принимаются と言えば, というと и といったら.", ["といえば", "というと"], ["といえば", "について"]),
            ("kato", "kato-sense",
             "Insert only なぜ or どちら to complete かというと. Question then answer or tentative preference. どうして／なんで and どっち are also accepted.",
             "Вставьте только なぜ или どちら в рамку かというと: вопрос с ответом или осторожное предпочтение "
             "или оценка. Также принимаются どうして／なんで и どっち.", ["なぜ", "どうして"], ["なぜ", "どちら"]),
            ("cleft", "cleft-person",
             "Insert the person whom the のは…の方だ frame singles out. Answer with 私（わたし） or 先輩（せんぱい）; kana spellings are accepted.",
             "Вставьте того, кого выделяет рамка のは…の方だ. Ответьте 私（わたし） или "
             "先輩（せんぱい）; принимается запись каной.", ["先輩", "せんぱい"], ["私", "先輩"]),
        ]
        source, russian = cue_rows(rows)
        self.assertEqual(invoke(self, "cue_problems", SET, source, russian), [])
        for index, old, new in (
            (0, "не принимаются", "принимаются"), (0, "названия с существительным", "двух действий"),
            (1, "ассоциация", "описание"), (1, "といったら", "といって"),
            (2, "вопрос с ответом", "сообщение"), (2, "осторожное предпочтение", "факт"),
            (3, "выделяет", "использует"), (3, "せんぱい", "せんばい"),
            (3, "каной", "кандзи"),
        ):
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(index=index, old=old):
                self.assertTrue(invoke(self, "cue_problems", SET, source, changed))

    def test_author_cue_inflections_preserve_requirements_without_forcing_wording(self):
        rows = [
            ("forecast-snow", "source-vs-topic", INSERT_EN,
             "Вставьте только によると или について. Определите, называет ли сочетание перед пропуском "
             "источник сведений или то, чему посвящено действие. Признанные варианты написания засчитываются.",
             ["によると"], ["によると", "について"]),
            ("yamada-call", "naming-slot",
             "Insert only という or というのは. Decide whether the blank links a name to the noun that follows "
             "it, or sets up a word or idea as the topic that the rest of the sentence explains or evaluates. "
             "Spellings with 言う are accepted; contracted spoken forms are not.",
             "Вставьте только という или というのは. Определите, связывает ли пропуск название со следующим "
             "за ним существительным или выдвигает слово либо мысль как тему, которую остальная часть "
             "предложения объясняет или оценивает. Написания с 言う засчитываются, разговорные стяжённые формы — нет.",
             ["という"], ["という", "というのは"]),
            ("kotatsu-def", "toiunowa-sense",
             "Read the Japanese and type the role of its というのは: 定義（ていぎ, it explains what a word means）"
             "or 理由（りゆう, it introduces the reason for what was just said）.",
             "Определите роль というのは в японском тексте и введите её название: 定義（ていぎ, объясняет, "
             "что значит слово） или 理由（りゆう, вводит причину того, что только что было сказано）.",
             ["定義"], ["定義", "理由"]),
            ("kyoto-temples", "association-vs-topic",
             "Insert only といえば or について. Decide whether the blank picks up a topic to bring to mind "
             "something associated with it, or marks what an action is about. と言えば, というと and といったら "
             "are also accepted.",
             "Вставьте только といえば или について. Определите, подхватывает ли пропуск тему, чтобы напомнить "
             "о чём-то с ней связанном, или обозначает то, чему посвящено действие. Также засчитываются "
             "と言えば, というと и といったら.",
             ["といえば"], ["といえば", "について"]),
            ("breakfast-survey", "judgment-vs-saying",
             "Read the Japanese and type whose assessment its printed ending presents: 話し手（はなして, "
             "the speaker's own judgment）or 一般（いっぱん, a general or reported view）.",
             "Определите, чью оценку представляет напечатанное окончание японского предложения, и введите: "
             "話し手（はなして, собственное суждение говорящего） или 一般（いっぱん, общее или передаваемое мнение）.",
             ["話し手"], ["話し手", "一般"]),
            ("why-japanese", "kato-sense",
             "Insert only なぜ or どちら to complete the かというと frame. Decide whether the sentence poses "
             "a question and then answers it, or gives a tentative preference or judgment. どうして／なんで and "
             "どっち are also accepted.",
             "Вставьте только なぜ или どちら, чтобы завершить рамку かというと. Определите, ставит ли "
             "предложение вопрос и затем отвечает на него или осторожно выражает предпочтение либо суждение. "
             "Также засчитываются どうして／なんで и どっち.",
             ["なぜ"], ["なぜ", "どちら"]),
            ("arrived-early", "cleft-person",
             "Insert the person whom the のは…の方だ frame singles out. Answer with 私（わたし） or あなた; "
             "kana spellings are accepted.",
             "Вставьте того, кого выделяет рамка のは…の方だ. Ответьте: 私（わたし） или あなた; написание "
             "каной тоже засчитывается.",
             ["私"], ["私", "あなた"]),
        ]
        source, russian = cue_rows(rows)
        self.assertEqual(invoke(self, "cue_problems", SET, source, russian), [])
        for index, old, new in (
            (0, "засчитываются", "не засчитываются"),
            (1, "формы — нет", "формы — да"),
            (2, "значит", "напечатано"),
            (3, "напомнить", "рассказать"),
            (4, "чью", "ночью"),
            (5, "отвечает", "повторяет"),
            (6, "засчитывается", "не  засчитывается"),
        ):
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(index=index, old=old):
                self.assertTrue(invoke(self, "cue_problems", SET, source, changed))

    def test_partition_memberships_cannot_split_or_merge(self):
        rows = [("one", "source-vs-topic", INSERT_EN, INSERT_RU, ["によると"], ["によると", "について"]),
                ("two", "source-vs-topic", INSERT_EN, INSERT_RU, ["について"], ["によると", "について"])]
        source, russian = cue_rows(rows)
        self.assertEqual(invoke(self, "cue_problems", SET, source, russian), [])
        russian["exercises"][1]["translation"] += " Внимательно."
        self.assertTrue(invoke(self, "cue_problems", SET, source, russian))
        source["exercises"][1]["translation"] += " Carefully."
        russian["exercises"][1]["translation"] = INSERT_RU
        self.assertTrue(invoke(self, "cue_problems", SET, source, russian))


class W57SourceClosure(unittest.TestCase):
    def test_exact_nine_next_occurrences_are_removed_without_mutating_source(self):
        source = next_fixture()
        original = deepcopy(source)
        adjusted, errors = invoke(self, "adjusted_source", SET, source, [], available_groups())
        self.assertEqual(errors, [])
        self.assertEqual(source, original)
        self.assertEqual([g["next"][0]["groupId"] for g in adjusted["introductionGroups"]],
                         [PREFIX + s for s in ("sou", "endings", "datte", "naming", "topic", "kato", "cleft", "source")])
        self.assertEqual([len(g["next"]) for g in adjusted["introductionGroups"]], [1] * 8)
        self.assertEqual([g["next"][0]["importance"] for g in adjusted["introductionGroups"]], [3, 3, 2, 2, 2, 2, 2, 1])

    def test_next_source_position_unknown_edge_missing_owner_and_availability_are_guarded(self):
        source = next_fixture()
        changed = deepcopy(source)
        changed["introductionGroups"][1]["next"].reverse()
        self.assertTrue(invoke(self, "adjusted_source", SET, changed, [], available_groups())[1])
        changed = deepcopy(source)
        changed["introductionGroups"][0]["next"].append({"groupId": "extra", "importance": 1, "reason": "Unexpected"})
        self.assertTrue(invoke(self, "adjusted_source", SET, changed, [], available_groups() | {"extra"})[1])
        changed = deepcopy(source)
        changed["introductionGroups"].pop()
        self.assertTrue(invoke(self, "adjusted_source", SET, changed, [], available_groups())[1])
        self.assertTrue(invoke(self, "adjusted_source", SET, source, [], available_groups() | {"reports-questions-reports"})[1])
        self.assertTrue(invoke(self, "adjusted_source", SET, source, [], available_groups() - {PREFIX + "sou"})[1])

    def test_projection_rejects_changes_to_grading_spans_groups_or_retained_next(self):
        source, russian = grammar_fixture()
        report, errors = invoke(self, "check_set", SET, source, russian, [], available_groups())
        self.assertEqual(errors, [])
        self.assertEqual(report["acceptedAnswers"], 3)
        self.assertEqual(report["sourceProjectionSha256"], report["russianProjectionSha256"])
        mutations = [
            ("prompt", "僕____。"), ("acceptedAnswers", ["によると"]), ("answer", "topic"),
            ("options", list(reversed(russian["exercises"][0]["options"]))),
            ("additionalCorrectOptions", [{"id": "extra", "label": "に依ると", "rationale": "Принять"}]),
        ]
        for field, value in mutations:
            changed = deepcopy(russian)
            changed["exercises"][0][field] = value
            with self.subTest(field=field):
                self.assertTrue(invoke(self, "check_set", SET, source, changed, [], available_groups())[1])
        for field, value in (("requires", ["extra"]), ("next", []), ("members", [{"exerciseId": "other"}])):
            changed = deepcopy(russian)
            changed["introductionGroups"][0][field] = value
            self.assertTrue(invoke(self, "check_set", SET, source, changed, [], available_groups())[1])
        for field, value in (("reading", "ぼく"), ("end", 2), ("word", "私")):
            changed = deepcopy(russian)
            changed["exercises"][0]["vocabulary"]["spans"][0][field] = value
            self.assertTrue(invoke(self, "check_set", SET, source, changed, [], available_groups())[1])
        changed = deepcopy(russian)
        changed["exercises"][0]["vocabulary"]["spans"] = []
        self.assertTrue(invoke(self, "check_set", SET, source, changed, [], available_groups())[1])

    def test_no_hint_exception_is_implicitly_authorized_and_retained_spans_stay(self):
        source, russian = grammar_fixture()
        span = source["exercises"][0]["vocabulary"]["spans"][0]
        for op in ("remove", "add", "replace"):
            change = {"exerciseId": "one", "op": op, "span": deepcopy(span), "reason": "Claim", "finding": "candidate"}
            self.assertTrue(invoke(self, "span_change_errors", {SET: [change]}, False))
        self.assertTrue(invoke(self, "span_change_errors", {"grammar/other.json": []}, False))
        adjusted, errors = invoke(self, "adjusted_source", SET, source, [], available_groups())
        self.assertEqual(errors, [])
        self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"], [span])
        self.assertEqual(invoke(self, "check_set", SET, source, russian, [], available_groups())[1], [])

    def test_reviewed_jaa_removal_is_exact_required_and_cannot_remove_premises(self):
        source, russian = disclosure_fixture()
        original = deepcopy(source)
        span = source["exercises"][0]["vocabulary"]["spans"][4]
        change = {"exerciseId": PREFIX + "three-hours", "op": "remove", "span": deepcopy(span),
                  "reason": "Answer-bearing inference cue in this occurrence.", "finding": "W57-L1-F02"}
        self.assertEqual(invoke(self, "span_change_errors", {SET: [change]}, False), [])
        self.assertTrue(invoke(self, "span_change_errors", {SET: []}, True))
        self.assertTrue(invoke(self, "span_change_errors", {SET: [change, change]}, True))
        restored = deepcopy(russian)
        del russian["exercises"][0]["vocabulary"]["spans"][4]
        report, errors = invoke(self, "check_set", SET, source, russian, [change], available_groups())
        self.assertEqual(errors, [])
        self.assertEqual(report["spans"], 6)
        self.assertEqual(source, original)
        self.assertTrue(invoke(self, "check_set", SET, source, restored, [change], available_groups())[1])
        self.assertTrue(invoke(self, "check_set", SET, source, russian, [], available_groups())[1])
        for index, retained in enumerate(russian["exercises"][0]["vocabulary"]["spans"]):
            with self.subTest(retained=retained["text"]):
                changed = deepcopy(russian)
                del changed["exercises"][0]["vocabulary"]["spans"][index]
                self.assertTrue(invoke(self, "check_set", SET, source, changed, [change], available_groups())[1])
                extra = deepcopy(change)
                extra["span"] = deepcopy(retained)
                self.assertTrue(invoke(self, "span_change_errors", {SET: [change, extra]}, False))
        for field, value in (("reading", "じゃ"), ("gloss", "a different source gloss")):
            changed = deepcopy(change)
            changed["span"][field] = value
            self.assertTrue(invoke(self, "check_set", SET, source, russian, [changed], available_groups())[1])
        for field in ("reason", "finding"):
            changed = deepcopy(change)
            changed[field] = ""
            self.assertTrue(invoke(self, "check_set", SET, source, russian, [changed], available_groups())[1])

    def test_jaa_exception_does_not_authorize_temporal_or_negated_evidence_removal(self):
        source, russian = disclosure_fixture()
        change = {"exerciseId": PREFIX + "three-hours", "op": "remove",
                  "span": deepcopy(source["exercises"][0]["vocabulary"]["spans"][4]),
                  "reason": "Answer-bearing inference cue.", "finding": "W57-L1-F02"}
        self.assertEqual(invoke(self, "span_change_errors", {SET: [change]}, False), [])
        controls = [
            ("museum-closed", 7, 10, "月曜日"), ("museum-closed", 15, 17, "今日"),
            ("museum-closed", 18, 21, "月曜日"), ("museum-closed", 25, 27, "今日"),
            ("museum-closed", 28, 32, "入れない"), ("rain-any-moment", 10, 13, "今にも"),
        ]
        for suffix, start, end, text in controls:
            with self.subTest(exercise=suffix, span=(start, end, text)):
                extra = deepcopy(change)
                extra.update(exerciseId=PREFIX + suffix, span={"start": start, "end": end, "text": text})
                self.assertTrue(invoke(self, "span_change_errors", {SET: [change, extra]}, False))

    def test_auxiliary_removal_preserves_all_twelve_other_walked_home_taps(self):
        source, russian = auxiliary_fixture()
        original = deepcopy(source)
        change = {"exerciseId": PREFIX + "walked-home", "op": "remove",
                  "span": deepcopy(source["exercises"][0]["vocabulary"]["spans"][10]),
                  "reason": "Coordinator-approved function segment, not an answer-bearing removal.",
                  "finding": "W57-L3-P01"}
        restored = deepcopy(russian)
        del russian["exercises"][0]["vocabulary"]["spans"][10]
        report, errors = invoke(self, "check_set", SET, source, russian, [change], available_groups())
        self.assertEqual(errors, [])
        self.assertEqual(report["spans"], 12)
        self.assertEqual(report["acceptedAnswers"], 5)
        self.assertEqual(source, original)
        self.assertTrue(invoke(self, "check_set", SET, source, restored, [change], available_groups())[1])
        self.assertTrue(invoke(self, "check_set", SET, source, russian, [], available_groups())[1])
        for index, retained in enumerate(russian["exercises"][0]["vocabulary"]["spans"]):
            with self.subTest(retained=retained["text"]):
                changed = deepcopy(russian)
                del changed["exercises"][0]["vocabulary"]["spans"][index]
                self.assertTrue(invoke(self, "check_set", SET, source, changed, [change], available_groups())[1])
                extra = deepcopy(change)
                extra["span"] = deepcopy(retained)
                self.assertTrue(invoke(self, "span_change_errors", {SET: [change, extra]}, False))
        for field, value in (("end", 53), ("reading", "しまった"), ("gloss", "a different source gloss")):
            changed = deepcopy(change)
            changed["span"][field] = value
            self.assertTrue(invoke(self, "check_set", SET, source, russian, [changed], available_groups())[1])
        changed = deepcopy(change)
        changed["exerciseId"] = PREFIX + "another-auxiliary"
        self.assertTrue(invoke(self, "span_change_errors", {SET: [changed]}, False))

    def test_final_registry_requires_both_distinct_dispositioned_occurrences_once(self):
        jaa = disclosure_fixture()[0]["exercises"][0]
        auxiliary = auxiliary_fixture()[0]["exercises"][0]
        changes = [
            {"exerciseId": jaa["id"], "op": "remove", "span": deepcopy(jaa["vocabulary"]["spans"][4]),
             "reason": "Answer-bearing inference cue.", "finding": "W57-L1-F02"},
            {"exerciseId": auxiliary["id"], "op": "remove", "span": deepcopy(auxiliary["vocabulary"]["spans"][10]),
             "reason": "Coordinator-approved function segment.", "finding": "W57-L3-P01"},
        ]
        self.assertEqual(invoke(self, "span_change_errors", {SET: changes}, True), [])
        for incomplete in ([], changes[:1], changes[1:]):
            self.assertTrue(invoke(self, "span_change_errors", {SET: incomplete}, True))
        self.assertTrue(invoke(self, "span_change_errors", {SET: changes + changes[1:]}, True))
        for op in ("add", "replace"):
            changed = deepcopy(changes)
            changed[1]["op"] = op
            self.assertTrue(invoke(self, "span_change_errors", {SET: changed}, False))

    def test_reviewed_cues_bind_current_bytes_and_complete_once_only_membership(self):
        source, russian = grammar_fixture()
        registry = [{"exerciseIds": ["one"], "cueSha256": sha256(INSERT_RU.encode()).hexdigest()}]
        self.assertEqual(invoke(self, "check_set", SET, source, russian, [], available_groups(), registry)[1], [])
        for bad in ([], registry * 2, [{"exerciseIds": ["one", "one"], "cueSha256": registry[0]["cueSha256"]}],
                    [{"exerciseIds": ["one"], "cueSha256": "0" * 64}]):
            self.assertTrue(invoke(self, "check_set", SET, source, russian, [], available_groups(), bad)[1])
        russian["exercises"][0]["translation"] += " Внимательно."
        self.assertTrue(invoke(self, "check_set", SET, source, russian, [], available_groups(), registry)[1])

    def test_owner_reversal_preserves_every_other_byte_including_following_line(self):
        source = f"[Hearsay]({TARGET}) and its continuation.\nFollowing line.\n".encode()
        base = (PHRASE + " — дополнительная тема.\nПродолжение не менять.\n").encode()
        final = base.replace(PHRASE.encode(), f"[{PHRASE}]({TARGET})".encode())
        self.assertEqual(invoke(self, "owner_errors", OWNER, source, base, final), [])
        for changed in (base, final.replace("дополнительная".encode(), "новая".encode()),
                        final.replace("Продолжение".encode(), "Изменение".encode()),
                        final + f"[{PHRASE}]({TARGET})\n".encode(),
                        final.replace(b"\n", b"\r\n")):
            self.assertTrue(invoke(self, "owner_errors", OWNER, source, base, changed))

    def test_article_keeps_ordered_japanese_headings_and_links_except_four_wrappers(self):
        omitted = ["embedded-questions-and-reports.md", "appearance-resemblance-and-impressions.md",
                   "explanations-quotations-and-endings.md", "advice-certainty-and-partial-denial.md"]
        source = "# Title\n## Sources\nらしい、とか。\n[Source](https://bunpro.jp/grammar_points/によると)\n"
        source += "".join(f"[Topic]({url})\n" for url in omitted)
        source += "[Present](basis-field-and-viewpoint.md)\n[Source](https://bunpro.jp/grammar_points/そうだ)\n"
        russian = "# Тема\n## Источники\nらしい、とか。\n[Источник](https://bunpro.jp/grammar_points/によると)\n"
        russian += "Связанная тема\n" * 4
        russian += "[Связанная тема](basis-field-and-viewpoint.md)\n[Источник](https://bunpro.jp/grammar_points/そうだ)\n"
        self.assertEqual(invoke(self, "article_errors", source, russian, {ARTICLE, OWNER}), [])
        self.assertTrue(invoke(self, "article_errors", source, russian, {ARTICLE, OWNER, "articles/" + omitted[0]}))
        self.assertTrue(invoke(self, "article_errors", source, russian, {ARTICLE}))
        for changed in (russian.replace("らしい", "ようだ"), russian.replace("## Источники", "### Источники"),
                        russian.replace("https://bunpro.jp", "https://example.com"),
                        russian + "[Ссылка](embedded-questions-and-reports.md)\n"):
            self.assertTrue(invoke(self, "article_errors", source, changed, {ARTICLE, OWNER}))

    def test_a_fourth_runtime_file_or_historical_checker_is_outside_the_wave(self):
        self.assertEqual(invoke(self, "outside_scope", [*RUNTIME, CUES, "manifest.json",
                                                       "docs/grammar-vocabulary-review.json", "tools/test_w57_closure.py"]), [])
        self.assertEqual(invoke(self, "outside_scope", ["words/訳.md", "tools/grammar_vocabulary.py",
                                                       "docs/translation-batches/w55-closure-check.py"]),
                         ["docs/translation-batches/w55-closure-check.py", "tools/grammar_vocabulary.py", "words/訳.md"])

    def test_raw_lf_size_blob_and_newline_binding_domains_are_not_interchangeable(self):
        raw = b"one\r\ntwo\n"
        binding = {"gitBlob": "a" * 40, "rawSha256": sha256(raw).hexdigest(),
                   "lfSha256": sha256(b"one\ntwo\n").hexdigest(), "rawBytes": 9,
                   "lines": 2, "CRLF": 1, "bareLF": 1}
        self.assertEqual(invoke(self, "binding_errors", binding, raw, "a" * 40), [])
        for field, value in (("gitBlob", "b" * 40), ("rawSha256", binding["lfSha256"]),
                             ("rawBytes", 8), ("CRLF", 0), ("bareLF", 2), ("lines", 1)):
            changed = dict(binding, **{field: value})
            self.assertTrue(invoke(self, "binding_errors", changed, raw, "a" * 40))


def scope_fixture():
    return {
        "sourceCommit": SOURCE, "intakeBaselineCommit": BASE,
        "authoringBaselineCommit": BASE, "publicationBaselineCommit": None,
        "runtimePaths": list(RUNTIME), "newPaths": list(NEW), "ownerPaths": [OWNER], "postW55OwnerPaths": [],
        "w55LearnerAcceptedRevision": None, "w55TechnicalClearedRevision": None, "w55MergeCommit": None,
        "w50RuntimePaths": [f"words/w50-{n}.md" for n in range(100)],
        "w52RuntimePaths": [f"words/w52-{n}.md" for n in range(100)],
        "w54PrecursorRuntimePaths": [f"words/w54-{n}.md" for n in range(9)],
        "w55RuntimePaths": ["grammar/tendency-noun-suffixes.json", "articles/tendency-and-noun-suffixes.md",
                            "articles/ease-methods-and-descriptive-forms.md"],
        "formalNounCardReservation": [f"words/formal-{n}.md" for n in range(20)],
    }


def provenance_fixture():
    reviewer, revision, tree = "independent-reviewer", "a" * 40, "b" * 40
    registry = {"reviewer": reviewer, "reviewedRevision": revision, "reviewedTree": tree, "sets": {SET: []}}
    registry_path = "docs/translation-batches/w57-reviewer-cues-001.json"
    proposal_path = "docs/translation-batches/w57-vocabulary-proposal-001.json"
    evidence = "docs/translation-batches/w57-learner-review-001.md"
    resolution = "docs/translation-batches/w57-controller-resolution-001.json"
    proposal, raw_registry = encoded({"reviewer": reviewer, "exercises": []}), encoded(registry)
    pin = {"reviewer": reviewer, "revision": revision, "tree": tree,
           "proposalSha256": sha256(proposal).hexdigest(), "cueRegistrySha256": sha256(raw_registry).hexdigest()}
    receipt = {"status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE,
               "cueReview": CUES, "reviewedRevision": revision, "reviewedTree": tree,
               "reviewEvidence": [evidence], "controllerResolution": resolution,
               "proposal": {"path": proposal_path, "rawBytes": len(proposal), "rawSha256": pin["proposalSha256"]}}
    cues = {**registry, "reviewEvidence": [evidence, registry_path],
            "derivedFrom": {"path": registry_path, "rawSha256": pin["cueRegistrySha256"]}}
    files = {path: b"reviewed Russian bytes" for path in RUNTIME}
    reviewed = {"revision": revision, "tree": tree, "ancestor": True, "files": dict(files)}
    artifacts = {evidence: b"review", resolution: b"{}", proposal_path: proposal, registry_path: raw_registry}
    return receipt, cues, artifacts, reviewed, files, pin


def snapshot_git_fixture():
    commit, tree = "1" * 40, "2" * 40
    source, _ = grammar_fixture()
    omitted = ["embedded-questions-and-reports.md", "appearance-resemblance-and-impressions.md",
               "explanations-quotations-and-endings.md", "advice-certainty-and-partial-denial.md"]
    urls = [*omitted, "basis-field-and-viewpoint.md"]
    raw = {SET: encoded(source), ARTICLE: "".join(f"[Topic]({url})\n" for url in urls).encode(),
           OWNER: b"Source owner\n"}
    owner = b"Reviewed owner\n"
    scope = scope_fixture()

    def binding(path, value, revision, repository):
        return {"path": path, "revision": revision, "repository": repository,
                "gitBlob": sha1(f"blob {len(value)}\0".encode() + value).hexdigest(),
                "rawSha256": sha256(value).hexdigest(), "lfSha256": sha256(value).hexdigest(),
                "rawBytes": len(value), "lines": len(value.splitlines()),
                "CRLF": 0, "bareLF": value.count(b"\n")}

    scope.update(
        sourceBindings={path: binding(path, value, SOURCE, "stop-cran/learning-japanese")
                        for path, value in raw.items()},
        ownerBindings={OWNER: binding(OWNER, owner, BASE, "stop-cran/learning-japanese-ru")},
        sourceCounts={"exercises": 1, "spans": 1, "vocabularyObjects": 1, "wordLinks": 0,
                      "constructions": 1, "relationships": 1, "groups": 8, "cuePartitions": 1,
                      "singletons": 1, "acceptedAnswers": 3, "distinctAcceptedAnswers": 3,
                      "ordinaryOptions": 2, "extraCorrectOptions": 0, "next": 17},
        cuePartitions=[{"sourceCue": INSERT_EN, "exerciseIds": ["one"]}],
        effectiveRequires={PREFIX + suffix: [] for suffix in
                           ("source", "sou", "endings", "datte", "naming", "topic", "kato", "cleft")},
        articleLinks=urls, articleOmissions=sorted(omitted),
    )
    replies = {
        ("rev-parse", "--verify", commit + "^{commit}"): commit.encode(),
        ("rev-parse", "--verify", commit + "^{tree}"): tree.encode(),
        ("rev-parse", "--verify", tree + "^{tree}"): tree.encode(),
        ("merge-base", BASE, BASE): BASE.encode(),
        ("merge-base", BASE, commit): BASE.encode(),
        ("ls-tree", "-r", "--name-only", "-z", BASE): (OWNER + "\0").encode(),
        ("show", f"{BASE}:{OWNER}"): owner,
        ("rev-parse", f"{BASE}:{OWNER}"): scope["ownerBindings"][OWNER]["gitBlob"].encode(),
    }
    for reference in (commit, tree):
        replies["ls-tree", "-r", "--name-only", "-z", reference] = (CHECK["SCOPE"] + "\0" + OWNER + "\0").encode()
    for path, value in raw.items():
        replies["show", f"{SOURCE}:{path}"] = value
        replies["rev-parse", f"{SOURCE}:{path}"] = scope["sourceBindings"][path]["gitBlob"].encode()

    def git(*args):
        if args in (("show", f"{commit}:{CHECK['SCOPE']}"), ("show", f"{tree}:{CHECK['SCOPE']}")):
            return encoded(scope)
        if args not in replies:
            raise AssertionError(f"Unexpected Git object query: {args}")
        return replies[args]

    return commit, tree, scope, replies, git


class W57TreeSnapshots(unittest.TestCase):
    def run_cli(self, args, git):
        output, errors = StringIO(), StringIO()
        with patch.dict(CHECK["main"].__globals__, {"git": git}), redirect_stdout(output), redirect_stderr(errors):
            try:
                code = CHECK["main"](args)
            except SystemExit as exc:
                code = exc.code
        return code, json.loads(output.getvalue()) if output.getvalue() else None, errors.getvalue()

    def test_tree_preflight_binds_source_without_inventing_commit_ancestry(self):
        _, tree, scope, _, git = snapshot_git_fixture()
        code, result, _ = self.run_cli(["--preflight", "--tree", tree], git)
        self.assertEqual(code, 0)
        self.assertIsNone(result["revision"])
        self.assertEqual(result["tree"], tree)
        self.assertEqual(result["snapshotKind"], "tree")
        self.assertFalse(result["candidateAncestryChecked"])
        self.assertTrue(result["verifiedContract"])
        scope["sourceBindings"][SET]["rawSha256"] = "0" * 64
        code, result, _ = self.run_cli(["--preflight", "--tree", tree], git)
        self.assertEqual(code, 1)
        self.assertFalse(result["verifiedContract"])
        self.assertTrue(result["errors"])

    def test_commit_preflight_still_rejects_an_unrelated_candidate(self):
        commit, tree, _, replies, git = snapshot_git_fixture()
        code, result, _ = self.run_cli(["--preflight", "--revision", commit], git)
        self.assertEqual(code, 0)
        self.assertEqual(result["revision"], commit)
        self.assertIn("tree", result)
        self.assertEqual(result["tree"], tree)
        self.assertTrue(result["candidateAncestryChecked"])
        replies["merge-base", BASE, commit] = b"3" * 40
        code, result, _ = self.run_cli(["--preflight", "--revision", commit], git)
        self.assertEqual(code, 1)
        self.assertFalse(result["verifiedContract"])

    def test_tree_runtime_does_not_bypass_the_author_gate(self):
        _, tree, _, _, git = snapshot_git_fixture()
        code, result, _ = self.run_cli(["--tree", tree], git)
        self.assertEqual(code, 1)
        self.assertIn("runtime requires the coordinator-confirmed immutable w55LearnerAcceptedRevision",
                      result["errors"])
        self.assertFalse(result["verifiedLedger"])

    def test_tree_snapshot_cannot_authorize_adoption(self):
        _, tree, _, _, git = snapshot_git_fixture()
        code, _, errors = self.run_cli(["--ledger", "--tree", tree], git)
        self.assertEqual(code, 2)
        self.assertIn("committed snapshot", errors)
        with self.assertRaisesRegex(ValueError, "committed snapshot"):
            CHECK["snapshot"](tree, ledger=True, tree_only=True)


class W57Adoption(unittest.TestCase):
    def test_scope_reservations_and_exact_runtime_boundary_are_checked(self):
        scope = scope_fixture()
        self.assertEqual(invoke(self, "scope_errors", scope), [])
        for field in ("w50RuntimePaths", "w52RuntimePaths", "w54PrecursorRuntimePaths",
                      "w55RuntimePaths", "formalNounCardReservation"):
            for bad in (scope[field][:-1], [OWNER, *scope[field][1:]], [scope[field][1], *scope[field][1:]]):
                changed = deepcopy(scope)
                changed[field] = bad
                self.assertTrue(invoke(self, "scope_errors", changed))
        for field, bad in (("runtimePaths", [*RUNTIME, "words/訳.md"]), ("sourceCommit", "main"),
                           ("ownerPaths", []), ("postW55OwnerPaths", [OWNER])):
            changed = deepcopy(scope)
            changed[field] = bad
            self.assertTrue(invoke(self, "scope_errors", changed))

    def test_preflight_does_not_authorize_authoring_review_or_adoption(self):
        scope = scope_fixture()
        self.assertEqual(invoke(self, "phase_errors", scope, "preflight"), [])
        self.assertTrue(invoke(self, "phase_errors", scope, "runtime"))
        self.assertTrue(invoke(self, "phase_errors", scope, "learner"))
        self.assertTrue(invoke(self, "phase_errors", scope, "ledger"))
        scope["w55LearnerAcceptedRevision"] = "a" * 40
        self.assertEqual(invoke(self, "phase_errors", scope, "runtime"), [])
        self.assertTrue(invoke(self, "phase_errors", scope, "learner"))
        scope["w55TechnicalClearedRevision"] = "b" * 40
        self.assertEqual(invoke(self, "phase_errors", scope, "learner"), [])
        self.assertTrue(invoke(self, "phase_errors", scope, "ledger"))
        scope.update(w55MergeCommit="c" * 40, publicationBaselineCommit="d" * 40)
        self.assertEqual(invoke(self, "phase_errors", scope, "ledger"), [])
        scope["w55MergeCommit"] = "main"
        self.assertTrue(invoke(self, "phase_errors", scope, "ledger"))
        self.assertTrue(invoke(self, "phase_errors", scope, "unknown"))

    def test_omission_counts_measure_reading_values_not_category_keys(self):
        rows = [
            {"omittedOptionalLinks": ["one.md", "two.md"], "omittedQuizExclusions": ["一"],
             "omittedQuizReadings": {"quizKunyomi": ["ひた.す", "ひた.る"]}},
            {"omittedOptionalLinks": ["three.md"], "omittedQuizExclusions": ["二", "三"],
             "omittedQuizReadings": {"quizOnyomi": ["セン"], "quizKunyomi": ["あさ.い"]}},
            {"omittedQuizReadings": {"quizOnyomi": []}}, {},
        ]
        self.assertEqual(invoke(self, "omission_counts", rows),
                         {"omittedOptionalLinks": [3, 2], "omittedQuizExclusions": [3, 2], "omittedQuizReadings": [4, 2]})

    def test_tree_bound_predecessor_clearance_needs_no_invented_commit(self):
        scope = scope_fixture()
        scope.update(w55LearnerAcceptedRevision="a" * 40, w55TechnicalClearedTree="b" * 40)
        self.assertEqual(invoke(self, "phase_errors", scope, "learner"), [])
        self.assertTrue(invoke(self, "phase_errors", scope, "ledger"))
        scope.update(w55MergeCommit="c" * 40, publicationBaselineCommit="d" * 40)
        self.assertEqual(invoke(self, "phase_errors", scope, "ledger"), [])

    def test_explicit_invalid_clearance_tree_cannot_fall_back_to_a_revision(self):
        scope = scope_fixture()
        scope.update(w55LearnerAcceptedRevision="a" * 40, w55TechnicalClearedRevision="b" * 40,
                     w55MergeCommit="c" * 40, publicationBaselineCommit="d" * 40)
        for tree in (None, "", "main", "b" * 39, 123):
            with self.subTest(tree=tree):
                scope["w55TechnicalClearedTree"] = tree
                self.assertTrue(invoke(self, "phase_errors", scope, "learner"))
                self.assertTrue(invoke(self, "phase_errors", scope, "ledger"))

    def test_tracking_retains_history_and_appends_only_new_objects_in_order(self):
        old = {"schemaVersion": 1, "records": [
            {"path": "words/既存.md", "reviewStatus": "accepted"},
            {"path": OWNER, "sourceCommit": "old-source", "sourceRawSha256": "old-raw",
             "sourceSha256": "old-lf", "coverage": "complete", "reviewStatus": "accepted",
             "adaptations": ["Old adaptation"], "reviewEvidence": ["Old review"],
             "omittedOptionalLinks": [TARGET, "another-topic.md"]},
        ]}
        new, inputs = deepcopy(old), {}
        new["records"][1]["adaptations"].append("One wrapper")
        new["records"][1]["reviewEvidence"].append(ACCEPTED)
        for path in RUNTIME:
            source, russian = ("source:" + path).encode(), ("русский:" + path).encode()
            omissions = ["another-topic.md"] if path == OWNER else []
            inputs[path] = (source, russian, omissions)
            row = new["records"][1] if path == OWNER else {"path": path, "reviewEvidence": [ACCEPTED]}
            row.update(coverage="complete", reviewStatus="accepted", ruRawSha256=sha256(russian).hexdigest(),
                       ruGitRawSha256=sha256(russian).hexdigest(), ruSha256=sha256(russian).hexdigest(),
                       omittedOptionalLinks=omissions)
            if path in NEW:
                row.update(sourceCommit=SOURCE, sourceRawSha256=sha256(source).hexdigest(),
                           sourceSha256=sha256(source).hexdigest())
                new["records"].append(row)
        self.assertEqual(invoke(self, "ledger_errors", old, new, inputs), [])
        for index, field, value in ((0, "reviewStatus", "pending"), (1, "sourceCommit", SOURCE),
                                    (1, "reviewEvidence", [ACCEPTED]), (2, "ruRawSha256", "stale"),
                                    (1, "omittedOptionalLinks", [])):
            changed = deepcopy(new)
            changed["records"][index][field] = value
            self.assertTrue(invoke(self, "ledger_errors", old, changed, inputs))
        changed = deepcopy(new)
        changed["records"][-2:] = list(reversed(changed["records"][-2:]))
        self.assertTrue(invoke(self, "ledger_errors", old, changed, inputs))
        changed = deepcopy(new)
        changed["schemaVersion"] = 2
        self.assertTrue(invoke(self, "ledger_errors", old, changed, inputs))

    def test_review_pin_requires_actual_reviewed_learner_bytes_and_committed_evidence(self):
        args = provenance_fixture()
        self.assertEqual(invoke(self, "provenance_errors", *args), [])
        self.assertTrue(invoke(self, "provenance_errors", *args[:-1], None))
        for field, value in (("revision", "c" * 40), ("tree", "d" * 40), ("ancestor", False)):
            changed = deepcopy(args)
            changed[3][field] = value
            self.assertTrue(invoke(self, "provenance_errors", *changed))
        changed = deepcopy(args)
        changed[4][ARTICLE] = b"unreviewed revision"
        self.assertTrue(invoke(self, "provenance_errors", *changed))
        changed = deepcopy(args)
        del changed[2][changed[0]["reviewEvidence"][0]]
        self.assertTrue(invoke(self, "provenance_errors", *changed))
        changed = deepcopy(args)
        changed[2][changed[0]["proposal"]["path"]] = b"{}"
        self.assertTrue(invoke(self, "provenance_errors", *changed))

    def test_derived_registry_itself_must_name_the_independent_reviewer_revision_and_tree(self):
        args = provenance_fixture()
        registry_path = args[1]["derivedFrom"]["path"]
        for field, value in (("reviewer", "author"), ("reviewedRevision", "c" * 40), ("reviewedTree", "d" * 40)):
            changed = deepcopy(args)
            registry = json.loads(changed[2][registry_path])
            registry[field] = value
            raw = encoded(registry)
            changed[2][registry_path] = raw
            changed[5]["cueRegistrySha256"] = sha256(raw).hexdigest()
            changed[1]["derivedFrom"]["rawSha256"] = sha256(raw).hexdigest()
            self.assertTrue(invoke(self, "provenance_errors", *changed))

    def test_acceptance_covers_exactly_three_current_runtime_bindings(self):
        records = {path: {"sourceCommit": SOURCE, "ruRawSha256": sha256(path.encode()).hexdigest()} for path in RUNTIME}
        receipt = {"records": deepcopy(records)}
        self.assertEqual(invoke(self, "acceptance_errors", receipt, records), [])
        receipt["records"][ARTICLE]["ruRawSha256"] = "stale"
        self.assertTrue(invoke(self, "acceptance_errors", receipt, records))
        receipt = {"records": deepcopy(records)}
        receipt["records"]["words/訳.md"] = {}
        self.assertTrue(invoke(self, "acceptance_errors", receipt, records))


if __name__ == "__main__":
    unittest.main()
