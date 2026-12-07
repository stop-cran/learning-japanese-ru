# W16 review 001 findings: author dispositions

2026-12-07 · The reviewed snapshot is `3a57a7f0d9142b79cdcf5de8f90d9269e85fa27c`; its learner bytes are those of
`1836d7fdd9d4fa3750da5c87a259652d8ff80346`. The revised learner candidate is
`c8b70c9c652fee94435c04fa213608f2770ae50b`. It changes seven kanji lessons and `words/結ぶ.md`, the
[status register](w16-status-edits.json), the pinned register hash and Russian-only exclusions in the
[checker](w16-closure-check.py), and the [reconciliation](w16-kanji-reconciliation.md). The checker's logic and the
tests are unchanged. [Candidate output 002](w16-closure-candidate-002.json) is the checker result on that revision:
0 errors, and decisions author 37, copy-strokes 37, whole 23, wrap 96, restore 22, defer 2. Its records differ from
[candidate output 001](w16-closure-candidate-001.json) only for kanji/張, 括, 製, 索, 掃, 毒, 章 and words/結ぶ. Candidate output
001 and [author validation 001](w16-author-validation-001.json) describe the earlier bytes and are left unchanged;
where they conflict with this record, this record applies. The reviewer's two reports (initial and
replacement) are summarised in the [review record](w16-kanji-independent-review-001.md); the replacement supersedes
the initial one, and this table answers both.

| Finding | Status | Change in the revised candidate | Evidence |
|---|---|---|---|
| F1: four restore lines named only the base exclusions | withdrawn by the reviewer; edits kept | 張 line 61 «Все пять исключены…»; 括 line 49 «結, 束, 包 и 囲 исключены…»; 製 line 51 «作, 造, 産, 築, 建, 構 и 工 исключены…» (創 stays plain text, 製→創 deferred); 索 line 47 «[査](査.md) («проверять; расследовать») и [究](究.md) («основательно исследовать») исключены осторожно — из-за пересечения с выяснением фактов.» Each is one changed line, now in the register with full before/after text and a `ruling` field, and inside the checker's mechanical inverse check. | The coordinator approved the four edits as proposed and pre-ruled the class ([#7 comment 7474455727](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7474455727)). Each follows its target sentence at `d63eadf` (張 61, 括 45, 製 50, 索 47) and the head's `quiz_exclusions`. The class scan over all 22 restore cards (recorded in the reconciliation) found no further line in the class. The replacement report withdrew F1 because the old sentences did not say "only"; the edits stay, since they are approved, true for the head's quiz data and follow the target. |
| F2: record said 造/製 is explained in 造 and 創 is in neither body | resolved | The reconciliation now says 造/製 is explained in the 製 lesson (line 51), the 造 lesson names 製 only inside 製造, and 創 is named only as plain text in 製 line 51. | Reviewer's reading of `kanji/造.md` and `kanji/製.md` at `3a57a7f0`. |
| O1: 掃 vs 払 | adopted | `kanji/掃.md`: `quiz_exclusions: [除, 払]`, and a Примечания bullet explains the guard. 払 is plain text, so the checker's extra links stay only the distractor replacements. | JMdict 払う lists the spelling 掃う, sense 2 "to brush off; to wipe away; to clear away; to dust off; to cut off" (jisho API, keyword 払う). Titles 掃 «подметать; сметать», 払 «платить; отряхивать». |
| O2 / F4: 毒 vs 害 | resolved | `kanji/毒.md`: `quiz_exclusions: [害]`, and line 42 adds why. | JMdict 毒 sense 2 "harm; evil influence" (jisho API, keyword 毒); the lesson already contrasted 害 «вред». The replacement report raised O2 to F4 (medium), citing Digital Daijisen 毒: character sense 2 「害を与える。ひどくそこなう」 and the next entry's sense 2 「ためにならないもの。わざわいになるもの。害悪」; the requested guard is this one, on 毒 only. |
| O3: 章 title «знак отличия» | adopted | Title and heading «глава (текста); значок». Body line 20 still lists «значок, медаль или знак отличия» as uses. 童 line 43 (a ruled line) still glosses 章 «глава; знак отличия»; changing it needs a new ruling and the gloss stays true. | words/章 and the target "badge". The title overlap scan rerun on the cohort gives the same 12 pairs, all guarded, no conflict. |
| F3: 結ぶ «Действие выбирает дополнение» reads reversibly | resolved | `words/結ぶ.md` lines 38–39: «Какое действие имеется в виду, зависит от дополнения: завязать…». Register edit 10, with `ruling` citing the whole reconciliation and this finding; inside the inverse check. | Target `words/結ぶ.md:32` "The object selects the action". |
| F5: author validation 001 `inboundCardsWithWrappers: 118` | adjudicated | none to the signed file | The field counts the 118 reviewed-current inbound cards checked, including 混 and 溶, which restore only a distractor; 116 cards gained the 123 wrappers, as the reconciliation says. This dated note corrects the label; author validation 001 stays unchanged. |
| O4: glosses of newly linked cohort kanji differ from their titles | not adopted | none | The glosses sit on existing cards outside the ruled class; they are consistent in meaning and no rule requires identity. |
| O5: weak target neighbours | not adopted | none | The reviewer asked for no action. |

Russian-only exclusions are now 44 on 24 lessons (42 on 23 before); the status register holds ten edits. Its
SHA-256 pinned in the checker is `edac05d4ffab01500b3405720ef75e4cc3c94b6e8a692b22e0626a8ee4236f31`.

## Validation of the revised candidate

- Checker on `c8b70c9c`: exit 0, no errors.
- `tools.test_w16_closure`: 19 tests OK.
- Mutation campaign on the revised checker (SHA-256 `bd3d12b1474e4ccce5db2ca5f4eaba696db0415dbf8f1026b59be18be02449bd`):
  103 mutants, none survived; one (ledger sweep base default removed) is killed only by a test error, as in campaign
  001 and 002. The checker bytes were restored afterwards.
- `tools/validate.py`: 0 errors.

The reviewer's recheck of this revision will be recorded separately.
