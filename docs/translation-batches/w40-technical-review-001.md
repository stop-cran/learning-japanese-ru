# W40 independent technical review 001

**Disposition: NEEDS FIX — not technically clear yet.** The adopted runtime bytes and regenerated accounting pass the assigned checks. Two reproducible checker gaps remain in the new, unverified technical surface; neither finding reopens accepted learner text.

Snapshot: `3757dbd8f99e47cd451dc8649f6d5ac225b65e2d`, including adoption `ed38f4b52c8f339c1df1be31fc2839bc223cc7a3`; no uncommitted changes included. Published W38 baseline: `f0b0ac6c2ce383a15ce4b10a4890f20074c094c6`. Accepted candidate: `f52d6b1669cf482861b5f385698842cef6bc54ac`. Decisions: `c00f127e1ceccb5583479b9aacddcdfdcb0ce4ff`. Fixed source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; prior source: `6af98cb717755690a9ca793e5454a96ebd7a8f9f`.

Reviewer session: `b85f7428-e304-4c51-b3b0-e866718c4e7f`. Scope: the W40 contract/amendment, intake/checker/tests, baseline integration, review evidence and decision bindings, 100 runtime identities, citations/references, omission ledgers, tracking, progress, manifest and local archive budget. This is a single read-only technical review, not a second language audit.

## Actionable findings

**T1 — Moderate; evidence/decision binding; high confidence; unresolved.** `docs/translation-batches/w40-closure-check.py:117–138,193–205`; regression coverage at `tools/test_w40_closure.py:109–136`.

The ledger audit verifies the accepted runtime revision, path/assets coverage and receipt hashes, but does not bind the final acceptance/report to the independently returned artifact. On separate in-memory overlays of the real candidate, each of these changes still returns `errors: []` and `verifiedLedger: true`:

- Set acceptance `decisionsRevision` to forty zeroes.
- Change acceptance from `accepted-qualified` to `accepted` and remove its qualifications.
- Redirect acceptance `report` to the withdrawn `w40-learner-recheck-002-report.md`.
- Set receipt `reviewReportCommit` to forty zeroes.

The actual committed records are correct and preserve 004's compatible-client qualification. The demonstrated defect is that subsequent regenerated records can silently contradict those bindings while retaining a green ledger proof; this is not evidence of a currently corrupted lesson or of reused rejected runtime bytes.

Fix: bind the final acceptance and report to the immutable independent evidence already available, validate the decision revision against the supplied/bound decisions, and preserve the final qualified disposition and its limits. Add focused real-record regression cases for these four mutations. Do not require another learner review or alter accepted runtime content.

**T2 — Moderate; authorization boundary; high confidence; unresolved.** `docs/translation-batches/w40-closure-check.py:117–138,193–210`; `docs/translation-batches/w40-reviewed-source.json:3–6`.

Changing only receipt `authority.deviceMediaReleaseOrOrdinaryActivationApproval` from `false` to `true` also returns `errors: []` and `verifiedLedger: true`. Neither the acceptance check nor ledger reconstruction validates that field. A green technical proof must not accompany a contradictory generated approval claim.

Fix: explicitly require the W40 receipt's non-authorizing state (`checkpointReady: false`, `checkpointAuthority: null`, and device/media/release/ordinary-activation approval `false`) and test rejection of approval elevation. Actual committed authorization remains false; no activation or publication occurred.

Optional findings: none. These are bounded W40 tooling corrections, not new linguistic or release gates.

## Corroborated results

- Exact footprint: 24 new N1 kanji, 24 raw-identical stroke copies, 48 wrapper-only words and four presence-edited words; 53 prescribed wrapper sites across 52 words. All 100 runtime blobs match the independently accepted candidate. The 52 word files match exact replay on published W38. All 32 historical RU-only exclusion values and three surplus link occurrences survive.
- New cards retain all fixed-source external citation occurrences and 433 present internal-link occurrences. The 47 absent occurrences produce 38 optional-link ledger values on 20 owners. Exactly 29 absent exclusions on 18 owners are deferred; no selected reading is omitted. Whole-ledger totals: optional links `814/516 → 852/536`; exclusions `69/34 → 98/52` (values/owners).
- The only added active RU-only guard is the ordered append `煮→消` at index 2, after `沸, 炊`. `熟` remains omitted. Neither omission ledger treats `消` as absent. `消` is unchanged, with no reverse declaration. The actual amendment, 003 evidence digest, source/target identities and 99 unchanged runtime objects match.
- W38 publication was corroborated from GitHub's merged record. Its 54 runtime blobs and manifest equal projected W38; the 54 tracking/progress differences are only published `reviewEvidence`, which W40 preserves. W40 intersects neither W38's 54 runtime paths nor its 86-path final diff, nor the seven reserved W39 paths.
- Manifest and tracking have exactly 48 additions and 52 updates, with no removals. Progress has exactly 100 transitions: 48 `pending → reviewed-current`, 52 `source-changed → reviewed-current`. All outside records and original ordering are unchanged; tracking appends the 48 new paths. Totals are **7402 adopted / 6780 reviewed-current / 622 source-changed / 3647 pending / 2 draft-reviewed-runtime-blocked**.
- The actual 002 acceptance remains withdrawn, 003 remains rejected for its earlier snapshot, and 004 is `accepted-qualified` only under the documented supporting-client contract. Card/asset identities, original decision bytes, published review-artifact hashes, finding dispositions, contextual word scope and qualifications match the adopted records. No semantic verdict was upgraded.

## Executed checks

All following commands/checks completed with exit code 0 on the stated snapshot:

- `python -X utf8 -B tools\validate.py`: `0 error(s)`.
- W40 closure with exact `--revision`, `--decisions-revision`, published `--base` and `--ledger`: 100 objects, `errors: []`, `verifiedLedger: true`.
- W40 intake remeasurement on published W38; fresh immutable-source inventories and progress report to a new output; exact progress byte reproduction.
- Native `build_manifest` generation in memory using its normal serialization: exact committed manifest bytes, SHA-256 `1ca83830e93e6c330e1acee6fc4ea7988b7dc24bd9eec0793f9df64cbb7489cf`. No tracked file was rewritten.
- Full suite: `python -X utf8 -B -m unittest discover -s tools -p test_*.py` — `Ran 609 tests in 148.625s`, `OK`.
- Archive budget, after manifest regeneration/comparison: 7411 files, 7420 entries, 24970741 retained bytes, 24988905 inflated bytes, 11364386 local ZIP bytes, zero task-media bytes.
- Independent corroboration: 50 checks, no failed assertion. `git diff --check` and final clean-worktree checks passed.

Additionally, 23 real-object audit invocations exercised one unchanged control and 22 bounded in-memory mutations. Seventeen mutations were rejected: non-byte stroke copies, CRLF, misplaced wrappers, unauthorized presence wording, missing/reordered/duplicated/extra/absent-target guards, reverse guard, altered author decisions, altered 003 evidence, receipt hash/coverage defects, withdrawn 002 reuse and the rejected original runtime candidate. Five mutations were incorrectly accepted, exactly as T1/T2 describe; direct calls to `acceptance_errors()` independently corroborated all five. These were function-level virtual candidates, not fabricated Git commits or claimed negative CLI runs.

## Limits and clearance

Return coverage was corroborated from committed per-tool range/identity records and immutable blobs: the 001/003 whole-lesson union, all 53 contextual wrapper sites, the 12 three-version presence sections and 004's four excerpts/80 lines. Original private transcripts and tool/network return bytes were not retrieved independently. Chronology supplies timed completion/idle/admission observations, not proof of process termination. No whole-file word reread is claimed.

No device/client execution, old-client compatibility, live quiz draw, stroke geometry/order review, language re-audit, release, media or ordinary-activation approval is supplied. The budget is a local archive measurement, not a downloaded published archive.

The accepted runtime and accounting require no change on this evidence. Technical clearance is withheld for T1/T2 only. Recheck their checker/tests and any regenerated evidence in this same reviewer session; unchanged accepted learner content stays outside that delta review.
