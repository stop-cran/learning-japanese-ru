# W41 technical recheck 002 (final delta)

Snapshot: f3cedf471645bbee3463ba93c0b1ff752f8976a0 (tree 6147261dd4b55aca63e861e8b0b792bde5a82418). It has a single parent, 7477aab2b4362e78b7e714c009432215469141bf, and its local signature is G 9D94B9D311BD26A7. My isolated worktree was fast-forwarded to it for reading only and stays clean. Nothing was committed, pushed or edited.

Scope: the 7477aab2..f3cedf47 delta and the accuracy of the controller's provenance and resolution records. Review 001 carries forward on unchanged bytes.

Verdicts: correctness CLEAN; coverage CLEAN (delta scope).

## Checks

1. Delta: `git diff --no-renames --name-status 7477aab2 f3cedf47` lists exactly four added files under docs/translation-batches: w41-technical-review-001.md, w41-technical-evidence-001.json, w41-technical-provenance-001.json and w41-technical-resolution-001.json. No learner, runtime, manifest, progress, tracking, vocabulary or checker bytes changed.
2. Delivered files are raw-identical to my private originals:
   - review: 10113 B, 9820e41f59fd59af6181ea6a68b0fb54c87c23cee1d8a9f2e0d1f571f8e75fac
   - evidence: 30553 B, e02ffc04522a0d1627c4e58309045056be3c3e883e4c7dadee795d919af87e88
3. Provenance file: 7357 B, c7df370937a7ee72ea70d8d8d015f7458826aaf84fb22fb3311c41778c06254e; LF-only, no local paths. I checked it against this session's own event log:
   - All 16 cited tool-call IDs resolve.
   - For all nine checks, the start-command SHA-256, decoded return size and decoded return SHA-256 match, and every quoted observed string is present.
   - The final report return hash matches.
   - The superseded draft body is 10103 B, f7ae1c230697f752321f29618eb68ff01c68a2a918565a1d1a530f901f321fe6. It is correctly recorded as not accepted and differs only in hygiene-count wording.
   - The recorded return timestamps are log-projection times, as the record's limits state.
4. Resolution file: 1971 B, a926b3a6b68e791e0a3c824e3e6dba1f96ad412d000bb06684317eafa93fc1ab; LF-only, no local paths. Its claims are accurate:
   - Scope line 1416 has the quoted text.
   - a867644f and d6bacdb1 each change only publicationBaselineCommit.
   - Scope ownerBindings.baselineCommit at lines 47, 64, 82 and 93 is 979dab13; checker BASE is at line 15.
   - Owner blobs 59afe4cc, 6f07f762, 9c49908d and 5012c551 are identical at 979dab13 and de78cd6a.
   - Declining O-T1 and O-T2 as optional or label-only is consistent with review 001.
5. `python -X utf8 -B docs/translation-batches/w41-closure-check.py --revision f3cedf47... --ledger` exits 0 with `errors: []`, verifiedLedger true and publicationBaseline de78cd6a.... The output is identical to the 7477 run apart from `revision`.
6. Optional checks:
   - `tools/validate.py`: `0 error(s)`, exit 0.
   - `unittest -p test_w41_closure.py`: 17 OK, exit 0.
   - `git -c core.whitespace=-blank-at-eol diff --check` exits 0 for both de78cd6a..f3cedf47 and 7477aab2..f3cedf47. Default mode on the delta also exits 0.

## Findings

none.

## Limits

- Tool-call binding uses decoded log content, not raw network bytes.
- The reviewerIdleNotified flag was not independently observed.
- No semantic, reader, device, checkpoint, activation or release claim.

Clearance: the final delta is cleared. Qualified technical clearance extends to f3cedf471645bbee3463ba93c0b1ff752f8976a0 within the review 001 scope, for qualified source-progress publication only.
