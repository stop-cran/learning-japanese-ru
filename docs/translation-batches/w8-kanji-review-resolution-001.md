# W8 — resolution of the initial independent review

Date: 2026-12-05. Reviewed candidate: `42681641aca705b9e2226480ce682b083126b54f`. Review: [initial independent review](w8-kanji-independent-review-001.md). This record is added by the W8 author in the commit that applies the fix below. It supplements the signed [reconciliation](w8-kanji-reconciliation.md) and the signed [intake](w8-kanji-intake.json); neither is rewritten. The intake keeps the candidate hashes of `kanji/献.md`; the bytes accepted later are bound by the reviewed-source record, not by the intake.

## Findings

1. **Resolved** — `kanji/献.md`, last paragraph of «Примечания». The English target (`d63eadf`, `kanji/献.md`, same paragraph) says that 建, 検, 今, 金 and 近, which can also read ケン or コン, "are never offered as wrong answers". That is a statement about how the app draws wrong answers. W8 did not test the app's option draw, so the Russian card does not repeat it. The candidate replaced it with a sentence that the reviewer found ambiguous («такое чтение нельзя считать неверным лишь потому, что оно принадлежит другому знаку»), and the reconciliation did not record the deviation. The card now says only what the lesson needs: «Другие кандзи тоже могут читаться ケン или コン, например 建, 検, 今, 金 и 近. Совпадение чтения не означает общего значения с 献.» It makes no claim about answer options. None of the five kanji is in this card's distractors or `quiz_exclusions`; that is unchanged. This record is the missing reconciliation entry.
2. **Optional, not adopted in W8** — quoted neighbour glosses. In 46 of 107 places the Russian text quotes a short contextual gloss of a neighbouring kanji that differs from that card's title (for example 文 «письменность» against the title «предложение; письменный текст»). The reviewer found every such gloss readable and none used to justify an answer guard; the guards and their reasons quote exact titles. Aligning all 46 would rewrite parts of many lessons without a learner defect, so W8 leaves them as they are. A later editorial pass can align them.

## Optional notes

- **Narrower tests.** The validator lines are a byte-identical port of the English checks, and the six English kanji-exclusion tests pass against it. W8 adds three focused tests for that rule; the reviewer confirmed that they fail against the base validator. W8 does not port the further English cases (alias key, exact case, non-list values, supplementary-plane noncharacter, preserved legacy keys). The removed Russian test asserted that the word-card exclusion rule did not apply to kanji cards: a kanji card with a repeated `quiz_exclusions` key passed. The port applies the rule to kanji cards, so that assertion no longer holds.
- **Own radical as distractor.** 犬 in 献 and 手 in 挙 are kept. Both are W8 replacements for distractors absent from the Russian set (独 and 掃); the English target does not use them. Each lesson names them as its distractors in the text.
- **改善 «кайдзэн».** The wording is present at the base and outside W8's change.
- **幹 line endings.** The English blob uses CRLF; the Russian card uses LF. The comparison is by LF-normalised text.

## English observation

The English claim in finding 1 is not verified either way: W8 ran no test of the app's option draw. It is passed to the program coordinator as an unverified observation, not as an English defect.
