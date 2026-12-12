"""W43 operation, projection, navigation and exact-review boundaries."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/translation-batches/w43-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}
PRODUCTIVE = "grammar/productive-descriptions.json"
DESCRIPTIVE = "grammar/descriptive-contexts.json"
ARTICLE = "articles/ease-methods-and-descriptive-forms.md"
OWNER = "articles/japanese-adjective-foundations.md"
NEW = (ARTICLE, PRODUCTIVE, DESCRIPTIVE)
ACCEPTED = "docs/translation-batches/w43-grammar-reviewed-source.json"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"


def invoke(test, name, *args):
    test.assertIn(name, CHECK, f"W43 {name} behavior has not been implemented")
    return CHECK[name](*args)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def cue_fixture():
    source = {"exercises": [
        {"id": "form", "relationship": "ease-suffixes",
         "translation": "Base: 読む（よむ）. Form やすい in affirmative plain nonpast. Use hiragana.",
         "options": [{"label": "読みやすい"}, {"label": "読みにくい"}]},
        {"id": "context", "relationship": "ease-context",
         "translation": "Base: 食べる（たべる）. Choose やすい, にくい or づらい in affirmative plain past. Use hiragana.",
         "options": [{"label": "食べやすかった"}, {"label": "食べにくかった"}]},
        {"id": "method", "relationship": "method-nouns",
         "translation": "Build from 名前を書く（なまえをかく）: かた, する, のしかた, を, の, 方法, かた/方, しかた/仕方.",
         "options": [{"label": "名前の書き方"}, {"label": "名前の書きのしかた"}]},
        {"id": "recover", "relationship": "adverb-forms",
         "translation": "Recover the adjective from 高かった（たかかった）, not a past predicate.",
         "options": [{"label": "高く"}, {"label": "高に"}]},
        {"id": "quality", "relationship": "quality-nouns",
         "translation": "Recover きれいだった, then form its さ noun.",
         "options": [{"label": "きれいさ"}, {"label": "きれさ"}]},
        {"id": "role", "relationship": "description-roles",
         "translation": "Classify: 名詞（めいし） or 動作修飾（どうさしゅうしょく）. Base: 長い（ながい）.",
         "options": [{"label": "名詞"}, {"label": "動作修飾"}]},
    ]}
    russian = deepcopy(source)
    cues = [
        "Образуйте от 読む（よむ） форму с やすい: утвердительную простую, непрошедшее время; пишите хираганой.",
        "Выберите для 食べる（たべる） суффикс やすい, にくい или づらい и образуйте утвердительную простую форму прошедшего времени; хираганой.",
        "Образуйте название способа от 名前を書く（なまえをかく）: かた, する, のしかた, を, の, 方法, かた/方, しかた/仕方.",
        "Образуйте определение действия: восстановите прилагательное из 高かった（たかかった）, не прошедшее сказуемое.",
        "Образуйте название качества: восстановите прилагательное из きれいだった и добавьте さ.",
        "Определите роль: 名詞（めいし） или 動作修飾（どうさしゅうしょく）. Основа: 長い（ながい）.",
    ]
    for row, cue in zip(russian["exercises"], cues):
        row["translation"] = cue
    return source, russian


def next_fixture():
    return {"exercises": [], "introductionGroups": [
        {"id": "productive-descriptions-ease-suffixes", "next": [
            {"groupId": "n5-adjective-foundations-forms", "importance": 2, "reason": "Reuse"},
            {"groupId": "productive-descriptions-ease-context", "importance": 2, "reason": "Select"},
            {"groupId": "n5-comparisons-change-excess-formation", "importance": 2, "reason": "Later"},
        ]},
        {"id": "productive-descriptions-adverb-forms", "next": [
            {"groupId": "productive-descriptions-quality-nouns", "importance": 2, "reason": "Compare"},
            {"groupId": "transitivity-results-quality", "importance": 2, "reason": "Later"},
        ]},
    ]}


def provenance_fixture():
    head, tree = "a" * 40, "b" * 40
    review_path = "docs/translation-batches/w43-learner-review-001.md"
    registry_path = "docs/translation-batches/w43-reviewer-cues-001.json"
    proposal_path = "docs/translation-batches/w43-vocabulary-proposal-001.json"
    registry = {"reviewedRevision": head, "sets": {PRODUCTIVE: [
        {"exerciseIds": ["one"], "cueSha256": sha256("Образуйте.".encode()).hexdigest()}]}}
    registry_raw = encoded(registry)
    proposal = b'{"reviewer":"independent","exercises":[]}\n'
    artifacts = {review_path: b"bounded learner acceptance\n", registry_path: registry_raw, proposal_path: proposal}
    receipt = {
        "status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE,
        "cueReview": "docs/translation-batches/w43-cue-review.json",
        "reviewedRevision": head, "reviewedTree": tree,
        "reviewEvidence": [review_path], "controllerResolution": review_path,
        "proposal": {"path": proposal_path, "rawBytes": len(proposal), "rawSha256": sha256(proposal).hexdigest()},
    }
    cue_review = {
        "reviewer": "independent", "reviewedRevision": head,
        "reviewEvidence": [review_path, registry_path],
        "derivedFrom": {"path": registry_path, "rawSha256": sha256(registry_raw).hexdigest()},
        "sets": deepcopy(registry["sets"]),
    }
    russian = {p: b"reviewed learner bytes\n" for p in (*NEW, OWNER)}
    reviewed = {"revision": head, "tree": tree, "ancestor": True, "files": deepcopy(russian)}
    pin = {"revision": head, "tree": tree, "cueRegistrySha256": sha256(registry_raw).hexdigest(),
           "proposalSha256": sha256(proposal).hexdigest()}
    return receipt, cue_review, artifacts, reviewed, russian, pin


class W43Cues(unittest.TestCase):
    def test_distinct_operations_keep_bases_readings_and_answer_independent_scaffolding(self):
        source, russian = cue_fixture()
        self.assertEqual(invoke(self, "cue_problems", PRODUCTIVE, source, russian), [])
        for index, old, new in [
            (0, "Образуйте", "Выберите"), (1, "Выберите", "Образуйте"),
            (1, "и образуйте", "и запомните"), (5, "Определите", "Образуйте"),
            (0, "（よむ）", ""), (2, "かた/方", "方/かた"),
            (0, "утвердительную", "отрицательную"), (0, "непрошедшее", "прошедшее"),
            (1, "прошедшего", "непрошедшего"), (1, "хираганой", "любым способом"),
            (3, "восстановите", "используйте"),
        ]:
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(index=index, old=old):
                self.assertTrue(invoke(self, "cue_problems", PRODUCTIVE, source, changed))

    def test_unknown_operations_and_added_solved_forms_are_rejected(self):
        source, russian = cue_fixture()
        russian["exercises"][0]["translation"] += " Ответ: 読みやすい."
        self.assertTrue(invoke(self, "cue_problems", PRODUCTIVE, source, russian))
        source, russian = cue_fixture()
        source["exercises"][0]["relationship"] = "new-operation"
        self.assertTrue(invoke(self, "cue_problems", PRODUCTIVE, source, russian))

    def test_phrase_formation_and_entailment_are_not_a_uniform_choice_template(self):
        source = {"exercises": [
            {"id": "material", "relationship": "material-forms",
             "translation": "Negate 牛乳（ぎゅうにゅう） with できている in ordinary polite nonpast. Use hiragana.",
             "options": [{"label": "牛乳でできています"}, {"label": "牛乳でできていません"}]},
            {"id": "judgment", "relationship": "feature-reading",
             "translation": "Judge: 言える（いえる） or 言えない（いえない）.",
             "options": [{"label": "言える"}, {"label": "言えない"}]},
        ]}
        russian = deepcopy(source)
        russian["exercises"][0]["translation"] = (
            "Образуйте отрицательную форму с 牛乳（ぎゅうにゅう） и できている: вежливую непрошедшую; пишите хираганой.")
        russian["exercises"][1]["translation"] = "Определите по тексту: 言える（いえる） или 言えない（いえない）."
        self.assertEqual(invoke(self, "cue_problems", DESCRIPTIVE, source, russian), [])
        for index, old, new in [
            (0, "отрицательную", "утвердительную"), (0, "вежливую", "простую"),
            (1, "Определите", "Образуйте"), (1, "言える（いえる）", "言えた（いえた）"),
        ]:
            changed = deepcopy(russian)
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            self.assertTrue(invoke(self, "cue_problems", DESCRIPTIVE, source, changed))

    def test_reviewed_registry_binds_actual_membership_and_decoded_cue_bytes(self):
        russian = {"exercises": [{"id": "a", "translation": "Определите."},
                                 {"id": "b", "translation": "Определите."},
                                 {"id": "c", "translation": "Образуйте."}]}
        registry = [{"exerciseIds": ["a", "b"], "cueSha256": sha256("Определите.".encode()).hexdigest()},
                    {"exerciseIds": ["c"], "cueSha256": sha256("Образуйте.".encode()).hexdigest()}]
        self.assertEqual(invoke(self, "accepted_cue_errors", russian, registry), [])
        for mutate in [
            lambda r: r.pop(), lambda r: r[0].update(cueSha256="stale"),
            lambda r: r[0]["exerciseIds"].append("a"),
            lambda r: r[1]["exerciseIds"].append("b"),
        ]:
            changed = deepcopy(registry)
            mutate(changed)
            self.assertTrue(invoke(self, "accepted_cue_errors", russian, changed))
        russian["exercises"][1]["translation"] += " Новое условие."
        self.assertTrue(invoke(self, "accepted_cue_errors", russian, registry))


class W43Projection(unittest.TestCase):
    def test_grading_order_dependencies_and_card_buttons_are_not_translation_fields(self):
        source = {"title": "Lesson", "exercises": [
            {"id": "one", "prompt": "本を____。", "translation": "Form", "answer": "a",
             "acceptedAnswers": ["読む", "よむ"],
             "vocabulary": {"spans": [{"start": 0, "end": 1, "text": "本", "reading": "ほん",
                                        "headword": "本", "gloss": "book"}]},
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
            lambda r: r["exercises"][0].update(prompt="本は____。"),
            lambda r: r["exercises"][0]["vocabulary"]["spans"][0].update(word="本"),
            lambda r: r["exercises"][0]["vocabulary"]["spans"][0].update(reading="もと"),
        ]:
            changed = deepcopy(russian)
            mutate(changed)
            self.assertTrue(invoke(self, "projection_errors", source, changed))

    def test_next_drops_are_exact_and_become_invalid_when_targets_are_available(self):
        source = next_fixture()
        available = {"n5-adjective-foundations-forms", "productive-descriptions-ease-context",
                     "productive-descriptions-quality-nouns"}
        adjusted, errors = invoke(self, "adjusted_source", PRODUCTIVE, source, [], available)
        self.assertEqual(errors, [])
        self.assertEqual([[n["groupId"] for n in g["next"]] for g in adjusted["introductionGroups"]],
                         [["n5-adjective-foundations-forms", "productive-descriptions-ease-context"],
                          ["productive-descriptions-quality-nouns"]])
        self.assertEqual(source, next_fixture())
        for target in ["n5-comparisons-change-excess-formation", "transitivity-results-quality"]:
            self.assertTrue(invoke(self, "adjusted_source", PRODUCTIVE, source, [], available | {target})[1])
        self.assertTrue(invoke(self, "adjusted_source", PRODUCTIVE, source, [], available - {"n5-adjective-foundations-forms"})[1])
        source["introductionGroups"][0]["next"].pop()
        self.assertTrue(invoke(self, "adjusted_source", PRODUCTIVE, source, [], available)[1])

    def test_span_changes_need_exact_occurrences_and_independent_registration(self):
        span = {"start": 0, "end": 2, "text": "毎朝", "reading": "まいあさ", "headword": "毎朝", "gloss": "every morning"}
        source = {"exercises": [{"id": "x", "vocabulary": {"spans": [span]}}], "introductionGroups": []}
        change = {"exerciseId": "x", "op": "remove", "span": span, "finding": "F1", "reason": "discloses evidence"}
        adjusted, errors = invoke(self, "adjusted_source", DESCRIPTIVE, source, [change], set())
        self.assertEqual(errors, [])
        self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"], [])
        self.assertTrue(invoke(self, "adjusted_source", DESCRIPTIVE, source,
                               [{**change, "span": {**span, "start": 1}}], set())[1])
        self.assertTrue(invoke(self, "span_change_errors", {DESCRIPTIVE: [change]}, False))
        self.assertEqual(invoke(self, "span_change_errors", {}, False), [])

    def test_reviewed_disclosure_removals_require_all_nine_exact_occurrences(self):
        occurrences = [
            ("descriptive-contexts-nonmetal-lid", 5, 7, "本体"),
            ("descriptive-contexts-nonmetal-lid", 13, 15, "ふた"),
            ("descriptive-contexts-nonmetal-lid", 16, 17, "木"),
            ("descriptive-contexts-reply-to-work-style-antecedent", 34, 38, "できます"),
            ("descriptive-contexts-reply-to-work-style-already-doing", 34, 38, "できます"),
            ("descriptive-contexts-lid-versus-body-lid", 26, 28, "不明"),
            ("descriptive-contexts-lid-versus-body-body-too", 26, 28, "不明"),
            ("descriptive-contexts-expression-not-motive-appearance", 23, 29, "分かりません"),
            ("descriptive-contexts-expression-not-motive-genuine-feeling", 23, 29, "分かりません"),
        ]
        approved = {DESCRIPTIVE: [
            {"exerciseId": identity, "op": "remove",
             "span": {"start": start, "end": end, "text": text}}
            for identity, start, end, text in occurrences]}
        self.assertEqual(invoke(self, "span_change_errors", approved, True), [])
        for mutate in [
            lambda changes: changes[DESCRIPTIVE].pop(),
            lambda changes: changes[DESCRIPTIVE].append(deepcopy(changes[DESCRIPTIVE][0])),
            lambda changes: changes[DESCRIPTIVE][0]["span"].update(start=4),
            lambda changes: changes[DESCRIPTIVE][0]["span"].update(text="材料"),
            lambda changes: changes[DESCRIPTIVE][0].update(op="add"),
            lambda changes: changes[DESCRIPTIVE][0].update(exerciseId="another-context"),
            lambda changes: changes.update({PRODUCTIVE: changes.pop(DESCRIPTIVE)}),
        ]:
            changed = deepcopy(approved)
            mutate(changed)
            with self.subTest(mutation=mutate):
                self.assertTrue(invoke(self, "span_change_errors", changed, True))


class W43Navigation(unittest.TestCase):
    def test_frozen_source_hrefs_are_flattened_without_losing_retained_navigation(self):
        omitted = (
            "ability-and-perception.md",
            "tendency-and-noun-suffixes.md#8-がたい-and-にくい",
            "comparisons-change-and-degree.md#より-and-ほう-follow-the-property-not-the-word-order-alone",
            "actions-events-and-results.md#2-make-something-different-or-describe-its-becoming-different",
            "nouns-from-verbs-and-adjectives.md#2-adjective--さ-name-a-quality-or-degree",
            "comparisons-change-and-degree.md#すぎる-too-much-for-a-relevant-standard",
            "tendency-and-noun-suffixes.md#3-み-and-さ",
            "pointing-and-asking-questions.md#asking-which-one-which-noun-or-where",
        )
        source = ("# Lesson\n読む\n[existing](japanese-adjective-foundations.md#time-and-negation)\n"
                  + "\n".join(f"[topic]({url})" for url in omitted)
                  + "\n[Source](https://example.com/)\n")
        russian = "# Урок\n読む\n[текущий](japanese-adjective-foundations.md)\nТемы.\n[Источник](https://example.com/)\n"
        self.assertIn("OMITTED_ARTICLES", CHECK, "W43 omission behavior has not been implemented")
        self.assertEqual(invoke(self, "article_errors", source, russian, CHECK["OMITTED_ARTICLES"], {OWNER}), [])

    def test_article_preserves_all_ordered_urls_except_exact_local_omissions_and_anchors(self):
        source = ("# Lesson\r\n読む\r\n[first](japanese-adjective-foundations.md#time-and-negation)\r\n"
                  "[second](japanese-adjective-foundations.md#two-basic-patterns)\r\n"
                  "[later](absent.md)\r\n[Source](https://example.com/)\r\n"
                  "[Evidence](https://github.com/stop-cran/learning-japanese/blob/main/docs/grammar-descriptive-contexts-sources.json)\r\n")
        russian = ("# Урок\n読む\n[первое](japanese-adjective-foundations.md)\n"
                   "[второе](japanese-adjective-foundations.md)\nПозже.\n[Источник](https://example.com/)\n"
                   "[Свидетельство](https://github.com/stop-cran/learning-japanese/blob/main/docs/grammar-descriptive-contexts-sources.json)\n")
        present = {OWNER}
        self.assertEqual(invoke(self, "article_errors", source, russian, {"absent.md": 1}, present), [])
        for old, new in [
            ("読む", "読んだ"), ("# Урок", "## Урок"),
            ("https://example.com/", "https://wrong.example/"),
            ("/blob/main/", "/blob/d63eadf/"),
            ("japanese-adjective-foundations.md)", "japanese-adjective-foundations.md#new)"),
        ]:
            self.assertTrue(invoke(self, "article_errors", source, russian.replace(old, new),
                                   {"absent.md": 1}, present))
        self.assertTrue(invoke(self, "article_errors", source, russian, {"absent.md": 1}, present | {"articles/absent.md"}))
        self.assertTrue(invoke(self, "article_errors", source, russian, {"absent.md": 2}, present))

    def test_reverse_wrapper_preserves_quotation_marks_other_prose_and_line_endings(self):
        base = "разбираются в теме «Лёгкость, способы и описательные формы».\n".encode()
        final = "разбираются в теме «[Лёгкость, способы и описательные формы](ease-methods-and-descriptive-forms.md)».\n".encode()
        self.assertEqual(invoke(self, "owner_errors", OWNER, base, final), [])
        for changed in [
            final.replace("разбираются".encode(), "изучаются".encode()),
            final.replace(b"\n", b"\r\n"),
            final.replace(b".md)", b".md#English)"),
        ]:
            self.assertTrue(invoke(self, "owner_errors", OWNER, base, changed))
        self.assertTrue(invoke(self, "owner_errors", "words/場合.md", base, final))


class W43Adoption(unittest.TestCase):
    def test_scope_excludes_both_neighboring_lanes_and_historical_checkers(self):
        good = [*NEW, OWNER, "docs/translation-batches/w43-cue-review.json", "tools/test_w43_closure.py"]
        bad = ["grammar/conditionals-core.json", "words/場合.md", "kanji/井.md",
               "docs/translation-batches/w41-closure-check.py", "tools/test_w41_closure.py"]
        self.assertEqual(invoke(self, "outside_scope", good + bad), sorted(bad))

    def test_tracking_extends_only_the_bounded_owner_and_three_new_objects(self):
        source, russian = b"source\r\n", "текст\n".encode()
        fields = {"coverage": "complete", "reviewStatus": "accepted", "sourceCommit": SOURCE,
                  "sourceRawSha256": sha256(source).hexdigest(), "sourceSha256": sha256(b"source\n").hexdigest()}
        old = {"checkpoint": None, "records": [
            {"path": "words/本.md", "reviewStatus": "accepted"},
            {**fields, "path": OWNER, "sourceCommit": "old-source", "adaptations": ["old"],
             "reviewEvidence": ["old"], "omittedOptionalLinks": ["ease-methods-and-descriptive-forms.md",
                                                                "koto-wake-and-formal-nouns.md"]}]}
        new = deepcopy(old)
        owner = new["records"][1]
        owner["adaptations"].append("W43 wrapper")
        owner["reviewEvidence"].append(ACCEPTED)
        owner["omittedOptionalLinks"].remove("ease-methods-and-descriptive-forms.md")
        for path in NEW:
            new["records"].append({**fields, "path": path, "adaptations": ["W43"],
                                   "reviewEvidence": [ACCEPTED], "omittedOptionalLinks": []})
        inputs = {}
        for row in new["records"][1:]:
            row.update(ruRawSha256=sha256(russian).hexdigest(), ruGitRawSha256=sha256(russian).hexdigest(),
                       ruSha256=sha256(russian).hexdigest())
            inputs[row["path"]] = (source, russian, list(row["omittedOptionalLinks"]))
        self.assertEqual(invoke(self, "ledger_errors", old, new, inputs), [])
        for mutate in [
            lambda r: r.update(checkpoint="approved"),
            lambda r: r["records"][0].update(reviewStatus="pending"),
            lambda r: r["records"].reverse(),
            lambda r: r["records"][1].update(sourceCommit=SOURCE),
            lambda r: r["records"][1].update(reviewEvidence=[ACCEPTED]),
            lambda r: r["records"][1].update(omittedOptionalLinks=[]),
            lambda r: r["records"][-1].update(sourceRawSha256=sha256(b"source\n").hexdigest()),
            lambda r: r["records"][-1].update(ruRawSha256="stale"),
        ]:
            changed = deepcopy(new)
            mutate(changed)
            self.assertTrue(invoke(self, "ledger_errors", old, changed, inputs))

    def test_acceptance_binds_all_four_files_and_raw_lf_baseline_domains(self):
        records = {p: {"sourceCommit": SOURCE, "sourceRawSha256": sha256(b"en\r\n").hexdigest(),
                       "sourceSha256": sha256(b"en\n").hexdigest(), "ruRawSha256": "actual",
                       "ruGitRawSha256": "actual", "ruSha256": "normalized",
                       "baseReviewedRawSha256": "old" if p == OWNER else None,
                       "omittedOptionalLinks": []} for p in (*NEW, OWNER)}
        receipt = {"records": deepcopy(records)}
        self.assertEqual(invoke(self, "acceptance_errors", receipt, records), [])
        for mutate in [
            lambda r: r["records"].pop(OWNER),
            lambda r: r["records"][ARTICLE].update(sourceRawSha256=sha256(b"en\n").hexdigest()),
            lambda r: r["records"][OWNER].update(baseReviewedRawSha256="another-owner"),
            lambda r: r["records"][DESCRIPTIVE].update(ruGitRawSha256="stale"),
        ]:
            changed = deepcopy(receipt)
            mutate(changed)
            self.assertTrue(invoke(self, "acceptance_errors", changed, records))

    def test_adoption_requires_independently_pinned_ancestor_and_unchanged_learner_bytes(self):
        args = provenance_fixture()
        self.assertEqual(invoke(self, "provenance_errors", *args), [])
        for mutate in [
            lambda a: a[0].update(status="pending"),
            lambda a: a[0].update(reviewedRevision="c" * 40),
            lambda a: a[0].update(reviewEvidence=[]),
            lambda a: a[2].clear(),
            lambda a: a[3].update(ancestor=False),
            lambda a: a[3].update(tree="c" * 40),
            lambda a: a[4].update({OWNER: b"unreviewed owner change\n"}),
            lambda a: a.__setitem__(5, None),
        ]:
            changed = list(deepcopy(args))
            mutate(changed)
            self.assertTrue(invoke(self, "provenance_errors", *changed))

    def test_rewritten_cue_registry_or_proposal_cannot_self_authorize_with_new_hashes(self):
        args = provenance_fixture()
        for index in ["registry", "proposal"]:
            changed = list(deepcopy(args))
            raw = encoded({"reviewer": "replacement", "sets": {}, "exercises": []})
            if index == "registry":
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
