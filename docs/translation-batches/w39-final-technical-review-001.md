# W39 completed-head technical review 001

**Overall: NEEDS FIX — two technical findings, T01 and T02.** The current learner bytes retain their qualified independent acceptance; the findings concern acceptance enforcement and public-record privacy, not a new semantic rejection.

Reviewer: native project session `8fb7ad8b-c556-4f78-ab0f-22247ec5f275`. Auto mode; underlying model family **unverified**. No delegation.

## Snapshot

- Candidate: `979dab13303a2dffc2f42072e070d0ab2f8ca086`
- Tree: `c58445f017579521c3e949fd3a21921fe01f2bdf`
- Publication base: `f0b0ac6c2ce383a15ce4b10a4890f20074c094c6`
- Intake: `badac2b66e87a56af0e934e75b61eedb5a7c759c`
- Qualified learner head: `2b0ed67ce312eb3b43b53f7cdda2e2f782f31b18`
- Fixed EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`

No included uncommitted changes. The isolated worktree remained unchanged; only the app-requested branch rename and private session evidence were produced. No repository edits, commits, remote writes or additional reviewers.

## Scope actually checked

Read the complete W39 checker and its 13-test file; traced invoked W37/W35 restoration and W33 projection/span helpers, vocabulary implementation and accounting generators. Read all assigned receipts, chronology, resolution/corrections, rebaseline, author decisions/read-coverage and both public learner reports. Large scope/coverage/registry/proposal objects received relevant-section reads plus complete binding/membership/accounting checks, not a second semantic reading.

Complete structured/byte checks covered the 39-file candidate diff, all seven learner paths, 30 coverage/control/intake bindings, every proposal row, all old/new inventory and tracking records, both frozen EN inventories, generated manifest/progress, and every manifest entry in the local exact-head export.

Learner paths: new `grammar/time-linking.json`, `grammar/n5-actions-time.json`, `articles/japanese-actions-states-and-time.md`; bounded changes in `grammar/n5-verb-foundations.json`, `grammar/result-topic-connectives.json`, `articles/japanese-verb-foundations.md`, and `articles/sentence-composition-and-text-grammar.md`.

## Verdicts

- Technical correctness: **NEEDS FIX** — T01.
- Declared technical scope/dependency/accounting coverage: **CLEAN**.
- Technical consistency/public-record privacy: **NEEDS FIX** — T01/T02.
- Learner Japanese/Russian judgments: **qualified inherited acceptance**, not independently repeated. Source-naturalness qualifications remain **UNVERIFIED**.

## Findings

**T01 — medium; acceptance binding; unresolved; high confidence.** `docs/translation-batches/w39-closure-check.py:278,310-312,339-348`. Ledger mode checks that tracking lists the acceptance pathname, but never reads `w39-grammar-reviewed-source.json`. Cue evidence is checked only for truthiness; its reviewed revision, derived artifact hash and evidence targets are not verified.

Read-only in-memory Git-response overlays through the actual `snapshot(..., ledger=True)` reproduced five invalid cases returning `verifiedLedger: true` and `errors: []`: an altered accepted learner hash; an absent acceptance receipt; an unreviewed Russian explanation with recomputed tracking hashes; stale/nonexistent cue provenance; and an unreviewed cue with recomputed cue/tracking hashes while its independently delivered registry remained unchanged. No repository or Git objects were mutated. By contrast, changing a cue hash alone was rejected.

Consequence: future regenerated accounting can pass the advertised ledger gate without matching accepted learner bytes or the independently delivered cue artifact. The actual candidate's bindings were independently checked and are correct; this is a demonstrated enforcement gap, not evidence that its current learner material is unreviewed.

Fix: in W39 ledger mode, load and validate the acceptance record against its immutable reviewed revision/tree, fixed source and all seven current learner raw hashes. Resolve and verify the cue registry's derived artifact, recorded hash, reviewed revision and evidence references. Add snapshot-level negative cases for absent/stale acceptance and coherently rehashed but unreviewed learner/cue changes. Keep these technical checks separate from semantic approval; do not modify historical checkers.

**T02 — medium; publication privacy; unresolved; high confidence.** `docs/translation-batches/w39-learner-review-001-coverage.json:12,16,31-99,290-291`. Independence metadata retains two private-note filenames; capture/preflight locators retain private directory/file names after prefix redaction. These identifiers are not repeated here.

Consequence: publishing this candidate discloses private locators contrary to the explicit W39 public-record boundary. The 39 changed files showed no absolute-local-path or credential-pattern match in the bounded scan; that does not make retained private-note identifiers public-safe.

Fix: replace private locators with non-identifying artifact-role labels or appropriate repository references. Preserve the original delivered hashes and document any changed public bytes in an explicit redaction successor/disposition; update dependent public hashes without falsely presenting sanitized bytes as identical to the delivery. Do not copy private note contents. The existing redaction/provenance records must remain intelligible.

## Positive technical evidence

**Inheritance and exceptions.** All seven current Git blobs and working files equal the qualified learner head and accepted raw hashes. The first-review-to-qualified-head delta was independently reconstructed exactly: two whole-span removals and four identical cue replacements, only in the N5 set. Other learner files are unchanged. Learner F01/F02 remain resolved by inherited exact-byte evidence.

The span registry permits exactly the two registered F01 intervals/owners/operations; W33's complete-source-span equality also rejects altered readings despite matching intervals. Missing/duplicate removals and wrong complete span data fail snapshot ledger checks. All four F02 IDs reject restoration of the removed cue run or removal of that run from answer-side explanation. Twenty real-set mutations were rejected, covering prompts, keys, exercise deletion, unreviewed cue bytes, missing vocabulary, word links and those eight F02 cases. Existing tests also cover wrong-path/ID cue exceptions and additional span changes. These are structural controls, not semantic proof.

Current counts are 38/24 exercises, 145/44 spans, and 26/9 cue partitions with 20/6 singletons for time-linking/N5. The independent complete registry's sets are copied exactly into the controller registry. Nine retained next entries and seven registered omissions are enforced. All 70 historical W33/W35/W37 batch files, including their checkers, are byte-unchanged.

**Merge and disjointness.** The ten W39 commits inspected have local signature status `G`, key `9D94B9D311BD26A7`. Merge `050ab507acfd9d06e7cc8dce4b541e9760a0cc42` has the recorded parents. Its 86 W38-side files equal the publication base; its 22 pre-adoption W39-side files equal the premerge branch. Those sets do not intersect. Intake is an ancestor of the publication base, which is an ancestor of the candidate; intervening changes do not touch the seven W39 paths. The rebaseline changes only its declared scope field plus its receipt. Live read-only [PR #222](https://github.com/stop-cran/learning-japanese-ru/pull/222) confirms the base merge. The 100 runtime paths declared in [issue #221](https://github.com/stop-cran/learning-japanese-ru/issues/221) are disjoint from W39; this is a declared-scope check, not a review of a completed W40 head.

**Accounting and receipts.** Tracking preserves the envelope, unrelated records, order and all prior history: four owner rebindings and three appended entries, 7,354 to 7,357. Optional-link omissions are 814/516 to 821/517 (values/owners). All 523 previous vocabulary records, relative order and envelope are preserved. The 62 new rows exactly equal independently reconstructed proposal-derived records with current context hashes: 595 segments, 189 hints, 62 distinct notes, no word links; inventory remains `pilot`, 585/585.

All eleven public review artifact hashes/sizes match their provenance. The two declared CRLF-to-LF conversions reproduce their delivered hashes when reconstructed; redacted private originals were not accessed. Acceptance/application/accounting bindings and nineteen available stdout/stderr hashes match. The final progress stdout hash cannot be independently reconstructed from its deliberately redacted public string; its explicit redaction note correctly distinguishes the domains. Historical native process/read observations remain attestations, not independently recovered execution records.

**Generation and export.** Pure manifest generation and progress generation reproduce committed bytes exactly; a separate progress CLI run to a fresh session output also reproduces the bytes. Both frozen EN inventories independently regenerate identically from Git objects. Content version `664516e86a5410be`, 7,357 manifest/adopted entries; statuses: reviewed-current 6,683, source-changed 674, pending 3,692, runtime-blocked drafts 2. There are 17 grammar sets, 585 exercises and 12 articles. Checkpoint authority is null and ready is false.

The exact-head local `git archive --prefix=repository/` has 7,375 entries and 11,434,807 bytes, SHA-256 `cac9b489ec9c83101d769ee9a98d4841042045f9be1c69a5144737f88d5fcc4b`. Every manifest entry and root license/notice matches its Git blob; developer paths are excluded. Post-manifest budget: 7,366 files, 7,375 entries, retained 25,001,916 bytes, inflated 25,020,080 bytes, local compressed 11,302,069 bytes, task media 0. The budget ZIP and Git archive are separate byte domains.

## Executed checks and limits

Fresh closure `--revision HEAD --ledger`, `tools\validate.py`, vocabulary `check --require-complete`, and whitespace check with intentional Markdown hard breaks allowed all exit 0. Full `unittest discover -s tools -p test_*.py` exits 0: `Ran 613 tests in 118.368s`, `OK`. These green results do not override the reproduced T01 mutations.

The reviewer stopped one slow export harness and corrected a wrong notice filename in its successor. The final complete generation/export/budget run passed; these were harness issues.

**Optional:** none. No new semantic, rendered reader/device, native-speaker, efficacy, media, remote archive, CI, publication, checkpoint or activation approval. English-source concerns remain private. Exact correction/regeneration clearance by the same reviewer remains pending; T01/T02 are unresolved.
