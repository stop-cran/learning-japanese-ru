# W53 independent technical review 001

## Snapshot and verdict

- Candidate: `cda518df5572e38021e868fa8a1515ead93064de`.
- Tree: `7fd05613c41aefe3506b9e971e43b4e2be68fe69`.
- Actual published baseline: `89d2d3992c8d819f88fc499d391eee00b786cff3`.
- Fixed EN source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Accepted learner revision/tree: `a302ea44983425549719ecf3bba3c460446cc161` / `fccd8504135f9676d579299536a1195a3476ff19`.
- No included uncommitted repository changes.

**Technical correctness: CLEAN. Authorized scope, dependencies, byte identity, provenance and hermetic W53 tests: CLEAN. Published accounting: NEEDS FIX, limited to W53-T1 below.** The proposed private correction is independently verified; its committed final delta is still pending. No new linguistic verdict or release approval.

## Actual inspected scope

Read all 532 lines of `docs/translation-batches/w53-closure-check.py` and all 445 lines of `tools/test_w53_closure.py`; traced their reused projection, span-application, cue-partition and exact-owner-reversal helpers in W33/W37/W39. Read the complete four-owner net diff. Mechanically checked all eight runtime/reuse files, all source bindings, final proposal/coverage/cue-registry identities, tracking and vocabulary records, generated metadata, and final support-artifact net scope.

Read both complete learner reports, both controller dispositions, acceptance/application/adoption receipts, final author/learner provenance, and relevant initial-provenance structures. Large coverage/proposal files were parsed completely for technical identities, counts, segmentations and hashes, not reread as a second semantic review. Audited canonical execution records and actual returned packet bodies, rather than treating requested ranges as evidence.

## Confirmed technical results

1. **Boundary and source domains.** Seven runtime writes only: two new sets, the new causative article, three article wrappers, and one connected-text `next`. Reversing each approved owner delta recovers the exact published baseline bytes. The restored next is source index 2, importance 1. W51 sentence-composition dependency and read-only volition bytes match accepted W51 and published main. All eight learner/reuse files remain raw-equal to independent acceptance. No card, stroke, historical checker or unrelated runtime change.

   Verified all eight source Git-blob/raw/LF bindings, including the 229-line CRLF EN causative article and reused CRLF EN volition source. Final causative RU has 233 lines. No re-pin. Baseline ancestry is verified.

2. **Fail-closed contract.** Projection permits only declared learner-text fields, the two exact photo occurrences, and the registered unavailable next target. Full source span objects plus finding/reason are required by the shared application helper. Japanese structures, options, accepted strings, operation constraints, ordered article links and current target availability are checked. Registry coverage binds every current cue and its exact membership. Acceptance checks seven writes plus unchanged reuse; independent reviewer/revision/tree are checked against the actual pinned registry bytes, not just a controller assertion.

   Confirmed 64 exercises, 251 spans, 20 constructions, 9 relationships, 9 groups, 140 ordinary options, 180 accepted strings, zero extra branches/card buttons, and 58 cue partitions/56 singleton memberships. Seven outgoing next entries survive; only absent `desire-comparisons-participants` is omitted. Exactly three unavailable article wrappers are flattened; five external links remain.

3. **Vocabulary and tracking.** Independently reconstructed every final proposal segmentation with production `annotations()`: all 64 match runtime vocabulary and their accepted inventory rows exactly. All 959 prior records, relative order and envelope are unchanged; only 64 records are inserted, giving 1023. No init/apply mutation was performed by this reviewer.

   Canonical application execution and its script show `apply --require-complete`, followed by `check --require-complete`, and immediate eight-file raw equality. Independently verified the resulting bytes and hashes. Exact raw object extraction confirms 25 changed contexts, but only 24 changed tool context hashes: the vocabulary-only photo correction is not a missing review.

   Only four old tracking owners change, retaining their source identities/history; three new complete rows are appended. Reuse's entire row is unchanged. `efa09caf` to candidate changes tracking serialization only at JSON-value level and adds the historical closure output; progress remains raw-equal.

4. **Provenance and honest history.** Verified 213 distinct canonical event records referenced by 141 provenance entries, including start/completion/content hashes and applicable exit codes/owners. All 48 complete learner packet returns have valid end markers and matching raw/LF payload domains; three contain one CRLF each. The ten final packet ranges cover exactly the 25 changed complete contexts. The other 39 whole objects and five owner/reuse files are raw-equal carry-forwards; removing the four inserted article lines reconstructs the prior article.

   Both learner reports occur in actual canonical stdout. Original 001 artifacts and the author's original private-report prefix are preserved. Verified actual source-object returns and final RU learner-field returns covering all 44+20 author contexts. Author agent identity is distinct from its resumed native execution owner; no model-family claim.

   Reproduced the author's historical closure failure at `098a80e...`: exit 1, two missing-reason/finding errors plus projection mismatch. The controller fix changes only the exception registry and its real-registry regression test, not author runtime. The current test covers full span-object application and rejection of missing finding/reading or changed source gloss. This history is not rewritten as an earlier pass.

5. **Production outputs and accounting.** Fresh in-memory calls to production `build_manifest()` and `current_report()`, using their exact serializers, reproduce committed manifest and progress bytes. No repository output was written. Budget was recomputed afterward: 7,703 files, 7,712 entries, 28,410,895 retained bytes, 28,429,059 inflated bytes, 12,201,267 local ZIP bytes, zero task-media bytes.

   Confirmed 7,694 adopted entries; statuses 7,208 reviewed-current, 486 source-changed, 3,355 pending, 2 reviewed non-runtime drafts; checkpoint remains false. Actual surface: 31 grammar sets/1,023 exercises/23 articles. Optional-link omissions remain 1,094/646 owners; quiz-exclusion omissions 248/132. Selected-reading accounting is corrected below. Boundary-aware inspection of new decoded string values found zero introduced absolute filesystem paths; relative Windows paths and the approved placeholder were not classified as leaks.

## Finding W53-T1

**Low severity; reporting/accounting; high confidence; unresolved in this candidate, correction verified privately.**

`docs/translation-batches/w53-adoption-verification-001.json:169-180` reports selected-reading omissions as 13/12 before and after. This counts dictionary category keys, not individual reading strings, making comparison with W51's 14/12 misleading.

Independently read every affected owner at baseline and candidate: **14 reading strings, in 13 category fields, across 12 owners**, unchanged. `kanji/浸.md` has `quizKunyomi: ["ひた.す", "ひた.る"]`: one field contains two readings. All 12 full tracking rows and raw card bytes are equal; no kanji/words runtime diff exists.

Remedy: append the explicit accounting adjudication, preserving the historical receipt; report **14/12 readings/owners, delta 0/0**, not a content deletion. The proposed private `w53-adoption-accounting-adjudication-001.json` (SHA-256 `3361fc8a8217a11f6fe5cd3df5fb1af1faa6c0dd369cc2d9f567f8ed6c40553a`) matches independently recomputed owner values/hashes. Its counting function and three regression controls were checked without executing its write path. Final committed-byte clearance remains separate.

## Commands and evidence

Independent executions, all exit 0 unless explicitly stated:

- `git merge-base --is-ancestor <published-base> <candidate>`; clean `git status --porcelain=v1`.
- `python -X utf8 -B docs\translation-batches\w53-closure-check.py --revision <candidate> --contract-only`.
- Same checker with `--ledger`: no errors, `verifiedLedger=true`.
- W53 unittest module through `unittest.TextTestRunner`, with `subprocess.Popen` denied before module import: **22 tests passed**. Thus these tests do not need Git/source objects or an EN sibling checkout. Source-object command-line closure is a separate check.
- `python -X utf8 -B tools\validate.py`: **0 errors**.
- `python -X utf8 -B tools\grammar_vocabulary.py check --require-complete`: **1023/1023**.
- In-memory production generation, post-generation budget, inventory/identity/provenance/accounting assertions: passed.
- Historical checker `--revision 098a80e...`: **expected exit 1**, as described above.

The controller's **821-test full suite was not rerun**. Its complete 928-byte output was hash-verified, and canonical completion of shell 282 independently shows all six gate exits 0, `Ran 821 tests`, and the budget after manifest generation. This is audited historical execution evidence, not a new reviewer test run.

The companion evidence JSON records exact commands, exits, canonical record hashes, actual returned ranges and probe recoveries. Initial oversized aggregate returns were not counted as fully read; bounded rereads recovered the checker/tests and required inventories. Reviewer-only failures involved inline syntax, a mistaken coverage-field name, and report LF normalization; these were recovered, not candidate failures.

## Limits and handoff

No actual reader, rendering, Android, device, media, activation, native-speaker or learning-effectiveness test. Existing learner acceptance intentionally covers worked comparisons, not independent assessments; this review does not remove supported-first/prior-feedback assistance or reopen that linguistic decision. No runtime/support edits, inventory mutation, commits, pushes, public posts, nested agents or other-worktree access.

Optional changes: none. Retained for clarification and same-reviewer clearance of the exact final evidence/accounting delta.
