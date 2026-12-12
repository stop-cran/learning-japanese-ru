# W35 completed-head technical review 001

**Disposition: technically accepted within the assigned fixed-source scope; no confirmed technical defect found.** This is independent technical acceptance, not a new Japanese/source-naturalness verdict or publication authorization. L1 below remains UNVERIFIED.

## Snapshot and scope

- Target: `6b132f65dd55e6760e42eb2783849d73f941bcfb`
- Tree: `0a7aa5c3a30b180f8a33a9e897aca397d4394de3`
- Published RU base: `6c2e392cb2ab4bd6dc97b6897920f731948c9eb9`
- Fixed EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`
- Reviewer: native session `dbbd6787-db2b-4042-a4e2-25f0d95b27bd`; Auto selection, underlying model family not established. Completed 2026-12-12 UTC.
- No uncommitted changes included. Confirmed a clean isolated worktree, then fast-forwarded only its own branch to the target with `git -c core.hooksPath=NUL merge --ff-only --no-edit <target>` (exit 0). No authoring, repository-file edits, commits, remote writes, delegation or archive actions.

Whole 26-file delta covered: new `articles/result-and-topic-connectives.md` (246 lines) and `grammar/result-topic-connectives.json`; three `next` insertions in `grammar/connected-text-grammar-intermediate.json`; two wraps in `articles/sentence-composition-and-text-grammar.md`; inventory/tracking/progress/manifest; all 17 `docs/translation-batches/w35-*` files; `tools/test_w35_closure.py`.

Read repository/scoped instructions; entire W35 checker/tests and reused W33 checker; vocabulary/manifest/budget implementations and relevant progress code. Bounded lossless reads covered every learner field: 43 prompts/cues, accepted forms, 102 ordinary options, 11 extra-correct branches, evidence/explanations, 301 hints, set/group/facet/navigation metadata. Read article, owner diffs, intake and every receipt narrative. Duplicated author payloads were mechanically matched to their historical head; exact repeated narratives read once. Read all 43 proposal notes and the remainder register; reconstructed every segmentation. Unchanged inventory/tracking/progress bodies were compared, not semantically re-audited.

## Independent technical evidence

All 26 changed worktree files matched target Git bytes; all four learner blobs matched accepted learner head `16dd34dc87ce022cc4931f5327b54cf113924685` / tree `f6d6ad47298aeb825219ded59dd5e7085bbf5797`. Reversing precisely F1/F2 reconstructs original grammar bytes; the original author record is unchanged. Per-file hashes/bytes are in `w35-independent-evidence.json`.

Verified immutable local source bindings; 43 N3 exercises, 301 hints, 11 extra-correct branches, zero word links/span exceptions; 13 constructions, six relationships/groups, no prerequisites. Source-adjusted non-learner projections match. Cue partitions remain 9/6/9/9/5/5, four templates, empty singleton registry, candidate order/readings/spelling guidance preserved. These guards detect structural drift, not semantic disclosure.

Exactly three absent external `next` entries omitted, eight internal retained; five article-link occurrences into four absent destinations omitted/registered, two relative links and 14 source URLs retained. Checked source links/intake graph and all 46 hard-break positions. Reversing the three old-set insertions and two old-article wraps reconstructs baseline bytes. No additional owner/card/curriculum/W36 restoration.

Read and independently reconstructed the private proposal from local Git blob `379180234d42b2a30a1abb0d89101bbc95c540a6`: 100148 bytes, raw SHA256 `737fa623450922ce6558c0f8cefda189c88f60b9c2665b9ed664d60a66ca9057`. Its actual reviewer identity, 43 distinct context notes, all prompt segments, context hashes, annotations and exclusions match the adopted records. All 449 earlier record objects, their relative order and inventory envelope remain unchanged; 492/492 records are reviewed, still stage `pilot`. All grammar bytes are unchanged from pre-application head `e437ccad45ae25a68bc37da83481546fae8e5cfe`. No `init` or repository `apply` was run by this reviewer.

`w35-vocabulary-application-002.json` records actual controller CLI adoption with `apply --proposal --require-complete` and a separate `check --require-complete`; this is distinct from the learner reviewer's disposable function calls. I verified the resulting current bytes and ran the real check independently, not the historical controller process. The original proposal is local/private, not asserted publicly downloadable.

Tracking: exactly two appended/two updated records, 7348 to 7350; reviewed-current 6572 to 6574; pending 3701 to 3699; source-changed 776 and draft-reviewed-runtime-blocked 2 unchanged. Root/history/guidance preserved; old article omissions 14 to 13. Raw/normalized hashes remain separate, including the CRLF-bearing EN owner article. Fresh progress and regenerated manifest equal committed bytes; manifest has 7350 entries, version `46ca8bb086b17842`, with no checkpoint authority/readiness.

## Commands and observed results

`H` denotes the target SHA and `F` this report's directory. Commands ran in the target worktree via `F\w35_capture.py`; `*.command.json` retains expanded argv, UTC times, exits and subprocess-stream hashes, not tool-wrapper hashes.

| Command | Exit and result |
|---|---|
| `python -X utf8 -B -m unittest discover -s tools -p test_*.py` | 0; `Ran 571 tests in 97.030s`, `OK` |
| `python -X utf8 -B tools\validate.py` | 0; `0 error(s)` |
| `python -X utf8 -B tools\grammar_vocabulary.py check --require-complete` | 0; `Vocabulary coverage: 492/492 reviewed prompts; stage=pilot` |
| `python -X utf8 -B docs\translation-batches\w35-closure-check.py --revision H --ledger --output F\closure.json` | 0; errors `[]`, `verifiedLedger: true` |
| `python -X utf8 -B tools\translation_progress.py report --before docs\translation-batches\w1-en-6af98cb-inventory.json --after docs\translation-batches\w1-en-d63eadf-inventory.json --ledger docs\translation-tracking.json --russian-root . --output F\progress.json` | 0; fresh output subsequently byte-compared |
| `python -X utf8 -B F\w35_review_evidence.py` (`independent-002`) | 0; 14 byte/accounting checks, including actual `build_manifest(ROOT)` regeneration into session files |
| `python -X utf8 -B tools\check_content_budget.py` | 0, after manifest regeneration/equality |
| `git archive --format=zip --prefix=repository/ --output=F\w35-local-export.zip H` | 0; independently inspected local export |
| `python -X utf8 -B F\w35_controls.py` (`controls-002`) | 0; positive actual candidate and all 27 negative controls |
| `python -X utf8 -B F\w35_supplemental.py` | 0; intake structures/counts/links, hard breaks, privacy-regex controls, final exact head/tree/26 bindings and clean status |

Budget output: `{'files': 7359, 'entries': 7368, 'retainedBytes': 24551497, 'inflatedBytes': 24569661, 'localZipBytes': 11223546, 'listeningTaskMediaBytes': 0}`.

The 27 in-memory controls rejected prompt/key/spelling drift, hint loss, added word links, lost extra-correct branch/English rationale, singleton/reordered cue, changed/lost navigation, available-but-omitted destinations, article Japanese/link drift, unrelated owner edits, tracking envelope/row/order/hash/history/omission drift, other-owner scope, stale context/gloss and incomplete segmentation. Full-suite W35 and coupled W33/vocabulary/generator/progress tests passed. W35 intentionally rebinds shared function globals; W33 source is unchanged. Cyrillic presence/projection equality do not establish linguistic correctness.

The exact-head local ZIP is 11356158 bytes, SHA256 `65ad2732c1b55ec609ca4c61950521493ed4a88b3492aae7d1dd9797d5a2d19e`: one `repository/` root, 7368 entries, developer directories excluded, manifest plus LICENSE/NOTICE.md/UNICODE-LICENSE.txt equal target, all 7350 runtime hashes checked. Its compression/hash domain differs from the budget ZIP. This is not a downloaded public archive or app-loaded package.

Private failures retained: `independent` exited 1 on my wrong JLPT expectation (`"N3"` instead of `3`); `controls` exited 1 on a home-path regex falsely matching `heavy/home/not use`. Only session helpers were corrected; numbered reruns exited 0, including positive-path/false-positive controls. The first report-size guard exited 1 at 11322 LF bytes; shortened before report stdout/handoff. None is a repository defect. Bounded privacy patterns found no hits, not a comprehensive secret audit.

## Provenance, findings and limits

**Technical correctness: CLEAN in this scope. Coverage/accounting: CLEAN in this scope. Japanese/source naturalness: not blanket CLEAN; L1 remains UNVERIFIED.** Prior qualified RU fidelity/comprehensibility acceptance is inherited from the same learner reviewer's 002 receipt on identical learner bytes, not recreated by these tests.

**L1 — unresolved / UNVERIFIED:** Source-inherited acceptance of すなわち in three つまり contexts remains UNVERIFIED; Russian preserves source grading and formality wording; an owner note is retained privately.

Affected IDs: `result-topic-connectives-tsumari-part-time-party`, `result-topic-connectives-tsumari-family-time`, `result-topic-connectives-tsumari-manual-meaning`, and the corresponding article claim at lines 152-153. Qualified RU acceptance uses the coordinator's interpretation of existing #7 comment 7417096606 fixed-source policy, not a new owner message. No grading/text change, disclaimer or promotion of L1 to CLEAN is implied.

F1/F2 are resolved by precisely the two accepted gloss changes; O1-O5 remain optional/unapplied. Review 002 explicitly corrects 001's Bunpro register attribution and initial-versus-supplemental reading chronology without rewriting the historical receipt. I did not inspect the private original execution records: matching elided-return slice lengths are metadata, not raw-return hashes or proof of semantic reading. Supplementary source reads must not be backdated into 001.

Controller receipts' nine mutation controls/export belong to integration head `094b538c885d87d162ef0107fcabae1637f787f2`; its sole successor delta is the completed-head receipt. My commands/controls/export above ran on the assigned target. Historical controller output-domain qualifications and two private pre-write guard mistakes remain historical evidence, not fresh executions by me.

No private owner/EN note contents were requested or copied into this report. No remote-source/archive, browser/reader/device, media, native-speaker, proficiency or learning-effectiveness verification. Source ordering, completed-article priming and supported referent/arithmetic tasks do not establish 43 independent transfer tests. No release, ordinary RU activation, checkpoint or future-successor clearance is granted. Final repository status is clean; all review commands completed. Optional technical changes: none.
