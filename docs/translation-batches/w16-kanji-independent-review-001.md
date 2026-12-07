# W16 independent learner review, 2026-12-07

Public summary of the single read-only nested reviewer's initial review. Snapshot: RU `3a57a7f0d9142b79cdcf5de8f90d9269e85fa27c`, which contains the [initial learner candidate](w16-kanji-reconciliation.md) `1836d7fdd9d4fa3750da5c87a259652d8ff80346`; the later commits change only the checker, tests, candidate and validation JSON, record and manifest. Base: `e050b0a70668a03d048521506613af7f7b25ed3f`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes every correction. The author's response is in the [resolution](w16-kanji-review-resolution-001.md).

The reviewer, a native nested app session, returned two reports on this snapshot: an initial one and a replacement that supersedes it (below). It says the app's Auto model selection chose the model and that the actual underlying model cannot be determined, so this record does not attribute the report to a model or family. The reviewer read immutable Git objects and a temporary detached worktree of the snapshot, which it removed; it included no uncommitted content and made no repository or GitHub writes.

## Scope actually read

- **Records and tooling:** the complete reconciliation and status register; the W16 checker; the candidate and author-validation JSON for structure and counts. It ran the checker on `1836d7fd` (exit 0, no errors; author 37, copy-strokes 37, whole 23, wrap 96, restore 22, defer 2), the 19 W16 closure tests (OK, not read line by line) and `tools/validate.py` (0 errors).
- **37 new lessons:** every line side by side with the target: titles, distractors including the 13 replacements, exclusions including Russian-only ones, the narrowed readings 結 ゆ.う, ゆ.わえる and 保 たも.つ, tables, explanations, words and visual notes. Readings and stroke counts against the target's capture (誰 身 結 保 派) and EDRDG KANJIDIC2 database version 2026-341 for all 37.
- **23 whole word reconciliations:** the base-to-snapshot diff, one link-only line per card, equal to the target's link-only delta; absent 証 基 検 標 独 deferred.
- **22 restore cards:** complete base-to-snapshot diffs; the five ruled lines (挙 60, 揚 50, 稚 54, 童 43, 贈 42) against the target bullets and base text; the other prose around every restored kanji.
- **96 wrap cards:** its own unwrap of all 97 cohort wrappers reproduced the base bytes; kanji/疲 and words/作る byte-identical with the deferral recorded.
- **Titles:** its own mechanical scan of 885 kanji titles reproduced the record's 12 flagged pairs, all guarded; a judgment-based neighbour review of the 37 new titles.

## Verdicts

| Facet | Verdict |
|---|---|
| Japanese correctness | NEEDS FIX (F1, minor) |
| Declared coverage | CLEAN, later withdrawn by the reviewer (below) |
| Russian comprehensibility | CLEAN within the read learner text |
| Records | NEEDS FIX (F1 undisclosed, F2) |

CLEAN is not a native-speaker or learning-effectiveness certification.

## Findings

- **F1 (minor; correctness).** `kanji/張.md:61`, `kanji/括.md:49`, `kanji/製.md:51` and `kanji/索.md:47` each listed exactly the base exclusions in a Russian-only sentence. After W16 restored 述, 結, 造 and 築, and 査, the sentences told the learner that the restored kanji was not excluded. The ruling covered only lines made false by a restored distractor, so these got wrappers only. Suggested fix: adapt each target sentence.
- **F2 (minor; records).** Reconciliation lines 178–179 said that 造/製 is explained in the 造 lesson and that 創 is named in neither body; the comparison is in `kanji/製.md:51`, which also names 創 as plain text.

## Optional points

- **O1:** 掃 «подметать; сметать» against 払 «платить; отряхивать». JMdict 払う lists the spelling 掃う and the sense "to brush off; to wipe away; to clear away; to dust off". Consider excluding 払 on 掃.
- **O2:** 毒 against 害: JMdict 毒 sense 2 "harm; evil influence"; the lesson itself contrasts 害. Optional exclusion.
- **O3:** 章 title «глава (текста); знак отличия» leans toward an award; «значок» matches words/章 and the target.
- **O4:** glosses of newly linked cohort kanji on existing cards differ from their new titles (for example 造 on 製); meanings are consistent and no rule requires identity.
- **O5:** weak target-inherited neighbours (派 against 組 and 団; 述 against 説; 税 against 料); no action.

## Limits stated in the first report

- KANJIDIC2 for 32 of the 37 kanji was checked against database version 2026-341, downloaded during review, not the 2026-11-02 snapshot that the lessons cite.
- Whole-word and wrap-card prose was not reread beyond the diff, which it verified mechanically as base bytes plus links.
- Raw identity of the 37 stroke files relied on the reproduced checker.
- The title review was judgment-based around the 37 new titles, not a pairwise semantic audit; quiz-pool behaviour was inferred from the format reference, not an app run.
- Mutation runs and historical replays were not rerun.

## Replacement report

After the first report, the reviewer said that its coverage CLEAN was premature: the 23 whole-word cards had been
checked only by diff, the tests run but not read in full, and the candidate and validation JSON read incompletely. It
then sent a replacement report on the same snapshot, which supersedes the first.

**Added scope.** The 23 whole words read in full beside the target, not only by diff. The complete W16 test file (503
lines), author validation 001 and all 217 rows of candidate output 001, with its 577 digest fields compared with Git.
All 5,647 titles (885 kanji, 4,762 words) compared with the new ones by exact string, segment and the E/A classes. Raw
equality of all 37 stroke files with the target, checked independently. Readings and stroke counts: 27 kanji found in
the target's pinned dictionary captures; 暴 築 島 祝 干 庁 掘 浴 皮 章 only against the live EDRDG file (database
version 2026-341, read 2026-12-07), against which all 37 were also checked. The reproduction in a clean detached
checkout gave the same results as before (checker exit 0, 19 tests OK, `validate.py` 0 errors).

| Facet | Verdict |
|---|---|
| Japanese correctness | NEEDS FIX (F4) |
| Declared coverage | CLEAN within the scope above |
| Russian comprehensibility | NEEDS FIX (F3) |
| Records | NEEDS FIX (F2, F5) |

- **F1 withdrawn.** The four sentences list part of the exclusions but do not say "only" or deny the others, so they
  stay true; no ruling is needed for them.
- **F2 (minor; records)** unchanged.
- **F3 (minor; Russian comprehensibility).** `words/結ぶ.md:38–40`: «Действие выбирает дополнение» easily reads as
  the reverse of the target's "The object selects the action". Suggested: «Какое действие имеется в виду, зависит от
  дополнения: …». The phrase is inherited from the base but is inside the whole-card scope.
- **F4 (medium; correctness).** This is O2 raised to a finding: 害 «вред» can be a correct answer for the new 毒 lesson,
  and neither side excludes the other. Evidence: Digital Daijisen 毒, character sense 2 「害を与える。ひどくそこなう」
  and the following entry's sense 2 「ためにならないもの。わざわいになるもの。害悪」; JMdict 毒 sense 2. Add 害 to 毒's
  exclusions only; the risk is directional.
- **F5 (minor; records).** Author validation 001 field `inboundCardsWithWrappers: 118` includes 混 and 溶, which gained
  no wrappers; 116 cards gained the 123 wrappers.
- **Optional:** O1, O3, O4 and O5 are not defects or acceptance conditions.

The reviewer's English observation: the target has the same 毒/害 overlap, with no exclusion on either side.

**Limits of the replacement report:** the semantic title review is not pairwise exhaustive; the old dictionary capture
is not confirmed for the ten kanji above; mutation runs and historical replays were not rerun; no app, device or stroke
animation review.

The added scope replaces three limits of the first report: readings now rest on the live EDRDG file only for the ten
kanji above, not 32; the 23 whole-word cards were read in full; raw stroke identity was checked independently, not
taken from the checker. The other first-report limits stand: wrap-card prose was verified only as base bytes plus
links, and quiz-pool behaviour was inferred from the format reference, not an app run.
