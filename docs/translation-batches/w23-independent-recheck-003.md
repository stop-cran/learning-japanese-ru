# W23 independent learner-content recheck 003, 2026-12-08

This is the third report of the same single read-only native nested reviewer as [review 001](w23-independent-review-001.md) and [recheck 002](w23-independent-recheck-002.md): the app session named “W23 content review” (Copilot session `88dc8166-9f00-4d25-9b14-2793a91ec0a8`, project session `bd66d459-c2ae-438c-ad8e-d3959b122806`; both IDs name this one reviewer). Snapshot: RU `bd765e437c3720e5f3619c51ddbacfbfef9f97f2`, the candidate that [resolution 002](w23-review-resolution-002.md) describes. Base `ce67f536b1c516fc95dd5fa5425e95dd1d67abbe`; EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The author sent the request just before the [status comment on the PR](https://github.com/stop-cran/learning-japanese-ru/pull/188#issuecomment-7529917469), which GitHub timestamps 2026-12-08T20:16:36Z; the send time itself was not recorded. The recheck covers only the `df46ea38..bd765e43` diff. It reports no new finding; all six facets are CLEAN within that scope.

The session ran with no model override, so it used the author's Auto selection; the report says “model unknown (Auto mode)”, and this record attributes it to no model or family.

The optional C30/C31 wording stays declined for the reason in resolution 002. The time-gap limit concerns the 002 record's request time, 19:49:20Z, against the reviewer's receipt at 19:50:07Z. The status comment for that request is timestamped 19:49:21Z; no more exact send time exists, and the signed 002 record is not changed.

Its vocabulary proposal stayed untracked in the reviewer's worktree: `w23-review-proposal-003.json`, 60 entries, 66,007 bytes, SHA-256 `34654a45324ef5d898449146b8938ba333daf8937a076f333ade6ffd3532abb2`. It matches the snapshot and is applied unchanged to `docs/grammar-vocabulary-review.json` in the acceptance commit that adds this record; the W23 learner files are not changed by that commit.

In the report, `C` and `N` are the two sets, numbered from zero; line numbers are at the snapshot.

## Report (verbatim)

```text
Snapshot: RU bd765e437c3720e5f3619c51ddbacfbfef9f97f2 (parent df46ea3828bfa51ba897078f0ab5879f9e2f0e76), read only as Git objects; no uncommitted changes. EN reference d63eadfadc0f2615c8266870c5c8a3d61ddf273f; RU cards at ce67f536 (the words/ and kanji/ diff ce67f536..bd765e43 is empty).
Scope: the df46ea38..bd765e43 diff only: 5 files, consisting of grammar/compound-relations.json (exactly 6 lines: 2544/2554/2559 C32 and 2584/2594/2599 C33), docs/translation-batches/w23-grammar-scope.json (+2/-2), new w23-independent-recheck-002.md (+60) and w23-review-resolution-002.md (+20), and manifest.json. Read C30–C35 hidden and then shown, in authored order, against EN; checked the term against the W19 glossary, the set labels (lines 61/415), the W23 article, n5-foundation-connections and the W21 particles article. Ran the W23 checker and a manifest rebuild; built proposal 003. No other exercises, cards or articles were reread.
Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN; disclosure CLEAN; word links CLEAN; vocabulary CLEAN (all within the diff scope).
Findings: none new.
Status of earlier findings:
- R1 resolved. compound-relations.json:2544/2554/2559 (C32 compound-necessary-case) and :2584/2594/2599 (C33 compound-dangerous-case) are the evidence, the な rationale and the の rationale. They now read «прилагательное-определение (な-прилагательное)»; the の rationale reads «как прилагательное-определение (な-прилагательное)». All are post-answer fields. The translation cue and the explanation are unchanged, so with choices hidden or shown there is no new pre-answer cue, and C32 feedback still models C33 only as the recorded worked pair. The bracket links the cue term «прилагательное-определение» to the W19 glossary term «な-прилагательное»: no clash inside an item or with the set labels («связующий элемент な-прилагательного»). Bracket reason checked: with the checker's japanese() Counter, the EN evidence «The requested ordinary な-adjective modifier takes な before 場合.» against an unbracketed Russian draft drops {'な': 1}, and against the shipped text drops {}. The author's actual unbracketed draft is not committed, so only this mechanism was verified.
- R2 resolved. The quote in resolution-002 is an exact substring of the shipped translations of compound-school-related-book and compound-history-related-book (compound-relations.json:1553/1620) after the prefix «Задание на образование: ». Resolution-001 line 28 keeps the old quote; this is acceptable because resolution-002 says it overrides 001 where they conflict.
- R4 resolved. w23-grammar-scope.json:805 is "reveals": "を" (compound-plan-koto-object span 0, 計画). Of the 19 wordOmissions entries, all 9 'reveal' entries now name what they reveal, so «the other eight» is accurate. The 3 null 'reveals' are 話す and 親切 in compound-child-directed-form and 話す in compound-teacher-directed-form; none is a reveal entry. The new F3 sentence (evidence and rationales lead with the same term, post-answer only) matches the bytes.
- R3 still withdrawn. F1, F2 and F4–F7, F9 and F10 stay resolved; F3 and F8 stay partially resolved (EN-inherited residuals recorded as limitations). None of their lines is in this diff.
Records:
- The fenced report in w23-independent-recheck-002.md equals the recheck-002 message I sent, character for character (7,653 characters).
- Its attribution note is accurate: this reviewer's project session is bd66d459-c2ae-438c-ad8e-d3959b122806 and its Copilot session is 88dc8166-9f00-4d25-9b14-2793a91ec0a8. They name the same reviewer, not two.
- Resolution-002's claim «No card, article, ledger, tracking, checker or test changes» matches the diff stat. The checker blob (sha256 b5da3b53104b…) and the test blob (a813bafad793…) equal the hashes in w23-mutation-sites-002.json.
- The optional items it declines are listed with reasons.
Checks:
- manifest.json: rebuilt with tools/build_manifest.py on a git-archive tree at bd765e43; the result equals the shipped bytes. contentVersion is 8031e265c6c3e345. Against df46ea38 only the compound-relations.json entry changed; its hash and those of n5-foundation-particles.json and the article match the file bytes.
- W23 checker at --revision bd765e43: without --ledger, 0 errors, rc 0. With --ledger, 3 «ledger record missing» errors, rc 1 (expected before the ledger exists).
Optional:
- C30/C31 (compound-relations.json:2442/2509) still say «определение-な-прилагательное», while C32/C33 now say «прилагательное-определение (な-прилагательное)». The author declined to change them with a reason; the two wordings never meet inside one item. Still optional.
- Otherwise none.
Limits:
- Android behaviour is from code reading of main 70159e53, not run on a device; no native-speaker check.
- These EN-inherited residuals stay UNVERIFIED and recorded:
  - the C32/C33 choice mode (cue plus buttons な/の);
  - N7 and N10/N11;
  - the C16/C17 pair;
  - the naturalness of «является студентом/учителем».
- The record gives 2026-12-08T19:49:20Z as the request time; this session received the request at 19:50:07Z. The gap fits delivery latency, but I cannot verify the author's send time.
- The scope of this recheck is the diff only.
Vocabulary proposal: w23-review-proposal-003.json, untracked in the worktree root; 60 entries, 66,007 bytes, SHA-256 34654a45324ef5d898449146b8938ba333daf8937a076f333ade6ffd3532abb2. Built from proposal 002, with the same reviewer (Copilot session 88dc8166-9f00-4d25-9b14-2793a91ec0a8).
- Recomputed all 60 contextSha256 at bd765e43: only compound-necessary-case and compound-dangerous-case changed, and only those two entries differ from 002 (fresh hashes and fresh notes).
- Each segmentation reproduces its prompt exactly, with one standalone ____ marked grammar-target; each prompt has exactly one blank.
- Dry run of grammar_vocabulary annotations() and vocabulary_problems() against the bd765e43 tree: 0 problems; 60/60 identical to the shipped vocabulary; 142 spans.
- 60 unique, non-empty notes.
- Not applied.
Model: model unknown (Auto mode).
```
