# W25 independent learner-content review 001, 2026-12-09

This is the single read-only native nested reviewer's initial review. Snapshot: RU `ffc0e30cb9092f92fd3fb2040ad9157bb1340683`. Its learner bytes are those of commit `bf8374ba`, which holds the exercise set, the restored `next` entry, the [scope record](w25-grammar-scope.json) and the manifest. The later commits `fa84cb4f` and `ffc0e30cb9092f92fd3fb2040ad9157bb1340683` add only the W25 checker, its tests, mutation record 001, author validation 001 and closure candidate 001. Base: `d7fd49e2ea52c40aa5226d7ad041789a4ef10450`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes every correction. The author's response is in the [resolution](w25-review-resolution-001.md).

The reviewer was a native nested app session named “W25 content review” (Copilot session `7617a471-e400-43d9-9455-f342518a8daf`, created 2026-12-09T06:43:07Z). It read the snapshot as Git objects in its own worktree and compared it with immutable English Git objects at the target. It was created without a model override, so it used this author session's Auto selection. The report says “model unknown (Auto mode)”, so this record does not attribute it to a model or family. Its vocabulary proposal stayed untracked in the reviewer's worktree: `w25-review-proposal-001.json`, 36 entries, 59,781 bytes, SHA-256 `e4768ac3326f16482f7df19dd83ab739a1df684569f20f45f9a592cb3d8d0f91`. The proposal records the snapshot. It is not an approval to apply it to a successor and was not applied: the review-001 corrections change the context hashes of seven exercises, so a successor proposal is needed.

The report below is byte-identical to the reviewer's untracked `w25-review-report-001.md` (8,784 bytes, SHA-256 `6787b190abfe98ec07653181e7bbf1de3b76fbbb7c73a1edfb60897f07cd08a4`). Its line numbers are at the snapshot. Its one local path was already written as `[local temporary path]` by the reviewer.

## Report (verbatim)

```text
Snapshot: ffc0e30cb9092f92fd3fb2040ad9157bb1340683, read only through Git objects; no uncommitted changes included. The learner bytes come from bf8374ba; fa84cb4f and ffc0e30c add only the W25 checker, its tests and records. RU cards were read at base d7fd49e2ea52c40aa5226d7ad041789a4ef10450 and are unchanged at the head. The English target is d63eadfadc0f2615c8266870c5c8a3d61ddf273f.

Scope:
- grammar/listing-and-examples.json, everything: the set, group, construction and relationship metadata, and all 36 exercises in authored order, read twice (choices hidden, then shown). Read: instructions and translations, options with rationales and feedback, explanations including «Перевод: …», accepted answers, `next` reasons, and all 157 glosses, each compared with EN d63eadf.
- Japanese invariants, 0 diffs against EN: prompts, keys, ids, option labels, accepted Japanese answers, and the start, end, text, reading, headword and word of every span.
- grammar/n5-foundation-connections.json: the only diff from d7fd49e2 is lines 312–318. Target listing-tari and importance 1 equal EN.
- docs/translation-batches/w25-grammar-scope.json: every claim named in the request, checked against the files. Hashes and counts, glossary notes, planned and Japanese adaptations, cues kept for determinacy, fixed-order limits, the word audit and its card-line citations, the `next` decisions, the two deferred inbound entries (degree-excess-addition, quantity-scope), the no-anchor decision and curriculum absence all match the files.
- articles/japanese-listing-and-examples.md, byte-equal to base, used as the terminology reference.
- Word links: all 152 `word` spans → 90 RU cards. I read each card in full as part of its unanswered exercise, then pattern-scanned every Japanese card line for など, とか, たり, し, て/で, のに, でも, か and AもBも.

Verdicts: correctness CLEAN for learner content; the scope record NEEDS FIX for minor wording (F1, F2). Coverage CLEAN. Russian comprehensibility CLEAN (optional polish below). Disclosure CLEAN (inherited fixed-order limits listed). Word links CLEAN (keep all 152). Vocabulary CLEAN.

Notes behind the CLEAN verdicts:
- Connectors keep their Japanese functions:
  - と joins neutrally; や, とか and など give representative examples.
  - AもBも means inclusion; か means alternatives.
  - でも, など and とか offer an example in an invitation, separate from も «тоже».
  - たり has example, alternation and negation readings; the final polarity decides.
  - し adds a fact or gives a reason; のに runs contrary to expectation.
  - て/で joins co-present properties and is not forced into a sequence.
- No connector is equated with one Russian conjunction or case.
- Every rationale explains its option for that prompt without giving the answer before a response. The planned adaptations improve on EN without changing the Japanese.
- Learner text has no Latin letters and no statement that an article, card or question is absent.
- Terms agree with the article and the W19, W21 and W23 glossaries.
- Article line 419 («Это не переносит задания на перечисление в другие группы упражнений.») is true of this set: the set adds no exercises to other groups, and the only cross-file change is the advisory `next` entry.
- The «Как отвечать» supplement (lines 536–540) belongs to the verb て / noun-predicate で section (lines 483–489). Its method (read the printed frame, then choose the connection) still fits the adjectival て/で items here.
- No card example gives a missing answer or models a tested connection, connector or reading. This includes the source-changed cards 休み, 漫画, 棚, 天気 and 博物館 as they are in RU. The scan hits were false positives: 便利な道具, 人気, 静かです, もう/まだ and を-objects. 開く lists あく first, matching the gloss reading in あいている.

Findings:
- F1; low; record accuracy; docs/translation-batches/w25-grammar-scope.json:105 (inboundRestorationsNote).
  - Defect: it says "the accepted article names it in its own front matter only". The article has no front matter (line 1 is its `#` heading) and never names the set or its groups. The reference runs the other way: the set's `article` field (grammar/listing-and-examples.json:5) names the article, as the same record says correctly at line 353.
  - Consequence: a later reader looks for a front-matter reference that does not exist. The sentence's conclusion is true: at the head, only the set and n5-foundation-connections.json name listing-and-examples or its group ids.
  - Fix: for example, "No other present Russian file links to the set; the set's article field names the accepted article, not the reverse."
  - Evidence: `git show ffc0e30c:articles/japanese-listing-and-examples.md` line 1, and a tree-wide search at ffc0e30c.
  - Confidence: high.
- F2; very low; record accuracy; w25-grammar-scope.json:237.
  - Defect: it says "«оценка» in one rationale". The only occurrence in the set is «оценки» in the explanation of exercise 17, listing-te-good-view (grammar/listing-and-examples.json:1590), not in a rationale.
  - Fix: "in one explanation".
  - Confidence: high.

Optional:
- O1, #17 (grammar/listing-and-examples.json:1590): «いい здесь образуется от основы よい» is loose wording. Suggested: «て-форма いい строится от よい: よくて …».
- O2, #4–6 (lines 689, 761, 832) and #29–30 (lines 2543, 2630): «одно か» can read as «один か». Suggested: «само по себе か» or «か без второго варианта».
- O3, #13–15 instructions (lines 1269, 1350, 1432): «без вежливого или расширенного окончания со связкой» faithfully renders EN "not a polite or expanded copular ending" but is opaque to a beginner. Naming the excluded endings by example would help. I did not establish which forms EN means, so this is not a finding.
- O4, #34 gloss (line 3053): «пустеть; здесь — お腹がすいた: проголодаться» quotes が, while the prompt has お腹もすいたし. «здесь — お腹がすく: проголодаться» avoids the mismatch. This does not disclose anything: the gloss explains vocabulary, not the し relation.

Limits:
- Inherited fixed-order and label limits come from the EN design. The scope record lists them, and I do not count them as findings:
  - the たり option labels print し and て/で forms;
  - the #11 option label 休みだし precedes #14, whose answer is 休みだし;
  - the し clauses of #13–15 are rendered as reasons before the #33–34 meaning items;
  - the labels and definitions of the meaning items are visible before every answer;
  - nouns are shared across items (静か, パン, 休み);
  - the #29 explanation lists でも, など and とか before #30;
  - paired meaning items share labels;
  - #1–3 and #4–6 reuse explanations.
- Two things checked and judged non-disclosing: the menu in the #26 instruction, and the #29 gloss «в приглашении», which restates the visible ませんか rather than cueing でも.
- No app, device or offline-reader rendering was checked.
- No external dictionary lookups: glosses were judged against EN glosses, the RU cards and the prompt context.
- The model family cannot be confirmed.

Vocabulary proposal:
- File: w25-review-proposal-001.json; 36 entries for listing-and-examples.json; 59,781 bytes; SHA-256 e4768ac3326f16482f7df19dd83ab739a1df684569f20f45f9a592cb3d8d0f91.
- Reviewer: "Copilot session 7617a471-e400-43d9-9455-f342518a8daf (independent W25 learner-content review)". Each entry has its own notes.
- Verification on a temporary full copy of ffc0e30c ([local temporary path]), materialized with read-tree and checkout-index because git archive omits the export-ignored tools/ and docs/:
  - `tools/grammar_vocabulary.py apply --proposal` exited 0, and `check --require-complete` exited 0 with "Vocabulary coverage: 227/227 reviewed prompts; stage=pilot";
  - after apply, the SHA-256 of grammar/listing-and-examples.json was unchanged (93ab74e08b976cc50c2c2d3564889f7837d9641381b4af1c137c158306110a76);
  - the 191 existing records were unchanged;
  - all 36 new records equal EN d63eadf in exclusions and promptSha256. vocabularySha256 differs, as expected, because the RU glosses differ.
  - The copy was deleted afterwards.
- The proposal records the ffc0e30c snapshot only. It is not an approval of a corrected successor: any change to a gloss or the exercise context needs a fresh review.

Model: model unknown (Auto mode).
```
