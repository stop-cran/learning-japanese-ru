# W22 review 001 findings: author dispositions

2026-12-08 · The reviewed snapshot is `7333fc43a3285b852c81651fe3cda5b1f3b118ba`; its learner bytes are those of
`bb48159982d4123ac92ed8462e20c8f10823f5b2`. The revised learner revisions are
`aa770e14b8f6ce1a977a97bbc38f4bbc7aded0e5` (F1–F3) and `9ef73d707c165afa0074d697f224714c1a683bd7` (an author-found correction in 命ずる, below; it
keeps the checker and tests of `aa770e14` byte-identical). Together they change three new lessons: line 31 of 偶数,
lines 42–44 of 命ずる and line 9 of 増やす. They also change the [checker](w22-closure-check.py), which gains a W22
fragment pattern and the Russian-only entry `"増やす": ["広める"]`, and its [tests](../../tools/test_w22_closure.py),
which gain one test. No other lesson, existing card or the [status register](w22-status-edits.json) changes.
[Candidate output 002](w22-closure-candidate-002.json) is the checker result on `9ef73d70`: no errors, decision author
60 and 121 example fragments. [Candidate output 001](w22-closure-candidate-001.json),
[author validation 001](w22-author-validation-001.json), [mutation sites 001](w22-mutation-sites-001.json) and the
[intake](w22-words-intake.json) describe the earlier bytes and are left unchanged; they count 120 fragments (何々: 1)
and 13 Russian-only exclusions, and their 偶数, 命ずる and 増やす hashes are those of `bb481599`. The
[reconciliation](w22-words-reconciliation.md) is updated to the revised bytes. Where they conflict with this record,
this record applies. The reviewer's report is in the [review record](w22-words-independent-review-001.md).

| Finding | Status | Change in the revised revision | Evidence |
|---|---|---|---|
| F1: example fragment missed in 何々 | resolved | The checker matches fragments with a W22-local pattern that also accepts closing quotation marks before the reading. The new test `test_quoted_example_fragments_are_checked` fails on both of the reviewer's mutations of 何々: swapping the two example lines, and replacing the second example's separator with a tab. Candidate output 002 records 121 fragments (何々: 2), with no Russian/English mismatch. | 何々 line 19 ends its sentence with 。」 before the reading. The inherited pattern (W13 `FRAGMENT`) missed it. Both examples were already present and in order in the reviewed bytes, so no learner line changes. Mutation campaign 002 ([sites](w22-mutation-sites-002.json)) covers the new pattern. |
| F2: unguarded B pair 増やす/広める | resolved | 増やす line 9 `quiz_exclusions` appends 広める. The checker's `RU_ONLY_EXCLUSIONS` gains `"増やす": ["広める"]`. The reconciliation's guard table gains a `required` row. | 広める lines 16–18 teach «расширять, увеличивать охват». The target's evidence (`docs/n2-vocabulary-batch-sources/batch-72.json`, `entryFamilies.1278460`, sense 2) lists broaden, extend, widen and enlarge. 増やす's bare title segment «увеличивать» translates that sense. No transitive closure is implied. |
| F3: comparisons resting on English polysemy | resolved | 偶数 line 31 drops «: слово не означает «ровный», «равный» или «спокойный»» and keeps the mathematical の explanation. 命ずる lines 42–43 at `aa770e14` replace the English-gloss paragraph with contrasts in Japanese meaning: 順序 «порядок следования», which says what follows what, and 望む. The reconciliation's statement that no such comparison was carried over now names both removals. | The target paragraphs contrast the English senses of *even* and *order*/*command*/*view*, not Japanese senses. Both source links (順序, 望む) and the Japanese mentions stay, so the checker's link and mention projections are unchanged. |
| F4: 便所/トイレ called class S | resolved | The reconciliation's deviations section (line 274) now classes the pair O, in line with its overlap section. The target exclusion 便所 → トイレ stays. | «туалет» is not the exact qualified segment «туалет (помещение или унитаз)». The rerun scan (below) classes the pair O. |
| O1: quote 判子's full title | applied | The reconciliation (line 152) quotes «личная печать; штамп». | 判子 line 12, its title. |
| O2: distinguish 原始's word sense from its 始 component | applied | The guard row for 原始/開始 (reconciliation line 126) separates the whole word's first sense (line 16; JMdict 1261500 sense 1) from the component explanation (line 25). | 原始 lines 16 and 25. |
| Author-found: 望む contrast in 命ずる | corrected in `9ef73d70` | The `aa770e14` line read as if 望む named the speaker's own wish. It now reads «[望む](望む.md) (のぞむ) — «желать; надеяться»: оно называет чьё-то желание, / а 命ずる — распоряжение, которое один человек даёт другому.» | The one who wishes is 望む's subject, not necessarily the speaker. The reviewer's recheck covers this line. |

## Title overlap after review

The overlap scan declared in the reconciliation (its section "Russian-title overlap scan") was rerun on `9ef73d70` with
the same rule. No title changed. It gives 464 pairs, against 468 on the reviewed snapshot, and no conflict:

- 偶数's R pairs with 平ら, 穏やか, 等しい and 静か disappear with the removed comparison.
- 命ずる/順 (R) is replaced by 命ずる/順序 (R), which the target exclusion 命ずる → 順序 guards.
- 増やす/広める (B) is now guarded.

That gives 104 guarded pairs and 360 unguarded, against 103 and 365. By class: B 17 guarded and 45 unguarded, R 32 and
71, and O 236 unguarded. W22's Russian-only exclusions rise from 13 on 10 cards to 14 on 10; the source exclusion
count stays 225.

## Validation of the revised revision

- Checker on `9ef73d70`: exit 0, no errors; candidate output 002. The checker changed (Git blob
  `d2bc561a23caf5a85ee158601fab27fc75d5a631`, SHA-256
  `3e3861fc72369aedcd4860aaaf2cd32ead023df0c56b3e0090dae66518de4211`), and so did `tools/test_w22_closure.py` (Git blob
  `171f7ebf0fcfa05dc0be5585ca5c417b35ce25ee`, 18 tests). Both blobs are the same at `aa770e14` and `9ef73d70`.
  Mutation campaign 002 ran on `aa770e14`: 93 mutants, none survived, recorded in
  [mutation sites 002](w22-mutation-sites-002.json). The mutated checker was restored and its hash checked.
- `tools/test_w22_closure.py`: 18 tests pass on `9ef73d70`. All closure test modules: 190 tests pass. The full unit
  suite (`tools/test_*.py`, 317 tests) passes on the `aa770e14` working tree with the 命ずる edit of `9ef73d70`.
- `tools/validate.py` on `9ef73d70`: 0 errors. `tools/build_manifest.py` twice: identical output, content version
  `26651b37906610ab` (author validation 001: `0f4d100aea2bd696`), committed with this record.
  `tools/check_content_budget.py`: 6,877 files, 6,886 entries and 20,766,901 retained bytes, 294 fewer than in author
  validation 001.
- Absence-marker scan of the changed learner lines: the 偶数 line now makes no absence claim. The 命ずる lines contrast
  meanings («а не о распоряжении») and make no claim that a form, use or file is absent.
- The historical checkers were not rerun on the revised revisions. Their earlier replays are recorded in the
  reconciliation.

The reviewer's recheck of the revised revision follows.
