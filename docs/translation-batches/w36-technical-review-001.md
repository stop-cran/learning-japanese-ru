# W36 independent completed-head technical review 001

Snapshot: `1f6529a933a81d827847a11c91919bad780289d9`, clean on entry. Net comparison: published RU base `b9ff8355ac1d3c788acecf71037f1450c1a18ddb`. Fixed EN target: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; prior accepted EN: `6af98cb717755690a9ca793e5454a96ebd7a8f9f`. No live EN main was used.

Reviewer: independent native technical-review session, GPT-6.1 Sol. Read-only except this report; no delegated reviewer, learner/tooling edits, public writes or generated-file writes. Tracker: [#215](https://github.com/stop-cran/learning-japanese-ru/issues/215).

Scope: final 59-file net diff; technical reconciliation of all 50 approved existing objects (30 kanji, 18 words, article, counter), including ten byte-identical outcomes. Read W36 intake/checker/tests, contract, decisions, replay register, reconciliation and review/provenance records; inspect runtime diffs and dependent W34 metadata/link rules, W19 replay, W13/W10 extraction helpers, counter validator, manifest/budget and progress implementations. Complete serialized intake, receipt, tracking, closure and generated maps were compared programmatically, not claimed as a manual semantic reading of every record.

Verdicts: **technical correctness CLEAN; scoped technical coverage/dependencies CLEAN**. Japanese correctness and Russian comprehensibility were not redundantly re-audited: the exact learner acceptance at `6e859e2c394f2096774328ff32e83d764a3c8912` remains **accepted-qualified**, with its original limits, not a new unconditional semantic verdict.

## Findings

No confirmed actionable defect in the reviewed technical scope. No correction is requested. Optional: none.

## Independent checks

- **Snapshot and scope:** all 50 learner blobs, author decisions and article register at the completed head exactly equal the learner-accepted candidate; both decision/register blobs also equal author revision `84cf815bc6a322738356f6bbe9d9af3e218f3699`. Exactly 40 runtime objects changed and ten did not. No new/removed runtime paths or changed strokes. The last completed-head commit adds only the two stated verification documents; it does not move learner acceptance to a later revision.
- **Three-way reconciliation:** independently recomputed source/base/current Markdown link counters, including exact `.md#fragment` destinations, and all 48 card metadata outcomes. Confirmed 38 restored occurrences after the two accepted count-zero decisions, 30 retained RU-only excess occurrences, and 56 absent-target occurrences deduplicated to 50 omission values on 40 records. No absent target was introduced. The eight RU-only quiz-exclusion edges survive; the direct source guard 丘→山 and the accepted 長 distractors remain. This is technical preservation, not a fresh quiz-pool or guard-necessity audit.
- **Article:** a separate original-line replay reproduces the complete 1,039-line candidate byte-for-byte from all 19 operations. Base/source raw hashes agree; all five exact source hunks have nonempty dispositions and match independently extracted ranges. No front matter or source-heading parity was invented.
- **Counter:** an independent JSON projection, serialized type-sensitively, confirms every value outside root `title` and expression `cue`/`explanation` equals the fixed target, including all nine expression IDs, answer/read arrays, sources, scalar types and array order. The existing expression validator is invoked, rather than replaced by the projection.
- **Ledger and receipt:** all 7,350 record paths/order and the entire tracking envelope are preserved. Exactly 50 records receive the bound source/RU hashes and the receipt's appended evidence/adaptations; all 7,300 unrelated records and existing history prefixes remain identical. No selected empty/null omission declaration is retained. The receipt and acceptance agree on revision, identity, exact unique scope and qualified verdict. Fresh immutable closure reproduces the saved adoption closure except for its correctly different `revision`.
- **Native provenance:** a fresh native lookup resolves creation alias `20b4b0c7-582a-448a-b859-8c69f67df633` to session `34fe6316-ec72-46ac-a9f9-fa182ab3f0f6`, with the stated controller as creator/coordinator. Independently joined native post-tool calls to canonical completion returns: all 25 packets, totaling 413,099 UTF-8 bytes, match their private packet bytes, public hashes, event IDs and timestamps. Separately reconstructed all 25 packets from the exact pinned Git source deltas, complete accepted candidates and RU diffs; bytes match. All 50 coverage line counts and grouped target ranges agree. Replayed the reviewer's original Add and subsequent reviewer-owned Update patches in memory: all three final artifacts equal the preserved report-only-commit blobs and public raw hashes. Eleven stored native observations and two dispatch records match canonical controller events, including author-idle-before-learner-dispatch. Tagged learner assistant events identify `gpt-6.1-sol`; no delegation tool was observed in that execution. These establish provenance and returned coverage, not human comprehension or OS-wide process accounting.
- **Generated output:** the intake regenerates byte-identically. Read-only `build_manifest(Path('.'))` plus the generator's exact serialization reproduces committed manifest bytes: 7,350 entries, `contentVersion b5341be2c4a5fe50`; only 40 `files` hashes and `contentVersion` differ from base, with no map inventory change. Progress regeneration is byte-identical: 11,051 fixed-source entries; reviewed-current 6,624, source-changed 726, pending 3,699, reviewed drafts blocked from runtime 2. No checkpoint or activation authority was added.

## Commands and observed results

All commands below ran in this review worktree at the stated completed-head bytes, before adding this report. Private output destinations are redacted; no reviewed file was rewritten.

```text
python -X utf8 -B -m unittest tools.test_w36_closure tools.test_w34_closure
exit 0; 13 tests, OK

PYTHONPATH=<worktree tools directory>
python -X utf8 -B -m unittest tools.test_w19_closure tools.test_counters tools.test_translation_progress tools.test_content_language tools.test_validate
exit 0; 126 tests, OK

python -X utf8 -B docs\translation-batches\w36-closure-check.py --revision 1f6529a933a81d827847a11c91919bad780289d9 --decisions-revision 84cf815bc6a322738356f6bbe9d9af3e218f3699 --ledger --output <private-output>
exit 0; 50 objects, 40 changed, errors [], receipt true, verifiedLedger true

python -X utf8 -B docs\translation-batches\w36-intake.py --output <fresh-private-output>
exit 0; errors []; exact committed intake bytes reproduced

python -X utf8 -B tools\translation_progress.py report --before docs\translation-batches\w1-en-6af98cb-inventory.json --after docs\translation-batches\w1-en-d63eadf-inventory.json --ledger docs\translation-tracking.json --russian-root . --output <fresh-private-output>
exit 0; exact committed progress bytes reproduced

python -X utf8 -B tools\validate.py
exit 0; 0 error(s)

python -X utf8 -B tools\check_content_budget.py
exit 0; after byte-identical manifest reproduction
files 7359; entries 7368; retainedBytes 24574602;
inflatedBytes 24592766; localZipBytes 11232084; listeningTaskMediaBytes 0

git diff --check b9ff8355ac1d3c788acecf71037f1450c1a18ddb 1f6529a933a81d827847a11c91919bad780289d9
exit 0
```

Additional read-only Python assertions returned exit 0 for the independent comparisons above. A process-local disabled duplicate-ID diagnostic makes the corrected W36 control test fail for the intended missing diagnostic; the control harness confirms that expected failure. Six injected empty/null omission declarations are rejected against a valid absent-field ledger control. No tracked mutation was used.

An initial legacy-suite module invocation omitted the required `tools` import root and failed with four import errors (exit 1). The explicit `PYTHONPATH` invocation above resolved that harness error without a source change or dependency installation. A preliminary nonexistent manifest-script help probe failed; the actual `build_manifest` implementation was then located, read and used read-only. These unsuccessful probes are not counted as passed verification.

## Limits

CLEAN means no confirmed actionable technical defect within this exact scope, not absolute correctness. Japanese run/substring and example-pair checks remain mechanical aids, not occurrence-sensitive fidelity or semantic proof. The accepted learner review's selective dictionary coverage, transport failure, inherited source/quiz qualifications and W32 UNVERIFIED items are not upgraded.

This review did not rerun the full 579-test suite; the 139 selected tests above are the tests freshly executed here. Earlier 579-test runs and adoption commands remain attributed to their original snapshots, including the controller's explicitly precommit working-tree checks. The local budget is not a hosted-archive/download observation. No reader rendering, media inspection, native-app/device testing, release, ordinary RU activation, corpus-wide audit or W37 work is claimed.

Clearance covers the stated completed snapshot and the verified technical preservation of its prior learner acceptance. This report is not acceptance of a future integration/publication head or permission to publish; exact final-delta clearance remains separate.
