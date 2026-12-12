# W39 T03 delta technical clearance 003

**Overall: CLEAN — T03 resolved.** T01 and T02 stay resolved. The T02 history residual is now an explicit controller decision. Nothing outside the declared four-file docs delta changed.

Reviewer: the same technical reviewer as review 001 and recheck 002 (project session `8fb7ad8b-c556-4f78-ab0f-22247ec5f275`), read-only, no delegation. Auto mode; the underlying model is **unverified**.

## Snapshot

- Candidate `21a6d83f2f3e2646cb24fd029774a3128e9503ae`, tree `5575c88fd6bdd25e4c529c7a8c309783053ef9bf`, signed `G` with key `9D94B9D311BD26A7`. Its single parent is `235e00eb`, the head of recheck 002. Remote `main` is `f0b0ac6c`; the branch is not on the remote.
- To run code at the candidate, I used a temporary `git clone --shared`, then deleted it. The review worktree stayed clean. No repository or remote writes.

## Scope actually checked

I read the full delta `235e00eb..21a6d83f`. It changes four files, all under `docs/translation-batches/`; their raw SHA-256 and sizes equal the controller's list, all are LF with no BOM:

- `w39-review-provenance-003.json`: 5077 B, `8c30b96c…514f`
- `w39-technical-resolution-001.json`: 5409 B, `514f4e76…62dc`
- `w39-technical-recheck-002.md`: 8650 B, `08eb86e8…8352`
- `w39-final-technical-provenance-002.json`: 1631 B, `5b78fe41…2f81`

I compared both modified records field by field, read the new provenance record in full, and checked every historical claim in the corrected sentences against Git.

## Verdicts

- Correctness: **CLEAN**.
- Coverage of T03 and of the delta: **CLEAN**.
- Technical consistency: **CLEAN**.
- Learner judgments: still the inherited, qualified acceptance at `2b0ed67c`; not re-reviewed.

## Finding status

**T03 — resolved (high confidence).**

Field changes:

- `w39-review-provenance-003.json`: only `historyLimit` (line 88) changed. Key order is unchanged and no other byte differs.
- `w39-technical-resolution-001.json`: `T02.historyLimit` and `next` changed; `T02.residualDecision` and a `T03` entry were added. Nothing else changed, and key order is preserved. This matches the controller's description.

Each claim in the corrected sentences holds against Git:

- `8e191d42` ("Capture W39 learner review round 1") has the single parent `2b0ed67c` ("Address W39 learner disclosure findings F01 and F02").
- `2787c956` and `2b0ed67c` are ancestors of `8e191d42`, so a rewrite from there keeps both author commits and the learner pin.
- `050ab507`, `979dab13`, `75c5fe09`, `66b4b832`, `235e00eb` and `21a6d83f` all descend from `8e191d42`. A rewrite would replace them and invalidate commit IDs cited in the W39 records.
- All eight removed strings were recovered by their declared SHA-256. A bounded `git log -S` over `badac2b6..2b0ed67c` finds none of the eight exact strings. None of the private name cores (the eight entries minus the generic directory word below) is in the intake or `main` trees. So the names first entered the branch at `8e191d42`.
- The only earlier hit belongs to one core token, the generic directory word `snapshot`, which is ordinary repository vocabulary rather than a private name.

The new T03 entry's `confirmedBy` statement is accurate.

`T02.residualDecision` faithfully reflects my earlier assessment: low severity, and acceptance is the controller's decision rather than a technical blocker.

**T01, T02 — still resolved.** The delta does not touch the checker, the tests, the coverage capture or any learner or accounting file.

## Capture accuracy

- `w39-technical-recheck-002.md` is byte-identical to the report I delivered (8650 B, `08eb86e89d8a8eada96d7e58bde6921364b889fb8a6f8301c8550c08ee628352`).
- `w39-final-technical-provenance-002.json` is correct: reviewed revision and tree `235e00eb`/`49adb35a`, previous revision `979dab13`, identical delivered and published size and hash, encoding, method, and the recheck 002 verdict and finding statuses. It does not overstate T03 as resolved.

## Commands at the candidate (all exit 0)

- `w39-closure-check.py --revision HEAD --ledger` printed `{"revision": "21a6d83f2f3e2646cb24fd029774a3128e9503ae", "errors": []}`.
- `tools\validate.py` printed `0 error(s)`.
- `grammar_vocabulary.py check --require-complete` printed `Vocabulary coverage: 585/585 reviewed prompts; stage=pilot`.
- `git -c core.whitespace=-blank-at-eol diff --check f0b0ac6c HEAD` and a plain `git diff --check 235e00eb HEAD`.
- The full `unittest discover -s tools -p test_*.py` printed `Ran 615 tests in 106.704s` and `OK`.
- The manifest regenerated in memory and the progress CLI output (written to a fresh temp path) both equal the committed bytes.

I also scanned all 46 files changed versus `f0b0ac6c`. None contains a removed private name, absolute path, user directory or credential pattern. The only pattern hit is the public-style local branch name in report 001's own process disclosure, which was already cleared.

## Optional

In `w39-technical-resolution-001.json`, `T03.change` says "No other byte changed in either record". That is exact for provenance 003. For the resolution record it holds only for pre-existing content, because this commit also added `T02.residualDecision` and `T03` and updated `next`. A possible rewording is "no other pre-existing field changed". This does not block.

## Limits

No new semantic, rendered reader or device, media, native-speaker, CI, remote-archive, publication, checkpoint or activation check. The history residual is the controller's accepted decision. If the controller adds only this report and its provenance, that publication head still needs my exact-head confirmation. If `main` moves, the regenerated head needs a same-reviewer delta clearance.
