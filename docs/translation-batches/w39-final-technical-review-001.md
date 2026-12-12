# W39 completed-head technical review 001 (revision 2)

**Overall: NEEDS FIX — two low/medium technical findings (T01 gate binding, T02 public-record locators).** The candidate's learner bytes, bindings and accounting are correct; neither finding is a semantic rejection or shows unreviewed learner material.

Reviewer: Copilot app project session `8fb7ad8b-c556-4f78-ab0f-22247ec5f275`, read-only, no delegation. Auto mode: the underlying model is **unverified** and may differ between passes of this session. This revision supersedes an earlier draft of the same session (session files only, never committed or published).

## Snapshot

- Candidate `979dab13303a2dffc2f42072e070d0ab2f8ca086`, tree `c58445f017579521c3e949fd3a21921fe01f2bdf`; no uncommitted changes (`git status` empty).
- Publication base `f0b0ac6c2ce383a15ce4b10a4890f20074c094c6`; intake `badac2b66e87a56af0e934e75b61eedb5a7c759c`; qualified learner head `2b0ed67ce312eb3b43b53f7cdda2e2f782f31b18`; fixed EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

**Process disclosure:** an earlier pass of this review session used the app's branch-rename tool, renaming this isolated worktree's *local* branch ref `romanko-microsoft-vigilant-garbanzo` to `romanko-microsoft-w39-technical-review` (reflog 2026-12-12 15:51 +0100). It is not on the remote; no commit, tracked file or other worktree changed. That rename breached the read-only boundary; I did not reverse it because raw branch renames are app-managed and a second rename would be another ref write. No other Git state was written; all mutation probes below ran in memory.

## Scope actually checked

Fresh in this pass: complete read of `w39-closure-check.py` lines 60-366 (exceptions, cue/span/ledger logic, `snapshot`); acceptance record and cue registry structure; the 39-file diff; all seven learner paths; tracking, vocabulary inventory, manifest and progress; signatures, ancestry, merge sides; [issue #221](https://github.com/stop-cran/learning-japanese-ru/issues/221) body (read-only `gh`); privacy scan of all 39 changed files; hashes in `w39-review-provenance-001/002.json` and path/hash pairs in the vocabulary, accounting, final-checks, chronology and rebaseline receipts. Not re-read in this pass: learner reports' prose, resolution/corrections receipts beyond their bindings, and the remaining W39 docs; earlier-pass session evidence (proposal-row reconstruction, local export/budget) is cited below as such.

Learner paths: new `grammar/time-linking.json`, `grammar/n5-actions-time.json`, `articles/japanese-actions-states-and-time.md`; owners `grammar/n5-verb-foundations.json`, `grammar/result-topic-connectives.json`, `articles/japanese-verb-foundations.md`, `articles/sentence-composition-and-text-grammar.md`.

## Verdicts

- Correctness of candidate bytes/bindings/accounting: **CLEAN**.
- Coverage of declared technical scope and dependencies: **CLEAN**.
- Technical consistency (gate enforcement, public-record privacy): **NEEDS FIX** — T01, T02.
- Learner Japanese/Russian: inherited qualified acceptance at `2b0ed67c`, not re-reviewed.

## Findings

**T01 — medium; gate enforcement; unresolved; high confidence.** `docs/translation-batches/w39-closure-check.py:278` checks only that tracking `reviewEvidence` contains the string `w39-grammar-reviewed-source.json`; the record is never read. `:311-312` checks the cue registry only for truthy `reviewer`/`reviewEvidence`; its `reviewedRevision`, `derivedFrom.rawSha256` and evidence paths are unchecked (`:172-187` binds `cueSha256` only to *current* cue bytes). Real `snapshot(979dab13, ledger=True)` with in-memory Git overlays: control → `verifiedLedger: true`, 0 errors; acceptance record absent from tree → **true, 0 errors**; cue registry with `reviewedRevision` zeroed, wrong `derivedFrom.rawSha256`, nonexistent evidence → **true, 0 errors**. The same string-only pattern exists in the accepted W37 checker (`w37-closure-check.py:160`), so this is inherited, but the W39 task asked whether ledger mode binds these artifacts: it binds the span registry exactly, the cue registry to current bytes only, and the acceptance record by name only.
Candidate impact: none observed. Independently: all seven HEAD blobs equal `2b0ed67c` and appear among the acceptance record's hashes; acceptance `reviewedRevision`/`reviewedTree` = `2b0ed67c`/`21695113…`; the cue registry's sets equal the delivered `w39-learner-recheck-002-cue-registry.json` (raw `7b4bda97…`, matching `derivedFrom`), and every `cueSha256` matches the cue bytes at `2b0ed67c` (time-linking 26 partitions/20 singletons; N5 9/6); evidence paths exist.
Fix (W39 checker and tests only; historical checkers untouched): in ledger mode load the acceptance record and require its reviewed revision/tree, fixed source and per-path raw hashes to equal the current seven learner blobs; require cue `reviewedRevision` = that revision, `derivedFrom.rawSha256` = the referenced blob, sets equal to it, and evidence paths present. Add negative tests for the three probes above. Alternatively the controller may adjudicate it as an inherited, documented limit, but then no record should describe the ledger as binding these artifacts.

**T02 — low; public-record privacy; unresolved; high confidence.** `docs/translation-batches/w39-learner-review-001-coverage.json:12,16` publish two bare reviewer note filenames, and nine locators (`:31` and following capture entries; `:290-291` preflight) keep reviewer session subdirectory/file names after the `<reviewer-session-files>/` prefix redaction; `:99` also names a private manifest file. The scan of all 39 changed files found no absolute local path, user directory, session-state path or credential pattern, and no other file with such locators. These names are non-identifying but fall under the assigned criterion "no … private session-file names". Precedent: `w37-learner-recheck-002-coverage.json:167` on main publishes a `<session-files>\…verify.py` name, so a disposition is reasonable.
Fix: either replace the names with role labels in a documented redaction successor (keep both hash domains, as `w39-review-provenance-001.json` already does for the path prefixes, and update dependent hashes), or record an explicit controller disposition that redacted-prefix artifact names are public-safe, citing the W37 precedent.

## Positive technical evidence

- **Inheritance:** the seven HEAD blobs equal `2b0ed67c` (sizes 25427/13788/40058/68472/111826/178323/158541 bytes for the order listed in the record) and its recorded hashes. HEAD vs base, the diff outside `docs/` is only those seven paths, `manifest.json` and `tools/test_w39_closure.py`.
- **Exceptions narrow:** `SPAN_EXCEPTIONS` (`:73-79`) is a `Counter` match on (ID, op, start, end, text) for exactly `n5-time-running-habit` 毎朝 [1,3) and `n5-time-teaching-habit` 毎週 [1,3); `CUE_RUN_REMOVALS` (`:81-84`) covers only the four F02 IDs. In-memory probes were all rejected: restoring たことがある in `n5-time-experience-kyoto`'s cue; deleting it from `n5-time-episode-sushi`'s explanation; adding a third span removal (`unregistered span change`); dropping one registered removal (`not exactly recorded`). `git diff f0b0ac6c 979dab13` for `w33-*`, `w35-*`, `w37-*` batch files is empty.
- **Merge/rebaseline:** ten commits `6980e2f9`…`979dab13`, all `G` with key `9D94B9D311BD26A7`. Merge `050ab507` has parents `8e191d42`, `f0b0ac6c`. Intake → base → HEAD ancestry holds; `2b0ed67c` is an ancestor of HEAD; `git diff badac2b6 f0b0ac6c` touches none of the seven paths. The checker enforces the moved `publicationBaselineCommit` (`:291-302`).
- **Accounting:** tracking envelope unchanged; 7354 prior rows a prefix of 7357; only the four owners changed, each preserving and extending `adaptations` and `reviewEvidence`; three new rows appended. Optional-link omissions 814/516 → 821/517. Vocabulary envelope unchanged; all 523 prior records unchanged in relative order; 62 new `reviewed` rows, no word links. Manifest regenerated in memory equals committed bytes (`contentVersion 664516e86a5410be`). Progress CLI regenerated to a fresh temp path equals committed bytes (raw SHA-256 `2e792bc0…8ccb8b8f`); statuses reviewed-current 6683, source-changed 674, pending 3692, draft-reviewed-runtime-blocked 2; adoptedEntries 7357; checkpointAuthority null; checkpointReady false. Earlier-pass session evidence: 17 grammar sets/585 exercises/12 articles; 62 new rows equal proposal-002-derived records (189 spans); exact-head local `git archive --prefix=repository/` and post-manifest budget passed.
- **Receipts:** all 11 artifact hashes in the two review-provenance records match their Git blobs; six further path/hash pairs across the other receipts match, none mismatched. The final-checks stdout redaction note correctly separates the redacted public string from `rawStdoutSha256` (not reconstructible by design).
- **Disjointness:** W38 merge-side files equal the base; [#221](https://github.com/stop-cran/learning-japanese-ru/issues/221) (W40, open) names none of the seven W39 paths and no `grammar/` or `articles/` path. This checks declared scope, not a completed W40 head.

## Commands run in this pass (all exit 0)

`w39-closure-check.py --revision HEAD --ledger` → `errors: []`; `tools\validate.py` → `0 error(s)`; `grammar_vocabulary.py check --require-complete` → `585/585 reviewed prompts; stage=pilot`; `git -c core.whitespace=-blank-at-eol diff --check f0b0ac6c HEAD`; `unittest discover -s tools -p test_*.py` → `Ran 613 tests in 134.467s`, `OK`. Green gates do not override T01's probes.

## Optional

none.

## Limits

No rendered reader/device, media, native-speaker, efficacy, remote archive, CI, publication, checkpoint or activation check. Execution chronology and native process records remain attestations. English-source concerns, if any, are kept private. Same-reviewer clearance of any correction or regenerated head is pending.
