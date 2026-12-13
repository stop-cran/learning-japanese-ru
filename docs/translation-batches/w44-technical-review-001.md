# W44 technical review 001

**Snapshot:** `af6ee676f8f607293617b39214309da1d1c083dc` (clean; parent `eed768785948e35e570f6dd1ffaf39903f7a438e`; locally verified signature G by `9D94B9D311BD26A7`). Adoption baseline `8ded5ad6697db2f3cc88976502a644bb5448be63` was verified as `origin/main` after fetch; it contains W42 (#231) and W43 (#232). Initial intake/author-decision anchor: `0c9efd28ecf60d8d57073b4d973fa5d33bf8357a`; fixed EN source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. Accepted runtime/decisions: `df283031a4066723bd87c1a1de5106afe60dba75`; pinned learner report commit: `86d46b5a6c6aa6b8e0952508c453c0ca218dea80`. The `8ded5ad6..af6ee676` range has 18 commits, all signed G by the same key, and 120 changed files. The candidate commit adds only `w44-reviewed-source.json` and regenerates tracking/progress/manifest; its runtime is identical to `df283031`.

**Scope:** W44 checker, intake generator, tests, frozen intake and contract; exact 100-object runtime delta; 25 approved Russian-only guards; receipt against the pinned acceptance; tracking history; deterministic manifest/progress; accounting; W42/W43 disjointness; archive bytes, licenses and newly reachable-blob hygiene. Technical consistency only: no fresh learner-prose, title, Japanese-meaning, device/client, media, activation or release review.

**Verdict:** CLEAR for this exact candidate within that boundary; no confirmed technical defect. This is not clearance for later deltas, public-download bytes or release.

**Evidence:**
- **Closure:** `w44-closure-check.py --revision af6ee676… --decisions-revision df283031… --base 8ded5ad6… --ledger` exit 0: 100 objects, `errors: []`, `verifiedLedger: true`. Omissions (before + cohort → after): optional links 918/563 + 58/25 → 976/588; exclusions 119/65 + 41/20 → 160/85; selected readings 6/6 + 5/4 → 11/10. Frozen intake raw SHA-256 `6a45c68db02f896d189d233d70b65a006462af46b9be4779bc85edbcb62781d7` equals `INTAKE_HASH`. `w44-intake.py --base 0c9efd28…` (exit 0) reproduces it byte-exactly. Remeasurement on actual main (exit 0) gives identical records, empty W42/W43 intersections, 32 inbound owners and no restored historical omission.
- **Delta:** exactly 120 files: 100 runtime (34 kanji A, 34 strokes A, 32 words M), manifest, tracking, progress, `tools/test_w44_closure.py` and 16 `w44-*` batch artifacts. No other runtime file, historical lane file or checker changed. Runtime inventory = baseline + 68. All 120 changed blobs are LF without CR and end in LF.
- **Strokes:** all 34 blob IDs and raw bytes equal EN `d63eadf`; none contains CR. W42's CRLF `strokes/企.json` is unchanged (SHA-256 `326a596dec6ad695e45b9594d34887fe0afd49533f3441df08892b3f5fa8a89b`). The `kanji/滝.md` source is CRLF (raw ≠ normalized hash); the Russian lesson is LF.
- **Words:** independent replay wraps the first occurrence on each frozen line, in reverse order. It reproduces all 32 candidates byte-exactly at 33 sites: only anchor lines changed, unwrapped text equals the baseline, the wrapper-count delta equals the anchors, and baseline bytes equal the `0c9efd28` anchor. 漬ける 28:1 浸 and 33:1 漬; 瀬戸物 28:1 瀬; 相撲 24:85, the first of three 撲 on that line.
- **Metadata:** 34 Russian titles (Cyrillic, no Latin). Every non-title front-matter key equals the source, in the same order, except for:
  - 41 absent-target exclusions removed on 20 owners, order preserved;
  - 5 selected readings removed on 4 owners (丹 タン; 撲 ボク; 浸 ひた.す, ひた.る; 漸 ゼン), with both selected lists explicit `[]` and full readings unchanged.

  All distractors are present. 58 unavailable optional links on 25 owners match the receipt rows, and no candidate link points to an absent target.
- **Guards:** exactly 25 appended values on 15 owners, at the contract positions: 懸 6; 挿 5; 揺 3; 揮 7–8; 操 3–6; 旦 2; 条 11–12; 渇 7; 源 12–13; 瀬 6–10; 憲 36; 浸 2; 丹 3; 淡 8; 狂 8. The other 19 new kanji have none. Targets are present, unchanged and not distractors.
  - Registry: 25 single-value entries bound to `w44-learner-result-001.json`, raw SHA-256 `5fb5a89a33e4bcf5133b455ce4f1f0829fe4aecb83b7479982dfdecc7395a102` (49232 B; identical at `df283031`, `86d46b5a` and the candidate).
  - Confidences match result-001: author-qualified values carry `qualified-`; F2/F4 are qualified-medium; the five F5 values are qualified-low-medium, with frequency UNVERIFIED.
  - The seven declined pairs are absent. `kanji/明.md` and every guard-target file are untouched; there is no reverse or transitive expansion.
- **Receipt/acceptance:**
  - All 100 records' source/RU raw and LF hashes and `ruGitRawSha256` equal the actual bytes; word `baseRawSha256` equals the baseline.
  - The acceptance is raw-identical to `86d46b5a` (SHA-256 `108f3d3124d7e72f2162330a3a8f5580d0247912b69bb64ba3b30117365acd82`). Recheck-002 report, coverage and result equal the pinned bytes and `publicationArtifactSha256`. Runtime and decisions equal `df283031`.
  - 66 reviewed paths; 34 verified assets with raw hashes. Verdict `accepted-qualified`; facets, dispositions, qualifications, reviewer, model, baseline and source all agree.
  - All 13 evidence paths exist, including the receipt itself and the acceptance. Receipt authority: `checkpointReady: false`, `checkpointAuthority: null`, `deviceMediaReleaseOrOrdinaryActivationApproval: false`; the acceptance's extended authority keys are all false/null. Every adaptation note is `W44`-prefixed.
- **Tracking:** 7471 → 7539 rows. Only the 32 word records changed; 68 kanji/stroke records are appended in sorted order. Unrelated rows and the envelope are unchanged. Prior adaptations and review evidence remain as prefixes, and rows match the receipt.
- **Regeneration:** in-memory production `build_manifest.build_manifest` and `translation_progress.current_report` used the recorded inventories.
  - Manifest: exact; 676452 B, SHA-256 `bed2f8a2a226a18fc68888e58fa01b02926669acf8612a47574f3ebd39674df7`, version `b1f6b610babc3246`.
  - Progress: exact; 11447698 B, SHA-256 `ff809089f4d6f7704ac3670115bfc753508be012b1cac420df57e808ac2be3ad`.
  - Accounting moves from 7471 adopted / 6889 reviewed-current / 582 source-changed / 3578 pending / 2 blocked to 7539 / 6989 / 550 / 3510 / 2. All 100 W44 entries are adopted and reviewed-current; checkpoint ready is false and authority null.
- **Disjointness:** no intersection with W42's 100 paths or W43's 4. All 104 paths exist at the baseline and are unchanged. The residual-hub and W42 RU-only owners (索, 修正, 素, 酸性, 廊下, 弾く) are unchanged, and 栓→渋滞 is preserved.
- **Commands:** all exit 0.
  - Validator: `0 error(s)`.
  - Grammar vocabulary, `check --require-complete`: 709/709, stage pilot.
  - Focused W44 tests: 14. Full tools suite: 687 tests.
  - Content budget: 7548 files / 7557 entries; 26449326 retained, 26467490 inflated, 11751226 local-zip bytes.
- **Archive:** a local `git archive --format=zip --prefix=repository/` of the candidate (exit 0) is 11887240 B, SHA-256 `9423b215d36ed61870c960b00420f153ffb306d31d7e062e6ce54b64ffc2ec43`. Its 7548 files / 7557 entries equal the non-export-ignored tree, and every exported byte equals its blob. LICENSE, NOTICE.md and UNICODE-LICENSE.txt are present; W44 strokes are raw-equal to EN; 企 CRLF is preserved.
- **Hygiene:** 18 commits reach 10994 blobs.
  - 205 blobs absent from the merge-base tree (89772859 B): 0 flagged, with local-path patterns plus the OS user-name token.
  - 10789 blobs byte-identical to merge-base blobs: 217 flagged under this scanner's eight patterns (195 by path patterns alone). They are recorded, not blocking, and not reconciled to the controller's 208, which uses a different pattern set.
  - Commit messages: 0 flags. Scanner positive and negative fixtures pass.
- **Negative mutations:** each was run in memory through the real `audit(..., ledger=True)`; no Git object was written. The control returned 0 errors with `verifiedLedger: true`. All of these were rejected:
  - dropping 瀬→際;
  - swapping 揮's guard order;
  - converting `strokes/瀬.json` to CRLF;
  - moving 相撲's wrapper to a later 撲;
  - adding one LF to the read of the bound result-001;
  - setting receipt `checkpointReady: true`.

  `allowed()` also rejects edits to `kanji/明.md` and to W43 grammar.

**Limits:**
- The local archive is not a GitHub download or client import. No remote ref contained the candidate at fetch time; GitHub signature verification was not checked.
- No device/app execution, publication, media, ordinary activation, checkpoint or release authority.
- The learner facets are the accepted reviewer's qualified disposition, carried forward byte-for-byte, not a new semantic verdict.
- Inherited-blob counts depend on the scanner's patterns.
- No corpus-wide, native-speaker, proficiency or learning-effectiveness claim.

**Findings:** none within the assigned technical boundary.
