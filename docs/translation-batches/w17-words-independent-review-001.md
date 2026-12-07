# W17 independent learner review, 2026-12-07

Public summary of the single read-only nested reviewer's initial review. Snapshot: RU `8aed88235b0320c8ae25f15e6951e40a2b55a260`, the first head of [PR #176](https://github.com/stop-cran/learning-japanese-ru/pull/176), which contains the [initial learner candidate](w17-words-reconciliation.md) `bd72827b8c7fb4ac7f2a8cd4c21650d1bcfe3d03`; the later commits `50de4af3` and `8aed8823` change only the W17 records, checker, tests and manifest, which the reviewer verified. Base: `c53399a1f20d292737f01e397f47ac5fce537ac4`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes every correction. The author's response is in the [resolution](w17-words-review-resolution-001.md).

The reviewer, a native nested app session, returned one report on this snapshot. It says the app's Auto mode selects the model dynamically and that the model cannot be determined, so this record does not attribute the report to a model or family. It read English only through Git objects and ran its scripts in a temporary detached worktree of the snapshot, which it removed; the snapshot had no uncommitted content.

## Scope actually read

- **60 new word lessons** (the checker's cohort): every line side by side with the target: titles, prose, glosses, tables, examples and their Russian translations, readings, `quiz_exclusions` and links. The focus clusters were checked against the JMdict sense lists cited in the target's evidence: the entry families of N2 batches 41, 50, 51, 53, 57, 66, 73, 83, 84, 88, 89 and 90, and the N3–N2 supplement extract for 結う (1254600), 結わえる (1254680) and 保つ (1513250).
- **19 existing cards:** the base-to-candidate diff (80 files: 60 new, 15 kanji, 4 words and the [status register](w17-status-edits.json)) and a scripted unwrap of the Markdown link wrappers.
- **Records:** the [reconciliation](w17-words-reconciliation.md) in full; the status register, [intake](w17-words-intake.json), [candidate output 001](w17-closure-candidate-001.json) and [author validation 001](w17-author-validation-001.json) for structure, counts and claims, recomputed independently; the manifest and the ledger deltas the records state.
- **Title pool:** its own reproduction of the S/E/A scan over 4,822 titles (4,762 existing and 60 new), and manual neighbour and stem searches.
- **Reproduction:** the checker on `bd72827b` (exit 0, no errors; author 60, wrap 16, restore 3); `tools.test_w17_closure` (17 tests OK); `tools/validate.py` (0 errors); a checker rerun left candidate output 001 byte-identical.

## Verdicts

| Facet | Verdict |
|---|---|
| Japanese correctness | CLEAN |
| Declared coverage | CLEAN |
| Russian comprehensibility | NEEDS FIX (F1–F3, minor wording) |
| Records | CLEAN |

CLEAN is not a native-speaker certification: the reviewer claims no native-speaker naturalness.

## Findings

- **F1 (minor; Russian).** `words/めまい.md:16`: «ощущение, что всё кружится, качается или становится лёгким в голове» is ungrammatical. The added subject «всё» turns «становится лёгким в голове» into nonsense, while the target's "a sensation of spinning, swaying, or becoming light-headed" describes the person's sensation. Suggested: «ощущение вращения, покачивания или лёгкости в голове». Confidence high.
- **F2 (minor; Russian).** `words/列島.md:18`: «Я посмотрел на карте на Японский архипелаг» reads clumsily with the double «на» (target "I looked at the Japanese archipelago on a map"). Suggested: «Я посмотрел на Японский архипелаг на карте». Confidence medium-high.
- **F3 (minor; Russian).** `words/テーマ.md:27`: in «Это слово катаканой пришло из немецкого *Thema*» the instrumental «катаканой» attaches awkwardly to «пришло». Suggested: «Это заимствование из немецкого *Thema*, записывается катаканой.» Confidence medium.

No Japanese-correctness defect was found. The reviewer confirmed, among others:

- 結う as a transitive godan verb (ゆって; hair sense 1, tie or fence sense 2) against the transitive ichidan 結わえる and against 結ぶ.
- 保つ as を-transitive keeping of a state, distinguished from 保存 and 維持, with the intransitive "last" sense noted.
- 乗り換え as the noun against the verb 乗り換える, senses 1–2 taught and 3–4 separated; ダイヤル as a noun with する.
- よこす: direction toward the speaker, the auxiliary sense 3 and the blunt register, not a fixed くれる rule.
- 名詞, 代名詞 (pronoun, and the byword sense 2) and 副詞 adapted to Russian grammar without a one-to-one category mapping.
- 列島, 半島 and 諸島 distinguished (半島's sensitive sense 2 not taught, as in the target); 人造 against 人工 and 出入り against 増減 excluded and explained.
- めでたい senses 1–2 including "naive"; both senses of もたれる intransitive; the three senses of よそ; the tip (1077740) and chip (2850287) entries of チップ kept apart; ダブル senses 1–6, with the rare sense 7 excluded as in the target; コンセント kept as a false friend with the target's exclusions.
- The register of お気の毒に; スチュワーデス and ウェイトレス marked as dated and gendered, with modern alternatives; 耐震 as the noun «сейсмостойкость».
- No new learner prose asserting that a card or question is absent or disabled; the only marker line, `words/ストッキング.md:25`, is not such a claim.

**Existing cards.** After unwrapping, all 16 link-only cards equal their base bytes (30 wrappers); the three restore cards carry 10 wrappers, 40 in total, as recorded. The only other changes are 保 line 12 `quizKunyomi` [たも.つ], 結 line 12 [むす.ぶ, ゆ.う, ゆ.わえる] in the target's order, 耐 line 11 `quizOnyomi` [タイ], and the ruled edit on 保 line 45 «ホ и たも.つ;» (target line 44), with the rest of the line unchanged. The reviewer's own scan of 保, 結 and 耐 found no other sentence, cell or bullet made false.

**Records.** The status register holds one edit with exact before and after text (line 45, source line 44). Recomputed intake: cohort 60 and 79 payloads; 197 target exclusions in the target's order; 28 Russian-only exclusions on nine cards; `jlpt` 2 on 55 cards and none on five; 197 outbound links to 182 destinations; 44 source URLs and 38 evidence files; 124 example fragments; payload titles, front matter and link sets match the cards. Candidate output 001: 79 records (60, 16, 3), no errors, `verifiedLedger` false. The checker, test, register, candidate and manifest hashes match the records (manifest 594,442 bytes, 6,617 files). The stated ledger deltas hold: optional-link omissions 623 on 428 records → 603 on 423 (20 links, five records emptied); quiz-reading omissions 5 on 4 → 1 on 1 (only kanji/倣 `quizOnyomi` [ホウ] left); exclusion omissions 19 on 12 unchanged. The author-validation claims are internally consistent (91 mutants: 82 killed by failures only and 9 with errors, of which 6 only by errors; not exhaustive; limits stated). The overlap rule (reconciliation lines 64–88) was declared after authoring and before the scan, and the record says so; it was applied consistently, and the counts S 11, SA 5, SE 2, A guarded 8, A unguarded 5 and no conflict were reproduced exactly. The five unguarded A pairs (よこす/こっち, スクール/出身, スクール/私立, ダブル/または, 保つ/状態) are qualifier or part-of-speech artefacts, as the reconciliation says.

**Titles and exclusions.** The exact collisions ウーマン/女の人 «женщина» and スクール/学校 «школа» are guarded both ways; the めいめい/各々 adjudication is sound. The 28 Russian-only exclusions rest on Japanese senses, not only on English glosses: ウーマン (7, including 子 via "young woman"); スクール (8, including 門 via JMdict 1584800 sense 2 "school", conservative); めでたい 有利 (shared «благоприятный») and 幸運 (conservative); 保つ 支える, 賛成 and 援助 (the polysemy of Russian «поддерживать», conservative); 派 流れ ("school"), 学校 and スクール (派 line 18 «школа»); 結う 繋げる; 結わえる 繋げる and 包帯 («перевязывать»); カロリー 活気 (mirroring the target's 活力); シーズン 梅雨 (conservative). No unguarded pair with a plausible correct answer was found between the 60 new titles and the pool.

## Optional points

- **O1:** `words/めまい.md:25` «составляйте выдуманное регулярное онное сочетание» is awkward. Suggested, for example: «а не собирайте его из онных чтений кандзи».
- **O2:** `words/よこす.md:16` «в сторону говорящего или его стороны» repeats «сторон». Suggested, for example: «к говорящему или к его людям/кругу».
- **O3:** `words/シャッター.md:16` «рольставня» is narrower than the target's "security shutter" (line 33 says «часто рулонную»). Suggested, for example: «защитная штора (часто рольставня)».
- **O4:** the ダブル title «…двуспальная кровать или номер»: a bare «номер» is ambiguous. Suggested, for example: «номер с двуспальной кроватью», if length allows. Line 35 «значение, которым обозначают идентичность человека» is vague; the target is equally vague, and JMdict sense 7 is "biracial person"; a clarification is optional.
- **O5:** `words/代名詞.md:21` «стало синонимом успеха» against line 35 «не обязательно буквальный синоним»; «олицетворением успеха» would match the title.
- **O6:** the 結わえる title «перевязывать; привязывать»: «перевязывать» first evokes wound dressing (the 包帯 exclusion compensates); «связывать; привязывать» would be closer to "bind; fasten; tie up".
- **O7:** pre-existing, not W17: `kanji/結.md` lines 34, 35, 40 and 41 gloss 結う and 結わえる differently from the new titles.
- **O8 (hypothesis):** よこす «отдавать (сюда, мне)» against あげる «давать; дарить» is not excluded (nor in the target); the direction qualifiers distinguish them; no change required.

## Limits

- Not independently rerun: the absence-prose scan (5,672 files, 405 marker lines), the front-matter scan (5,647 cards, 535 CRLF), the B, R and O classes, the archive budget, the progress report, the historical replays and the mutation campaign, whose claims were checked only for internal consistency.
- Dictionary checks used the target's pinned evidence files; there was no live JMdict or Kotobank fetch.
- The pre-existing gap in 耐's `quiz_exclusions` (target [忍, 堪, 凌, 抗, 抵], Russian [堪, 凌]; 忍, 抗 and 抵 need N1 kanji cards) is recorded as an omission, not a W17 defect.
- No native-speaker naturalness is claimed.
