# W8 final bookkeeping recheck

Recorded on 2026-12-05. The following is a transcription of the same native
reviewer's delivered report, not a claim about raw transport bytes. It reviews
`8d74dcce0869a751bcd4a09745b9df68c3db80ea`; it does not grant release authority.

## Delivered report

W8 #157 - final bookkeeping recheck (read-only), candidate 8d74dcce0869a751bcd4a09745b9df68c3db80ea (parent cf7c156257085c5a476f53cf896b204dbab1b466; RU base 0d4b31de3650f333e4995b60ef0d3c1f22cdff7b; EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f, Git objects only). Nothing tracked modified; my worktree remained at 42681641, clean.

VERDICTS (bounded to the six metadata paths; no learner-facing byte changed): correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN (n/a beyond unchanged runtime bytes).

CHECKED (scripts over immutable Git objects):
- diff cf7c1562..8d74dcce = exactly the 6 docs paths (+12579/-2062); manifest blob identical (contentVersion 6bf2ce7673907128); no runtime/tools change.
- Receipt vs tracking vs Git: reviewedRevision cf7c1562, initialCandidate 42681641, sourceCommit d63eadfa, publishedBaseline 0d4b31de. Tracking 6009->6069: 60 added (30 kanji+30 strokes), 0 removed, 125 changed (124 words + kanji/糸.md), 5884 unchanged-identical; added+changed == the 185 payload keys. All sourceSha256/sourceRawSha256/ruSha256/reviewedRawSha256/reviewedGitBlob match Git blobs; strokes raw RU==raw EN 30/30; 74 evidence lists resolve; 暖まる/暖める identical before/after.
- 27 omittedQuizExclusions in payloads and records (0 at parent); no omitted target exists in base/cohort, no kept target is absent. Ledger 470 -> 542 (+91/-19), receipt added/removed equal set differences.
- Six superseded held drafts (塗 境 央 kanji+strokes) deep-equal the parent drafts; two listening drafts identical to parent; checkpoint/checkpointAuthority null; receipt authority flags false except qualifiedSourceProgressOnly true.
- Progress regenerated from 6093 raw Git blobs of the 8d74dcce runtime tree with that commit's tools/translation_progress.py (EN 6af98cb7 -> d63eadfa): BYTE-IDENTICAL to committed docs/translation-progress.json (9,382,976 bytes). reviewed-current 5088, source-changed 981, pending 4980, draft-reviewed-runtime-blocked 2; adopted 6069; runtime 11051; checkpointReady false; authority null. Delta from cf7c1562: exactly the 185 payload paths changed (106 rc->rc, 54 pending->rc, 5 draft-blocked->rc, 1 draft-stale->rc, 19 source-changed->rc). 16 progress unit tests OK.
- recheck-001 body vs my saved draft: 0 differing lines (4-line author header added).

FINDINGS / DISPOSITIONS:
1. 119 vs 110 - RESOLVED; my old report was wrong, the checker is right (Low, doc). My loose pattern accepted an empty directory prefix and also counted 9 pre-existing sibling WORD links in the base (words/四角->角; 国境,境界->境; 曲線,水平線,直線,線路->線; 直角,角度->角) resolving to words/K.md, not kanji/K.md. Loose pattern reproduces 9 base/119 candidate over the 106 cards; strict path resolution gives base 0/candidate 110 over 30 destinations (= checker's base 0/current 110). Unwrapping strict cohort links restores exact base bytes 106/106; per-file destination counts equal EN 106/106. "106 cards / 110 added wrappers" is correct; "119 incl. 9 pre-existing" is withdrawn as a regex-scope artefact (original script not retained, reproduced with same pattern). The adjudication's pending note can be closed.
2. "13 lessons" in my Limits - RESOLVED as my stale count. Scope was 10 line-by-line (塗央境斉整敷遣房献挙) + 20 full-RU read with token/number/link diffs = 30. Adjudication/receipt text use the explicit path lists and do not overstate (10 line-by-line; 20 full-RU+token/link; 19 words full base->candidate diff + metadata/token/link review, not fresh line-by-line of unchanged prose; 106 wrapper-only on prior evidence + exact-byte proof).
3. N1 - WITHDRAWN, adjudication accurate: "transcribed, not a byte copy" appears in no committed doc (it came from your request message); review-001 header says "delivered message, unchanged", recheck-001 header says "transcription ... not a claim about raw transport bytes"; adjudication states this and relies on no byte-identical claim. My earlier attribution to the doc was imprecise. UNVERIFIED: I cannot byte-compare transcriptions with delivered messages (session history unavailable).
4. N2 - historical receipt bound to 42681641/cf7c1562, not a defect; adjudication transcribes it consistently.
5. Earlier Finding 1 (献 note) resolved; Finding 2 (46/107 neighbour gloss wording) remains optional/not adopted.
6. N3 Low/optional: adjudication's "limited to the review's stated Jisho/JMdict check for 挙げる" should say: only a Jisho API (JMdict mirror) lookup for 挙げる was done; cited dictionary entries and JMdict IDs were not re-opened. Not blocking.

OPTIONAL: receipt per-payload reviewScope is generic (30 whole-new-lesson, 106 wrapper-only..., 30 raw-stroke-identity, 19 whole-source-reconciliation), so the 10-vs-20 split is only in prose, not per path. Earlier optional notes unchanged (narrower RU tests; 犬/手 replacement distractors; 改善 «кайдзэн»; 幹 CRLF/LF).

LIMITS: bookkeeping only; semantic content not re-reviewed. Inherited: only Jisho API for 挙げる checked externally; no native-speaker, device, Android or app verification; no public-ZIP or hosted-CI evidence (regeneration used raw Git blobs); 106 unchanged bodies covered by wrapper proof only; 'never offered' generator behaviour untested. I did not re-run the author's 127 tests, validate.py, closure checker or budget (author-validation-002 reports them bound to cf7c1562; author evidence, not acceptance). Large tracking/progress files verified programmatically, not by eye. Structural agreement is not semantic acceptance; the gate decision remains yours.

## Author disposition, 2026-12-05

This additive record closes the pending wrapper-count reconciliation in
`w8-kanji-recheck-adjudication-001.md`: 106 changed cards contain 110 restored
cohort-kanji links and no pre-existing cohort-kanji links. The nine sibling word
links are outside that count. The original independent report is retained.

The explicit 10/20 lesson split and the qualified 19-word review scope remain
authoritative for this acceptance; no scope is expanded. N1 is withdrawn, N2
remains historical evidence, and the optional N3 clarification is adopted here:
the reviewer made only a Jisho API (JMdict mirror) lookup for 挙げる; cited
dictionary entries and JMdict IDs were not re-opened. Other optional notes
remain unadopted. No learner bytes, tracking values, acceptance authority, or
release permissions change in this recording commit.
