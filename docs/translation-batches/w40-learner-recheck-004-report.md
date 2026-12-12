# W40 targeted recheck 004

Snapshot / accepted revision: `f52d6b1669cf482861b5f385698842cef6bc54ac`.
Sole parent / authoritative prior review: `461c6129ad50d4c35315c298819c7b0b11658d98` / 003.
Decisions revision: `c00f127e1ceccb5583479b9aacddcdfdcb0ce4ff`.
Reviewer session: `9053a4c0-3703-4c91-89ba-426ea957ac1f`.

**Verdict: accepted-qualified.** Correctness CLEAN; scoped coverage CLEAN; Russian comprehensibility CLEAN. F1 is resolved by the direct exclusion under the documented compatible-client contract. No consequential unresolved finding remains in the assigned scope. This is content-review acceptance, not runtime, old-client or release acceptance.

## Exact delta and pair semantics

The entire commit changes only `kanji/煮.md:14`:

```diff
-quiz_exclusions: [沸, 炊]
+quiz_exclusions: [沸, 炊, 消]
```

All other bytes in that lesson are unchanged. Its current Git blob is `c34b39107ba1bd009388e207371a98ac69a8569b`; raw SHA-256 is `8d6bc9ba0e000cc390d9e8b442ea228f1e66ba7ebfe857ce61b85ca241363c3d`.

The actual labels remain 煮 «варить в жидкости; тушить продукты» and 消 «тушить; стирать». The competing cooking interpretation of «тушить» has not disappeared; the repair prevents this pair from being presented together. It does not declare their Japanese meanings equivalent.

`docs/content-format-reference.md:84–97` specifies direct symmetric, non-transitive meaning-answer exclusions, honored from either side for targets and between distractors, in authored and fallback selection. Therefore:

- For a 煮 prompt, the new 煮→消 declaration excludes the misleading 消 option.
- For a 消 prompt, the same declaration on the candidate 煮 side excludes the pair; a reverse edit is unnecessary.
- The direct pair also cannot coexist as two distractors under that contract. No other pair follows transitively.

Both cards exist. 煮's distractors remain `[火, 水, 肉]`; 消's remain `[青, 泳, 深]`, and 消 still declares no exclusions. The added target is a valid single-character ID, not a duplicate or self-reference and not an authored distractor on either side. 沸 and 炊 remain in their original order. The W8 absent-target rule does not apply to present 消; neither omission ledger changes.

## Dispositions and carry-forward

F1: **resolved**, high confidence within the documented contract; the residual found in 003 is closed by the precise one-value repair.

F2–F5: **resolved**, retained from 003 by byte identity, not a new linguistic pass. The only changed byte sequence in 煮 is line 14, so F4's repaired wording and qualification also carry forward. Its に.やす row illustrates the whole idiom 業を煮やす, not an exhaustive standalone literal definition.

O1–O7 remain optional observations in 001, unchanged and not reopened. The withdrawn 002 acceptance remains withdrawn. This new acceptance does not rewrite the historical NEEDS FIX verdict on the different 003 snapshot.

## Evidence and coverage

`w40-recheck-004-evidence.txt` was actually returned in full by the verification command, with numbered immutable text and ending markers: **4 excerpts / 80 numbered lines**. It contains parent and candidate 煮 lines 1–17, candidate 消 lines 1–17, and the candidate's quiz contract lines 83–111. The transcript's hash covers generated LF text, not tool-wrapper or network bytes.

Fresh raw-byte, Git-blob and SHA-256 comparisons establish:

- The sole parent is the 003 candidate; the whole-tree delta is exactly the single replacement above.
- All **99 other runtime objects** are unchanged: 75 cards and 24 stroke assets. The complete 100-path set matches the immutable intake.
- All 24 stroke assets also match the fixed target source and prior verified raw hashes.
- Original decisions are identical at `c00f127e`, the parent and the accepted revision. Their blob remains `fbab4ba398536a092e0af086e11b9633faf759d9`; raw SHA-256 remains `436d2e5d2b969f07cb45ec6ddf6b76a78269364bc300bb1acdbec49c2d4054cb`.
- Tracking, intake, reconciliation and the documented contract are byte-identical. No title, other field, reverse declaration, other owner or omission ledger was edited.
- The prior 001–003 deliverables retain their recorded hashes.

The accompanying coverage and acceptance bind all **76 reviewed card paths** to current raw SHA-256 and blob IDs, and all **24 verified assets** to raw SHA-256. Combined semantic coverage remains the 001/003 scope: 24 whole new lessons and titles, four contextual word-content edits, and 48 contextual wrapper-only word edits (53 wrappers across 52 words). This recheck does not claim whole-file word rereads or repeat the unrelated prose review. Original decisions remain unchanged; the direct-guard amendment is justified by F1 and this recheck, not retroactively attributed to the original decisions.

## Qualifications

Acceptance depends on the documented client support for kanji exclusions. Lines 107–110 explicitly say older clients ignore the field. No device run, live quiz draw, grading observation, draw-frequency estimate or old-client compatibility is asserted.

The assets were checked mechanically, not for stroke geometry/order. No new dictionary recapture, whole-corpus ambiguity audit, human-native review, effectiveness claim, signature verification, publication permission or release approval is supplied. The broader 001/003 scope and optional limits remain in force. No requested 004 range or identity check remains uncovered.

Repository files were not changed; all new artifacts are private LF files.
