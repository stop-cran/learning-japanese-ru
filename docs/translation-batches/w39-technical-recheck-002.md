# W39 final-delta technical recheck 002

**Overall: NEEDS FIX — one new low record-accuracy finding (T03).** T01 is resolved. T02 is resolved in the candidate tree; its branch-history residual is a recorded limit for the controller to accept. Learner bytes, accounting and gates are unchanged and green.

Reviewer: the same technical reviewer as review 001 (project session `8fb7ad8b-c556-4f78-ab0f-22247ec5f275`), read-only, no delegation. Auto mode; the underlying model is **unverified**.

## Snapshot

- Candidate `235e00eb6e99a112af314dfb9eb517102e211d11`, tree `49adb35a0711c917300d855cd2d244fd380e1675`, after review-001 revision `979dab13`. Commits `75c5fe09`, `66b4b832` and `235e00eb` are signed `G` with key `9D94B9D311BD26A7`. Remote `main` is still `f0b0ac6c`; the branch is not on the remote.
- To run code at the candidate without touching the review worktree, I used a temporary `git clone --shared` checked out at `235e00eb`, then deleted it. The review worktree stayed clean at `979dab13`. Mutation probes ran in memory only. No repository or remote writes.

## Scope actually checked

The full delta `979dab13..235e00eb`: eight files, with raw SHA-256 and sizes equal to the controller's list. I read:

- the full diff of `w39-closure-check.py`;
- the new tests in `tools/test_w39_closure.py` (lines 286-446; the acceptance fixture starts at line 278, so its first eight lines were not read);
- `w39-review-provenance-003.json`, `w39-technical-resolution-001.json`, `w39-final-technical-provenance-001.json` and `w39-controller-final-checks-002.json` in full;
- the coverage-capture redaction hunks.

Nothing outside `docs/translation-batches/w39-*` and the W39 test changed. Historical W33/W35/W37/W38 batch files are unchanged versus `f0b0ac6c`. No learner, tracking, progress, manifest or vocabulary-inventory byte changed.

## Verdicts

- Correctness of the corrected checker and redaction: **CLEAN**.
- Coverage of T01/T02 and the delta: **CLEAN**.
- Technical consistency of the new public records: **NEEDS FIX** (T03).
- Learner judgments: still the inherited, qualified acceptance at `2b0ed67c`; not re-reviewed.

## Finding status

**T01 — resolved (high confidence).** `acceptance_errors()` runs in ledger mode (`w39-closure-check.py` lines 286-353; called at line 421, after `ledger_errors`). It reads the committed acceptance record and checks it against actual objects:

- the fixed status, source, intake and cue path;
- that the evidence, resolution and proposal paths are present, and the proposal's bytes and hash;
- that the reviewed revision and tree are pinned to `2b0ed67c`/`21695113`, resolve, and form an ancestor of the candidate;
- that the records cover exactly the seven paths, with source, Russian raw, Git and LF hashes, the base reviewed hash and the omissions matching;
- that each candidate learner blob equals its blob at the reviewed revision.

The cue review must name the same revision and have committed evidence. Its `derivedFrom` must be in that evidence, its blob must equal the pinned `7b4bda97…`, and its sets must equal the registry. Failures fail closed.

I probed the real `snapshot(235e00eb, ledger=True)` with in-memory overlays of real Git responses:

| Overlay | verifiedLedger | Rejected by |
|---|---|---|
| none (control) | true, 0 errors | — |
| acceptance record absent | false | committed acceptance record required |
| stale or nonexistent cue provenance | false | cue revision / evidence checks |
| coherent acceptance naming `66b4b832` | false | pin to the rechecked head |
| unreviewed time-linking explanation, tracking and acceptance hashes recomputed | false | the **only** error: learner bytes differ from the reviewed revision |
| N5 cue rewrite, cue registry, delivered registry, tracking and acceptance all recomputed | false | reviewed bytes and pinned registry hash |
| changed acceptance omissions | false | omissions check |

Both coherent rewrites fail only on the new checks, so the fix is load-bearing. The 15 W39 tests pass: 25 unit mutations plus a snapshot-level test with bound, absent, changed-hash and two coherent cases. I did not repeat the controller's RED/GREEN run.

**T02 — resolved in the candidate tree; history residual recorded (high confidence).** I replayed the redaction from `8e191d42` in both passes. Each of the eight removed strings was located by its declared SHA-256 and its occurrence count matched (1, 1, 7, 2; then 1, 1, 1, 7). Pass 1 reproduces `75c5fe09` exactly, and pass 2 reproduces the successor exactly (`d63c2bfd…`, 99845 B, LF, valid JSON). The first-public, intermediate and successor hash domains equal their Git blobs, and provenance 001 is byte-unchanged.

A scan of all 44 files changed versus `f0b0ac6c` found none of the removed names and no absolute path, user directory or credential pattern. The only matches were in records that already pass: the generic `<reviewer-session-files>/` role prefix in provenance 001 and report 001, and report 001's branch names and its phrase "session-state path".

Residual: the private names first appear in `8e191d42` and remain in it, its descendants through `979dab13`, and `75c5fe09`. They would become public if these commits are published by merge. Provenance 003 records this; the names are non-identifying (severity low). Accepting the residual is the controller's or owner's decision, not a technical blocker.

**T03 — new; low; record accuracy; unresolved; high confidence.** `docs/translation-batches/w39-review-provenance-003.json:88` says rewriting "would replace the signed reviewed author commits 2787c956 and 2b0ed67c". That is not so. A bounded `git log -S` for the four distinctive removed names finds none in `badac2b6..2b0ed67c`. All four first appear in `8e191d42`, whose parent is `2b0ed67c`, and the coverage file itself was first committed there. A rewrite from `8e191d42` would keep both author commits and the learner pin.

Its real cost is replacing `8e191d42` and every descendant: the `f0b0ac6c` merge `050ab507`, the technically reviewed head `979dab13`, and later commits. That would invalidate commit IDs cited in public W39 records, such as provenance 003's `committedIn` and report 001's snapshot. `w39-technical-resolution-001.json:23` ("so the signed reviewed lineage is kept") is ambiguous in the same direction.

Fix: before publication, correct both sentences (the files are new and unpublished) to state the actual rewrite boundary and its cost. Alternatively, if the controller prefers to remove the residual, rewrite from `8e191d42`, which keeps the learner pin intact; that would need re-clearance of the regenerated head.

## Other checks

- `w39-final-technical-review-001.md` at the candidate is byte-identical to the delivered revision 2 (9970 B, `d1d0c4a3…`). The superseded draft captured at `75c5fe09` equals the delivered draft (10716 B, `9a5c185d…`), and `w39-final-technical-provenance-001.json` records both correctly. Its chronology lines about my earlier pass come from before my current context and are not independently verifiable by me; they are consistent with the committed objects.
- `w39-controller-final-checks-002.json`: 15 of the 16 stdout/stderr hashes match their recorded strings. Progress stdout differs only by its declared redaction. Its checked head `66b4b832` differs from the candidate by this receipt alone. Its 43 changed files plus this receipt equal my 44.

## Commands at the candidate (all exit 0)

- `w39-closure-check.py --revision HEAD --ledger` → `{"revision": "235e00eb6e99a112af314dfb9eb517102e211d11", "errors": []}`
- `tools\validate.py` → `0 error(s)`
- `grammar_vocabulary.py check --require-complete` → `Vocabulary coverage: 585/585 reviewed prompts; stage=pilot`
- `git -c core.whitespace=-blank-at-eol diff --check f0b0ac6c HEAD`, and a plain `diff --check 979dab13 HEAD`
- `unittest tools.test_w39_closure` → `Ran 15 tests`, `OK`
- full `unittest discover -s tools -p test_*.py` → `Ran 615 tests in 94.696s`, `OK`
- manifest regenerated in memory equals the committed bytes; progress CLI to a fresh temp path equals the committed bytes
- `check_content_budget.py` → `{'files': 7366, 'entries': 7375, 'retainedBytes': 25001916, 'inflatedBytes': 25020080, 'localZipBytes': 11302069, 'listeningTaskMediaBytes': 0}`

## Optional

none.

## Limits

No new semantic, rendered reader/device, media, native-speaker, CI, remote-archive, publication, checkpoint or activation check. Whether the history residual is acceptable is a decision for the controller or owner. If `main` moves or T03 is fixed, the regenerated head needs a same-reviewer delta clearance.
