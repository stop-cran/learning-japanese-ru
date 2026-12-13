"""W45 operation, navigation, owner-delta and independent-adoption boundaries."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/translation-batches/w45-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}
BENEFIT = "grammar/benefactive-requests.json"
TRIAL = "grammar/try-prepare-complete.json"
BENEFIT_ARTICLE = "articles/benefactive-actions.md"
TRIAL_ARTICLE = "articles/trying-preparing-and-finishing.md"
TEXT_OWNER = "articles/sentence-composition-and-text-grammar.md"
STATE_OWNER = "articles/japanese-actions-states-and-time.md"
SET_OWNER = "grammar/connected-text-grammar-intermediate.json"
NEW = (BENEFIT_ARTICLE, TRIAL_ARTICLE, BENEFIT, TRIAL)
OWNERS = (TEXT_OWNER, STATE_OWNER, SET_OWNER)
ACCEPTED = "docs/translation-batches/w45-grammar-reviewed-source.json"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"


def invoke(test, name, *args):
    test.assertIn(name, CHECK, f"W45 {name} behavior has not been implemented")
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
    if path == BENEFIT:
        names = ["roles", "forms", "thanks-apologies", "requests"]
        edges = [
            [("benefactive-requests-forms", 2), ("n5-giving-receiving-role-interpretation", 2)],
            [("benefactive-requests-thanks-apologies", 2), ("benefactive-requests-requests", 2)],
            [], [("desire-comparisons-negative-position", 2)],
        ]
        prefix = "benefactive-requests-"
    else:
        names = ["trial", "preparation", "completion", "contractions"]
        edges = [
            [("try-prepare-complete-preparation", 2), ("n4-existing-maintained-practice", 2)],
            [("try-prepare-complete-completion", 2), ("transitivity-results-context", 2)],
            [("try-prepare-complete-contractions", 2)], [],
        ]
        prefix = "try-prepare-complete-"
    return {"exercises": [], "introductionGroups": [
        {"id": prefix + name, "next": [
            {"groupId": target, "importance": importance, "reason": "Next"}
            for target, importance in targets]}
        for name, targets in zip(names, edges)
    ]}


def distress_fixture():
    # Bounded W45-L01 fields; immutable full-file checks remain in the closure CLI.
    source = next_fixture(TRIAL)
    english_cue = (
        "Labels (kana also accepted): 試行（しこう）, 準備（じゅんび）, 維持（いじ）, "
        "完了（かんりょう）, 不本意（ふほんい）. "
        "Which contribution of the auxiliary is foregrounded in this stated context? "
        "Uses can overlap; do not infer an unstated emotion or purpose."
    )
    russian_cue = (
        "Определите, какой смысл вспомогательного глагола выделен в контексте. Метки, также каной: "
        "試行（しこう）, 準備（じゅんび）, 維持（いじ）, 完了（かんりょう）, 不本意（ふほんい）. "
        "Употребления могут пересекаться; не приписывайте неуказанную эмоцию или цель."
    )
    distress = {"start": 0, "end": 3, "text": "困った", "reading": "こまった", "headword": "困る",
                "gloss": "oh no; I am in trouble in this exclamation"}
    for suffix, prompt, lexical in [
        ("letter-discarded", "困った。大事な手紙を捨ててしまいました。→____", [
            {"start": 4, "end": 7, "text": "大事な", "reading": "だいじな", "headword": "大事",
             "gloss": "important (before a noun)"},
            {"start": 7, "end": 9, "text": "手紙", "reading": "てがみ", "headword": "手紙", "gloss": "letter"},
        ]),
        ("meeting-asleep", "困った。会議で寝てしまいました。→____", [
            {"start": 4, "end": 6, "text": "会議", "reading": "かいぎ", "headword": "会議", "gloss": "meeting"},
        ]),
    ]:
        source["exercises"].append({
            "id": "try-prepare-complete-" + suffix, "prompt": prompt, "relationship": "meaning",
            "translation": english_cue, "acceptedAnswers": ["不本意", "ふほんい"],
            "options": [{"id": "unwelcome-use", "label": "不本意"},
                        {"id": "completion-use", "label": "完了"}],
            "vocabulary": {"schemaVersion": 1, "promptSha256": sha256(prompt.encode()).hexdigest(),
                           "spans": [deepcopy(distress), *lexical]},
        })
    russian = deepcopy(source)
    russian["introductionGroups"][0]["next"].pop(1)
    russian["introductionGroups"][1]["next"].pop(1)
    for group in russian["introductionGroups"]:
        for entry in group["next"]:
            entry["reason"] = "Повторите следующую тему."
    glosses = {"困った": "здесь восклицание: вот беда; у меня неприятности",
               "大事な": "важный (перед существительным)", "手紙": "письмо", "会議": "совещание"}
    for exercise in russian["exercises"]:
        exercise["translation"] = russian_cue
        for span in exercise["vocabulary"]["spans"]:
            span["gloss"] = glosses[span["text"]]
    return source, russian


def provenance_fixture():
    revision, tree = "a" * 40, "b" * 40
    report = "docs/translation-batches/w45-learner-review-001.md"
    registry_path = "docs/translation-batches/w45-reviewer-cues-001.json"
    proposal_path = "docs/translation-batches/w45-vocabulary-proposal-001.json"
    registry = {"reviewedRevision": revision, "sets": {BENEFIT: [
        {"exerciseIds": ["one"], "cueSha256": sha256("Определите.".encode()).hexdigest()}]}}
    registry_raw = encoded(registry)
    proposal = b'{"reviewer":"independent","exercises":[]}\n'
    artifacts = {report: b"bounded learner acceptance\n", registry_path: registry_raw, proposal_path: proposal}
    receipt = {
        "status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE,
        "cueReview": "docs/translation-batches/w45-cue-review.json",
        "reviewedRevision": revision, "reviewedTree": tree,
        "reviewEvidence": [report], "controllerResolution": report,
        "proposal": {"path": proposal_path, "rawBytes": len(proposal), "rawSha256": sha256(proposal).hexdigest()},
    }
    cues = {
        "reviewer": "independent", "reviewedRevision": revision,
        "reviewEvidence": [report, registry_path],
        "derivedFrom": {"path": registry_path, "rawSha256": sha256(registry_raw).hexdigest()},
        "sets": deepcopy(registry["sets"]),
    }
    russian = {p: b"reviewed learner bytes\n" for p in NEW + OWNERS}
    reviewed = {"revision": revision, "tree": tree, "ancestor": True, "files": deepcopy(russian)}
    pin = {"revision": revision, "tree": tree, "proposalSha256": sha256(proposal).hexdigest(),
           "cueRegistrySha256": sha256(registry_raw).hexdigest()}
    return receipt, cues, artifacts, reviewed, russian, pin


class W45Cues(unittest.TestCase):
    def test_benefactive_formation_is_not_generic_choice_or_a_changed_polarity(self):
        source, russian = cue_rows([
            ("past", "forms",
             "Combine 貸す（かす） with あげる. Form its ordinary plain affirmative past. "
             "Keep the printed participant frame; write the added auxiliary in kana. Add no other clause or ending.",
             "Образуйте от 貸す（かす） с あげる простую утвердительную форму прошедшего времени. "
             "Сохраните рамку участников; вспомогательный глагол пишите каной. Не добавляйте другую часть или окончание.",
             ["貸してあげた", "貸してあげる"]),
            ("negative", "forms",
             "Combine 読む（よむ） with もらう. Form its ordinary plain negative past, using なかった. "
             "Keep the printed participant frame; write the added auxiliary in kana. Add no other clause or ending.",
             "Образуйте от 読む（よむ） с もらう простую отрицательную форму прошедшего времени с なかった. "
             "Сохраните рамку участников; вспомогательный глагол пишите каной. Не добавляйте другую часть или окончание.",
             ["読んでもらわなかった", "読んでもらった"]),
        ])
        self.assertEqual(invoke(self, "cue_problems", BENEFIT, source, russian), [])
        for index, old, new in [
            (0, "Образуйте", "Выберите"), (0, "утвердительную", "отрицательную"),
            (0, "прошедшего", "непрошедшего"), (0, "простую", "вежливую"),
            (0, "каной", "кандзи"), (0, "（かす）", ""), (1, "отрицательную", "утвердительную"),
            (1, "なかった", "なかったです"), (0, "рамку участников", "оформление"),
        ]:
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(index=index, change=old):
                self.assertTrue(invoke(self, "cue_problems", BENEFIT, source, changed))

    def test_interpretation_retains_complete_label_menus_and_second_favor_boundary(self):
        source, russian = cue_rows([
            ("transfer-map-actor", "roles",
             "For the SECOND favor only, who carries the bags? Count distinct people from their first introduction. "
             "Lexical bases: 描く（かく）, 運ぶ（はこぶ）. Labels: 前者（ぜんしゃ）; 後者（こうしゃ）. "
             "Use only a printed label or its given kana reading.",
             "Определите, кто несёт сумки, только во второй услуге. Считайте разных людей по первому упоминанию. "
             "Основы: 描く（かく）, 運ぶ（はこぶ）. Метки: 前者（ぜんしゃ）; 後者（こうしゃ）. Можно указанное чтение каной.",
             ["前者", "後者"]),
            ("request", "requests",
             "This utterance is a favor request addressed to the listener, not a factual report or complaint. "
             "Labels: する; しない. Use one of these labels. Lexical verb: 貸す（かす）. What is being requested?",
             "Определите, о чём просят собеседника: это просьба об услуге, не сообщение о факте и не жалоба. "
             "Метки: する; しない. Выберите одну метку. Глагол: 貸す（かす）.",
             ["する", "しない"]),
        ])
        self.assertEqual(invoke(self, "cue_problems", BENEFIT, source, russian), [])
        for index, old, new in [
            (0, "второй", "первой"), (0, "разных людей", "действия"),
            (0, "по первому упоминанию", "по порядку действий"), (0, "Определите", "Образуйте"),
            (0, "後者（こうしゃ）", ""), (1, "する; しない", "しない; する"),
        ]:
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            self.assertTrue(invoke(self, "cue_problems", BENEFIT, source, changed))

    def test_trial_formation_keeps_full_polite_nonpast_and_the_named_function(self):
        source, russian = cue_rows([
            ("trial", "formation",
             "Build the affirmative nonpast polite auxiliary construction for trying the action out "
             "from 食べる（たべる）. Use the full, uncontracted construction and write the added auxiliary in kana; add no extra clause.",
             "Образуйте утвердительную вежливую форму непрошедшего времени, чтобы попробовать действие, от 食べる（たべる）. "
             "Используйте полную несокращённую конструкцию; вспомогательный глагол пишите каной. Не добавляйте другую часть.",
             ["食べてみます", "食べておきます"]),
        ])
        self.assertEqual(invoke(self, "cue_problems", TRIAL, source, russian), [])
        for old, new in [
            ("Образуйте", "Определите"), ("утвердительную", "отрицательную"),
            ("непрошедшего", "прошедшего"), ("вежливую", "простую"),
            ("полную несокращённую", "краткую"), ("попробовать", "завершить"),
            ("каной", "кандзи"),
        ]:
            changed = deepcopy(russian)
            changed["exercises"][0]["translation"] = changed["exercises"][0]["translation"].replace(old, new)
            self.assertTrue(invoke(self, "cue_problems", TRIAL, source, changed))

    def test_expansion_and_five_way_interpretation_keep_their_distinct_operations(self):
        source, russian = cue_rows([
            ("expand", "contractions",
             "The original casual clause ends in 読んどいた. Expand that contraction to its full plain past form "
             "without changing the auxiliary or tense. Write the added auxiliary in kana; do not turn it into a polite form or add an explanation.",
             "Разверните сокращение 読んどいた в полную простую форму прошедшего времени, не меняя вспомогательный глагол и время. "
             "Вспомогательный глагол пишите каной; не делайте форму вежливой и не добавляйте объяснение.",
             ["読んでおいた", "読んでおきます"]),
            ("meaning", "meaning",
             "Labels (kana also accepted): 試行（しこう）, 準備（じゅんび）, 維持（いじ）, 完了（かんりょう）, 不本意（ふほんい）. "
             "Which contribution of the auxiliary is foregrounded in this stated context? Uses can overlap; do not infer an unstated emotion or purpose.",
             "Определите, какой смысл вспомогательного глагола выделен в контексте. Метки, также каной: "
             "試行（しこう）, 準備（じゅんび）, 維持（いじ）, 完了（かんりょう）, 不本意（ふほんい）. "
             "Употребления могут пересекаться; не приписывайте неуказанную эмоцию или цель.",
             ["試行", "不本意"]),
        ])
        self.assertEqual(invoke(self, "cue_problems", TRIAL, source, russian), [])
        for index, old, new in [
            (0, "Разверните", "Образуйте"), (0, "простую", "вежливую"), (0, "прошедшего", "непрошедшего"),
            (0, "не меняя", "меняя"), (0, "読んどいた", "読んどいて"),
            (1, "維持（いじ）, ", ""), (1, "Определите", "Разверните"),
        ]:
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            self.assertTrue(invoke(self, "cue_problems", TRIAL, source, changed))
        changed = deepcopy(russian)
        changed["exercises"][0]["translation"] += " Ответ: 読んでおいた."
        self.assertTrue(invoke(self, "cue_problems", TRIAL, source, changed))

    def test_reviewed_registry_rejects_stale_cues_and_changed_membership(self):
        russian = {"exercises": [{"id": "a", "translation": "Определите."},
                                 {"id": "b", "translation": "Определите."},
                                 {"id": "c", "translation": "Разверните."}]}
        registry = [{"exerciseIds": ["a", "b"], "cueSha256": sha256("Определите.".encode()).hexdigest()},
                    {"exerciseIds": ["c"], "cueSha256": sha256("Разверните.".encode()).hexdigest()}]
        self.assertEqual(invoke(self, "accepted_cue_errors", russian, registry), [])
        for mutate in [
            lambda r: r.pop(), lambda r: r[0].update(cueSha256="stale"),
            lambda r: r[0]["exerciseIds"].append("a"),
        ]:
            changed = deepcopy(registry)
            mutate(changed)
            self.assertTrue(invoke(self, "accepted_cue_errors", russian, changed))


class W45Projection(unittest.TestCase):
    def test_reviewed_distress_hints_require_two_exact_removals_and_retain_scene_help(self):
        source, russian = distress_fixture()
        identities = ("try-prepare-complete-letter-discarded", "try-prepare-complete-meeting-asleep")
        changes = []
        corrected = deepcopy(russian)
        for identity in identities:
            original = next(e for e in source["exercises"] if e["id"] == identity)
            span = next(s for s in original["vocabulary"]["spans"] if s["text"] == "困った")
            changes.append({"exerciseId": identity, "op": "remove", "span": span,
                            "finding": "W45-L01", "reason": "Distress gloss selects the unwanted-outcome label."})
            target = next(e for e in corrected["exercises"] if e["id"] == identity)
            target["vocabulary"]["spans"] = [s for s in target["vocabulary"]["spans"] if s["text"] != "困った"]
        self.assertEqual(invoke(self, "span_change_errors", {BENEFIT: [], TRIAL: changes}, True), [])
        available = {g["id"] for g in source["introductionGroups"]}
        self.assertEqual(invoke(self, "check_set", TRIAL, source, corrected, changes, available)[1], [])
        self.assertTrue(invoke(self, "check_set", TRIAL, source, russian, changes, available)[1])
        for altered in (changes[:1], changes + [changes[0]],
                        [{**changes[0], "span": {**changes[0]["span"], "start": 1}}, changes[1]]):
            self.assertTrue(invoke(self, "span_change_errors", {TRIAL: altered}, True))
        self.assertEqual([[s["text"] for s in e["vocabulary"]["spans"]] for e in corrected["exercises"]],
                         [["大事な", "手紙"], ["会議"]])
        for exercise_index, exercise in enumerate(corrected["exercises"]):
            for span_index in range(len(exercise["vocabulary"]["spans"])):
                with self.subTest(exercise=exercise["id"], removed=span_index):
                    overremoved = deepcopy(corrected)
                    overremoved["exercises"][exercise_index]["vocabulary"]["spans"].pop(span_index)
                    self.assertTrue(invoke(self, "check_set", TRIAL, source, overremoved, changes, available)[1])

    def test_next_omissions_require_exact_indexes_and_absent_targets(self):
        for path in (BENEFIT, TRIAL):
            source = next_fixture(path)
            available = {g["id"] for g in source["introductionGroups"]}
            adjusted, errors = invoke(self, "adjusted_source", path, source, [], available)
            self.assertEqual(errors, [])
            self.assertEqual(sum(len(g["next"]) for g in adjusted["introductionGroups"]), 3)
            self.assertEqual(source, next_fixture(path))
            for group in source["introductionGroups"]:
                for entry in group["next"]:
                    if entry["groupId"] not in available:
                        self.assertTrue(invoke(self, "adjusted_source", path, source, [], available | {entry["groupId"]})[1])
            moved = deepcopy(source)
            moved["introductionGroups"][0]["next"].reverse()
            self.assertTrue(invoke(self, "adjusted_source", path, moved, [], available)[1])
            self.assertTrue(invoke(self, "adjusted_source", path, source, [], set())[1])

    def test_span_changes_cannot_authorize_themselves_or_target_another_occurrence(self):
        source = next_fixture(TRIAL)
        span = {"start": 0, "end": 3, "text": "困った", "reading": "こまった", "headword": "困る", "gloss": "oh no"}
        source["exercises"] = [{"id": "one", "vocabulary": {"spans": [span]}}]
        change = {"exerciseId": "one", "op": "remove", "span": span, "finding": "F1", "reason": "Disclosure"}
        available = {g["id"] for g in source["introductionGroups"]}
        adjusted, errors = invoke(self, "adjusted_source", TRIAL, source, [change], available)
        self.assertEqual(errors, [])
        self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"], [])
        self.assertTrue(invoke(self, "adjusted_source", TRIAL, source,
                               [{**change, "span": {**span, "start": 1}}], available)[1])
        self.assertTrue(invoke(self, "span_change_errors", {TRIAL: [change]}, False))
        self.assertEqual(invoke(self, "span_change_errors", {BENEFIT: [], TRIAL: []}, False), [])

    def test_projection_preserves_answers_options_dependencies_and_no_card_buttons(self):
        source = {"title": "Lesson", "exercises": [
            {"id": "one", "prompt": "本を____。", "translation": "Form", "answer": "a",
             "acceptedAnswers": ["読む", "よむ"],
             "vocabulary": {"spans": [{"start": 0, "end": 1, "text": "本", "reading": "ほん", "headword": "本", "gloss": "book"}]},
             "options": [{"id": "a", "label": "読む", "rationale": "Yes"},
                         {"id": "b", "label": "読んだ", "rationale": "No"}]}],
             "foundationRequirements": {"requires": {"g": []}}}
        russian = deepcopy(source)
        russian["title"] = "Урок"
        row = russian["exercises"][0]
        row["translation"] = "Образуйте"
        row["vocabulary"]["spans"][0]["gloss"] = "книга"
        for option in row["options"]:
            option["rationale"] = "Объяснение"
        self.assertEqual(invoke(self, "projection_errors", source, russian), [])
        for mutate in [
            lambda r: r["exercises"][0]["acceptedAnswers"].pop(),
            lambda r: r["exercises"][0]["options"].reverse(),
            lambda r: r["exercises"][0].update(additionalCorrectOptions=[{"label": "読む", "rationale": "Да"}]),
            lambda r: r["foundationRequirements"]["requires"]["g"].append("new-gate"),
            lambda r: r["exercises"][0]["vocabulary"]["spans"][0].update(word="本"),
        ]:
            changed = deepcopy(russian)
            mutate(changed)
            self.assertTrue(invoke(self, "projection_errors", source, changed))


class W45Navigation(unittest.TestCase):
    def test_both_articles_keep_ordered_external_and_present_local_links_only(self):
        omissions = {
            BENEFIT_ARTICLE: [
                "giving-receiving-and-viewpoint.md", "japanese-requests-permission-and-rules.md",
                "ability-and-perception.md", "desire-actions-and-outcomes.md",
                "honorifics-humble-and-polite-language.md#courteous-requests-who-will-do-the-action",
            ],
            TRIAL_ARTICLE: [
                "verb-extensions-direction-and-aspect.md", "actions-events-and-results.md",
                "koto-wake-and-formal-nouns.md", "attempts-compulsion-and-pretence.md",
                "actions-events-and-results.md#5-ておく-do-something-as-preparation-or-leave-it-that-way",
                "change-phases-and-trends.md", "verb-extensions-direction-and-aspect.md", "compound-verb-endings.md",
            ],
        }
        for path, dropped in omissions.items():
            source = ("# Lesson\r\n読む\r\n[existing](japanese-verb-foundations.md)\r\n"
                      + "\r\n".join(f"[later]({url})" for url in dropped)
                      + "\r\n[first](https://example.com/first)\r\n[second](https://example.com/second)\r\n")
            russian = ("# Урок\n読む\n[основа](japanese-verb-foundations.md)\nДругие темы.\n"
                       "[первый](https://example.com/first)\n[второй](https://example.com/second)\n")
            present = {"articles/japanese-verb-foundations.md"}
            self.assertEqual(invoke(self, "article_errors", path, source, russian, present), [])
            for old, new in [
                ("読む", "読んだ"), ("# Урок", "## Урок"),
                ("japanese-verb-foundations.md)", "japanese-verb-foundations.md#new)"),
                ("https://example.com/first", "https://example.com/other"),
            ]:
                self.assertTrue(invoke(self, "article_errors", path, source, russian.replace(old, new), present))
            self.assertTrue(invoke(self, "article_errors", path, source, russian,
                                   present | {"articles/" + dropped[0]}))
            self.assertTrue(invoke(self, "article_errors", path,
                                   source.replace(f"[later]({dropped[0]})", "", 1), russian, present))

    def test_two_and_one_wrappers_preserve_every_other_owner_byte(self):
        for path, label, target, count in [
            (TEXT_OWNER, "Действия для других и просьбы об услуге", "benefactive-actions.md", 2),
            (STATE_OWNER, "Попробовать действие, подготовить его заранее и довести до завершения",
             "trying-preparing-and-finishing.md", 1),
        ]:
            base = (f"См. «{label}».\n" * count).encode()
            final = base.replace(label.encode(), f"[{label}]({target})".encode())
            self.assertEqual(invoke(self, "owner_errors", path, b"", base, final), [])
            for changed in [
                final.replace(b"\n", b"\r\n"),
                final.replace("См.".encode(), "Читайте".encode(), 1),
                final.replace(b".md)", b".md#new)", 1),
            ]:
                self.assertTrue(invoke(self, "owner_errors", path, b"", base, changed))

    def test_restored_next_keeps_source_order_importance_and_exact_old_bytes(self):
        group = "connected-text-grammar-intermediate-benefit-direction"
        kept = {"groupId": "connected-text-grammar-intermediate-state-in-narration",
                "importance": 2, "reason": "Сохранённое пояснение."}
        added = {"groupId": "benefactive-requests-roles", "importance": 1, "reason": "Повторите роли."}
        source = {"introductionGroups": [{"id": group, "next": [kept, {**added, "reason": "Review roles"}]}]}
        base = {"exercises": [{"id": "untouched", "explanation": "Сохранить."}],
                "introductionGroups": [{"id": group, "next": [kept]}]}
        final = deepcopy(base)
        final["introductionGroups"][0]["next"].append(added)
        self.assertEqual(invoke(self, "owner_errors", SET_OWNER, encoded(source), encoded(base), encoded(final)), [])
        for mutate in [
            lambda r: r["introductionGroups"][0]["next"].reverse(),
            lambda r: r["introductionGroups"][0]["next"][1].update(importance=2),
            lambda r: r["introductionGroups"][0]["next"][0].update(reason="Другой текст."),
            lambda r: r["exercises"][0].update(explanation="Изменено."),
        ]:
            changed = deepcopy(final)
            mutate(changed)
            self.assertTrue(invoke(self, "owner_errors", SET_OWNER, encoded(source), encoded(base), encoded(changed)))
        self.assertTrue(invoke(self, "owner_errors", SET_OWNER, encoded(source), encoded(base),
                               encoded(final).replace(b"\n", b"\r\n")))


class W45Adoption(unittest.TestCase):
    def test_scope_excludes_neighboring_lanes_and_historical_tools(self):
        good = [*NEW, *OWNERS, "docs/translation-batches/w45-cue-review.json", "tools/test_w45_closure.py"]
        bad = ["grammar/descriptive-contexts.json", "kanji/丹.md", "words/条件.md",
               "docs/translation-batches/w43-closure-check.py", "tools/test_w43_closure.py"]
        self.assertEqual(invoke(self, "outside_scope", good + bad), sorted(bad))

    def test_ledger_appends_four_objects_without_rewriting_three_owner_histories(self):
        source, russian = b"source\r\n", "текст\n".encode()
        fields = {"coverage": "complete", "reviewStatus": "accepted", "sourceCommit": SOURCE,
                  "sourceRawSha256": sha256(source).hexdigest(), "sourceSha256": sha256(b"source\n").hexdigest()}
        old = {"checkpoint": None, "records": [{"path": "words/本.md", "reviewStatus": "accepted"}] + [
            {**fields, "path": path, "sourceCommit": "old-source", "adaptations": ["old"],
             "reviewEvidence": ["old"], "omittedOptionalLinks": ["retained.md"]} for path in OWNERS]}
        new = deepcopy(old)
        for row in new["records"][1:]:
            row["adaptations"].append("W45 navigation")
            row["reviewEvidence"].append(ACCEPTED)
        for path in NEW:
            new["records"].append({**fields, "path": path, "adaptations": ["W45"],
                                   "reviewEvidence": [ACCEPTED], "omittedOptionalLinks": []})
        inputs = {}
        for row in new["records"][1:]:
            row.update(ruRawSha256=sha256(russian).hexdigest(), ruGitRawSha256=sha256(russian).hexdigest(),
                       ruSha256=sha256(russian).hexdigest())
            inputs[row["path"]] = (source, russian, list(row["omittedOptionalLinks"]))
        self.assertEqual(invoke(self, "ledger_errors", old, new, inputs), [])
        for mutate in [
            lambda r: r["records"].reverse(),
            lambda r: r["records"][0].update(reviewStatus="pending"),
            lambda r: r["records"][1].update(sourceCommit=SOURCE),
            lambda r: r["records"][2].update(reviewEvidence=[ACCEPTED]),
            lambda r: r["records"][3].update(omittedOptionalLinks=[]),
            lambda r: r["records"][-1].update(sourceRawSha256=sha256(b"source\n").hexdigest()),
            lambda r: r.update(checkpoint="approved"),
        ]:
            changed = deepcopy(new)
            mutate(changed)
            self.assertTrue(invoke(self, "ledger_errors", old, changed, inputs))

    def test_acceptance_binds_all_seven_files_and_distinct_raw_lf_domains(self):
        records = {p: {"sourceCommit": SOURCE, "sourceRawSha256": sha256(b"en\r\n").hexdigest(),
                       "sourceSha256": sha256(b"en\n").hexdigest(), "ruRawSha256": "raw",
                       "ruGitRawSha256": "raw", "ruSha256": "lf",
                       "baseReviewedRawSha256": "prior" if p in OWNERS else None,
                       "omittedOptionalLinks": []} for p in NEW + OWNERS}
        receipt = {"records": deepcopy(records)}
        self.assertEqual(invoke(self, "acceptance_errors", receipt, records), [])
        for mutate in [
            lambda r: r["records"].pop(SET_OWNER),
            lambda r: r["records"][TRIAL_ARTICLE].update(sourceRawSha256=sha256(b"en\n").hexdigest()),
            lambda r: r["records"][STATE_OWNER].update(baseReviewedRawSha256="other"),
            lambda r: r["records"][BENEFIT].update(ruGitRawSha256="stale"),
        ]:
            changed = deepcopy(receipt)
            mutate(changed)
            self.assertTrue(invoke(self, "acceptance_errors", changed, records))

    def test_adoption_requires_independent_ancestor_and_unchanged_learner_bytes(self):
        args = provenance_fixture()
        self.assertEqual(invoke(self, "provenance_errors", *args), [])
        for mutate in [
            lambda a: a[0].update(reviewedRevision="c" * 40),
            lambda a: a[0].update(reviewEvidence=[]),
            lambda a: a[2].clear(),
            lambda a: a[3].update(ancestor=False),
            lambda a: a[3].update(tree="c" * 40),
            lambda a: a[4].update({SET_OWNER: b"unreviewed reason\n"}),
            lambda a: a.__setitem__(5, None),
        ]:
            changed = list(deepcopy(args))
            mutate(changed)
            self.assertTrue(invoke(self, "provenance_errors", *changed))

    def test_self_rehashed_proposal_or_registry_cannot_replace_independent_delivery(self):
        args = provenance_fixture()
        for which in ("proposal", "registry"):
            changed = list(deepcopy(args))
            raw = encoded({"reviewer": "replacement", "sets": {}, "exercises": []})
            if which == "registry":
                path = changed[1]["derivedFrom"]["path"]
                changed[1]["derivedFrom"]["rawSha256"] = sha256(raw).hexdigest()
                changed[1]["sets"] = {}
            else:
                proposal = changed[0]["proposal"]
                path = proposal["path"]
                proposal.update(rawBytes=len(raw), rawSha256=sha256(raw).hexdigest())
            changed[2][path] = raw
            self.assertTrue(invoke(self, "provenance_errors", *changed))


if __name__ == "__main__":
    unittest.main()
