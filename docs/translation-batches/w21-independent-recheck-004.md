# W21 independent recheck 004, 2026-12-08

**Snapshot:** learner and records commit `43a1d11e11482f2dc34ea98f89285c8f8039f6cd`, compared with the previously rechecked `327699bff41ed50d96d5f6f47915bbb84547783a`. Base `5e043d0bb79ddc01fb85cff6660abe284e3167b2`; English target `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

The same reviewer session (`c1188a8f-de0a-42a2-9834-0216804e74ed`) did this recheck; no model or model family is attributed. Its scope is the complete delta of fix round 004 and both role exercises in full, including their lexical hints, card examples, options, evidence, explanations and rationales. It checked them with choices hidden and shown, in authored order between the preceding duration task and the following library task. It compared all 64 exercises with recheck 003: only the two pre-answer translation fields changed, and prompts, keys, accepted spellings and option labels also match EN. The article, the inbound files, the cards, the checker and the mutation record had no delta; the report says this was not a second full reading of them.

It gave correctness, coverage and Russian comprehensibility CLEAN. It reported F2 and F9 resolved, found no new fixable defect in the changes and listed no optional point.

Its proposal 004 is a new untracked file with 64 entries (59,210 bytes, SHA-256 `8352be4dca4cd6c9b3cd9f23b24247b83432dcf17eaa007de625cb0f215ebc34`). The report states that all 64 hashes match, that only basic-topic-book-object and basic-included-fish-object changed since 003, that every prompt reconstructs with one isolated blank and that all 159 spans match: 99 retained links, 51 omitted and nine never linked in EN.

## Author disposition

- **No learner change was needed.**
- **Proposal 004: applied** to `docs/grammar-vocabulary-review.json` with `tools/grammar_vocabulary.py apply`; `check --require-complete` then reported 131 of 131 prompts reviewed. [Resolution 002](w21-review-resolution-002.md) records the checks.
- **Shared facet label:** the report notes that a reader showing the shared facet label, which is about direct objects, before an attempt would give an extra cue. This is kept as a limit: W21 checked no reader or device presentation.

## Request and report

The recheck request the author sent was 3,385 UTF-8 bytes with LF line ends and no final newline (SHA-256 `f79b9f26e7d6f7b0a8d0ecfe1f49b800c506de145c3bb48bc95fc54be40ba919`); it contains no local path.

The report below is the text the reviewer sent, as received. It sits in a fenced text block, so GitHub shows it as sent instead of rendering it as Markdown; the fence lines are not part of the text. It contains no local path and nothing is replaced. It is 3,675 UTF-8 bytes with LF line ends and no final newline (SHA-256 `f4dac252f530f1150a692325fe26584c6d772902531242eb32c10d53960079ea`). This is a hash of the author's saved copy, not of the bytes the reviewer session returned over the app channel.

````text
Snapshot: W21 recheck 004, RU 43a1d11e11482f2dc34ea98f89285c8f8039f6cd; direct parent 327699bff41ed50d96d5f6f47915bbb84547783a; EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f. Reviewer: Copilot session c1188a8f-de0a-42a2-9834-0216804e74ed; model unknown. No tracked changes.

Scope: Read the complete delta and both role exercises, including their lexical hints, card examples, options, evidence, explanations and rationales. Checked them with choices hidden and shown, in authored order between the preceding duration task and the following library task. Compared all 64 exercises with 003: only the two pre-answer translation fields changed. Prompts, keys, accepted spellings and option labels also match EN. The article, inbound files, cards, checker and mutation receipt have no delta; this was not a second full reading of those materials.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN in this recheck. F2 and F9 are resolved. No new fixable defect found in the changes.

F2 — resolved; high confidence. At grammar/basic-particles.json:3981–3984, «Друг показывает вам книгу» introduces the referent of この本. The local gloss 本 = «книга» identifies that same thing, not its role in the speaker’s reply. The book is the object of *showing* in the Russian scene; the learner has to interpret *reading* in この本は読みました. The instruction does not say who read what. At lines 4044–4047, «У тебя на обед был только суп?» makes 魚も食べました a natural reply about an additional food, rather than a report that a fish also ate. It does not mention fish or echo the definition of 対象. Был agrees with суп, not the speaker. Both instructions give the same three generic role definitions without a book/fish parenthesis; showing the options adds only the Japanese labels. The completed translations and the explanations of は and も remain after the answer. In authored order the book feedback teaches the object pattern but does not state the fish sentence or assign 魚 its role. These are related practice items, not two independent demonstrations of learning. The four head/modifier fixes from 003 are unchanged.

F9 — resolved; high confidence. docs/translation-batches/w21-grammar-scope.json:1479,1484–1485 distinguishes the superseded fish cue from both current cues. Its corrected number matches the immutable checker and EN/RU field values: eight evidence/rationale fields lose one Japanese run each; two explanation fields lose two each. That is ten field exceptions and twelve dropped occurrences. Both revised instructions preserve 対象/たいしょう, 主語/しゅご and 場所/ばしょ. No new exception was needed.

Vocabulary proposal: w21-review-proposal-004.json, 64 entries, SHA-256 8352be4dca4cd6c9b3cd9f23b24247b83432dcf17eaa007de625cb0f215ebc34. I reopened every context hash and span from the written proposal against the pinned Git object. All 64 hashes match; only basic-topic-book-object and basic-included-fish-object changed since 003. All full prompts reconstruct with one isolated blank, and all 159 spans match: 99 retained links, 51 omitted links and nine spans never linked in EN. The proposal was not applied.

Optional: none. Limits: this is a content/data verdict, not a device, native-speaker or learner-outcome test. The shared facet is explicitly about direct objects; a reader displaying its label before an attempt would provide that extra cue. No such device presentation is claimed here. The snapshot closure checker returned no errors without ledger mode. No acceptance, publication or PR action.
````
