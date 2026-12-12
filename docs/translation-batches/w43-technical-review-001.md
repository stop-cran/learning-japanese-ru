# W43 technical review 001 (read-only)

Snapshot: candidate `65b01c747fbcc11494b7bc12792102c19d408c69`, tree `9e9077e69ef4480980735a8a9fcf085c1b9c28b9`; isolated checkout clean, no uncommitted change included. Base/main `0c9efd28ecf60d8d57073b4d973fa5d33bf8357a` (remote `main` re-read via `git ls-remote`: unchanged). Accepted snapshot `a5c6d8e56923da4c9a553a0d0cc311f9f2f2f02b`, tree `ee27f08add95bcdbe9c36ee8037727c8f840ef10` (ancestor). EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`, not re-pinned.

Scope: technical/mechanical only. Learner bytes checked by raw equality with the accepted snapshot. Reviewed: checker and 16 tests, scope/span/amendment/mutation/correction records, provenance/adoption wiring, inventory, tracking, manifest, progress, counts, omissions and publication evidence. The accepted Japanese/Russian editorial review was not repeated.

Verdicts: technical correctness CLEAN; scope/contract coverage CLEAN; Russian comprehensibility not re-reviewed (carried forward by raw equality; accepted CLEAN at `a5c6d8e`). Technical readiness: READY for the coordinator's publication decision. This review does not authorize publication, activation, media or device claims.

Findings: none. No confirmed fixable defect in the assigned scope.

## Verified, with actual exits

1. Closure `--revision 65b01c7… --ledger`: exit 0, `errors: []`, `verifiedLedger: true`. The same on `06f4434a`: exit 0, output byte-equal to committed `w43-closure-final.json` (4905 B, `d9dee76a…edae`); the `65b` output differs only in `revision`. Non-ledger on `a5c6d8e`: exit 0.
2. `python -m unittest tools.test_w43_closure -v`: 16 tests OK (4 cue, 4 projection, 3 navigation, 5 adoption).
3. All four runtime blobs are identical at `a5c6d8e`, `06f4434` and `65b01c7`. Base→HEAD runtime diff is exactly those 4 paths. The owner change only wraps the line-108 phrase, with no anchor. `content-language.json` is unchanged.
4. In-memory production regeneration (no writes):
   - `build_manifest.build_manifest` is byte-equal to `manifest.json` (665188 B, `0d60fedb…ef49a`; contentVersion `3e849d7761b591bf`; baseLanguage ru).
   - `translation_progress.current_report` with the recorded arguments is byte-equal to progress (11194730 B, `3ead811c…f2e`).
   - Versus base, only the 4 W43 entries change: pending 3641→3638, reviewed-current 6786→6789, adopted 7408→7411; source-changed 622 and blocked 2 unchanged; checkpointReady false.
   - Manifest: +3 files and the owner hash; nothing else.
5. Actual `apply` reproduced in an isolated export under session files: base inventory + HEAD `grammar/`/`words/` + pinned proposal.
   - `grammar_vocabulary.py apply --proposal … --require-complete` exit 0; `check --require-complete` exit 0 (`709/709 reviewed prompts; stage=pilot`).
   - Result byte-equal to the HEAD inventory (`a7ba7880…e8ac`). All 21 grammar files stay byte-equal after apply's rewrite. The worktree `check --require-complete` also exits 0.
   - A first attempt was invalid: Windows `tar` mangled UTF-8 `words/` names, so exit 1 came from pre-existing word links. Rerun with Python `tarfile`.
   - Inventory: envelope unchanged (stage pilot, baselineRevision unchanged, no init); 649 old records unchanged; 60 new reviewed records with 60 distinct notes and one reviewer attribution; 492 exclusions (function 207, punctuation 176, grammar-target 109).
6. Tracking: envelope equal. The 7408 old rows are prefix-identical except the owner. ARTICLE, PRODUCTIVE, DESCRIPTIVE are appended in that order.
   - Owner: adaptations 4→6 and reviewEvidence 15→21 (prefixes kept), hashes updated, only the `ease-methods-and-descriptive-forms.md` omission removed.
   - New-row and owner adaptations equal the receipt's. The evidence list shape matches W41's rows.
   - Optional omissions 862/538→867/539; quiz-exclusion omissions 98/52 unchanged. Runtime surface: 21 sets, 709 exercises, 14 articles.
7. Counts from EN and HEAD objects:
   - 60 exercises; hints 61+265=326 → 61+256=317: exactly 9 removals in 7 contexts, 0 additions. Each removal is an exact EN span object at matching prompt offsets, with finding and reason.
   - Amendment `changes` equals `w43-span-changes.json`; all 7 listed retained controls are present.
   - Accepted 118+196=314; options 68+60=128; 0 extra-correct; 0 word links; `foundationRequirements` null on both sides.
   - Next: 9 kept (8 internal + `n5-adjective-foundations-forms`). Omitted exactly `n5-comparisons-change-excess-formation` (owner `…-ease-suffixes`) and `transitivity-results-quality` (owner `…-adverb-forms`).
   - The cue-review sets equal the pinned registry (`bcf88fb1…`). Partitions 30/13; singletons 30/12, plus one 18-member cue.
8. Article: 362 = 362 visible Japanese runs. Links 28 (17 external, 11 local) → 20 (the 17 external in identical order, plus 3 local without anchors); 8 omitted occurrences into 6 files. The EN-main evidence URL is EN line 352 / RU line 354; the scope's `line: 352` refers to EN, so this is consistent. No link-like text escapes the link regex.
9. Provenance:
   - `REVIEW_PIN` equals the assigned proposal/registry SHA256s.
   - provenance-001 (4 artifacts; 4 runtime files at `f103cd34`) and provenance-002 (4 artifacts; 4 runtime files at `a5c6d8e`) hashes match the committed blobs.
   - `f103`→`a5c6d8e`: only the descriptive set changed; 53 exercise objects unchanged; the 7 changed ones differ in `vocabulary` only. The 7 recorded line ranges match.
   - The historical mutation record binds checker@`0d06d9a3c`, span registry@`0d06d9a3c` and uncorrected `f103` descriptive bytes.
10. Adoption: all 18 `inputBindings` are raw-equal at `06f` and HEAD. `693f..06f` changed exactly the 14 declared paths plus the verification record. `06f` and `65b` are signed `G 9D94B9D311BD26A7`. `06f..65b` adds only the two evidence records (docs, export-ignored).
11. On `65b`: `check_content_budget.py` exit 0 (7420 files / 7429 entries / 25870416 retained / 25888580 inflated / 11496780 zip / 0 task media; identical to the record); `validate.py` exit 0 (`0 error(s)`). Worktree clean afterwards.
12. The W41 list equals the actual W41 merge runtime paths (7). The W42 list (100) has no grammar paths, none of W43's omitted targets, and no overlap with W43.
13. Path scan, merges included:
    - base..`06f`: 10 commits / 46 blobs / 31674558 B (matches the commit proof).
    - base..`65b`: 11 commits / 48 blobs / 31680795 B.
    - 0 hits for drive-letter, home, application-data and OS-user patterns.
14. Fresh mutation harness (current checker, real HEAD data):
    - Restoring each removed hint: 0/9 undetected.
    - Deleting each retained hint: 0/317 undetected.
    - All rejected: an extra unregistered removal, a word link, a cue byte, a kept or an omitted next, option order, an added accepted string, added requires, article URL/anchor/omitted-target presence, an extra owner edit, an unrelated tracking row, the tracking envelope, the owner receipt dropped, and new-row coverage.
15. #195 comment 7570718913 (read-only `gh api`) is a W27-scoped ruling with a general clause for later units: removal of answer-bearing spans under recording, checker-exactness/mutation and independent final-byte conditions. W43's records meet those conditions; nothing else is suppressed.

## Optional (not defects)

- O-A (low; hardening; confidence high) `w43-closure-check.py:270`. The new-row tracking check only requires the receipt path in `reviewEvidence`; it does not bind new-row `adaptations`/`reviewEvidence` to the receipt. Fresh mutations that empty a new row's adaptations, or reduce its evidence to the receipt alone, pass `ledger_errors`. The current bytes are consistent (item 6). Minimal fix if wanted: assert that each row's adaptations tail equals the receipt's `records[path].adaptations`.
- O-B (info) `:225`. The checker allowlists the manifest/progress/inventory paths but does not bind their content, and no existing test guards committed freshness. Correctness rests on the recorded production commands, which this review reproduced byte-for-byte. Same design as W33 onward.
- O-C (info) `:79`/`:166`. Projection/article heuristics ignore gloss-only and Japanese-punctuation-only edits (fresh mutations pass `check_set`/`article_errors`). In `--ledger` mode, the raw pin (`:309`) and the inventory's `vocabularySha256` reject them. Non-ledger runs are not byte guards.
- O-D (info) `:83`/`:204`. Helpers and the `vocabulary_problems` root load from the working tree, not from `--revision`. No effect here: the helpers are unchanged since base and there are 0 word links. Keep running from a clean checkout at the target revision.

## Limits

- The accepted learner content was not re-reviewed; the Japanese/Russian verdicts remain the independent reviewer's.
- The full 659-test suite was not re-run: its bound evidence exists and nothing found here required it. Focused tests, validator, budget, regenerations and apply were run.
- The historical 23-mutation script was not re-run: it is not committed and is bound by hash. It was replaced by the broader fresh harness above.
- No reader/device/Android run, no media, and no EN-private observations.
- No `git fetch`. Network use was limited to `ls-remote` and one read-only `gh api` read.
- The apply reproduction ran only in the isolated export; the repository inventory was never written.

## Declined

- The app's branch-rename request: the assignment forbids branch changes.
- An editorial re-review and a full-suite rerun: out of scope / not required.
- Commits, pushes, posts and extra reviewers or sessions: not authorized.
