"""Hermetic controls for W57's operation, omission and exact-review boundaries."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest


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


def cue_rows(rows):
    source = {"exercises": [
        {"id": identity, "relationship": relation, "translation": en,
         "acceptedAnswers": answers, "options": [{"label": value} for value in labels]}
        for identity, relation, en, ru, answers, labels in rows]}
    russian = deepcopy(source)
    for exercise, row in zip(russian["exercises"], rows):
        exercise["translation"] = row[3]
    return source, russian


class W57Cues(unittest.TestCase):
    def test_insertion_preserves_both_operands_and_recognized_variants(self):
        source, russian = grammar_fixture()
        self.assertEqual(invoke(self, "cue_problems", SET, source, russian), [])
        for old, new in (("Вставьте", "Образуйте"), ("перед пропуском", "после пропуска"),
                         ("источник сведений", "место"), ("тему действия", "признак предмета"),
                         ("написания принимаются", "написания запрещены")):
            changed = deepcopy(russian)
            changed["exercises"][0]["translation"] = INSERT_RU.replace(old, new)
            with self.subTest(old=old):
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
        self.assertEqual(invoke(self, "span_change_errors", {SET: []}, True), [])
        span = source["exercises"][0]["vocabulary"]["spans"][0]
        for op in ("remove", "add", "replace"):
            change = {"exerciseId": "one", "op": op, "span": deepcopy(span), "reason": "Claim", "finding": "candidate"}
            self.assertTrue(invoke(self, "span_change_errors", {SET: [change]}, False))
        self.assertTrue(invoke(self, "span_change_errors", {"grammar/other.json": []}, False))
        adjusted, errors = invoke(self, "adjusted_source", SET, source, [], available_groups())
        self.assertEqual(errors, [])
        self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"], [span])
        self.assertEqual(invoke(self, "check_set", SET, source, russian, [], available_groups())[1], [])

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
