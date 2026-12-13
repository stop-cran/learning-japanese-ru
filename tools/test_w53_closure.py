"""Hermetic W53 ownership, source projection, cue and review boundaries."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/translation-batches/w53-closure-check.py"
CHECK = runpy.run_path(str(SCRIPT)) if SCRIPT.exists() else {}
CAUSE = "grammar/causative-perspective.json"
HOPE = "grammar/hopes-wishes.json"
ARTICLE = "articles/making-letting-and-being-made-to-act.md"
REUSED = "articles/volition-plans-and-goals.md"
NEW = (ARTICLE, CAUSE, HOPE)
LABEL = "Заставить, позволить и быть вынужденным действовать"
WRAPPERS = (
    "articles/japanese-verb-foundations.md",
    "articles/passive-and-affected-participants.md",
    "articles/sentence-composition-and-text-grammar.md",
)
OWNER = "grammar/connected-text-grammar-intermediate.json"
OWNERS = (*WRAPPERS, OWNER)
TARGET = "causative-perspective-causative-roles"
GROUP = "connected-text-grammar-intermediate-voice-in-text"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
SCOPE = "docs/translation-batches/w53-grammar-scope.json"
CHANGES = "docs/translation-batches/w53-span-changes.json"
CUES = "docs/translation-batches/w53-cue-review.json"
ACCEPTED = "docs/translation-batches/w53-grammar-reviewed-source.json"


def invoke(test, name, *args):
    test.assertIn(name, CHECK, f"W53 {name} behavior has not been implemented")
    return CHECK[name](*args)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def cue_fixture(rows):
    source = {"exercises": [{"id": row[0], "relationship": row[1], "translation": row[2],
                            "options": [{"label": label} for label in row[4]]} for row in rows]}
    russian = deepcopy(source)
    for exercise, row in zip(russian["exercises"], rows):
        exercise["translation"] = row[3]
    return source, russian


def next_fixture():
    return {"exercises": [], "introductionGroups": [
        {"id": "causative-perspective-" + name, "next": [
            {"groupId": target, "importance": 2, "reason": "Next"} for target in targets]}
        for name, targets in (
            ("causative-formation", [TARGET, "n5-verb-foundations-finite"]),
            ("causative-roles", ["causative-perspective-make-let", "desire-comparisons-participants"]),
            ("make-let", ["causative-perspective-cp-formation"]),
            ("cp-formation", ["causative-perspective-cp-roles", "passive-participants-formation"]),
            ("cp-roles", ["causative-perspective-short-forms"]), ("short-forms", []))]}


class W53Cues(unittest.TestCase):
    def check_mutations(self, path, rows, mutations):
        en, ru = cue_fixture(rows)
        self.assertEqual(invoke(self, "cue_problems", path, en, ru), [])
        for index, old, new in mutations:
            changed = deepcopy(ru)
            self.assertIn(old, changed["exercises"][index]["translation"])
            changed["exercises"][index]["translation"] = changed["exercises"][index]["translation"].replace(old, new)
            with self.subTest(old=old, new=new):
                self.assertTrue(invoke(self, "cue_problems", path, en, changed))

    def test_full_causatives_preserve_operation_voice_polarity_and_frame(self):
        rows = []
        for identity, relation, voice, ru_voice, polarity, ru_polarity in (
                ("cause", "causative-formation", "causative", "побудительного", "affirmative", "утвердительную"),
                ("passive", "cp-formation", "causative-passive", "побудительно-страдательного", "negative", "отрицательную")):
            rows.append((identity, relation,
                         f"From 読む（よむ）, read, form the standard unshortened {voice} in the ordinary plain {polarity} past. "
                         "For a negative use なかった; keep the printed frame and add no aspect, clause or sentence-ending particle.",
                         f"Образуйте от 読む（よむ）, читать, стандартную полную {ru_polarity} форму {ru_voice} залога "
                         "простого прошедшего времени. Для отрицания используйте なかった; сохраните данную рамку, "
                         "не добавляйте аспект, часть предложения или конечную частицу.", ["読ませた", "読ませなかった"]))
        self.check_mutations(CAUSE, rows, [
            (0, "Образуйте", "Определите"), (0, "полную", "сокращённую"),
            (0, "утвердительную", "отрицательную"), (1, "отрицательную", "утвердительную"),
            (1, "побудительно-страдательного", "побудительного"), (0, "прошедшего", "непрошедшего"),
            (0, "рамку", "описание"), (0, "не добавляйте", "добавляйте"), (0, "なかった", "ない")])

    def test_role_codes_keep_action_question_and_first_introduction_not_final_clause(self):
        self.check_mutations(CAUSE, [
            ("causer", "causative-roles",
             "Which entity causes or arranges the action? Codes: 第一（だいいち） = first named entity; 第二（だいに） = second. "
             "Kana codes are accepted, not button order. Lexical verb: 読む（よむ）, read.",
             "Определите, кто вызывает или организует действие. Метки: 第一（だいいち） — первый названный участник; "
             "第二（だいに） — второй. Принимается ответ каной; это не порядок кнопок. Глагол: 読む（よむ）, читать.",
             ["第一", "第二"]),
            ("transfer-made-to-sing", "cp-roles",
             "Who performs the singing, rather than causing it? Count the people from their FIRST introduction, "
             "not from the final clause. Lexical base: 歌う（うたう）, sing. Labels: 第一（だいいち） = the first named person, "
             "先生; 第二（だいに） = the second named person, 生徒. Use only a printed label or its given kana reading.",
             "Определите, кто выполняет пение, а не вызывает его. Считайте людей по первому упоминанию, не по последней части. "
             "Основа: 歌う（うたう）, петь. Метки: 第一（だいいち） — первый названный человек, 先生; 第二（だいに） — второй, 生徒. "
             "Используйте только данную метку или её чтение каной.", ["第一", "第二"]),
        ], [(0, "вызывает или организует", "наблюдает"), (0, "не порядок кнопок", "порядок кнопок"),
            (1, "первому упоминанию", "последнему упоминанию"), (1, "не по последней", "по последней"),
            (1, "выполняет пение", "слушает пение"), (1, "先生", "教師")])

    def test_make_let_and_photo_exception_do_not_become_general_rule(self):
        self.check_mutations(CAUSE, [
            ("meal", "make-let",
             "Classify the final causative. Labels: 強制（きょうせい） = requiring despite the expressed wish; "
             "許可（きょか） = permitting the requested action. These labels do not assert physical force or anger. Kana accepted.",
             "Определите значение последнего побудительного глагола. Метки: 強制（きょうせい） — требование вопреки выраженному "
             "желанию; 許可（きょか） — разрешение на запрошенное действие. Метки не утверждают физическую силу или гнев. "
             "Принимается кана.", ["強制", "許可"]),
            ("transfer-photo-permission", "make-let",
             "Classify TODAY'S product-photograph action under the stated exception, not the shop's general rule. "
             "Lexical base: 撮る（とる）, photograph. Labels: 強制（きょうせい） = requiring despite the expressed wish; "
             "許可（きょか） = permitting the requested action. Use only a printed label or its given kana reading.",
             "Определите сегодняшнее действие по съёмке товара в рамках исключения, а не общее правило магазина. "
             "Основа: 撮る（とる）, фотографировать. Метки: 強制（きょうせい） — требование вопреки выраженному желанию; "
             "許可（きょか） — разрешение на запрошенное действие. Используйте только данную метку или чтение каной.",
             ["強制", "許可"]),
        ], [(0, "вопреки", "согласно"), (0, "не утверждают", "утверждают"),
            (1, "сегодняшнее", "обычное"), (1, "исключения", "правила"), (1, "а не общее", "и общее")])

    def test_shortening_and_expansion_preserve_direction_and_do_not_copy_the_base(self):
        self.check_mutations(CAUSE, [
            ("short", "short-forms", "Shorten 読ませられた for 読む（よむ）. Keep affirmative plain past, participants and "
             "causative-passive meaning. Change the supplied form rather than repeating it.",
             "Сократите 読ませられた для 読む（よむ）. Сохраните утвердительную простую форму прошедшего времени, участников "
             "и побудительно-страдательное значение. Измените данную форму, не повторяйте её.", ["読まされた"]),
            ("long", "short-forms", "Expand 読まされた for 読む（よむ）. Keep affirmative plain past, participants and "
             "causative-passive meaning. Change the supplied form rather than repeating it.",
             "Разверните 読まされた для 読む（よむ）. Сохраните утвердительную простую форму прошедшего времени, участников "
             "и побудительно-страдательное значение. Измените данную форму, не повторяйте её.", ["読ませられた"]),
        ], [(0, "Сократите", "Разверните"), (1, "Разверните", "Сократите"),
            (0, "не повторяйте", "повторяйте"), (1, "участников", "слова")])

    def test_hope_frames_keep_nonpast_printed_ending_noun_and_negative_target(self):
        self.check_mutations(HOPE, [
            ("rain", "hope-forms",
             "Form the requested hope using a short plain nonpast predicate + といい/とよい; use ない for a negative. "
             "Keep lexical kanji as supplied or use its kana reading; write other endings in kana. "
             "The printed ですね remains outside the answer. Base: 雨です（あめです）. "
             "Using the supplied noun predicate, hope that tomorrow morning is not rainy.",
             "Образуйте надежду с простой формой непрошедшего времени + といい/とよい; для отрицания используйте ない. "
             "Сохраните данные лексические кандзи или их чтение каной; остальные окончания пишите каной. "
             "Напечатанное ですね не включайте в ответ. Основа: 雨です（あめです）. "
             "Используйте данное именное сказуемое: надежда, что завтра утром не будет дождя.", ["雨でないといい"]),
        ], [(0, "непрошедшего", "прошедшего"), (0, "не включайте", "включайте"),
            (0, "именное", "глагольное"), (0, "не будет", "будет"), (0, "ない", "なかった")])

    def test_wish_frames_keep_plain_embedded_vs_polite_final_and_potential(self):
        tail_en = " Keep lexical kanji or kana; other endings in kana; retain に in ように. Do not add another predicate or modal."
        tail_ru = " Сохраните лексические кандзи или кану; другие окончания пишите каной; сохраните に в ように. " \
                  "Не добавляйте другое сказуемое или модальность."
        self.check_mutations(HOPE, [
            ("plain", "prayer-forms", "Base: 成功します（せいこうします）. Use affirmative plain nonpast wish content "
             "before the printed prayer verb." + tail_en,
             "Образуйте от 成功します（せいこうします） утвердительное содержание желания в простой форме непрошедшего "
             "времени перед напечатанным глаголом молитвы." + tail_ru, ["成功するように"]),
            ("polite", "prayer-forms", "Base: 合格できる（ごうかくできる, the potential is already supplied）. "
             "Express a final wish using the ordinary affirmative ます form of the supplied potential predicate." + tail_en,
             "Образуйте от 合格できる（ごうかくできる, потенциальная форма уже дана） конечное пожелание с обычной "
             "утвердительной формой на ます данного потенциального сказуемого." + tail_ru, ["合格できますように"]),
        ], [(0, "простой", "вежливой"), (0, "перед напечатанным", "после напечатанного"),
            (1, "конечное", "встроенное"), (1, "потенциальная форма уже дана", "потенциальную форму добавьте"),
            (1, "Не добавляйте", "Добавляйте"), (0, "ように", "よう")])

    def test_claim_cue_retains_not_established_is_not_false_and_partition_membership(self):
        en = "Judge the claim from that utterance alone. Respond 言える（いえる） or 言えない（いえない）. " \
             "Do not assume unstated events or identify every unstated claim as false."
        ru = "Определите, следует ли утверждение только из данного высказывания. Ответьте 言える（いえる） или " \
             "言えない（いえない）. Не предполагайте неназванные события и не считайте любое неподтверждённое утверждение ложным."
        self.check_mutations(HOPE, [(x, "interpretation", en, ru, ["言える", "言えない"]) for x in ("yes", "no")],
                             [(0, "только из данного", "из любого"), (0, "не считайте", "считайте")])
        source, russian = cue_fixture([(x, "interpretation", en + suffix, ru + suffix, ["言える", "言えない"])
                                       for x, suffix in (("a", ""), ("b", ""), ("c", " Иначе."))])
        self.assertEqual(invoke(self, "cue_problems", HOPE, source, russian), [])
        for index, text in ((1, ru + " "), (2, ru)):
            wrong = deepcopy(russian)
            wrong["exercises"][index]["translation"] = text
            self.assertTrue(invoke(self, "cue_problems", HOPE, source, wrong))


class W53Boundaries(unittest.TestCase):
    def test_frozen_binding_rejects_raw_normalized_blob_and_byte_count_substitution(self):
        raw, blob = b"source\r\n", "a" * 40
        binding = {"gitBlob": blob, "rawSha256": sha256(raw).hexdigest(),
                   "lfSha256": sha256(b"source\n").hexdigest(), "rawBytes": 8,
                   "lines": 1, "CRLF": 1, "bareLF": 0}
        self.assertEqual(invoke(self, "binding_errors", binding, raw, blob), [])
        for key, value in (("rawSha256", sha256(b"source\n").hexdigest()), ("gitBlob", "b" * 40),
                           ("rawBytes", 7), ("CRLF", 0)):
            changed = {**binding, key: value}
            self.assertTrue(invoke(self, "binding_errors", changed, raw, blob))

    def test_contract_ownership_and_neighbor_reservations_cannot_be_widened(self):
        scope = {"sourceCommit": SOURCE, "toolingBaselineCommit": "e7f354f4b0458f535427ba46d25d01d0c92ed4f7",
                 "runtimePaths": list(NEW + OWNERS), "newPaths": list(NEW), "ownerPaths": list(OWNERS),
                 "reusePaths": [REUSED], "postW51OwnerPaths": [WRAPPERS[-1]],
                 "w48RuntimePaths": [f"words/card48-{i}.md" for i in range(100)],
                 "w50RuntimePaths": [f"words/card50-{i}.md" for i in range(100)],
                 "formalNounCardReservation": [f"words/formal-{i}.md" for i in range(20)],
                 "w51RuntimePaths": [WRAPPERS[-1], REUSED, "grammar/honorific-humble.json", "grammar/plans-goals.json",
                                     "articles/honorifics-humble-and-polite-language.md",
                                     "articles/benefactive-actions.md", "articles/japanese-requests-permission-and-rules.md"]}
        self.assertEqual(invoke(self, "scope_errors", scope), [])
        for mutate in (lambda s: s["runtimePaths"].append(REUSED),
                       lambda s: s.update(sourceCommit="b" * 40),
                       lambda s: s["w50RuntimePaths"].__setitem__(0, ARTICLE),
                       lambda s: s["formalNounCardReservation"].pop(),
                       lambda s: s["w51RuntimePaths"].remove(REUSED)):
            changed = deepcopy(scope)
            mutate(changed)
            self.assertTrue(invoke(self, "scope_errors", changed))

    def test_next_projection_keeps_seven_entries_and_requires_exact_omitted_position(self):
        source = next_fixture()
        available = {g["id"] for g in source["introductionGroups"]} | {
            "n5-verb-foundations-finite", "passive-participants-formation"}
        projected, errors = invoke(self, "adjusted_source", CAUSE, source, [], available)
        self.assertEqual(errors, [])
        self.assertEqual(sum(len(g["next"]) for g in projected["introductionGroups"]), 7)
        self.assertEqual(len(source["introductionGroups"][1]["next"]), 2)
        for changed, present in ((source, available | {"desire-comparisons-participants"}),
                                 (source, available - {"passive-participants-formation"})):
            self.assertTrue(invoke(self, "adjusted_source", CAUSE, changed, [], present)[1])
        wrong = deepcopy(source)
        wrong["introductionGroups"][1]["next"].reverse()
        self.assertTrue(invoke(self, "adjusted_source", CAUSE, wrong, [], available)[1])

    def test_hint_candidates_are_not_permission_and_accepted_answers_remain_immutable(self):
        source = {"exercises": [{"id": "transfer-photo-permission", "prompt": "いい", "acceptedAnswers": ["許可", "きょか"],
                                "options": [{"id": "yes", "label": "許可", "rationale": "Да"}],
                                "vocabulary": {"promptSha256": sha256("いい".encode()).hexdigest(),
                                               "spans": [{"start": 0, "end": 2, "text": "いい", "reading": "いい",
                                                          "headword": "いい", "gloss": "хорошо"}]}}],
                  "introductionGroups": []}
        removal = {"exerciseId": "transfer-photo-permission", "op": "remove", "span": {"start": 0, "end": 2, "text": "いい"}}
        self.assertTrue(invoke(self, "span_change_errors", {CAUSE: [removal]}, False))
        for mutate in (lambda d: d["exercises"][0]["acceptedAnswers"].pop(),
                       lambda d: d["exercises"][0]["vocabulary"]["spans"][0].update(word="いい"),
                       lambda d: d["exercises"][0]["vocabulary"]["spans"].clear()):
            wrong = deepcopy(source)
            mutate(wrong)
            self.assertTrue(invoke(self, "projection_errors", source, wrong))

    def test_three_wrappers_reverse_to_exact_bytes_and_preserve_w51_links(self):
        base = f"См. [{LABEL}](other.md).\nТема «{LABEL}».\n[Намерение, планы и цели](volition-plans-and-goals.md)\n".encode()
        final = base.replace(f"«{LABEL}»".encode(), f"«[{LABEL}](making-letting-and-being-made-to-act.md)»".encode())
        for path in WRAPPERS:
            self.assertEqual(invoke(self, "owner_errors", path, b"", base, final), [])
            for bad in (base, final.replace(b"\n", b"\r\n"), final.replace(b"(volition-", b"(wrong-")):
                self.assertTrue(invoke(self, "owner_errors", path, b"", base, bad))

    def test_photo_permission_exceptions_are_exact_and_do_not_remove_safe_controls(self):
        changes = [
            {"exerciseId": "transfer-photo-permission", "op": "remove",
             "span": {"start": 33, "end": 37, "text": "撮りたい"}},
            {"exerciseId": "transfer-photo-permission", "op": "remove",
             "span": {"start": 57, "end": 59, "text": "いい"}},
        ]
        self.assertEqual(invoke(self, "span_change_errors", {CAUSE: changes, HOPE: []}, True), [])
        self.assertTrue(invoke(self, "span_change_errors", {CAUSE: changes[:1], HOPE: []}, True))
        for extra in (
            {"exerciseId": "transfer-running-runner", "op": "remove",
             "span": {"start": 16, "end": 22, "text": "走りたくない"}},
            {"exerciseId": "transfer-photo-permission", "op": "remove",
             "span": {"start": 64, "end": 67, "text": "答えて"}},
            {"exerciseId": "transfer-photo-permission", "op": "remove",
             "span": {"start": 19, "end": 21, "text": "今日"}},
            {"exerciseId": "transfer-photo-permission", "op": "remove",
             "span": {"start": 48, "end": 50, "text": "今日"}},
        ):
            self.assertTrue(invoke(self, "span_change_errors", {CAUSE: changes + [extra], HOPE: []}, True))
        wrong = deepcopy(changes)
        wrong[0]["span"]["start"] = 32
        self.assertTrue(invoke(self, "span_change_errors", {CAUSE: wrong, HOPE: []}, True))

    def test_actual_photo_registry_applies_to_full_source_objects(self):
        changes = json.loads((ROOT / CHANGES).read_text(encoding="utf-8"))[CAUSE]
        source = next_fixture()
        safe = {"start": 64, "end": 67, "text": "答えて", "reading": "こたえて",
                "headword": "答える", "gloss": "answered"}
        source["exercises"] = [{
            "id": "transfer-photo-permission",
            "vocabulary": {"spans": [
                {"start": 33, "end": 37, "text": "撮りたい", "reading": "とりたい",
                 "headword": "撮る", "gloss": "want to take"},
                {"start": 57, "end": 59, "text": "いい", "reading": "いい",
                 "headword": "いい", "gloss": "fine"},
                safe,
            ]},
        }]
        available = {g["id"] for g in source["introductionGroups"]} | {
            "n5-verb-foundations-finite", "passive-participants-formation"}
        adjusted, errors = invoke(self, "adjusted_source", CAUSE, source, changes, available)
        self.assertEqual(errors, [])
        self.assertEqual(adjusted["exercises"][0]["vocabulary"]["spans"], [safe])
        self.assertEqual(len(source["exercises"][0]["vocabulary"]["spans"]), 3)
        for mutate in (lambda c: c[0].pop("finding"),
                       lambda c: c[0]["span"].pop("reading"),
                       lambda c: c[0]["span"].update(gloss="хочет сфотографировать")):
            bad = deepcopy(changes)
            mutate(bad)
            self.assertTrue(invoke(self, "adjusted_source", CAUSE, source, bad, available)[1])

    def test_incoming_next_is_third_and_reverse_delta_preserves_every_prior_byte(self):
        old = [{"groupId": "benefactive-requests-benefit-direction", "importance": 1, "reason": "Сохранить один."},
               {"groupId": "passive-participants-roles", "importance": 1, "reason": "Сохранить два."}]
        base = {"exercises": [{"id": "old", "explanation": "Без изменений."}],
                "introductionGroups": [{"id": GROUP, "next": old}]}
        source, final = deepcopy(base), deepcopy(base)
        source["introductionGroups"][0]["next"].append({"groupId": TARGET, "importance": 1, "reason": "Revisit roles."})
        final["introductionGroups"][0]["next"].append({"groupId": TARGET, "importance": 1, "reason": "Повторите роли."})
        self.assertEqual(invoke(self, "owner_errors", OWNER, encoded(source), encoded(base), encoded(final)), [])
        for mutate in (lambda d: d["introductionGroups"][0]["next"].reverse(),
                       lambda d: d["introductionGroups"][0]["next"][-1].update(importance=2),
                       lambda d: d["exercises"][0].update(explanation="Другое."),
                       lambda d: d["introductionGroups"][0]["next"][0].update(reason="Заменено.")):
            wrong = deepcopy(final)
            mutate(wrong)
            self.assertTrue(invoke(self, "owner_errors", OWNER, encoded(source), encoded(base), encoded(wrong)))
        self.assertTrue(invoke(self, "owner_errors", OWNER, encoded(source), encoded(base), encoded(final).replace(b"\n", b"\r\n")))

    def test_article_keeps_ordered_japanese_headings_and_non_omitted_links(self):
        kept = ["japanese-verb-foundations.md", "passive-and-affected-participants.md", "benefactive-actions.md"]
        omitted = ["desire-actions-and-outcomes.md", "giving-receiving-and-viewpoint.md", "attempts-compulsion-and-pretence.md"]
        source = "# Lesson\n読む。\n" + "\n".join(f"[Topic]({url})" for url in kept + omitted) + "\n[Source](https://example.org/grammar)\n"
        russian = "# Урок\n読む。\n" + "\n".join(f"[Тема]({url})" for url in kept) + "\nТема\nТема\nТема\n[Источник](https://example.org/grammar)\n"
        present = {"articles/" + p for p in kept}
        self.assertEqual(invoke(self, "article_errors", ARTICLE, source, russian, present), [])
        for bad in (russian.replace("読む", "読んだ"), russian.replace("# Урок", "## Урок"),
                    russian.replace("https://example.org/grammar", "https://example.org/other"),
                    russian.replace("[Тема](benefactive-actions.md)", "Тема")):
            self.assertTrue(invoke(self, "article_errors", ARTICLE, source, bad, present))
        self.assertTrue(invoke(self, "article_errors", ARTICLE, source, russian, present | {"articles/" + omitted[0]}))

    def test_readonly_reuse_rejects_raw_drift_even_when_normalized_text_matches(self):
        self.assertEqual(invoke(self, "reuse_errors", b"accepted\r\n", b"accepted\r\n", b"accepted\r\n"), [])
        self.assertTrue(invoke(self, "reuse_errors", b"accepted\r\n", b"accepted\n", b"accepted\n"))
        self.assertTrue(invoke(self, "reuse_errors", b"accepted\n", b"accepted\n", b"changed\n"))

    def test_scope_forbids_eighth_owner_cards_other_waves_and_historical_checker_edits(self):
        forbidden = [REUSED, "kanji/訳.md", "strokes/訳.json", "words/望む.md", "grammar/plans-goals.json",
                     "docs/translation-batches/w49-closure-check.py", "tools/test_w51_closure.py"]
        self.assertEqual(invoke(self, "outside_scope", [*NEW, *OWNERS, SCOPE, CHANGES, "tools/test_w53_closure.py", *forbidden]),
                         sorted(forbidden))

    def test_missing_publication_or_w51_acceptance_stops_before_reading_draft_content(self):
        revision = "a" * 40
        replies = {("rev-parse", "--verify", revision + "^{commit}"): revision.encode(),
                   ("show", f"{revision}:{SCOPE}"): encoded({"publicationBaselineCommit": None})}
        self.assertIn("snapshot", CHECK)
        def read(*args):
            self.assertIn(args, replies, f"premature content read: {args!r}")
            return replies[args]
        with patch.dict(CHECK["snapshot"].__globals__, {"git": read}):
            self.assertIn("post-W51", " ".join(invoke(self, "snapshot", revision, True)["errors"]))
            self.assertIn("accepted W51", " ".join(invoke(self, "snapshot", revision, False)["errors"]))


class W53Review(unittest.TestCase):
    def test_ledger_appends_three_only_and_never_reaccepts_or_modifies_reused_article(self):
        source, ru = b"source\r\n", "текст\n".encode()
        fields = {"coverage": "complete", "reviewStatus": "accepted", "sourceCommit": SOURCE,
                  "sourceRawSha256": sha256(source).hexdigest(), "sourceSha256": sha256(b"source\n").hexdigest()}
        old = {"checkpoint": None, "records": [{"path": REUSED, "reviewStatus": "accepted"}] + [
            {**fields, "path": p, "sourceCommit": "old", "adaptations": ["old"], "reviewEvidence": ["old"],
             "omittedOptionalLinks": []} for p in OWNERS]}
        new = deepcopy(old)
        for row in new["records"][1:]:
            row["adaptations"].append("W53 navigation")
            row["reviewEvidence"].append(ACCEPTED)
        new["records"].extend({**fields, "path": p, "adaptations": ["W53"], "reviewEvidence": [ACCEPTED]} for p in NEW)
        inputs = {}
        for row in new["records"][1:]:
            row.update(ruRawSha256=sha256(ru).hexdigest(), ruGitRawSha256=sha256(ru).hexdigest(), ruSha256=sha256(ru).hexdigest())
            inputs[row["path"]] = (source, ru, [])
        self.assertEqual(invoke(self, "ledger_errors", old, new, inputs), [])
        for mutate in (lambda d: d["records"][0].update(reviewStatus="pending"),
                       lambda d: d["records"].append(deepcopy(d["records"][0])),
                       lambda d: d["records"][1].update(sourceCommit=SOURCE),
                       lambda d: d["records"][-1].update(sourceRawSha256=sha256(b"source\n").hexdigest())):
            wrong = deepcopy(new)
            mutate(wrong)
            self.assertTrue(invoke(self, "ledger_errors", old, wrong, inputs))

    def test_acceptance_binds_seven_writes_plus_unchanged_companion_and_both_hash_domains(self):
        records = {p: {"sourceCommit": SOURCE, "sourceRawSha256": sha256(b"en\r\n").hexdigest(),
                       "sourceSha256": sha256(b"en\n").hexdigest(), "ruRawSha256": "reviewed",
                       "baseReviewedRawSha256": "prior", "omittedOptionalLinks": []} for p in (*NEW, *OWNERS, REUSED)}
        receipt = {"records": deepcopy(records)}
        self.assertEqual(invoke(self, "acceptance_errors", receipt, records), [])
        for mutate in (lambda r: r["records"].pop(REUSED),
                       lambda r: r["records"][ARTICLE].update(sourceRawSha256=sha256(b"en\n").hexdigest()),
                       lambda r: r["records"][REUSED].update(ruRawSha256="modified")):
            wrong = deepcopy(receipt)
            mutate(wrong)
            self.assertTrue(invoke(self, "acceptance_errors", wrong, records))

    def test_registry_identity_is_derived_from_independent_bytes_not_controller_assertions(self):
        rev, tree = "a" * 40, "b" * 40
        registry_path, proposal_path, evidence_path = "registry.json", "proposal.json", "review.md"
        registry = {"reviewer": "independent", "reviewedRevision": rev, "reviewedTree": tree, "sets": {CAUSE: []}}
        registry_raw, proposal_raw = encoded(registry), b'{"reviewer":"independent","exercises":[]}\n'
        artifacts = {registry_path: registry_raw, proposal_path: proposal_raw, evidence_path: b"review\n"}
        receipt = {"status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE, "cueReview": CUES,
                   "reviewedRevision": rev, "reviewedTree": tree, "reviewEvidence": [evidence_path],
                   "controllerResolution": evidence_path,
                   "proposal": {"path": proposal_path, "rawBytes": len(proposal_raw), "rawSha256": sha256(proposal_raw).hexdigest()}}
        cues = {**registry, "reviewEvidence": [registry_path, evidence_path],
                "derivedFrom": {"path": registry_path, "rawSha256": sha256(registry_raw).hexdigest()}}
        russian = {p: b"accepted\n" for p in (*NEW, *OWNERS, REUSED)}
        reviewed = {"revision": rev, "tree": tree, "ancestor": True, "files": deepcopy(russian)}
        pin = {"reviewer": "independent", "revision": rev, "tree": tree,
               "proposalSha256": sha256(proposal_raw).hexdigest(), "cueRegistrySha256": sha256(registry_raw).hexdigest()}
        args = [receipt, cues, artifacts, reviewed, russian, pin]
        self.assertEqual(invoke(self, "provenance_errors", *args), [])
        for mutate in (lambda a: a[1].update(reviewer="controller"),
                       lambda a: a[1].pop("reviewedTree"), lambda a: a[3].update(ancestor=False),
                       lambda a: a[4].update({REUSED: b"changed\n"}), lambda a: a[2].pop(proposal_path)):
            wrong = deepcopy(args)
            mutate(wrong)
            self.assertTrue(invoke(self, "provenance_errors", *wrong))
        for field, value in (("reviewer", "controller"), ("reviewedRevision", "c" * 40), ("reviewedTree", "d" * 40)):
            wrong = deepcopy(args)
            altered = {**registry, field: value}
            raw = encoded(altered)
            wrong[2][registry_path] = raw
            wrong[1]["derivedFrom"]["rawSha256"] = sha256(raw).hexdigest()
            wrong[5]["cueRegistrySha256"] = sha256(raw).hexdigest()
            self.assertTrue(invoke(self, "provenance_errors", *wrong))


if __name__ == "__main__":
    unittest.main()
