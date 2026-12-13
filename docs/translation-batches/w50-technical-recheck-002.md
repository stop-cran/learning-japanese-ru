# W50 technical recheck 002: same-reviewer final delta

Snapshot: `b13d8053ca7ae5e83c51a65925dd3d44b111fe45` on top of my review commit `b363c309`. The delta is
`b51295c3` (T1/T2 fix), `06ac8e6a` (merge of published main `b6329de4`, W53), `a3f4f857` (adoption
verification 002) and `b13d8053` (technical resolution 001). All four are signed `G 9D94B9D311BD26A7`
and unpublished (no remote branch contains them). `origin/main` = `b6329de4`. No uncommitted changes
were included. Accepted runtime and decisions stay at `ff6f6726`; the independent report pin stays at
`9a82188f`; the fixed EN source stays at `d63eadfa`.

Scope:
- The checker and test delta (`guard_finding_errors`, `report_pin_errors`, the `audit()` call sites,
  one ARTIFACTS entry; 4 new and 4 extended tests, 17 → 21).
- The reconciliation merge (path set, per-path blobs, tracking, progress, manifest, receipt, runtime and
  learner-artifact identity).
- The claims of `w50-adoption-verification-002.json` and `w50-technical-resolution-001.json`.
- Gates at the delta head and hygiene of introduced blobs.

Learner semantics and review-001 areas the delta does not touch were not re-reviewed. Runtime is
checked only as byte-identical to the accepted revision. Full evidence:
`w50-technical-recheck-002-evidence.json`.

## Verdicts

- correctness: CLEAN
- coverage: CLEAN for the assigned delta
- Russian comprehensibility: not in scope (no learner text changed)
- T1: **resolved**
- T2: **resolved**
- O1: optional-not-applied, accepted. The contract is cited review evidence, and the actual totals
  1108/654 are recorded in verification 001/002 and in every closure output.
- Reconciliation onto W53 main: **CLEAN**
- Private event-log contents: UNVERIFIED (unchanged limit)

## Finding status

**T1 (resolved).** The new test `test_each_acceptance_rule_rejects_drift_while_both_acceptance_copies_agree`
keeps acceptance equal to the pinned copy and asserts each rule's exact single error. I wrote 20
independent variants, different in form from the controller's:
- disabling each whole rule;
- dropping each half of the scope, baseline, reviewer/verdict and runtime-identity conditions;
- dropping each citation;
- removing each of the five keys from the receipt-versus-independent loop.

All 20 survive the original 17 tests and are killed by this test.

**T2 (resolved).** Each of these independent variants survives the original suite and is killed by the
named resolved test:

| Rule | Variants | Killing test |
|---|---|---|
| Guard position (M08) | position check dropped | `test_registered_guard_index_follows_retained_guards_and_value_is_never_a_distractor` |
| Guard-not-a-distractor (M10) | distractor check reads a wrong key | `test_registered_guard_index_follows_retained_guards_and_value_is_never_a_distractor` |
| W50 adaptation prefix (M12) | prefix weakened to `W`; empty list accepted | `test_ledger_preserves_other_lanes_history_and_drops_the_stale_omission` |
| Finding and confidence binding (M21/M22) | lookup by value instead of ID; confidence dropped (rule-absent in the original checker); registry drift 煩 F3→F4 and 坪 medium→medium-high | `test_approved_guards_require_the_unchanged_independent_finding` |
| No-CR qualification (M23) | condition weakened to no CRCR | `test_historical_crlf_binding_is_path_and_byte_specific` |
| Unchanged prose owner (M26) | rule disabled | `test_prose_owner_with_a_prose_only_source_delta_must_change` |
| Report pin (M27) | pin moved to `ff6f6726`; missing pin accepted | `test_adopted_receipt_binds_the_pinned_independent_report_commit` |
| Source hunks (M39) | op ignored; first hunk only; rule disabled | `test_russian_delta_map_and_dispositions_are_exact` |

Audit-level probes run as full ledger closures in a disposable clone:
- A1: a 坪 confidence drift is rejected with exactly `kanji/坪.md: Russian guard 畝 finding or
  confidence differs from independent review`. This closes the "unbound by audit" half of M21/M22.
- A5: a receipt with a mismatched `reviewReportCommit` is rejected with exactly `receipt independent
  report commit differs`, so the moved pin rule is still wired in.

**Controller replay.** All 20 recorded from/to mutants in the resolution reproduce their claims
exactly, including the killing tests. For M21c and M27b the target rule exists only in the head
checker, so "originalSuite: survived" is reproduced by running the original 17 tests on the mutated
head checker. The controller's reconstructions target the same rules as my review-001 descriptions.

## New observations

**O2 (optional, confidence high; no defect).** The unit suite tests the new rules as functions, not
their `audit()` wiring:
- Removing the `guard_finding_errors` or `report_pin_errors` call leaves all 21 tests green (W1, W2),
  and the closure then passes with the drift present (A2, A6).
- The owner/card-path half of `guard_finding_errors` survives a mutant (R2Xa).
- A registry entry moved to another card is still rejected by the runtime metadata checks, with or
  without that half (A3, A4).

Current wiring is proven by A1 and A5, and the controller's resolution already records this limit.
An optional hermetic audit fixture or a registry-move unit case would close it.

## Reconciliation

- **Path set.** `89d2d399..b363c309` and `b6329de4..06ac8e6a` are the same 126 paths. Only six blobs
  differ from my reviewed head:
  - checker: ARTIFACTS gained `adoption-verification-002.json`, as in the W48 precedent `47eab7f5`;
  - test file;
  - receipt: only `publishedBaseline` changed, 89d2d399 → b6329de4; it still cites 15 existing
    evidence paths;
  - tracking, progress and manifest.
- **What main changed.** Since `89d2d399`, main changed 42 paths: 0 card/stroke paths, 4 articles,
  3 grammar files, 1 tool and docs. Its only overlap with the W50 path set is the three generated files.
- **Tracking.** Main's 7694 records plus 78 appended, sorted, gives 7772. 22 records were updated.
  The 100 W50 records equal the prior adoption, and the other 7672 equal main. Main's order, top
  level and indent-1 serialization are preserved. Raw `49e5717a…`.
- **Progress.** 11051 entries in main's order. The 100 W50 entries equal the prior adoption and the
  other 10951 equal main. Statuses go from 7694/7208/486/3355/2 to 7772/7308/464/3277/2. The progress
  regenerates byte-identically (raw `bf4ee88b…`).
- **Manifest.** Main's 7689 files plus 78 added and 21 changed W50 entries; `words/およそ.md` is
  unchanged. Everything else equals main. Version `f96bb52e72930051` matches progress and regenerates
  byte-identically.
- **Omission totals.** Main (1094/646, 248/132, 14/12) equals the old base; head is 1108/654,
  257/138, 18/14.
- **Identity.** Runtime 100/100 and decisions are raw-equal to `ff6f6726`. All 7 learner artifacts
  equal `9a82188f`.
- **Intake on main.** Remeasured on main, the intake records equal the frozen ones. Disjointness is
  empty for W46, W48, W49, W51 and the formal-noun reservation.
- **New records.** Every checked claim in verification 002 and resolution 001 reproduces: artifact
  identities, accounting, budget, 146 introduced blobs, measured-file hashes, my unchanged review-001
  hashes, and the mutant table.

## Independent checks (at b13d8053 unless stated)

- `python -X utf8 -B -m unittest discover -s tools -p test_w50_closure.py`: exit 0, 21 OK.
- `python -X utf8 -B -m unittest discover -s tools -p "test_*.py"`: exit 0, 842 OK.
- `python -X utf8 -B tools\validate.py`: exit 0, 0 errors.
- `w50-closure-check.py --revision b13d8053… --decisions-revision ff6f6726… --base b6329de4… --ledger`:
  exit 0, 100 objects, `verifiedLedger: true`, no errors.
- `w50-intake.py --base b6329de4…`: exit 0.
- `tools\build_manifest.py`: exit 0; `git diff --quiet manifest.json` exits 0.
- `translation_progress.py report …`: exit 0, byte-identical.
- `check_content_budget.py`, run twice with identical results: files 7781, entries 7790, retained
  28666205, inflated 28684369, localZip 12322693, media 0.
- `git diff --check b6329de4 b13d8053`: exit 0.
- Hygiene (`rev-list --objects <rev> ^b6329de4`): 146 introduced blobs at 06ac8e6a and 148 at head,
  with 0 local-path flags.

## Limits

- Bounded to the delta. Mutation testing shows test sensitivity for the listed single-text mutants
  only.
- Audit wiring rests on closure runs (O2).
- Private event logs remain UNVERIFIED.
- This recheck carries no device, media, activation, checkpoint or release authority.
