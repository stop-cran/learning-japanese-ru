# W43 technical recheck 002 (same reviewer, read-only)

Snapshot: candidate `fb956883a0de9114e5d11452b9c9ea91c11ef6bf`, tree `b2b82b951801d0e16d24bfe5d4f965d51f490f07`. Published baseline `e71a8c324b87ff1c83b401e0859630f5f22b2fed` was confirmed by read-only `git ls-remote origin refs/heads/main`. EN remains pinned at `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

Verdict: **technical correctness CLEAN; regenerated scope/contract coverage CLEAN; technically READY for the coordinator's decision at this candidate and baseline.** No confirmed fixable defect. This is not publication authorization or a new Japanese/Russian editorial verdict.

## Scope and preserved acceptance

This review covers only the W42 reconciliation, current-baseline closure, regenerated tracking/manifest/progress, unchanged vocabulary adoption, the four new `w43-w42-*-001.json` records, and preservation of prior acceptance. It carries forward review 001 by exact bytes; it does not re-review accepted learner content or W42 semantics.

- Starting checkout was clean at `65b01c747fbcc11494b7bc12792102c19d408c69`. After checking that the assigned candidate was a descendant, the single authorized `git merge --ff-only --no-edit fb956883a0de9114e5d11452b9c9ea91c11ef6bf` exited 0. Final checkout is clean. No branch rename, repository edit, commit or publication was performed.
- Merge `5fc5a77f3a9088b63631fed3e5d225820db716ab` has exactly parents `65b01c747fbcc11494b7bc12792102c19d408c69` and the published baseline. Merge and candidate both verify locally as `G 9D94B9D311BD26A7`. The candidate adds only the new closure and commit-proof records after that merge.
- All four W43 runtime blobs are raw-identical at accepted `a5c6d8e56923da4c9a553a0d0cc311f9f2f2f02b`, prior candidate, integration merge and current candidate. Base-to-candidate runtime changes are exactly those four paths. The 100 actual W42 runtime paths equal the scope list, are disjoint from W43, and remain raw-identical to the published baseline.
- The 26 pre-existing W43 records other than the amended scope, all 55 pre-existing tools files, and `content-language.json` are unchanged. Scope changes exactly two fields: `publicationBaselineCommit` becomes `e71a8c3...`; `publicationReconciliation` points to the new reconciliation record. No optional hardening was added.
- Historical `w43-grammar-reviewed-source.json` is unchanged. Its old publication baseline remains explicitly qualified by the new reconciliation record; the baseline owner's raw bytes and tracking row are also unchanged from the old baseline. Source identities and the accepted four-file scope were not rewritten.
- The committed copies of review 001 match both original session files: report 9620 B / SHA256 `3c18af47593b951bbf9a070dd2801c099938670268e3e5d87777ae4386273b25`; evidence 7229 B / SHA256 `e4de571c9a6522f99c04c66da0fd5965ff367b454601300dd59b9bd7b9182c56`.

## Mechanical results

1. Current closure has `errors: []`, `verifiedLedger: true`, and publication baseline `e71a8c3...`. Its complete result equals committed `w43-w42-closure-001.json` after changing only the result's revision from the candidate to `5fc5a77...`.
2. All 148 recorded test-input size/SHA256 bindings match the integration merge and candidate. They are exactly the 144 included uncommitted paths plus four unchanged W43 runtime paths. The merge's changes from `65b` are exactly those 144 paths plus the verification record itself. Recorded command stdout/stderr hashes were recomputed successfully. The full 673-test record describes commands on the qualified precommit working tree, not a run falsely attributed to the later merge.
3. Tracking starts with the baseline's exact 7468 rows and appends ARTICLE, PRODUCTIVE, DESCRIPTIVE in that order. Every unrelated row and the envelope are unchanged. The permitted owner row and all three appended rows equal the original W43 adoption. Final tracking: 7471 rows; optional omissions 918 values / 563 owners; quiz-exclusion omissions 119 / 65.
4. Inventory is byte-identical to the original W43 adoption, SHA256 `a7ba7880545fadaa5794bec149b3cb567b1456dc0d12107bb409b66936d6e8ac`. The incoming 649-record inventory is byte-identical to the original pre-W43 baseline; the final inventory has 709 records with unchanged envelope. The same pinned proposal and learner bytes therefore preserve review 001's actual isolated-apply reproduction. The new controller apply/check records have consistent stream hashes. This reviewer ran the current complete check, not another apply.
5. In-memory production `build_manifest.build_manifest(ROOT)` and `translation_progress.current_report(before, after, ledger, ROOT)` regenerate exact committed bytes. Arguments are the two recorded `w1-en-6af98cb-inventory.json` / `w1-en-d63eadf-inventory.json` files and current tracking. Manifest: 670468 B, SHA256 `12317b4177868bd66bd0bf4b901a044cb0a0493cfebbb2792ed5e9c0822cdcd4`. Progress: 11357190 B, SHA256 `7501cd017493e4ee7cf8ed03bbef5e282936f46dfe0eb47e36fe4ce519eba903`.
6. Content version is `97466768e11a67dd`. Accounting: 7471 adopted / 6889 reviewed-current / 582 source-changed / 3578 pending / 2 reviewed-runtime-blocked; `checkpointReady: false`. Relative to the published baseline, only the four W43 progress entries change. Manifest adds the three new paths and changes only the owner's existing hash. The 7471 runtime working-copy files consumed by production regeneration were each checked against the candidate's raw Git blob, without line-ending normalization.
7. RU runtime surface remains 21 grammar sets / 709 exercises / 14 articles; source-universe counts are not substituted for these. Final budget after the current manifest: 7480 files / 7489 entries / 26153972 retained B / 26172136 inflated B / 11618455 compressed B / 0 task-media B. This exactly matches the reconciliation verification.

## Actual commands and exits

All following commands exited 0:

- Guarded positioning merge above; read-only `git ls-remote origin refs/heads/main`.
- `python -X utf8 -B docs\translation-batches\w43-closure-check.py --revision fb956883a0de9114e5d11452b9c9ea91c11ef6bf --ledger --output <session-files>\w43-technical-recheck-002-closure.json`.
- `python -X utf8 -B -m unittest tools.test_w43_closure -v`: 16 tests, `OK`.
- `python -X utf8 -B <session-files>\w43-technical-recheck-002-diagnostics.py`: immutable bindings, exact row comparisons, production regeneration and raw-input checks above; no repository writes.
- `python -X utf8 -B tools\validate.py`: `0 error(s)`.
- `python -X utf8 -B tools\grammar_vocabulary.py check --require-complete`: `Vocabulary coverage: 709/709 reviewed prompts; stage=pilot`.
- `python -X utf8 -B tools\check_content_budget.py`: the exact budget above.

The diagnostic and its child validator/check/budget commands completed twice. Its first omission probe mistakenly queried absent `omittedQuizExclusionTargets`, yielding 0/0; this was a reviewer-query error, not a repository defect. Reading the actual key established `omittedQuizExclusions`; the corrected diagnostic asserts 119/65. The final evidence contains the corrected result and records this limitation of the first probe.

## Findings, optional items and limits

Findings: none; no severity/file-line fix is warranted. Review 001's optional O-A through O-D remain unapplied, with no new mandatory gate. Its current-bytes findings-free verdict carries forward only for the identities checked above.

- Accepted Japanese/Russian review, W42 semantic review and the old mutation battery were deliberately not repeated: their relevant bytes and checker code are unchanged. This recheck does not newly claim learner comprehension, independent contexts or mastery.
- The full 673-test suite was not rerun; its qualified execution record is carried by the 148 verified input bindings. Focused tests, structural/vocabulary/budget checks and production regeneration were actually rerun.
- Apply/init and repository regeneration writes were declined: no changed inventory/proposal inputs require replay, and this assignment is read-only except positioning. Production functions regenerated manifest/progress in memory.
- The historical 12-commit / 193-blob scan and raw execution logs are controller evidence, not newly executed or independently authenticated observations here. The coordinator's separate final-head historical scan remains outside this recheck.
- No fetch, additional reviewer/session, commit, push, issue/comment/PR, archive, W44, activation, reader/device test, media generation or private EN observation. These are outside authorization or scope.

The companion evidence records full output hashes and bindings. Context is retained for the same-reviewer final docs-only delivery check.
