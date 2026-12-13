# W53 technical recheck 002 — final evidence delta

## Snapshot and verdict

- Candidate: `a7c8d6d1478d033a9398c5be5418a58e1acdbe95`.
- Tree: `09af1bdd9884845ea2792b88648ade7c5b35e44d`.
- Prior reviewed candidate: `cda518df5572e38021e868fa8a1515ead93064de`.
- Published-main reference: `89d2d3992c8d819f88fc499d391eee00b786cff3`.
- Fixed EN source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

**Exact final evidence delta: CLEAN; cleared. W53-T1: resolved, high confidence.** No remaining finding in this assigned delta. No new linguistic acceptance or release authorization.

## Verified scope

Git reports exactly six additions under `docs/translation-batches/`:

1. `w53-adoption-accounting-adjudication-001.json`
2. `w53-adoption-closure-002.json`
3. `w53-technical-evidence-001.json`
4. `w53-technical-provenance-001.json`
5. `w53-technical-resolution-001.json`
6. `w53-technical-review-001.md`

Compared complete recursive Git tree inventories: **all 11,245 prior entries retain their exact mode/type/object identity**. No old file changed or disappeared. Runtime, vocabulary inventory, tracking, manifest, progress, source bindings, historical receipts and checker/tests therefore remain unchanged. Both relevant ancestry checks passed; checkout is clean.

## Evidence derivation and provenance

The committed 10,449-byte technical report is raw-identical to my private report, SHA-256 `1332fe32a3c07841db91134ed72bd387838047085f59de916f8e3afd56bf2e64`.

The original private evidence remains intact at SHA-256 `a5cd9ed51c68366d9a6ec5f86ce6931839d207c4baedf6aa6344d3c3b1d8d845`. Independently reconstructed the public copy by replacing only the literal private **session-root** prefix with `[local temporary path]`, once in each command at indexes **10, 14, 18, 19, 20, 21, 22, 23, 25**.

The reconstructed JSON values **and exact serialized bytes** equal the committed public evidence: 146,690 bytes, SHA-256 `cf0dae0c2d148b5cca862483384f3bac134b1e4ef08ac8f6fb57e237dda3cef9`. Every other value, including canonical hashes, outputs, findings and limitations, is unchanged. This is a disclosed controller-derived copy, not a claim of raw equality to the original.

Verified the provenance artifact's original/public byte counts and hashes and its exact nine-field list. Rechecked all **54** referenced returns against both original evidence and canonical execution records, including owner, record/content hashes, exit codes and truncation flags. Also verified the full original report in actual stdout event `81f24267-3489-4eb6-9d4c-4b01309a2080`: matching canonical hashes and exit 0. Native execution owner and retained agent identity remain distinct.

Inspected decoded strings across all six additions, rather than scanning raw JSON escapes. **Zero introduced absolute filesystem paths** were found. Relative Windows paths, placeholders and code colon/newline syntax were not misclassified as absolute paths.

## W53-T1 disposition

**Resolved.** The committed accounting adjudication is raw-identical to the privately verified correction, SHA-256 `3361fc8a8217a11f6fe5cd3df5fb1af1faa6c0dd369cc2d9f567f8ed6c40553a`.

It correctly states **14 individual reading strings across 12 owners before and after; delta 0/0**. The old 13 count measured category fields. `kanji/浸.md` contains two readings within one `quizKunyomi` field. Matched all 12 recorded owner values/hashes to my independent 001 evidence; tree identity proves no intervening card or tracking change. The historical wrong receipt remains untouched.

The controller resolution's “partially resolved” and provenance's pending-clearance language describe their pre-recheck state. This report supplies the requested exact committed-delta clearance; those historical statements need not be rewritten.

## Checks and returned reading boundaries

Actual commands, exit **0**:

- `git status --porcelain=v1`; `git rev-parse HEAD HEAD^{tree}`.
- `git merge-base --is-ancestor <prior-candidate> <candidate>` and the same check for the published-main reference.
- `git diff --name-status --no-renames <prior-candidate> <candidate>`.
- `git ls-tree -r -z <revision>` for both candidates; complete inventories parsed.
- `python -X utf8 -B docs\translation-batches\w53-closure-check.py --revision a7c8d6d1478d033a9398c5be5418a58e1acdbe95 --ledger`: no errors, **verifiedLedger=true**.
- `git diff --check <prior-candidate> <candidate>`; final clean-status check.

In-memory checks of exact derivation, all 55 canonical completion records, all six artifact identities, path hygiene and accounting passed. Recomputed the historical closure for `cda518df`; its complete result equals added `w53-adoption-closure-002.json`. It is correctly labelled historical, not represented as the final candidate's output.

Directly read the complete new resolution and provenance lines 1–180 and 575–597. Parsed all provenance records and all public evidence values mechanically, including the intervening repetitive record list. Carried forward the already-read report and adjudication only after exact byte comparison. No truncated return was counted as a complete fresh read. Early reviewer probes targeted the wrong prefix boundary (`files` rather than session root); the final exact-root reconstruction passed. These were probe corrections, not candidate defects.

## Limits and handoff

No learner semantic rereview or rerun of the 821-test suite: the delta changes no prior entry. Original review limitations remain, including no actual-reader, rendering, Android, device, media, activation, native-speaker, learning-effectiveness or model-family claim. No repository edit, inventory mutation, commit, push, post, nested agent or other-worktree access.

Optional changes: none. Retained for clarification. Subsequent raw-identical preservation of these returned artifacts is evidence preservation, not another learner/content change.
