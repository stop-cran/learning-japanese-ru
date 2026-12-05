# W9 PR-review corrections

Author record, dated 2026-12-05, for the findings of the pull-request self-review
of `b4471105786417fac7ea6dfc6800c476ac6bcbdb`. This record does not replace the
[independent review](w9-words-independent-review-001.md), its
[fix recheck](w9-words-independent-recheck-001.md), the hosted checks or any
publication evidence. The signed [reconciliation](w9-words-reconciliation.md),
[resolution 001](w9-words-review-resolution-001.md),
[resolution 002](w9-words-review-resolution-002.md) and author validations
[001](w9-author-validation-001.json) and [002](w9-author-validation-002.json)
remain unchanged. Mechanical results for this correction are in
[author validation 003](w9-author-validation-003.json).

## P1: adjudication of the reconciliation's mutation sentence

The reconciliation was added in `614c6514` and has not been modified since.
Lines 115–116 state: "Each of its 16 guards was mutated in turn, and every
mutation made the suite fail."

That was not true of the revision it describes. Author validation 001 (added in
`27f14ae6`, bound to `614c6514` by its `revision` field) records 17 mutations of
the `614c6514` checker. Sixteen alter guards; the seventeenth,
`fullwidth-reading-layout`, narrows accepted example layout and does not alter a guard.
Sixteen mutations failed. `unwrap-only-added` (`if destination in additions:` → `if True:`)
passed. Resolution 001 reported the added test and the later result, but did
not correct the reconciliation's sentence.

The self-review of `b4471105` also found two further executable branches whose reversal no test detected:
T1 and T2 below. The sentence's guard count was therefore also incomplete.

**Superseding statement.** For lines 115–116, read:

- at `614c6514`, 16 of 17 mutations failed; `unwrap-only-added` passed
  (validation 001);
- at `27f14ae6`, all 17 failed (validation 002);
- in the commit that adds this record, all 19 mutations fail (validation 003).
  The two new mutations cover T1 and T2.

## T2: exit status of the checker

At `b4471105`, the checker ended with `raise SystemExit(bool(report["errors"]))`
(line 269). This is the fail-closed branch on which the recorded `exitCode` and
"exit 0" checks rely. The tests called only `check()`. Replacing the expression
with a constant success status left every test passing.

The author first treated this as advisory. The self-review's challenger showed
that it falls under the review policy's untested fail-closed-branch class. The
finding is adopted as blocking.

The script entry point is now `main(argv=None)` (lines 258–269), and the module
ends with `raise SystemExit(main())`. `check()` is unchanged. Exit statuses are
unchanged: 0 without errors, 1 with errors. The new test
`test_main_writes_report_and_exits_nonzero_on_errors` runs `main` against the
temporary-repository fixture:

- it returns 0 and writes a report with no errors;
- after the lesson is removed, it returns 1, and the written report contains
  `words/新語.md: not authored`.

The real checker run as a script still exits 0. It writes an intake byte-identical to the committed
[intake](w9-words-intake.json) (SHA-256
`95df3ac2381cb3da65d13931e7fc957c3190c28d7142a6912eb2e7bb6f84b9be`).

## T1: metadata key present only in the Russian card

The preserved-metadata comparison takes the union of the English and Russian
front-matter keys (lines 215–217). No test added a key only on the Russian side.
Narrowing the union to the English keys left every test passing. The validator
accepts optional keys such as `jlpt`, so such a key would not be caught there.

A new subcase in
`test_lesson_proof_rejects_metadata_exclusion_link_and_example_drift` adds
`jlpt: 5` to the Russian fixture only and expects
`words/新語.md: Japanese metadata differs`. The challenger rated this a medium
advisory finding, because reverting the whole guard was already detected; the
test is adopted anyway.

## Negative control

The 19 mutations are applied in memory to the checker in this commit. Tracked files are not
edited. Each mutated checker runs `tools/test_w9_closure.py`. Snippets 1–17 are
the same as in validation 002.

| # | Mutation | Result |
|---:|---|---|
| 1–3 | `reconcile-counts`, `reconcile-examples`, `reconcile-available-links` | each FAILED (failures=1) |
| 4 | `deferred-card-edited` | FAILED (failures=1) |
| 5–6 | `baseline-status`, `baseline-prelinked` | each FAILED (failures=1) |
| 7 | `wrapper-only` | FAILED (failures=2) |
| 8 | `wrapper-target-counts` | FAILED (failures=1) |
| 9 | `unwrap-only-added` | FAILED (failures=1) |
| 10 | `dropped-word-authored` | FAILED (failures=1) |
| 11 | `dropped-inbound-edited` | FAILED (failures=1) |
| 12 | `not-authored` | FAILED (failures=2) |
| 13 | `japanese-metadata` | FAILED (failures=2) |
| 14 | `retained-exclusions` | FAILED (failures=1) |
| 15–16 | `lesson-examples`, `lesson-available-links` | each FAILED (failures=1) |
| 17 | `fullwidth-reading-layout` | FAILED (failures=1) |
| 18 | `metadata-key-union` (T1) | FAILED (failures=1) |
| 19 | `main-exit-code` (T2): `return 1 if report["errors"] else 0` → `return 0` | FAILED (failures=1) |

The unmutated checker passes all seven tests. With the `b4471105` tests and the
same checker, mutations 18 and 19 pass and the other 17 fail. That run shows
that the new test cases close exactly these two gaps.

## P2: content versions

The base `c9042d01` has `contentVersion` `6bf2ce7673907128`. The candidate has
`18e54884dc79537e`. This commit leaves it unchanged.

## Findings not changed

- **D1 (advisory, not adopted).** No assertion checks that every path in
  `RECONCILED` took the whole-reconciliation branch. Lines 121–123 skip a card whose target source has no
  cohort link. At this head the intake lists all six reconciled cards with
  `whole-source-reconciliation`, and `wholeReconciledSourceChangedCards` is 6.
  No wrong result is reachable on the committed snapshot.
- **D2 (advisory, no defect).** `kanji/姓.md` has no source examples, so its
  example check is vacuous. The author read the whole card during
  reconciliation.
- **T3 (advisory, out of scope).** No CI test binds the tracking ledger and
  progress report to the tree. A manual check at `b4471105` found them
  consistent. This is existing infrastructure, not part of W9.
- **C1 (code taste 🧀, declined).** The source-minus-current link difference is
  computed at lines 83–84, 145–146 and 198, and the availability filter repeats
  at lines 146 and 224. This follows the W8 checker; the script is batch
  evidence, not a shared library.

## Unchanged boundary

No learner text, stroke bytes, `manifest.json`, `contentVersion`, tracking
ledger, progress report or validator changes. The
[reviewed-source record](w9-words-reviewed-source.json) keeps `reviewedRevision`
`27f14ae652dcb2f3cbd910eb4492d6279b4717ff`. The independent review and recheck
covered those learner bytes, and they are byte-identical here. This commit
changes only the checker's entry point, its tests, this record and validation
003.
