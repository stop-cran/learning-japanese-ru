# W20 review 001 findings: author dispositions

2026-12-08 · The reviewed snapshot is `4d2a77f70ff27fd23ae1c124de178518b9dce445`; its learner bytes are those of
`ac228a637334c081d26efc2ba976aa049a3050ab`. The revised learner revision is
`d3344817680a89ad2650dcdcee0164f82ae8a813`. It changes line 9 of the new ベテラン lesson, which drops its only
Russian-only exclusion, and removes the matching entry from `RU_ONLY_EXCLUSIONS` in the [checker](w20-closure-check.py).
No other lesson, existing card, the [status register](w20-status-edits.json) or the tests change.
[Candidate output 002](w20-closure-candidate-002.json) is the checker result on that revision: no errors, and
decisions author 60 and wrap 3. Its records differ from [candidate output 001](w20-closure-candidate-001.json) only in
the ベテラン entry (its Russian-only exclusions and raw hashes) and in the revision it names. Candidate output 001,
[author validation 001](w20-author-validation-001.json) and the [intake](w20-words-intake.json) describe the earlier
bytes and are left unchanged; for ベテラン the intake's Russian hashes and Russian-only exclusion are those of
`ac228a63`. The [reconciliation](w20-words-reconciliation.md) is updated to the revised bytes. Where they conflict with
this record, this record applies. The reviewer's report is in the [review record](w20-words-independent-review-001.md).

| Finding | Status | Change in the revised revision | Evidence |
|---|---|---|---|
| F1: Russian-only guard フリー → ノー | partially resolved | No learner change; the guard is kept. The reconciliation's evidence for it is corrected: the フリー row now cites フリー line 33 instead of line 16, and says why ノー's qualifier does not exclude the sense. | フリー line 33 «Как суффикс оно может значить «без» какого-либо вещества, как в カフェインフリー — «без кофеина».» follows target lines 45–46 ("As a suffix, it can mean "free of" a substance, as in カフェインフリー"), which cite Digital Daijisen at target line 54. That sense is bound to compounds, as ノー's segment «без (в составе слов)» is (ノー lines 16 and 19, ノーネクタイ), so under the rule (reconciliation lines 87–92, lines 80–84 at the snapshot) the qualifier matches the sense rather than excluding it. The reviewer was right that the old evidence, line 16 «без ограничений», did not support the guard. Whether a learner would give «без» for the standalone フリー is UNVERIFIED; the guard is a conservative choice, and the row says "Doubtful; conservative". |
| F2: Russian-only guard ベテラン → プロ | resolved | ベテラン line 9 `quiz_exclusions: [名人, 博士, プロ]` → `[名人, 博士]`, equal to the target; the checker entry `"ベテラン": ["プロ"]` removed. The ベテラン row of the guard table is deleted. | Target `words/ベテラン.md` line 9 excludes only 名人 and 博士; target lines 30–31 say a professional "can still be new to a particular job", which Russian line 27 renders. JMdict 1119700 (target line 41, sense 1) has no gloss for a professional. No direct lexical overlap was found. |

## Title overlap after review

The overlap scan declared in the reconciliation (its section "Russian-title overlap scan") was rerun on the revised
revision with the same rule. No title changed, so it gives the same 351 pairs and no conflict. Only the R pair
ベテラン/プロ moves, from guarded to unguarded: 117 guarded (89 on target exclusions and 28 on Russian-only ones) and
234 unguarded, against 118 and 233 before. W20's Russian-only exclusions fall from 33 on 19 cards to 32 on 18.

## Validation of the revised revision

- Checker on `d3344817`: exit 0, no errors; candidate output 002. The checker changed (Git blob
  `da088ef537c6aa9c4cc1a64cd4a4a1542bb39cb1`, SHA-256
  `a60f3cf7c691025216c030c00b1b574a49d8eae4a1f3734ad084e3b41042bfeb`), so mutation campaign 001 was rerun on it as
  campaign 002 with the same 91 mutants: none survived, and the same six were killed only by a test error. The mutated
  checker was restored and its hash checked. `tools/test_w20_closure.py` is unchanged (Git blob
  `55733c9cb90aa4068ebacc9411e5757e284e8c8c`); its 17 tests pass.
- The full unit suite (`tools/test_*.py`, 287 tests) passes on the working tree of the records commit.
- `tools/validate.py`: 0 errors. `tools/build_manifest.py` twice: identical output, content version
  `ca68470d2b28d55b`, committed with this record. `tools/check_content_budget.py`: 6,815 files, 6,824 entries and
  20,346,882 retained bytes, 8 fewer than at `2b7a63b9` (the removed `, プロ`).
- The absence-marker scan was not rerun: the only learner line that changed is a front-matter list.
- The historical checkers replayed on the revised revision give the same live counts as on `ac228a63`, except W19's
  (70 instead of 66): it also reports the four W20 records committed after the first learner revision as changes
  outside its scope. Each replays with no error on its own accepted tree, as before.

The reviewer's recheck of the revised revision follows.
