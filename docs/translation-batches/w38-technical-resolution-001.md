# W38 controller response to technical review 001

Review: `971cba8eb1b5f53ffb8527156213eb919fdbfe3c`, reviewing
`189360b894a2237d611d6c6e5854603886f31ee1`. This response preserves the original
review, contract and control receipts. It does not supersede learner acceptance
or pre-approve the later technical recheck.

- **T1 — corrected, same-reviewer recheck pending.** The source receipt now cites
  `w38-review-provenance-002.json` and `w38-native-review-chronology.json`.
  Tracking is rebuilt by the unchanged `expected_ledger` from the immutable
  baseline, so the two references reach exactly the 54 cohort records without
  duplicating W38 adaptations or losing historical prefixes. Progress is
  regenerated from that tracking. No learner bytes or decisions change.
- **T2 — resolved by the review's explicit erratum.** The 21 two-line pointers
  contain 42 article-link values. Their cards have 43 previously unrecorded
  values (including はらはら → `どきどき.md`); all 52 reconciled cards have 44
  (also 気付く → `../articles/koto-wake-and-formal-nouns.md`). At the adopted
  snapshot the 21 cards have 70 total omission values. The contract's wording
  attributing 44 to the pointers is imprecise. The historical contract and
  immutable intake are unchanged; no numeric checker expectation changes.
- **T3 — corrected, same-reviewer recheck pending.** The existing W38 test file
  now has negative assertions for all ten controls that review 001 found
  unenforced by CI tests: new guard-target presence, review-evidence history,
  W38 adaptation prefix, receipt source/base, receipt scope, receipt
  self-citation, acceptance verdict, all four per-path receipt hashes, stroke
  acceptance identity and the intake digest pin. The Git boundary of the
  intake test uses two synthetic immutable-object responses, not EN objects.
  Production checker code and historical helpers are unchanged.

The initial T3 mutation run caught the first four controls but missed removal
of the receipt-scope diagnostic: another diagnostic also rejected the input.
The assertion was narrowed to the relevant scope error. The fresh process-local
run then disabled each of the ten controls individually: every mutant failed
an assertion and none failed through an exception. The checker file was never
rewritten. Restored real behavior passed all 23 W38/W36/W34 tests (1.806 s).
The original nine-test coverage claim remains a historical overstatement for
per-path hashes, not retroactively made true by the new assertions.

**O1–O4 remain optional/qualified.** No broadened presence regex, new receipt
schema, new manifest/progress gate or empty-base convention change is made.
The original seven-test stages were pre-commit; committed W38 tests numbered
eight and nine, now ten after the intake-pin regression. Structural controls
remain separate from learner meaning, provenance qualifications and device
acceptance. Publication and exact-head technical clearance remain pending.
