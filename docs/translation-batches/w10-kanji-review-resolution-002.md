# W10 — resolution of the independent fix recheck

Date: 2026-12-05. Rechecked revision: `12020326885e8b9dbd6f5442c2864050e84271ef`. Review: [independent fix recheck](w10-kanji-independent-recheck-001.md). The W10 author adds this record in the acceptance commit. That commit changes only metadata: this record, the recheck, [author validation 002](w10-author-validation-002.json), the reviewed-source record, tracking and progress. This record supplements [resolution 001](w10-kanji-review-resolution-001.md), the signed [reconciliation](w10-kanji-reconciliation.md), the verbatim [initial review](w10-kanji-independent-review-001.md) and [author validation 001](w10-author-validation-001.json). None of them is rewritten.

## Finding

**Resolved by this record (erratum)** — low, record accuracy, `w10-kanji-review-resolution-001.md:8`. That line says "11 lines change beyond link wrappers". Its own list gives 14 lines:

- eight single lines: 仮:58, 房:53, 整:55, 敷:52, 斉:60, 斜:53, 献:61 and 脈:46;
- two in 挙: 62 and 64;
- four in 遣: 52 and 55–57.

The correct count is 14. The locations and descriptions in the list are right; only the count is wrong. The recheck found exactly these 14 lines by stripping the cohort link wrappers from the candidate and comparing it with the base.

## Optional point

**Qualified by this record** — record wording, `w10-kanji-review-resolution-001.md:13`. The sentence "dashes around items that became links change to commas" holds for 24 of the 25 cohort items newly linked in the ten W8 restoration lessons. The exception is 装 at `kanji/仮.md:58`, which keeps its dashes: «[装](装.md) — «наряд; снаряжение; притворяться» — пересекается…». On the same line, 借 and 許 use commas.

The Russian is correct either way, so the line is not restyled and no learner content changes. On 2026-12-05 at `12020326`, an author script listed the character after each of the 25 cohort links in these lessons: 24 are followed by a comma and one, 装 in 仮, by a dash.

## Other recheck notes

1. **Resolved** — the 幣:54 and 推:56 quotes. The recheck confirms the new wording and that the overlap claims still hold.
2. **Not changed** — the mnemonic and note quotes at 勧:25, 稚:55, 測:46 and 溶:22. The recheck finds each quote is the first segment of the current title and accepts them.
3. **Not changed** — the component glosses in 一致:28, 実施:25, 提出:27, 教授:28, 納得:28 and 紙幣:27. The recheck verifies that the target adds only the link wrapper on these lines.
4. **Resolved** — the 揚–登 pair. The recheck confirms the justification, the wording and that 揚 changes only at lines 14 and 53. Its scan found no other present card with «подним» in its title that needs the pair.
5. **Not adopted** — 童–幼. The recheck accepts the reason.
6. **Not adopted** — 普–布. The recheck accepts the reason.
7. **Not changed** — the half-width readings in 授業; outside W10.

## Scope of the recheck

The recheck checked the arithmetic of the 593 total but did not reproduce the acceptance dry run. The acceptance step in this commit derives the omissions from the trees. Its result:

- `omittedOptionalLinks`: 32 entries removed and 87 added (16 on existing cards, 71 on the new lessons), 593 in total;
- `omittedQuizExclusions`: 31;
- `omittedQuizReadings`: the four narrowed quiz readings (催 `quizKunyomi`, 勧 `quizOnyomi`, 阪 both).

The recheck did not review the content of [author validation 001](w10-author-validation-001.json); that record is author-mechanical only. [Author validation 002](w10-author-validation-002.json) records the author's checks at `12020326`. The checker and its tests are byte-identical to `b23057036`, so the negative control in validation 001 still applies.

## Correction to author validation 001

`w10-author-validation-001.json` gives its `date`, and the date in its negative-control `scope`, as 2026-12-06. The checks it records ran on 2026-12-05 (UTC+1): the record was committed in `f09cf98f9` at 2026-12-05T22:01:10+01:00. The correct date is 2026-12-05. Validation 001 stays as committed.

## English observations

None.
