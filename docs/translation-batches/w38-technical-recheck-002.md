# W38 same-reviewer technical recheck 002

Snapshot: corrected controller head `b43dfdbde6e2186a0cbff779dbb96a14b622dc17`, clean on entry. It is a fast-forward from my review 001 `971cba8eb1b5f53ffb8527156213eb919fdbfe3c`. The delta is `c37ea0cd444322f0bb2ce3a44ff19743fc3c875f` (7 paths) and `b43dfdbd` (2 added paths), both signed `G 9D94B9D311BD26A7`. Pins unchanged: RU base `badac2b66e87a56af0e934e75b61eedb5a7c759c`, fixed EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`, accepted EN `6af98cb717755690a9ca793e5454a96ebd7a8f9f`, learner-accepted runtime and decisions `1bdc3b45f77a4a25b2ac43e254a95435d4ef5db4`. No re-pin. `origin/main` was still `badac2b6` on fresh fetch.

Reviewer: the same native technical-review session as review 001, `3e56523f-33e3-4e29-a19e-bd763751b185`. The model was selected in Auto mode and is not established here; no model family is credited. Report-only: no delegation, no retained edits to reviewed files, no push or publication. Tracker [#219](https://github.com/stop-cran/learning-japanese-ru/issues/219).

Scope: only the 9 paths changed in `971cba8e..b43dfdbd` and the bindings and regressions they touch:
- the receipt `reviewEvidence`;
- tracking and progress regeneration;
- the W38 tests against all 23 checker controls from review 001;
- the chronology rows;
- the new controller records and closure proof.

As instructed, I did not repeat review 001's checks of unchanged content or its 37 real-object mutants. Details: `w38-technical-recheck-002-evidence.json`.

Verdicts: **T1 resolved; T3 resolved; T2 resolved by the review-001 erratum, with the historical contract unchanged. No new finding and no regression in the delta. Technical correctness CLEAN; scoped coverage CLEAN; evidence/control records CLEAN.** O1–O4 stay optional and qualified. Japanese and Russian semantics were not re-audited. The learner acceptance stays **accepted-qualified** with its seven qualifications; nothing is upgraded.

## Finding status

**T1 — resolved.**
- Receipt: `w38-reviewed-source.json` `reviewEvidence` goes from 11 to 13 entries. `w38-review-provenance-002.json` and `w38-native-review-chronology.json` are inserted after `w38-review-provenance-001.json`. The previous order is kept, all 13 paths exist at the snapshot, and no other receipt key changed.
- Tracking: the envelope is equal and all 7354 paths keep their order. Exactly the 54 receipt-scope records changed, and only in `reviewEvidence`. Each equals its base (`badac2b6`) prefix plus the 13-entry receipt list, which is the output of the unchanged `expected_ledger`.
- Progress: 11051 entries. The same 54 changed, only in `reviewEvidence`. Every other key is equal, including statuses, families and source/guidance changes, so the accounting is unchanged. Fresh regeneration is byte-identical (`3758e2ad…`).

**T2 — resolved by erratum.** `w38-technical-resolution-001.md` adopts the review-001 numbers: 42 article values on the pointer lines, 43 on the pointer cards, and 44 over all 52 cards. Its "70 total omission values" is correct: 70 (42 article, 28 word) at adoption `b5eef94f`, at `189360b8` and at the snapshot. The contract, intake and checker bytes are unchanged since `189360b8`.

**T3 — resolved.**
- `tools/test_w38_closure.py` adds 48 lines and one test. The committed W38 test count went 8 → 9 → 10 at `c2a995c9`/`70fe8969`/`c37ea0cd`.
- Method: my harness rewrote the checker file to disable each of the 23 review-001 controls one at a time, restoring its bytes after each run. The unmodified checker passes all 10 tests. All 23 neutralizations are caught, each by assertion failures and none by test errors.
- The ten review-001 misses now fail at these lines:
  - K10 guard targets: L54 (2 subtests)
  - K12 review history: L113
  - K13 W38 prefix: L126
  - K14 source/base: L149 (2 subtests)
  - K15 scope: L149
  - K16 self-citation: L149
  - K20 verdict: L141
  - K21 per-path hashes: L154 (4 subtests)
  - K22 stroke asset: L162
  - K23 intake pin: L174
- These counts (2/1/1/2/1/1/1/4/1/1 failures, 0 errors) independently match the controller's in-memory `w38-controller-mutations-001.json`.
- K15 still triggers another diagnostic (receipt hashes differ), so only the specific `assertIn` catches it, as the resolution states.
- K23: with the pin disabled, the later decisions-revision `ValueError` fires, so the regex assertion fails instead of erroring. A source read placed before the pin would hit the stub's `KeyError`.
- The checker blob is unchanged (`c353963b…`).

**O1–O4 — optional, unchanged.** No presence-regex, receipt-schema, manifest or progress gate, or empty-base change was made. The resolution's test-count history matches Git.

## Other delta checks

- **Boundary:**
  - `c37ea0cd` changes the receipt, chronology, tracking, progress and W38 test, and adds the controller mutations record and the technical resolution. `b43dfdbd` adds only `w38-controller-checks-002.json` and `w38-final-closure-002.json`.
  - No checker, intake, historical helper, learner, decision, acceptance, manifest or runtime byte changed. In particular, `git diff 1bdc3b45 b43dfdbd -- kanji words strokes w38-author-decisions.json` is empty.
  - My review-001 files, closure-001 and checks/controls-001 are byte-unchanged. `git diff --check` is clean.
- **Closure proofs:** a fresh `--ledger` closure at `c37ea0cd` is byte-identical to the committed `w38-final-closure-002.json` (SHA-256 `ae16cee6…`, 39222 B). The run at `b43dfdbd` differs only in `revision`. Both report 54 objects, `verifiedLedger` true and `errors` [].
- **Chronology:**
  - All 18 rows match the local native session logs. That includes the three new rows: my session's creation at 12:47:44Z and two `get_session` observations showing me busy, at 12:49:13Z and 13:47:28Z.
  - My review-001 turn ended with `task_complete` at 13:47:47Z, before both correction commits (13:56:29Z and 13:57:16Z UTC).
  - Since `971cba8e` I have kept no repository edit except this report. My harness's temporary checker rewrites were restored byte-exactly.
- **Controller records:** the claims in `w38-controller-checks-002.json` agree with my reruns below:
  - 23 targeted tests and the full 600-test suite pass;
  - validator 0 errors;
  - manifest unchanged;
  - progress byte-identical;
  - budget the same;
  - closure 54/true/[];
  - learner bytes identical.

  Its private paths are redacted. I cannot observe the controller's pre-commit working tree; my reruns used the committed snapshot, which adds only two docs records to `c37ea0cd`. The resolution keeps the line "same-reviewer recheck pending". This report answers it without rewriting it, as review 001 treated the learner's pending text.
- **Leak scan:** none of the 1438 added lines contains an absolute local path, user directory, session-state path or credential pattern. The single hit is the chronology's `baseBranch`, a Git branch name in a form already present in earlier public batch records.

## Commands and observed results

Run at `b43dfdbd` (Python 3.13.14); private outputs redacted.

```text
git merge-base --is-ancestor 971cba8eb1b5f53ffb8527156213eb919fdbfe3c b43dfdbde6e2186a0cbff779dbb96a14b622dc17  -> exit 0
python -X utf8 -B -m unittest discover -s tools -p "test_*.py"  -> exit 0; Ran 600 tests in 121.111s; OK
python -X utf8 -B -m unittest tools.test_w38_closure tools.test_w36_closure tools.test_w34_closure  -> exit 0; 23 OK
python -X utf8 -B docs\translation-batches\w38-closure-check.py --revision c37ea0cd444322f0bb2ce3a44ff19743fc3c875f --decisions-revision 1bdc3b45f77a4a25b2ac43e254a95435d4ef5db4 --ledger --output <private>
  -> exit 0; 54; true; []; = w38-final-closure-002.json bytes
  (same, --revision b43dfdbde6e2186a0cbff779dbb96a14b622dc17)  -> exit 0; 54; true; []
python -X utf8 -B tools\validate.py  -> exit 0; 0 error(s)
python -X utf8 -B tools\build_manifest.py; git diff --exit-code -- manifest.json  -> exit 0/0; 7354 files; 3d58516fb45cb19d
python -X utf8 -B tools\translation_progress.py report --before docs\translation-batches\w1-en-6af98cb-inventory.json --after docs\translation-batches\w1-en-d63eadf-inventory.json --ledger docs\translation-tracking.json --russian-root . --output <private>
  -> exit 0; committed bytes
python -X utf8 -B tools\check_content_budget.py  -> exit 0; 7363 files; 7372 entries; 24748544/24766708/11267403; media 0
git diff --check 971cba8eb1b5f53ffb8527156213eb919fdbfe3c b43dfdbde6e2186a0cbff779dbb96a14b622dc17  -> exit 0
git diff --exit-code 1bdc3b45f77a4a25b2ac43e254a95435d4ef5db4 b43dfdbde6e2186a0cbff779dbb96a14b622dc17 -- kanji words strokes docs/translation-batches/w38-author-decisions.json  -> exit 0
private checker-control harness  -> exit 0; unmodified 10 pass; 23/23 caught by FAIL, 0 ERROR; checker restored
```

Unsuccessful run, not counted: my evidence generator first exited 1 on the harness's summary line (no `case` key). After the filter fix it exited 0.

## Limits

CLEAN means no confirmed actionable technical defect in this delta, not absolute correctness.

Not repeated or re-audited:
- review 001's checks of unchanged content and its 37 real-object mutants;
- semantics, inherited provenance and qualifications.

The 23 neutralizations are an anchor-based set, not every possible checker change.

Not run: CI's Python 3.12, hosted download, reader, media, device, activation or release. No W39 work.

Exact-head checks on this report's own commit go in the clearance message, because a commit cannot contain its own results. Clearance covers only that report commit as the publication head. Any rebase, W39 landing or regenerated accounting needs a new same-reviewer clearance.
