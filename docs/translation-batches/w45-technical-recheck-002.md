# W45 technical recheck 002

Snapshot: `493975068967fe97a5c240eb19b4c1c94487729d`; tree `3c88e90e24c372f44a05d513dfb3b6485383f73f`. Previous technical candidate: `4c0e3d164fd46a99bcd0221f5e7c0f3215ddd62b`. Publication baseline remains `8ded5ad6697db2f3cc88976502a644bb5448be63`; fixed EN remains `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

Scope: only the correction and final unverified delta in `tools/test_w45_closure.py`, plus added `docs/translation-batches/w45-technical-review-001.md` and `docs/translation-batches/w45-technical-resolution-001.json`. No other path changed. The explicitly authorized fast-forward was guarded by exact old HEAD, branch, clean status, candidate tree, ancestry and three-path checks; it completed cleanly without renaming the branch.

Verdicts: technical correctness **CLEAN**; exact correction-scope coverage **CLEAN**. **W45-T01 resolved.** Japanese correctness and Russian comprehensibility retain the initial learner acceptance by unchanged bytes; neither was reviewed again.

## Finding disposition

`tools/test_w45_closure.py:73-119` now provides bounded in-memory prompt/span/operation fixtures. The historical Git reads are removed from the test at lines 272-273. The two fixture prompts, identities, relationship, accepted strings and full source vocabulary fields match their pinned EN counterparts. This is deliberately a partial unit fixture, not a replacement for full immutable-source integration.

The positive two-removal case still passes. Missing, duplicate and wrong-offset removal registrations and retained distress hints are still rejected. Lines 291-298 assert the three surviving lexical hints and separately reject overremoval of each of `大事な`, `手紙` and `会議`. No skip or weakened production guard was introduced. The three Russian fixture next-reasons correct the controller's initial fixture-only failure, whose history is retained in the resolution.

Fresh executions all exited 0:

```text
python -X utf8 -B -m unittest discover -s tools -p test_w45_closure.py
```

All 17 tests passed normally and again with an empty private `GIT_OBJECT_DIRECTORY`, empty `GIT_ALTERNATE_OBJECT_DIRECTORIES`, and `GIT_NO_REPLACE_OBJECTS=1`. A third run passed all 17 under the same missing-object environment with `subprocess.check_output` forbidden during discovery and execution. Thus the former Git helper cannot silently supply these fixtures. These are 17 cases run in three environments, not 51 distinct tests.

The unchanged production closure was separately executed against the exact corrected candidate with `--ledger`; exit 0:

```json
{"revision": "493975068967fe97a5c240eb19b4c1c94487729d", "errors": []}
```

## Preservation and provenance

All seven runtime blobs are raw-identical to the prior technical candidate and match the working files and resolution hashes. The production W45 checker, vocabulary inventory, translation tracking, manifest and progress are also raw-identical to the previously verified candidate. Prior mechanical and accepted learner evidence therefore carries forward; no linguistic or whole-pipeline repetition is claimed.

The added initial report exactly preserves the private 8583-byte LF artifact, SHA-256 `88d81898f218c15d90c65bb946d9bc9bb8aba8452cad914b469e269b45386033`. The resolution correctly binds the prior private evidence SHA-256 `64d39e796ebb000e27a8fcd160c13bf3d194456ec45f8f50282ca2d23687c224`. Its canonical return event/call, success, exit 0, decoded byte count/hash and complete report prefix were independently matched to this reviewer's actual event log. Report-file, decoded-return and private-evidence hash domains remain separate.

The resolution retains the initial empty-object reproduction and failed fixture attempts and says `controller-corrected-awaiting-same-reviewer`; it does not claim this clearance in advance. Its full 690-test results are controller-reported history, not this recheck's execution.

`git diff --check` exited 0. The correction commit has locally valid signature `G 9D94B9D311BD26A7` and the required coauthor trailer. The three-path delta contains no introduced absolute-local-path flags. HEAD, tree, branch, index entries and clean status match before and after verification following the authorized fast-forward.

Findings: none remaining in this bounded delta. Optional: none.

Limits: no actual Actions run, full 690-test rerun, new validator/vocabulary/generator/budget run, linguistic rereview, renderer/device/media/native-speaker/effectiveness check, publication or activation action. Prior qualified evidence is carried only for byte-identical material; all earlier source/presentation limitations remain. Missing-object and forbidden-helper runs establish unit-test independence from historical objects, not CI or release certification.

Private evidence: `w45-technical-evidence-002.json` records the guarded fast-forward, actual commands/exits, output hashes, exact carried bindings, canonical-return corroboration and reproducible harness source. Technical clearance applies only to this exact candidate and correction scope; any later successor has not yet been reviewed. Retain the same reviewer context for a bounded docs-only final-delta check.
