# W18 review 001 findings: author dispositions

2026-12-07 · The reviewed snapshot is `4056b2e1d223d779a6bc98af2442c4a52d6a913a`; its learner bytes are those of
`1badd7b82bfa3814c726aed5bad818ec3ee43a8a`. The revised learner candidate is
`b7a05e3f0ca4ebeb65a6bf561c577e4aff493507`. It changes one to three lines in each of 16 new kanji lessons: 層, 柱, 橋,
永, 泉, 濃, 符, 練, 脳, 腰, 衣, 輪, 辺, 郵, 鈍 and 預. No existing card, the [status register](w18-status-edits.json) or
the ledger changes. The checker and its tests change only as F2, F3 and F7 below describe. [Candidate output
002](w18-closure-candidate-002.json) is the checker result on `b7a05e3f`: 0 errors; 306 records with decisions author 60,
copy strokes 60, wrap 157, restore 28 and defer 1. Its records differ from [candidate output
001](w18-closure-candidate-001.json) only on those 16 lessons (their `ruRaw` hashes, the Russian-only exclusions of 14 of
them, and 腰's replaced distractor and extra link). Candidate output 001 and [author validation
001](w18-author-validation-001.json) describe the earlier bytes and are left unchanged; where they conflict with this
record, this record and [author validation 002](w18-author-validation-002.json) apply. The reviewer's report is
summarised in the [review record](w18-kanji-independent-review-001.md). Line numbers on the left of each change are at
the snapshot, on the right at `b7a05e3f`.

| Finding | Status | Change in the revised candidate | Evidence |
|---|---|---|---|
| F1: 濃 l41 makes 薄い the opposite of what it describes | resolved | l41 → l42: `[薄い](../words/薄い.md) может противопоставляться слабой концентрации или бледному цвету.` → `При слабой концентрации или бледном цвете говорят [薄い](../words/薄い.md), при высокой концентрации или насыщенном цвете — 濃い.` The 厚い sentence for a thick book is kept. 深 is also excluded on 濃 (see F3). | The reviewer's suggestion, adopted verbatim; Russian `words/薄い.md` l16–17 and `words/濃い.md` l16, l29. |
| F2: 腰 replacement distractor 背 offers «спина» | resolved | `distractors: [要, 背, 腹]` → `[要, 服, 腹]`, and `quiz_exclusions: [背]` added; l45 → l46: `Сравните [背](背.md) («спина; рост») и [腹](腹.md) («живот»): в них тоже есть часть в форме 月 (у 背 — внизу, у 腹 — слева), и оба знака связаны с телом, но остальные части и значения у них другие.` → `Сравните [服](服.md) («одежда») и [腹](腹.md) («живот»): у них тоже слева часть в форме 月, но остальные части и значения у них другие.` The checker's replaced-distractor and extra-link tables, the adapted-distractor table and the guard table of the [reconciliation](w18-kanji-reconciliation.md) follow. No curated 腰–背 edge remains; 背 stays a distractor on 骨, whose title «кость; скелет» it cannot answer. | Pinned JMdict 1288340 sense 1 “lower back; waist; hips”; Russian `words/腰.md` l32–34. 服 («одежда») shares the left 月-shaped part and cannot answer «поясница; талия». |
| F3: fallback pairs with no guard | resolved | 14 Russian-only exclusions on 12 lessons, appended after the existing ones: 輪 [円, 丸], 鈍 [遅], 符 [+札], 郵 [便], 辺 [+岸], 脳 [頭], 層 [階], 練 [習], 衣 [+装], 柱 [支], 預 [+委, 任], 永 [+長]. 濃 [深] answers the explicit 濃–深 point (F1 row). No title changes. | Pair, direction, label segment and source for each row are in the reconciliation's second guard table. Every row follows the reviewer's evidence. The pinned English extracts at `d63eadfa` contain 頭（あたま） (`docs/n2-batch-sources/batch-19.json`), 装い (`batch-20.json`) and 永い with entry spellings 長い and 永い (`batch-12.json`); [recheck 002](w18-kanji-independent-recheck-002.md) pointed them out after this record first said that none was found. |
| F4: 橋 l40 «слог»; 辺 l44 «неправильная окуригана» | resolved | 橋 l40: «слог はし озвончается в ばし» → «начальное は слова はし озвончается до ば». 辺 l44: «помечено как неправильная окуригана и обычно пишется каной» → «помечено как нестандартная запись окончания каной; обычно это слово пишут каной». | The reviewer's wording for 橋; for 辺, pinned JMdict 2842190 marks the spelling “irregular okurigana usage”, which is not an error. |
| F5: guard evidence wider than its citations | resolved | The reconciliation's first guard table now states the actual pair and direction for 府, 署, 著 and 預 and separates conservative title-segment design from lexical identity: 府→庁 rests on target 府 l37; 府→局, 府→署, 署→庁 and 署→局 are a conservative design choice; 著→書 rests on the `words/著す.md` guard against 書く, 著→筆 on the segment «написание текстов»; 預→収 and 預→蔵 rest on 預かる, JMdict 1544970 sense 1 against «хранить»; the necessity of 預→保 is UNVERIFIED by the cited evidence, not disproved. | Reconciliation, first guard table. |
| F6: mislabelled counts and lines | resolved | Reconciliation: the tree-wide figures are relabelled (at `1badd7b8`: 136 lessons with exclusions, 571 directed entries, 569 unordered exclusion pairs, 2,573 unordered distractor pairs; at `b7a05e3f`: 145, 587, 585, 2,573; no pair in both); the second learner commit is eight pairs on six lessons; the 製, 貯 and 線 wrapper lines are 製 l27 (衣 once) and l49 (衣 and 袋), 貯 l22 and 線 l54; the statement about kanji with no direct relation is narrowed to the titles actually compared. Author validation 001 l210 keeps its "six pairs" label as history; author validation 002 records the correction. | Front matter of the immutable blobs; base diffs. |
| F7: checker did not prove the visible-glyph rule | resolved | The checker now requires each cohort wrapper on an existing card to show its destination glyph, and `tools/test_w18_closure.py` gains `test_existing_card_wrappers_show_their_destination_glyph` with the reviewer's moved-wrapper case. The reconciliation's proof description now says that W13's tree lists the eight runtime folders it names, not every runtime file, and that the ledger and deferred-source checks run only with `--ledger`. | Mutation campaign 002 (below). No mislabelled wrapper exists in the actual 179; the checker passes on `b7a05e3f`. |
| O1: 泉 l41 detour through English “spring” | adopted | `Словари KANJIDIC2 и JMdict переводят 泉 английским spring, а это английское слово значит и «весна». Весну пишут знаком [春](春.md); значения «весна» у 泉 нет.` → `泉 — родник, источник; весна — [春](春.md). Значения «весна» у 泉 нет.` | The reviewer's suggestion, extended with «источник» from the lesson's title. |

Together the guards make 54 Russian-only exclusion values on 33 lessons (38 on 24 before): 14 for F3, 濃–深 and 腰–背.

## Overlap and absence scans after the fixes

The Russian-title overlap scan declared in the reconciliation (its section "Russian-title overlap scan") was rerun on
`b7a05e3f` with the same rule. No title changed, and it prints the same 19 directed rows, all guarded, none a curated
conflict. The scoped absence-marker scan on `b7a05e3f` returns the same 5,792 files, 627 marker lines and 14 cohort hits
as on `1badd7b8`, at the same paths and lines.

## Validation of the revised candidate

- Checker on `b7a05e3f`: exit 0, no errors; rerun output byte-identical to candidate output 002.
- All 256 tests: OK, including the 22 W18 closure tests and 107 tests of the W8–W17 closure modules.
- Mutation campaign 002 on the revised checker (SHA-256 `96b1d569…`): 123 mutants, none survived; two were killed only
  by test errors, as in campaign 001.
- `tools/validate.py`: 0 errors. `tools/build_manifest.py` twice: identical output, content version `601a5deda0dea3d4`
  (it was `c8c4d44367df4bdc`). `tools/check_content_budget.py`: 6,751 files, 6,760 entries, 19,969,266 retained bytes,
  within every limit.
- The W8–W17 checkers, replayed on their own accepted trees, still exit 0; their live results on `b7a05e3f` are the
  same as on `1badd7b8`.

Full commands and hashes are in [author validation 002](w18-author-validation-002.json). The reviewer's recheck of the
revised candidate is [recheck 002](w18-kanji-independent-recheck-002.md); its record findings are resolved in
[resolution 002](w18-kanji-review-resolution-002.md).
