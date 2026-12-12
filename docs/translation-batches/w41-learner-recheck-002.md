# W41 learner recheck 002 — conditionals (same reviewer, read-only)

## Snapshot and scope
- Snapshot: `d6bacdb1aafa9545d6d9fd6ce21861d9c7437470` (tree `be2c0273c37795b370780bb5cabb35be865c83ea`); clean checkout fast-forwarded only to read it; no uncommitted changes included. Local `git` verifies the signature as good (`G`, key 9D94B9D311BD26A7). Prior review: `00bae481` (report 001, preserved raw-identical in the repository). The fixed EN source `d63eadf` is unchanged.
- Delta actually checked:
  - The grammar diff from `00bae481` is exactly six removed `word` keys. Deleting only those keys from the 00bae481 JSON gives an object deep-equal to the new file.
  - The other five W41 paths are byte-identical.
  - All 410 first- and second-hop card paths reachable from the original 144 linked cards are byte-identical; the W40 merge touches none of them.
  - The five omitted-link articles are still absent, so the presence-neutral prose stays correct.
  - `w41-word-omissions.json` (six records) matches the removed spans and states each finding's boundary accurately.
  - I re-scanned all remaining first- and second-hop links in the four affected exercises for the accepted answers and decisive strings.
- Carried forward without rereading: every other learner byte is hash-identical to round 001. The per-exercise reading, notes and safe-control judgments from round 001 stand.

## Verdicts
Correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN (optional polish only); assessment integrity CLEAN.

## Finding status
- F1 (`cond-form-baai-rain`, span 11–16 中止します): **resolved**. The local reading, headword and gloss «отменим» are kept. The only remaining link is 試合, and neither hop reaches 雨の, あめの or 雨のため.
- F2 (`cond2-device-press`, spans 7–10 and 22–25 ボタン): **resolved**. No word links remain in the exercise, so 押すと/おすと cannot be reached from it.
- F3 (`cond-premise-future-visit`, span 10–12 予定): **resolved**. This stays a conservative, medium-confidence boundary. The remaining 美術館/明日/先/買う cards contain 行く only as the base the instruction itself prints (行く（いく, идти）), with no tense cue. The 予定 link in `cond-positive-time` is rightly kept.
- F4 (`cond2-trigger-arrival`, span 3–5 到着): **resolved**. The remaining links are 電話/後/駅/私, and no hop reaches 着いたら, ついたら or 到着したら. In-card navigation remains unverified.
- F5 (`cond2-device-not-press`, span 20–23 ボタン): **resolved**. The remaining links are 普段/消える, and neither 押すと nor 押さないと can be reached from them. Reader order remains unverified.
- Safe controls are confirmed unchanged: 美術館 in both visit exercises, 利用, and 着く in `cond-mixed-regret-hours`.
- O1–O3 were intentionally left unapplied and remain **optional** polish, not blockers.

## Acceptance
I accept `d6bacdb1` / `be2c0273` as the reviewed learner snapshot, within the stated limits. These deliverables were authored independently in my session files and are retained unchanged:
- `w41-learner-recheck-002-vocabulary-proposal.json`: 97522 B, sha256 `4ca04372b760ac41d785ec691370a75f95863ae5861000903e73bde36e37fbfe`.
  - Top-level fields: `reviewer`, `reviewedRevision`, `reviewedTree`, `reviewEvidence`, and `exercises`, which has 64 entries. Each entry carries `file` (the bare filename used by `tools/grammar_vocabulary.py`), `exerciseId`, `contextSha256`, its own notes (64 distinct) and ordered `segments`.
  - The segments cover every prompt character: 431 spans, including 287 word links (146 core, 141 contexts), plus 621 exclusions (function 325, grammar-target 94, punctuation 202, supplied-reading 0).
  - `grammar-target` is used only for the blank (64×) and for printed なら/場合, もし, the counterfactual のに, and the visible tested negative copula ではない in `cond-mixed-case-not-member`.
  - Checked in memory with the actual `annotations`, `context_hash`, `vocabulary_problems` and `coverage_problems` functions. All 64 annotations reproduce the runtime vocabulary exactly, including key order. Coverage reports no problem for the 64 records; the other messages are only "no coverage record" for exercises outside W41. I ran neither `init` nor `apply`, and the inventory is untouched.
- `w41-learner-recheck-002-cue-registry.json`: 10447 B, sha256 `3b2527e602fb23c7c6aa3960117ab4a6559d95bc71899c449b2bcb6e24aafd4b`.
  - It sets `reviewedRevision` to d6bacdb1 and has `sets` for `grammar/conditionals-core.json` (30) and `grammar/conditionals-contexts.json` (34).
  - All 64 cues are distinct, so there are 64 singleton partitions. Each `cueSha256` is the SHA-256 of the decoded UTF-8 cue. I checked the rows against a replica of the reused `accepted_cue_errors` logic: partitions and hashes match. No singleton membership was forced.
- `w41-learner-recheck-002-coverage.json`: 6648 B, sha256 `7e28cfe331e128c37d47dba2dcad72833a99d031fed63bf8dbc5df2c1d014692`. It records the delta status of each finding, the carry-forward, the bindings and the counts.
- `reviewEvidence` names the intended repository paths `docs/translation-batches/w41-learner-recheck-002{.md,-coverage.json,-vocabulary-proposal.json,-cue-registry.json}`. These map one-to-one to the delivered basenames.

## Seven-path raw bindings at d6bacdb1 (blob · raw sha256 · bytes; CRLF 0 in all)
- `articles/japanese-conditionals.md` e72ba2f0859f5151452ec3306aca862d15bfc134 · f51a31b34ca773c9572e0bd797a0a868100dc69a45e74fe4cd9a2d232c89ae8b · 29091
- `grammar/conditionals-core.json` f057cd37cfc2768127954ae41ce512764665a571 · a848c65324a855e83c8ed526b1a45af125a4aaa8ef3555d388f1e629efd1a5d8 · 141160
- `grammar/conditionals-contexts.json` 5864aca72b5ffef7d524409c2f39a68e43103924 · ec6c35a855bb1798c4794b447337c9967b53df8150c9db01c4fa8398a7cf5056 · 168016
- `articles/about-targets-and-perspectives.md` c10f4b19b30b8a4c22ea18af567437c65faa4d3b · d4eee6de3c93aca21543bf43a583f3f01ce8ba2d932d36ca7b0e814aaefda870 · 29992
- `articles/japanese-listing-and-examples.md` 7f88fa2b782dc72cde4e887967617ecf73909f7c · 172f4088c94b36e42df6d1f08a857c53761278c5954c16dad12df1fd79b292cf · 45964
- `words/場合.md` 9f184a513e2b2bc07e8b020f26474c9e5ca23665 · 58e2ea6c915d358c9efa84d3c99f66fef48e9b595dc552739fc66d98fac27c03 · 2876
- `grammar/time-linking.json` a7e4872073101527c5284ddfbab805eb6d48c29e · dae97d5d0e22ab517661ba47dd18a1d6d12ee7b2764eda8bc2df7c92c9dc4dd9 · 158824

## Limits (carried, not upgraded)
- 12 linked cards were read in full and 132 were screened mechanically. The delta re-scan was mechanical plus a targeted judgement, and adds no new full reads.
- Not verified: reader order and pairing, whether labels or facets are shown before the answer, and whether links inside cards can be followed.
- Teach-then-practice priming from near-identical article examples, and paired explanations shown after the answer, are source design.
- I make no claims about devices, the reader, native speakers, learning effectiveness, ordinary RU activation, media or release, and none about W42.
- The reviewer runs in Auto mode; the underlying model is unverified.
- I did not rerun the validator or the targeted tests; that technical closure belongs to the controller.
