# W17 recheck 002 findings: author dispositions

2026-12-07 · The rechecked snapshot is the records commit `8afefeb1df952a473f535d4248631a471c8f1355`; its learner
bytes are those of `0966d09c5d064f5a9d5a94e0627f518e0591efba`. The reviewer's report is the
[recheck 002 record](w17-words-independent-recheck-002.md). It found the learner bytes CLEAN on every facet and two
minor defects in the records, R1 and R2.

The final learner revision is `f7aa756804d02a7053b5fd8bfb4e3e43444f850c`. It changes only lines 4 and 12 of
`words/ダブル.md`, the title and heading, and regenerates `manifest.json` in the same commit. No other lesson, existing
card, the [status register](w17-status-edits.json), the [checker](w17-closure-check.py) or the tests change.
[Candidate output 003](w17-closure-candidate-003.json) is the checker result on that revision: 0 errors, and decisions
author 60, wrap 16, restore 3. It differs from [candidate output 002](w17-closure-candidate-002.json) only in its
`revision` and the `ruRaw` hash of `words/ダブル.md` (`781aff6b…` → `d28c8caa…`). The [intake](w17-words-intake.json)
and candidate outputs 001 and 002 describe earlier bytes and are left unchanged. The intake's ダブル title and Russian
hashes are those of `bd72827b`. Where they conflict with this record, this record applies.

| Finding | Status | Change | Evidence |
|---|---|---|---|
| R1: [resolution 001](w17-words-review-resolution-001.md) cites the overlap rule by stale line numbers | resolved | The citation now links the [reconciliation's section](w17-words-reconciliation.md#russian-title-overlap-scan) by its heading, "Russian-title overlap scan", not by line numbers. | The paragraph the [reconciliation](w17-words-reconciliation.md) gained for the revised learner revision shifted the section; a heading does not shift. |
| R2: `0966d09c` carries a stale manifest | resolved in the record; not repeated | Resolution 001's validation bullet now says that the regenerated manifest (content version `544093d29f75ebd7`) is committed in `8afefeb1`, while `0966d09c` keeps the manifest of `8aed8823` (`ac7be2dbde03ab8d`). The author's recheck request wrongly called `8afefeb1` records-only with an unchanged manifest. The final learner commit `f7aa7568` carries its own regenerated manifest (content version `05f8b67ed543dd8b`). | `git show f7aa7568 --stat` lists `words/ダブル.md` and `manifest.json`; `tools/build_manifest.py` run twice on that tree gives identical output. |
| O4 remainder: the ダブル title does not name the double room | adopted | Title and heading «двойной; двуспальная кровать или номер в отеле» → «двойной; двуспальная кровать или номер с ней». | Target title "double; double bed or room". Body line 23 already says «двуспальной кровати или номера с ней». Of the reviewer's two suggestions this one is shorter and does not repeat «двуспальн». |
| Review 001 omits the suggested wordings for O1–O4 | adopted | [Review 001](w17-words-independent-review-001.md) now quotes each suggestion as the reviewer gave it. | The reviewer's original report. |
| Review 001's CLEAN caveat adds "learning-effectiveness" | adopted | The caveat now says only that no native-speaker naturalness is claimed, as the reviewer did. | The reviewer's original report. |
| Credit the reviewer on O3 | adopted | Resolution 001's O3 evidence says that the adopted body wording is the reviewer's suggestion, verbatim. | The reviewer's original report. |
| Record the class O stop list | adopted | The reconciliation's class O rule now lists the stop words verbatim. | The scan script's stop set, unchanged since the first scan. |

## Title overlap after the new ダブル title

The stop list contains «в», so the reviewer's condition on the class O count holds for `0966d09c`. The author reran
the declared scan on the final titles with the same rule and stop list. It gives 575 pairs, 81 guarded and
494 unguarded, and no conflict. Classes S, SA, SE, A, B and R are unchanged: S 11, SA 5, SE 2, A guarded 8,
A unguarded 5. The nine earlier rows with ダブル change only their title text. One row is new: ダブル/下宿
(«съёмная комната; проживание в ней»), class O, unguarded. It shares only the pronoun «ней», which is not in the stop
list. A double bed or room is not a plausible answer for a rented room, nor the reverse, so the row needs no guard.
The reconciliation now gives these figures.

## Validation of the final learner revision

- Checker on `f7aa7568`: exit 0, no errors; 60 author, 16 wrap and 3 restore. The checker (SHA-256 `fef7f4d6…`) and
  `tools/test_w17_closure.py` (`6463507b…`) are unchanged, so mutation campaign 001 still applies.
- All 234 tests, including the 17 W17 closure tests: OK.
- `tools/validate.py`: 0 errors. `tools/build_manifest.py` twice: identical output, content version `05f8b67ed543dd8b`,
  committed in `f7aa7568`. `tools/check_content_budget.py`: 6,631 files, 6,640 entries, 19,601,090 retained bytes,
  within every limit. That is 8 bytes fewer than on `8afefeb1`, from the shorter title on two lines.
- The two changed lines contain no absence marker.

The reviewer's recheck of this revision is [recheck 003](w17-words-independent-recheck-003.md).
