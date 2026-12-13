"""Hermetic W59 quantity operations, exact wrappers and fragment boundaries."""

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
SCRIPT = ROOT / "docs/translation-batches/w59-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
BASE = "1e036f0c95f55d5ebec6dffeece0ee0459e23f30"
DEGREE = "grammar/degree-and-polarity.json"
MEANS = "grammar/means-and-scope.json"
ZUTSU = "grammar/quantity-zutsu.json"
SETS = (DEGREE, MEANS, ZUTSU)
ARTICLE = "articles/quantity-ranges-and-frequency.md"
LISTING = "articles/japanese-listing-and-examples.md"
NUMBERS = "articles/numbers-and-counters.md"
NEW = (ARTICLE, *SETS)
OWNERS = (LISTING, NUMBERS)
RUNTIME = (*NEW, *OWNERS)
TARGET = "quantity-ranges-and-frequency.md"
SCOPE = "docs/translation-batches/w59-grammar-scope.json"
CHANGES = "docs/translation-batches/w59-span-changes.json"
CUES = "docs/translation-batches/w59-cue-review.json"
ACCEPTED = "docs/translation-batches/w59-grammar-reviewed-source.json"
READONLY = ("words/あまり.md", "words/全然.md", "words/ほとんど.md", "words/以内.md")

JUDGMENT_EN = (
    "From the Japanese text alone, judge the claim: 言える（いえる, supported） or "
    "言えない（いえない, not established）. An unestablished claim need not be false."
)
JUDGMENT_RU = (
    "Определите только по японскому тексту, подтверждается ли утверждение: "
    "言える（いえる, подтверждается） или 言えない（いえない, не подтверждено）. "
    "Неподтверждённое утверждение не обязательно ложно."
)
NUMERIC_EN = (
    "Interpret the Japanese report; count only the activity it describes. Type the requested number "
    "in Arabic digits only, without a unit. "
)
NUMERIC_RU = (
    "Определите количество только для описанного действия. Введите число только арабскими цифрами, "
    "без единицы измерения. "
)
IMPLICATION_EN = (
    "Does the stated claim necessarily follow from the Japanese report? Use the external label "
    "言える（いえる）, follows, or 言えない（いえない）, not established; kana is accepted. "
    "'Not established' does not automatically mean the opposite is true. Claim: "
)
IMPLICATION_RU = (
    "Определите, обязательно ли утверждение следует из японского сообщения. Используйте метку "
    "言える（いえる） — следует, или 言えない（いえない） — не подтверждено; принимается кана. "
    "Неподтверждённость не означает, что противоположное верно. Утверждение: "
)


def invoke(test, name, *args, **kwargs):
    test.assertTrue(name in CHECK, f"W59 {name} behavior has not been implemented")
    return CHECK[name](*args, **kwargs)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def cue_fixture(rows):
    source = {"exercises": [
        {"id": identity, "relationship": relation, "translation": en,
         "options": [{"label": value} for value in labels], "acceptedAnswers": accepted}
        for identity, relation, en, _, labels, accepted in rows]}
    russian = deepcopy(source)
    for e, row in zip(russian["exercises"], rows):
        e["translation"] = row[3]
    return source, russian


def grammar_fixture(identity="one", cue=JUDGMENT_EN, accepted=None):
    span = {"start": 0, "end": 1, "text": "本", "reading": "ほん",
            "headword": "本", "gloss": "book"}
    return {
        "schemaVersion": 1, "id": "test", "title": "Title",
        "constructions": [{"id": "yes", "label": "Supported"}],
        "relationships": [{"id": "interpret", "label": "Interpret", "constructions": ["yes"]}],
        "introductionGroups": [
            {"id": "group", "label": "Read", "requires": [], "next": [],
             "facets": [{"id": "yes", "label": "Supported"}],
             "members": [{"exerciseId": identity, "exampleKey": "scene", "facetId": "yes"}]}],
        "exercises": [
            {"id": identity, "jlpt": None, "relationship": "interpret", "target": "yes",
             "prompt": "本。____", "translation": cue, "answer": "yes",
             "acceptedAnswers": accepted or ["言える", "いえる"],
             "options": [{"id": "yes", "label": "言える", "rationale": "It follows."},
                         {"id": "no", "label": "言えない", "rationale": "It does not follow."}],
             "evidence": "Text", "explanation": "Explanation",
             "vocabulary": {"schemaVersion": 1, "promptSha256": sha256("本。____".encode()).hexdigest(), "spans": [span]}}]}


class W59CueOperations(unittest.TestCase):
    def check_mutations(self, path, rows, mutations):
        en, ru = cue_fixture(rows)
        self.assertEqual(invoke(self, "cue_problems", path, en, ru), [])
        for index, old, new in mutations:
            bad = deepcopy(ru)
            self.assertIn(old, bad["exercises"][index]["translation"])
            bad["exercises"][index]["translation"] = bad["exercises"][index]["translation"].replace(old, new)
            with self.subTest(old=old, new=new):
                self.assertTrue(invoke(self, "cue_problems", path, en, bad))

    def test_degree_force_retains_zero_complete_denial_and_recognized_alternatives(self):
        self.check_mutations(DEGREE, [
            ("force", "negative-force",
             "Insert only あまり (also あんまり) or 全然（ぜんぜん）. Describe the context literally; if it states zero, "
             "make the complete denial explicit, not an understatement. Recognized spellings are accepted.",
             "Вставьте только あまり (также あんまり) или 全然（ぜんぜん）. Буквально опишите контекст; если количество "
             "нулевое, явно выразите полное отрицание, а не преуменьшение. Принимаются признанные варианты написания.",
             ["あまり", "全然"], ["あまり", "あんまり", "余り", "餘り"])
        ], [(0, "Вставьте", "Переведите"), (0, "полное отрицание", "ограниченную степень"),
            (0, "а не преуменьшение", "преуменьшение"), (0, "あんまり", "あまり"),
            (0, "Принимаются признанные варианты написания", "Ответьте как удобно")])

    def test_degree_polarity_copies_supplied_forms_without_repeating_hotondo(self):
        self.check_mutations(DEGREE, [
            ("copy", "predicate-polarity",
             "Complete the statement using 食べました or 食べませんでした. Copy one supplied completion, in its printed "
             "spelling or hiragana. Insert only the missing verb; do not repeat ほとんど.",
             "Вставьте 食べました или 食べませんでした. Скопируйте один из данных вариантов в напечатанном написании "
             "или хираганой. Вставьте только пропущенный глагол; не повторяйте ほとんど.",
             ["食べました", "食べませんでした"], ["食べました", "たべました"])
        ], [(0, "Скопируйте", "Измените"), (0, "хираганой", "катаканой"),
            (0, "не повторяйте", "повторяйте"), (0, "食べませんでした", "食べなかった"),
            (0, "только пропущенный глагол", "всё предложение")])

    def test_interpretation_labels_are_symmetric_and_unestablished_is_not_false(self):
        for path, relation in ((DEGREE, "interpret"), (MEANS, "means")):
            self.check_mutations(path, [
                ("claim", relation, JUDGMENT_EN, JUDGMENT_RU, ["言える", "言えない"], ["言える", "いえる"])
            ], [(0, "не обязательно ложно", "обязательно ложно"), (0, "言える（いえる", "言えた（いえた"),
                (0, "только по японскому тексту", "по общим знаниям"),
                (0, "言えない（いえない, не подтверждено）", "言えない（いえない, неверно）")])

    def test_numeric_unit_and_total_questions_keep_the_counted_objects_and_digit_only_boundary(self):
        definitions = [
            ("stickers-unit", "unit-amount", "How many stickers did one child receive?",
             "Сколько наклеек получил один ребёнок?", ["2"]),
            ("stickers-total", "whole-total", "How many stickers were distributed to all three children in total?",
             "Сколько наклеек получили все трое детей в сумме?", ["6"]),
            ("containers-unit", "unit-amount", "How many milliliters went into one container?",
             "Сколько миллилитров налили в одну ёмкость?", ["100"]),
            ("containers-total", "whole-total", "How many milliliters went into the two containers altogether?",
             "Сколько миллилитров налили в две ёмкости всего?", ["200"]),
            ("reading-days-unit", "unit-amount", "How many new pages were read in one day?",
             "Сколько новых страниц прочитано за один день?", ["3"]),
            ("reading-days-total", "whole-total", "How many new pages were read over the whole four days?",
             "Сколько новых страниц прочитано за все четыре дня?", ["12"]),
            ("entry-groups-unit", "unit-amount", "Each student enters exactly once. How many students are in each entering group?",
             "Каждый студент входит ровно один раз. Сколько студентов в каждой входящей группе?", ["2"]),
            ("entry-groups-total", "whole-total", "Each student enters exactly once. How many entering groups make up all ten students?",
             "Каждый студент входит ровно один раз. Сколько входящих групп составляют все десять студентов?", ["5"]),
        ]
        rows = [("quantity-zutsu-" + suffix, "amounts", NUMERIC_EN + en, NUMERIC_RU + ru, accepted, accepted)
                for suffix, _, en, ru, accepted in definitions]
        self.check_mutations(ZUTSU, rows, [
            (0, "только арабскими цифрами", "словами"), (0, "без единицы измерения", "с единицей измерения"),
            (0, "только для описанного действия", "для любых действий"),
            (0, "один ребёнок", "все дети"), (1, "все трое детей в сумме", "один ребёнок"),
            (2, "миллилитров", "литров"), (3, "две ёмкости всего", "одну ёмкость"),
            (4, "новых страниц", "книг"), (5, "все четыре дня", "один день"),
            (6, "ровно один раз", "сколько угодно раз"), (7, "Сколько входящих групп", "Сколько студентов")])

    def test_zutsu_claim_is_preserved_even_when_it_is_not_established(self):
        rows = [
            ("quantity-zutsu-stickers-follows", "implications",
             IMPLICATION_EN + "Each child received two stickers.",
             IMPLICATION_RU + "Каждый ребёнок получил две наклейки.", ["言える", "言えない"], ["言える", "いえる"]),
            ("quantity-zutsu-stickers-not-established", "implications",
             IMPLICATION_EN + "ずつ proves that all three children received their stickers at the same instant.",
             IMPLICATION_RU + "ずつ доказывает, что все трое детей получили наклейки одновременно.",
             ["言える", "言えない"], ["言えない", "いえない"]),
            ("quantity-zutsu-finished-photos-not-established", "implications",
             IMPLICATION_EN + "The job must still be unfinished because the report uses ずつ.",
             IMPLICATION_RU + "Работа обязательно всё ещё не закончена, поскольку в сообщении есть ずつ.",
             ["言える", "言えない"], ["言えない", "いえない"]),
            ("quantity-zutsu-timer-increments-follows", "implications",
             IMPLICATION_EN + "The timer's set duration increased by six minutes in total.",
             IMPLICATION_RU + "Установленное время таймера увеличилось на шесть минут в сумме.",
             ["言える", "言えない"], ["言える", "いえる"]),
            ("quantity-zutsu-spring-warming-follows", "implications",
             IMPLICATION_EN + "The town became warmer through small increments.",
             IMPLICATION_RU + "В городе теплело постепенно, небольшими шагами.",
             ["言える", "言えない"], ["言える", "いえる"]),
            ("quantity-zutsu-spring-warming-not-established", "implications",
             IMPLICATION_EN + "The town's overall increase in warmth must have been small.",
             IMPLICATION_RU + "Общее потепление в городе обязательно было небольшим.",
             ["言える", "言えない"], ["言えない", "いえない"]),
            ("quantity-zutsu-finished-photos-follows", "implications",
             IMPLICATION_EN + "The photographs were organized in small amounts, and the whole job was finished yesterday.",
             IMPLICATION_RU + "Фотографии разбирали понемногу, и вся работа была закончена вчера.",
             ["言える", "言えない"], ["言える", "いえる"]),
            ("quantity-zutsu-timer-increments-not-established", "implications",
             IMPLICATION_EN + "A total increase of six minutes means the change happened in one adjustment.",
             IMPLICATION_RU + "Общая прибавка в шесть минут означает, что настройку изменили за один раз.",
             ["言える", "言えない"], ["言えない", "いえない"]),
        ]
        self.check_mutations(ZUTSU, rows, [
            (0, "Утверждение: Каждый ребёнок получил две наклейки.", "Утверждение: Проверьте текст."),
            (1, "одновременно", "в разное время"), (1, "принимается кана", "кана запрещена"),
            (1, "не означает, что противоположное верно", "означает, что противоположное верно"),
            (2, "всё ещё не закончена", "уже закончена"), (3, "шесть", "две"),
            (4, "постепенно, небольшими шагами", "сразу"),
            (5, "Общее", "Местное"), (6, "вчера", "завтра"),
            (7, "за один раз", "в несколько приёмов")])

    def test_global_partition_membership_catches_cross_set_drift_that_counts_miss(self):
        en = {DEGREE: grammar_fixture("a"), MEANS: grammar_fixture("b")}
        ru = deepcopy(en)
        for data in ru.values():
            data["exercises"][0]["translation"] = JUDGMENT_RU
        self.assertEqual(invoke(self, "cue_partition_errors", en, ru), [])
        ru[MEANS]["exercises"][0]["translation"] += " "
        self.assertTrue(invoke(self, "cue_partition_errors", en, ru))
        ru[MEANS]["exercises"][0]["translation"] = JUDGMENT_RU
        extra = deepcopy(ru[DEGREE]["exercises"][0])
        extra["id"] = "unregistered"
        ru[DEGREE]["exercises"].append(extra)
        self.assertTrue(invoke(self, "cue_partition_errors", en, ru))

    def test_global_distinct_counts_do_not_sum_per_set_unions(self):
        data = {DEGREE: grammar_fixture("a", accepted=["a", "b"]),
                MEANS: grammar_fixture("b", accepted=["a", "c"])}
        counts = invoke(self, "source_counts", data)
        self.assertEqual(counts["acceptedOccurrences"], 4)
        self.assertEqual(counts["sumPerSetDistinctAccepted"], 4)
        self.assertEqual(counts["globalDistinctAccepted"], 3)
        self.assertEqual(counts["sumPerSetCuePartitions"], 2)
        self.assertEqual(counts["globalDistinctCues"], 1)
        self.assertEqual(counts["singletonCues"], 2)


RU_ARTICLE = (
    "# Количество\n"
    "## 7. Распределение и приращения\n"
    "ずつ。\n"
    "## 8. Степень и полярность\n"
    "## 9. Часть и остаток\n"
    "## 13. Возвращение после перерыва\n"
)
RU_NUMBERS = "## Следующий этап: группы разрядов, дроби и неточные количества\n"
OWNER_PHRASES = {
    LISTING: ["Тема количества, диапазонов и частотности"],
    NUMBERS: ["отдельный грамматический разбор", "разбора распределения и постепенного изменения",
              "самостоятельного определения этой величины", "Возвращение после перерыва"],
}
OWNER_HREFS = {
    LISTING: [TARGET],
    NUMBERS: [TARGET, TARGET + "#7-распределение-и-приращения", TARGET + "#9-часть-и-остаток",
              TARGET + "#13-возвращение-после-перерыва"],
}


def article_fixture():
    omissions = [
        "comparisons-change-and-degree.md",
        "only-and-unexpected-inclusion.md",
        "koto-wake-and-formal-nouns.md#practicing-quantities-and-action-patterns",
        "koto-wake-and-formal-nouns.md#common-formal-nouns-and-close-grammatical-neighbors",
        "noun-descriptions-and-activities.md",
        "noni-and-concessive-contrasts.md",
        "comparisons-change-and-degree.md#一番-identify-the-set-before-choosing-its-maximum",
        "koto-wake-and-formal-nouns.md#practicing-quantities-and-action-patterns",
        "focus-limits-and-intervals.md",
        "adverbs-with-negative-endings.md",
    ]
    source = "# Quantity\n## 7. Distribution and increments\nずつ。\n## 8. Degree and polarity in context\n"
    source += "## 9. A part and the amount left\n## 13. Returning after a gap\n"
    source += "[Degree](#8-degree-and-polarity-in-context)\n[Distribution](#7-distribution-and-increments)\n"
    source += "[Counts](numbers-and-counters.md#intermediate-quantities-grouping-fractions-and-uncertain-amounts)\n"
    source += "[Card](../words/全然.md)\n[Source](https://example.org/grammar)\n"
    source += "".join(f"[Related]({url})\n" for url in omissions)
    russian = RU_ARTICLE
    russian += "[Степень](#8-степень-и-полярность)\n[Распределение](#7-распределение-и-приращения)\n"
    russian += "[Числа](numbers-and-counters.md#следующий-этап-группы-разрядов-дроби-и-неточные-количества)\n"
    russian += "[Карточка](../words/全然.md)\n[Источник](https://example.org/grammar)\n"
    russian += "Связанная тема\n" * len(omissions)
    return source, russian, {ARTICLE, NUMBERS, "words/全然.md"}, omissions


class W59ScopeAndLinks(unittest.TestCase):
    def test_unapproved_hint_change_is_rejected_without_mutating_source(self):
        source = grammar_fixture()
        change = {"exerciseId": "one", "op": "remove", "span": source["exercises"][0]["vocabulary"]["spans"][0],
                  "finding": "candidate-only", "reason": "Not approved"}
        before = deepcopy(source)
        adjusted, errors = invoke(self, "adjusted_source", DEGREE, source, [change], {"group"})
        self.assertTrue(errors)
        self.assertEqual(source, before)
        self.assertEqual(adjusted, before)
        self.assertTrue(invoke(self, "span_change_errors", {"grammar/other.json": []}, False))

    def test_registered_span_change_requires_full_original_bytes_and_preserves_controls(self):
        source = grammar_fixture()
        source["exercises"][0]["vocabulary"]["spans"].append(
            {"start": 1, "end": 2, "text": "。", "reading": "。", "headword": "。", "gloss": "control"})
        span = deepcopy(source["exercises"][0]["vocabulary"]["spans"][0])
        change = {"exerciseId": "one", "op": "remove", "span": span,
                  "finding": "test-only-independent-finding", "reason": "Test-only registered occurrence"}
        self.assertTrue("adjusted_source" in CHECK)
        with patch.dict(CHECK["adjusted_source"].__globals__, {
                "SPAN_EXCEPTIONS": {DEGREE: (("one", "remove", 0, 1, "本"),)}}):
            result, errors = invoke(self, "adjusted_source", DEGREE, source, [change], {"group"})
            self.assertEqual(errors, [])
            self.assertEqual([x["text"] for x in result["exercises"][0]["vocabulary"]["spans"]], ["。"])
            for bad in ([change, change], [dict(change, span={**span, "start": 1})],
                        [dict(change, span={**span, "gloss": "different"})],
                        [dict(change, finding="")], [dict(change, span={k: v for k, v in span.items() if k != "reading"})]):
                self.assertTrue(invoke(self, "adjusted_source", DEGREE, source, bad, {"group"})[1])
            self.assertTrue(invoke(self, "span_change_errors", {DEGREE: []}, True))

    def test_next_and_effective_requirements_remain_empty(self):
        source = grammar_fixture()
        self.assertEqual(invoke(self, "adjusted_source", DEGREE, source, [], {"group"})[1], [])
        for mutate in (
                lambda s: s["introductionGroups"][0]["next"].append({"groupId": "other", "importance": 1, "reason": "Next"}),
                lambda s: s.update(foundationRequirements={"requires": {"group": ["required"]}})):
            bad = deepcopy(source)
            mutate(bad)
            self.assertTrue(invoke(self, "adjusted_source", DEGREE, bad, [], {"group", "required", "other"})[1])

    def test_five_wrappers_reverse_to_exact_bytes_including_source_qualified_owner_prose(self):
        for path in OWNERS:
            phrases, targets = OWNER_PHRASES[path], OWNER_HREFS[path]
            base = ("\n".join(phrases) + "\nВ полном исходном наборе есть задания.\n").encode()
            final = ("\n".join(f"[{phrase}]({url})" for phrase, url in zip(phrases, targets)) +
                     "\nВ полном исходном наборе есть задания.\n").encode()
            source_urls = [TARGET] if path == LISTING else [
                TARGET, TARGET + "#7-distribution-and-increments", TARGET + "#9-a-part-and-the-amount-left",
                TARGET + "#13-returning-after-a-gap"]
            source = ("\n".join(f"[Topic]({url})" for url in source_urls) + "\n").encode()
            self.assertEqual(invoke(self, "owner_errors", path, source, base, final, RU_ARTICLE), [])
            for bad in (base, final.replace(b"\n", b"\r\n"),
                        final.replace("полном исходном".encode(), "русском".encode()),
                        final + f"[Другая ссылка]({TARGET})\n".encode()):
                self.assertTrue(invoke(self, "owner_errors", path, source, base, bad, RU_ARTICLE))
            if path == NUMBERS:
                wrong = final.replace("#7-распределение-и-приращения".encode(), b"#7-distribution-and-increments")
                self.assertTrue(invoke(self, "owner_errors", path, source, base, wrong, RU_ARTICLE))

    def test_article_preserves_ordered_urls_card_links_and_only_registered_omissions(self):
        source, russian, present, omissions = article_fixture()
        self.assertEqual(invoke(self, "article_errors", source, russian, present, RU_NUMBERS), [])
        for bad in (
                russian.replace("ずつ", "だけ"),
                russian.replace("[Карточка](../words/全然.md)", "Карточка"),
                russian.replace("https://example.org/grammar", "https://example.org/other"),
                russian.replace("[Степень](#8-степень-и-полярность)", "[Степень](#7-распределение-и-приращения)"),
                russian + f"[Лишняя ссылка]({omissions[0]})\n"):
            self.assertTrue(invoke(self, "article_errors", source, bad, present, RU_NUMBERS))
        self.assertTrue(invoke(self, "article_errors", source, russian, present - {"words/全然.md"}, RU_NUMBERS))
        self.assertTrue(invoke(self, "article_errors", source, russian,
                               present | {"articles/koto-wake-and-formal-nouns.md"}, RU_NUMBERS))

    def test_fragment_integrity_rejects_missing_english_ambiguous_and_fenced_targets(self):
        source, russian, present, _ = article_fixture()
        for bad in (
                russian.replace("#8-степень-и-полярность", "#8-degree-and-polarity-in-context"),
                russian.replace("#7-распределение-и-приращения", "#7-отсутствует"),
                russian.replace("## 8. Степень и полярность", "## 8. Другая тема"),
                russian + "\n## 8. Степень и полярность\n",
                russian.replace("## 7. Распределение и приращения", "```\n## 7. Распределение и приращения\n```")):
            self.assertTrue(invoke(self, "article_errors", source, bad, present, RU_NUMBERS))
        self.assertTrue(invoke(self, "article_errors", source, russian, present, "# Не тот раздел\n"))
        # Keep the heading hierarchy identical: only slug uniqueness can reject this alias.
        duplicate = russian.replace("# Количество\n", "# 8. Степень и полярность\n", 1)
        errors = invoke(self, "article_errors", source, duplicate, present, RU_NUMBERS)
        self.assertTrue(any("ambiguous" in error or "uniquely" in error for error in errors))
        self.assertTrue(invoke(self, "article_errors", source, russian, present, RU_NUMBERS * 2))

    def test_historical_checkers_cards_and_seventh_owner_are_outside_scope(self):
        approved = [*RUNTIME, SCOPE, CHANGES, CUES, "manifest.json", "docs/grammar-vocabulary-review.json",
                    "tools/test_w59_closure.py"]
        self.assertEqual(invoke(self, "outside_scope", approved), [])
        forbidden = ["words/全然.md", "kanji/訳.md", "articles/basis-field-and-viewpoint.md",
                     "docs/translation-batches/w53-closure-check.py", "tools/grammar_vocabulary.py",
                     "docs/translation-batches/w59-unreviewed.exe", "docs/translation-batches/w59-nested/other.py"]
        self.assertEqual(invoke(self, "outside_scope", approved + forbidden), sorted(forbidden))

    def test_author_learner_and_adoption_gates_are_independent(self):
        scope = {"w57LearnerAcceptedTree": None, "w57TechnicalClearedTree": None,
                 "w55MergeCommit": None, "w57MergeCommit": None, "publicationBaselineCommit": None}
        self.assertEqual(invoke(self, "phase_errors", scope, "preflight"), [])
        for phase in ("runtime", "learner", "ledger"):
            self.assertTrue(invoke(self, "phase_errors", scope, phase))
        scope["w57LearnerAcceptedTree"] = "a" * 40
        self.assertEqual(invoke(self, "phase_errors", scope, "runtime"), [])
        self.assertTrue(invoke(self, "phase_errors", scope, "learner"))
        scope["w57TechnicalClearedTree"] = "b" * 40
        self.assertEqual(invoke(self, "phase_errors", scope, "learner"), [])
        self.assertTrue(invoke(self, "phase_errors", scope, "ledger"))
        scope.update(w55MergeCommit="c" * 40, w57MergeCommit="d" * 40, publicationBaselineCommit="e" * 40)
        self.assertEqual(invoke(self, "phase_errors", scope, "ledger"), [])
        scope["w57MergeCommit"] = "main"
        self.assertTrue(invoke(self, "phase_errors", scope, "ledger"))


def scope_fixture():
    return {
        "sourceCommit": SOURCE, "intakeBaselineCommit": BASE, "authoringBaselineCommit": BASE,
        "publicationBaselineCommit": None, "runtimePaths": list(RUNTIME), "newPaths": list(NEW),
        "ownerPaths": list(OWNERS), "postW55W57OwnerPaths": [],
        "w57LearnerAcceptedTree": None, "w57TechnicalClearedTree": None,
        "w55MergeCommit": None, "w57MergeCommit": None,
        "w52RuntimePaths": [f"words/w52-{n}.md" for n in range(100)],
        "w54RuntimePaths": [f"words/w54-{n}.md" for n in range(100)],
        "w55RuntimePaths": ["grammar/tendency-noun-suffixes.json", "articles/tendency-and-noun-suffixes.md",
                            "articles/ease-methods-and-descriptive-forms.md"],
        "w57RuntimePaths": ["grammar/hearsay-naming-frames.json", "articles/hearsay-naming-and-topic-frames.md",
                            "articles/basis-field-and-viewpoint.md"],
        "formalNounCardReservation": [f"words/formal-{n}.md" for n in range(19)],
    }


def binding(path, raw, revision, repository):
    return {
        "path": path, "revision": revision, "repository": repository,
        "gitBlob": sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest(),
        "rawSha256": sha256(raw).hexdigest(), "lfSha256": sha256(raw.replace(b"\r\n", b"\n")).hexdigest(),
        "rawBytes": len(raw), "lines": len(raw.splitlines()),
        "CRLF": raw.count(b"\r\n"), "bareLF": raw.count(b"\n") - raw.count(b"\r\n"),
    }


def snapshot_git_fixture():
    commit, tree = "1" * 40, "2" * 40
    source_article, _, _, _ = article_fixture()
    source = {path: encoded(grammar_fixture(path)) for path in SETS}
    source.update({ARTICLE: source_article.replace("\n", "\r\n").encode(), LISTING: b"Source listing\n",
                   NUMBERS: b"Source numbers\n"})
    owners = {LISTING: "Прежний указатель.\n".encode(), NUMBERS: RU_NUMBERS.encode()}
    cards = {path: ("Карточка " + path + "\n").encode() for path in READONLY}
    scope = scope_fixture()
    scope.update(
        sourceBindings={p: binding(p, raw, SOURCE, "stop-cran/learning-japanese") for p, raw in source.items()},
        ownerBindings={p: binding(p, raw, BASE, "stop-cran/learning-japanese-ru") for p, raw in owners.items()},
        readOnlyBindings={p: binding(p, raw, BASE, "stop-cran/learning-japanese-ru") for p, raw in cards.items()},
        sourceCounts={"sets": 3, "exercises": 3, "spans": 3, "vocabularyObjects": 3, "wordLinks": 0,
                      "constructions": 3, "relationships": 3, "groups": 3, "ordinaryOptions": 6,
                      "extraCorrectBranches": 0, "acceptedOccurrences": 6, "sumPerSetDistinctAccepted": 6,
                      "globalDistinctAccepted": 2, "sumPerSetCuePartitions": 3, "globalDistinctCues": 1,
                      "singletonCues": 3, "next": 0},
        cuePartitions={p: [{"sourceCue": JUDGMENT_EN, "exerciseIds": [p]}] for p in SETS},
        effectiveRequires={p: {"group": []} for p in SETS},
        articleLinks=[
            "#8-degree-and-polarity-in-context", "#7-distribution-and-increments",
            "numbers-and-counters.md#intermediate-quantities-grouping-fractions-and-uncertain-amounts",
            "../words/全然.md", "https://example.org/grammar",
            "comparisons-change-and-degree.md", "only-and-unexpected-inclusion.md",
            "koto-wake-and-formal-nouns.md#practicing-quantities-and-action-patterns",
            "koto-wake-and-formal-nouns.md#common-formal-nouns-and-close-grammatical-neighbors",
            "noun-descriptions-and-activities.md", "noni-and-concessive-contrasts.md",
            "comparisons-change-and-degree.md#一番-identify-the-set-before-choosing-its-maximum",
            "koto-wake-and-formal-nouns.md#practicing-quantities-and-action-patterns",
            "focus-limits-and-intervals.md", "adverbs-with-negative-endings.md"],
        articleOmissions=[
            "adverbs-with-negative-endings.md", "comparisons-change-and-degree.md",
            "focus-limits-and-intervals.md", "koto-wake-and-formal-nouns.md",
            "noni-and-concessive-contrasts.md", "noun-descriptions-and-activities.md",
            "only-and-unexpected-inclusion.md"],
    )
    base_paths = (*OWNERS, *READONLY)
    replies = {
        ("rev-parse", "--verify", commit + "^{commit}"): commit.encode(),
        ("rev-parse", "--verify", commit + "^{tree}"): tree.encode(),
        ("rev-parse", "--verify", tree + "^{tree}"): tree.encode(),
        ("merge-base", BASE, BASE): BASE.encode(),
        ("merge-base", BASE, commit): BASE.encode(),
        ("ls-tree", "-r", "--name-only", "-z", BASE): ("\0".join(base_paths) + "\0").encode(),
    }
    for reference in (commit, tree):
        replies["ls-tree", "-r", "--name-only", "-z", reference] = ("\0".join((*base_paths, SCOPE)) + "\0").encode()
        replies["diff", "--no-renames", "--name-only", "-z", BASE, reference] = (SCOPE + "\0").encode()
    for p, raw in source.items():
        replies["show", f"{SOURCE}:{p}"] = raw
        replies["rev-parse", f"{SOURCE}:{p}"] = scope["sourceBindings"][p]["gitBlob"].encode()
    for p, raw in (owners | cards).items():
        replies["show", f"{BASE}:{p}"] = raw
        replies["rev-parse", f"{BASE}:{p}"] = binding(p, raw, BASE, "stop-cran/learning-japanese-ru")["gitBlob"].encode()

    def git(*args):
        if args in (("show", f"{commit}:{SCOPE}"), ("show", f"{tree}:{SCOPE}")):
            return encoded(scope)
        if args not in replies:
            raise AssertionError(f"Unexpected immutable-object read: {args!r}")
        return replies[args]

    return commit, tree, scope, replies, git


def provenance_fixture(kind="tree"):
    reviewer, revision, tree = "independent-reviewer", None if kind == "tree" else "a" * 40, "b" * 40
    attribution = {"reviewer": reviewer, "reviewedRevision": revision, "reviewedTree": tree,
                   "reviewedSnapshotKind": kind}
    registry = {**attribution, "sets": {p: [] for p in SETS}}
    registry_path = "docs/translation-batches/w59-reviewer-cues-001.json"
    proposal_path = "docs/translation-batches/w59-vocabulary-proposal-001.json"
    evidence = "docs/translation-batches/w59-learner-review-001.md"
    resolution = "docs/translation-batches/w59-controller-resolution-001.json"
    proposal, raw_registry = encoded({"reviewer": reviewer, "exercises": []}), encoded(registry)
    pin = {"reviewer": reviewer, "revision": revision, "tree": tree, "snapshotKind": kind,
           "proposalSha256": sha256(proposal).hexdigest(), "cueRegistrySha256": sha256(raw_registry).hexdigest()}
    receipt = {"status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE, "cueReview": CUES,
               **{key: value for key, value in attribution.items() if key != "reviewer"},
               "reviewEvidence": [evidence], "controllerResolution": resolution,
               "proposal": {"path": proposal_path, "rawBytes": len(proposal), "rawSha256": pin["proposalSha256"]}}
    cues = {**registry, "reviewEvidence": [evidence, registry_path],
            "derivedFrom": {"path": registry_path, "rawSha256": pin["cueRegistrySha256"]}}
    files = {p: ("Reviewed Russian bytes:" + p).encode() for p in RUNTIME}
    reviewed = {"revision": revision, "tree": tree, "snapshotKind": kind,
                "ancestor": kind == "commit", "files": dict(files)}
    artifacts = {evidence: b"Review", resolution: b"{}", proposal_path: proposal, registry_path: raw_registry}
    return receipt, cues, artifacts, reviewed, files, pin


class W59ImmutableSnapshots(unittest.TestCase):
    def run_cli(self, args, git):
        self.assertTrue("main" in CHECK, "W59 immutable snapshot CLI has not been implemented")
        output, errors = StringIO(), StringIO()
        with patch.dict(CHECK["main"].__globals__, {"git": git}), redirect_stdout(output), redirect_stderr(errors):
            try:
                code = CHECK["main"](args)
            except SystemExit as exc:
                code = exc.code
        return code, json.loads(output.getvalue()) if output.getvalue() else None, errors.getvalue()

    def test_tree_contract_can_pass_without_claiming_commit_ancestry_or_opening_author_gate(self):
        _, tree, scope, _, git = snapshot_git_fixture()
        code, result, _ = self.run_cli(["--preflight", "--tree", tree], git)
        self.assertEqual(code, 0)
        self.assertIsNone(result["revision"])
        self.assertEqual(result["tree"], tree)
        self.assertEqual(result["snapshotKind"], "tree")
        self.assertFalse(result["candidateAncestryChecked"])
        self.assertTrue(result["verifiedContract"])
        self.assertFalse(result["verifiedLedger"])
        self.assertTrue(result["phaseBlocks"]["runtime"])
        scope["sourceBindings"][ARTICLE]["rawSha256"] = scope["sourceBindings"][ARTICLE]["lfSha256"]
        code, result, _ = self.run_cli(["--preflight", "--tree", tree], git)
        self.assertEqual(code, 1)
        self.assertFalse(result["verifiedContract"])

    def test_preflight_rejects_fabricated_counts_changed_cards_and_premature_runtime_edits(self):
        for mutation in ("counts", "card", "runtime", "source-inventory"):
            _, tree, scope, replies, git = snapshot_git_fixture()
            if mutation == "counts":
                scope["sourceCounts"]["globalDistinctAccepted"] = 6
            elif mutation == "card":
                replies["show", f"{BASE}:words/全然.md"] = "Изменённая карточка\n".encode()
            elif mutation == "runtime":
                replies["diff", "--no-renames", "--name-only", "-z", BASE, tree] = (SCOPE + "\0" + DEGREE + "\0").encode()
            else:
                scope["sourceBindings"]["grammar/unrelated.json"] = scope["sourceBindings"][DEGREE]
            code, result, _ = self.run_cli(["--preflight", "--tree", tree], git)
            self.assertEqual(code, 1)
            self.assertTrue(result["errors"])

    def test_commit_preflight_rejects_unrelated_ancestry(self):
        commit, tree, _, replies, git = snapshot_git_fixture()
        code, result, _ = self.run_cli(["--preflight", "--revision", commit], git)
        self.assertEqual(code, 0)
        self.assertEqual(result["revision"], commit)
        self.assertEqual(result["tree"], tree)
        self.assertTrue(result["candidateAncestryChecked"])
        replies["merge-base", BASE, commit] = b"3" * 40
        code, result, _ = self.run_cli(["--preflight", "--revision", commit], git)
        self.assertEqual(code, 1)
        self.assertFalse(result["verifiedContract"])

    def test_closed_runtime_gate_stops_before_any_draft_read(self):
        _, tree, _, _, git = snapshot_git_fixture()
        code, result, _ = self.run_cli(["--tree", tree], git)
        self.assertEqual(code, 1)
        self.assertIn("runtime requires the coordinator-confirmed immutable w57LearnerAcceptedTree", result["errors"])
        self.assertFalse(result["verifiedLedger"])

    def test_tree_cannot_be_promoted_to_ledger_acceptance(self):
        _, tree, _, _, git = snapshot_git_fixture()
        code, _, errors = self.run_cli(["--ledger", "--tree", tree], git)
        self.assertEqual(code, 2)
        self.assertIn("committed snapshot", errors)
        with self.assertRaisesRegex(ValueError, "committed snapshot"):
            CHECK["snapshot"](tree, ledger=True, tree_only=True)


class W59Adoption(unittest.TestCase):
    def test_scope_captures_exact_six_files_and_all_disjoint_reservations(self):
        scope = scope_fixture()
        self.assertEqual(invoke(self, "scope_errors", scope), [])
        for field in ("w52RuntimePaths", "w54RuntimePaths", "w55RuntimePaths", "w57RuntimePaths",
                      "formalNounCardReservation"):
            for bad in (scope[field][:-1], [NUMBERS, *scope[field][1:]], [scope[field][1], *scope[field][1:]]):
                changed = deepcopy(scope)
                changed[field] = bad
                self.assertTrue(invoke(self, "scope_errors", changed))
        for field, value in (("runtimePaths", [*RUNTIME, "words/全然.md"]), ("sourceCommit", "main"),
                             ("postW55W57OwnerPaths", [NUMBERS]), ("ownerPaths", [NUMBERS])):
            changed = deepcopy(scope)
            changed[field] = value
            self.assertTrue(invoke(self, "scope_errors", changed))

    def test_set_projection_preserves_keys_labels_order_readings_and_zero_extra_branches(self):
        en = grammar_fixture()
        ru = deepcopy(en)
        ru["title"] = "Название"
        for field in ("constructions", "relationships", "introductionGroups"):
            ru[field][0]["label"] = "Название"
        ru["introductionGroups"][0]["facets"][0]["label"] = "Признак"
        e = ru["exercises"][0]
        e.update(translation=JUDGMENT_RU, evidence="Свидетельство", explanation="Объяснение")
        e["vocabulary"]["spans"][0]["gloss"] = "книга"
        for option in e["options"]:
            option["rationale"] = "Объяснение варианта."
        record, errors = invoke(self, "check_set", DEGREE, en, ru, [], {"group"})
        self.assertEqual(errors, [])
        self.assertEqual(record["sourceProjectionSha256"], record["russianProjectionSha256"])
        for mutate in (
                lambda x: x["exercises"][0].update(answer="no"),
                lambda x: x["exercises"][0]["acceptedAnswers"].append("new"),
                lambda x: x["exercises"][0]["options"].reverse(),
                lambda x: x["exercises"][0]["vocabulary"]["spans"][0].update(reading="ぼん"),
                lambda x: x["exercises"][0]["vocabulary"]["spans"][0].update(word="本"),
                lambda x: x["exercises"][0].update(additionalCorrectOptions=[{"id": "extra", "label": "別", "rationale": "Да"}])):
            bad = deepcopy(ru)
            mutate(bad)
            self.assertTrue(invoke(self, "check_set", DEGREE, en, bad, [], {"group"})[1])
        registry = [{"exerciseIds": ["one"], "cueSha256": sha256(JUDGMENT_RU.encode()).hexdigest()}]
        self.assertEqual(invoke(self, "check_set", DEGREE, en, ru, [], {"group"}, registry)[1], [])
        registry[0]["cueSha256"] = "0" * 64
        self.assertTrue(invoke(self, "check_set", DEGREE, en, ru, [], {"group"}, registry)[1])

    def test_reading_omissions_count_individual_values_not_categories(self):
        rows = [{"omittedOptionalLinks": ["a", "b"], "omittedQuizExclusions": ["甲"],
                 "omittedQuizReadings": {"quizOnyomi": ["コウ", "オツ"], "quizKunyomi": ["あさ.い"]}},
                {"omittedOptionalLinks": ["c"], "omittedQuizReadings": {"quizOnyomi": ["ヘイ"]}}, {}]
        self.assertEqual(invoke(self, "omission_counts", rows),
                         {"omittedOptionalLinks": [3, 2], "omittedQuizExclusions": [1, 1], "omittedQuizReadings": [4, 2]})

    def test_tracking_extends_history_and_removes_exactly_one_omission_per_owner(self):
        old = {"schemaVersion": 1, "records": [{"path": "words/既存.md", "reviewStatus": "accepted"}] + [
            {"path": p, "sourceCommit": "old", "sourceRawSha256": "old-raw", "sourceSha256": "old-lf",
             "coverage": "complete", "reviewStatus": "accepted", "adaptations": ["Previous adaptation"],
             "reviewEvidence": ["Previous evidence"], "omittedOptionalLinks": [TARGET, "unrelated.md"]}
            for p in OWNERS]}
        new, inputs = deepcopy(old), {}
        for row in new["records"][1:]:
            row["adaptations"].append("Approved wrappers")
            row["reviewEvidence"].append(ACCEPTED)
        for p in RUNTIME:
            source, russian = ("source:" + p).encode(), ("Русский:" + p).encode()
            omissions = ["unrelated.md"] if p in OWNERS else []
            inputs[p] = (source, russian, omissions)
            row = next((r for r in new["records"] if r["path"] == p), None)
            if row is None:
                row = {"path": p, "reviewEvidence": [ACCEPTED], "sourceCommit": SOURCE,
                       "sourceRawSha256": sha256(source).hexdigest(), "sourceSha256": sha256(source).hexdigest()}
                new["records"].append(row)
            row.update(coverage="complete", reviewStatus="accepted", ruRawSha256=sha256(russian).hexdigest(),
                       ruGitRawSha256=sha256(russian).hexdigest(), ruSha256=sha256(russian).hexdigest(),
                       omittedOptionalLinks=omissions)
        self.assertEqual(invoke(self, "ledger_errors", old, new, inputs), [])
        for mutate in (
                lambda x: x["records"][1].update(sourceCommit=SOURCE),
                lambda x: x["records"][1].update(reviewEvidence=[ACCEPTED]),
                lambda x: x["records"][2].update(omittedOptionalLinks=[]),
                lambda x: x["records"][0].update(reviewStatus="pending"),
                lambda x: x["records"][-1].update(ruRawSha256="stale"),
                lambda x: x["records"].reverse()):
            bad = deepcopy(new)
            mutate(bad)
            self.assertTrue(invoke(self, "ledger_errors", old, bad, inputs))
        bad_old = deepcopy(old)
        bad_old["records"][1]["omittedOptionalLinks"].append(TARGET)
        self.assertTrue(invoke(self, "ledger_errors", bad_old, new, inputs))

    def test_independent_tree_attribution_never_fabricates_commit_ancestry(self):
        for kind in ("tree", "commit"):
            args = provenance_fixture(kind)
            self.assertEqual(invoke(self, "provenance_errors", *args), [])
            self.assertTrue(invoke(self, "provenance_errors", *args[:-1], None))
            for field, value in (("tree", "c" * 40), ("revision", "d" * 40), ("ancestor", kind != "commit")):
                changed = deepcopy(args)
                changed[3][field] = value
                self.assertTrue(invoke(self, "provenance_errors", *changed))
            changed = deepcopy(args)
            changed[4][NUMBERS] = b"Unreviewed bytes"
            self.assertTrue(invoke(self, "provenance_errors", *changed))
            changed = deepcopy(args)
            changed[2][changed[0]["proposal"]["path"]] = b"{}"
            self.assertTrue(invoke(self, "provenance_errors", *changed))

    def test_rehashed_registry_cannot_change_reviewer_revision_tree_or_snapshot_kind(self):
        args = provenance_fixture()
        path = args[1]["derivedFrom"]["path"]
        for field, value in (("reviewer", "author"), ("reviewedRevision", "c" * 40),
                             ("reviewedTree", "d" * 40), ("reviewedSnapshotKind", "commit")):
            changed = deepcopy(args)
            registry = json.loads(changed[2][path])
            registry[field] = value
            raw = encoded(registry)
            changed[2][path] = raw
            changed[5]["cueRegistrySha256"] = sha256(raw).hexdigest()
            changed[1]["derivedFrom"]["rawSha256"] = sha256(raw).hexdigest()
            self.assertTrue(invoke(self, "provenance_errors", *changed))

    def test_acceptance_covers_only_the_six_exact_current_bindings(self):
        records = {p: {"sourceCommit": SOURCE, "ruRawSha256": sha256(p.encode()).hexdigest()} for p in RUNTIME}
        receipt = {"records": deepcopy(records)}
        self.assertEqual(invoke(self, "acceptance_errors", receipt, records), [])
        receipt["records"][ARTICLE]["ruRawSha256"] = "stale"
        self.assertTrue(invoke(self, "acceptance_errors", receipt, records))
        receipt = {"records": {**deepcopy(records), "words/全然.md": {}}}
        self.assertTrue(invoke(self, "acceptance_errors", receipt, records))


if __name__ == "__main__":
    unittest.main()
