# W48 independent learner recheck 002

**Disposition: accepted-qualified for the assigned learner scope.** The three
approved direct Russian-answer guards resolve F1–F3. This is not publication,
checkpoint, device, media, activation, or release approval.

## Snapshot and scope

- Corrected candidate and decisions:
  `381aa829c9339c4d310d22842ca890fda1bc2acc`.
- Initial reviewed snapshot: `7b27e1534fde8503bbff1ad34f09e8e6aac1090e`;
  initial report commit: `a71ff9711a250d03985e8f702fabddc99ae7d223`.
- Guard registry and tests: `9bf24390d0f5922a8aa3a9a94b01043e5b250df6`.
- Fixed source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`;
  title-pool base: `e125877158f52b4cbbfc613331df570b75536de4`.
- Reviewer project session: `3fe22a9e-b361-42d6-8967-52addf276674`.
  Auto mode; concrete model not identified.

Rechecked the two changed metadata lines, their appended author-decision notes,
and the appended reconciliation section. Compared all 100 frozen runtime
objects against the initial review snapshot: 64 other textual objects and all
34 stroke blobs are raw-identical and their prior review is carried forward.
The only differences in the two changed lessons are the approved exclusion
lines; their other bytes are identical. The initial report, result, and coverage
are unchanged. Exact per-object raw hashes and review boundaries are in
[coverage](w48-learner-recheck-002-coverage.json).

## Verdicts

| Facet | Verdict | Boundary |
|---|---|---|
| Correctness | CLEAN | The previously unresolved title pairs now have approved direct guards |
| Coverage | CLEAN | Two changed lessons rechecked; 64 textual objects and 34 assets carried by byte identity |
| Russian comprehensibility | CLEAN | Initial review carried; no learner prose changed |
| Japanese-meaning preservation | CLEAN | Initial review carried; guards are not claims of Japanese equivalence |
| Title-pool answer safety | CLEAN-qualified | Exact approved guards added; ordinary quiz incidence and necessity remain unmeasured |
| Wrapper placements | CLEAN-carried | All 32 word owners are unchanged |
| Stroke raw identity | CLEAN-carried | 34 source-identical blobs unchanged; no visual inspection |

`CLEAN` is bounded to this snapshot and assigned facets; it is not absolute
correctness, native-speaker approval, or evidence of learning effectiveness.

## Findings

- **F1 — resolved:** `kanji/譲.md:14` appends 渡 at zero-based index 14,
  retaining the 14 prior entries. The direct shared Russian answer
  «передавать» is protected; 渡 itself remains unchanged.
- **F2 — resolved:** `kanji/豪.md:14` appends 英 at index 9, protecting the
  assessed «незаурядный/выдающийся» overlap.
- **F3 — resolved:** `kanji/豪.md:14` appends 優 at index 10, protecting the
  assessed «незаурядный/превосходный» overlap. 英 and 優 remain unchanged.

The three amendments match the exact parent-approved registry and are
conservative answer protection, not assertions that the Japanese characters
are interchangeable. Symmetric exclusion is the stated application contract;
runtime presentation and actual quiz incidence were not tested in this review.
Other initial hypotheses remain declined; the qualified `豪`–`勢` residual
does not establish another direct title collision. No additional guard is
approved here.

The author notes preserve the earlier `titleSelfCheck` and source decisions as
history, identify the later amendments and evidence hash, and do not claim
acceptance or publication. The reconciliation addition reports the same
ordered guards and qualifications. Both agree with the rechecked bytes.

## Checks

- `python -X utf8 -B -m unittest discover -s tools -p test_w48_closure.py` —
  exit 0; 17 tests passed, including the approved-guard rejection cases.
- `python -X utf8 -B tools\validate.py` — exit 0; `0 error(s)`.
- `python -X utf8 -B docs\translation-batches\w48-closure-check.py --revision 381aa829c9339c4d310d22842ca890fda1bc2acc --decisions-revision 381aa829c9339c4d310d22842ca890fda1bc2acc --base e125877158f52b4cbbfc613331df570b75536de4`
  — exit 0; 100 objects, no errors; `verifiedLedger: false`.
- A synthetic consistent receipt passed `acceptance_errors`; removing one
  reviewed text path or one asset was rejected. This does not verify a real
  publication ledger.
- Raw Git-blob comparison confirms all other 98 cohort objects are unchanged,
  plus the exact two metadata-line substitutions and the unchanged comparison
  cards `渡`, `英`, and `優`. Source was not repinned.

## Optional

None.

## Limits

- This is learner acceptance only. It grants no checkpoint, publication, device,
  media, native, activation, or release authority.
- No reader/UI, application, device, archive, media, or visual stroke check was
  performed. Quiz-option composition, incidence, frequency, and guard
  necessity remain unverified.
- The 64 unchanged textual objects and 34 stroke assets were not re-reviewed;
  their prior accepted scope and qualifications carry by raw-byte identity.
  Previously accepted word prose was not newly re-accepted.
- No native-speaker, proficiency, learning-effectiveness, or whole-corpus-parity
  claim is made. The independent read-provenance receipt concerns actual
  returned material, not separate semantic acceptance.
