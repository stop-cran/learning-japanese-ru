# W8 PR-review corrections

Author evidence recorded on 2026-12-05 for findings on
`e1eeebbf2f9bcf9d5c957ffd9bbc3b161197d7ac`. This record does not replace the
independent review, its fix recheck, hosted checks, or publication evidence.
The earlier signed reports and receipts remain unchanged.

## T1: protect the executable closure proof

The test-review seat found that the new proof's rejection branches had no
regression tests. Its successful run on valid W8 content did not exercise
those branches. This is a missing-test finding, not a demonstrated defect in
the reviewed learner bytes.

`tools/test_w8_closure.py` now runs the actual checker against small temporary
Git repositories containing separate baseline and source commits plus current
RU files. Git tree/blob reading, path resolution, metadata parsing and the
proof itself are not mocked. Only the batch's root, revisions, cohort and
reconciliation set are bound to the fixture. Synthetic fixtures are not
semantic-review evidence.

The valid case includes a sibling word link with the same label as the added
kanji link. Twelve invalid cases cover non-wrapper edits, missing links,
changed example layout, edits to a deferred card, unexpected baseline state,
a missing lesson, raw stroke-byte drift, Japanese metadata drift, a missing
retained exclusion, and omission of an available source link.

Author execution:

- Removing all nine `result["errors"].append(...)` statements in an in-memory
  copy of the checker produced 12 expected assertion failures and zero errors.
- Removing each statement separately also produced the expected failures:

| Checker line at the reviewed revision | Guard | Assertion failures |
|---|---|---:|
| 128 | Reconciled links or examples | 2 |
| 132 | Deferred source-changed card | 1 |
| 135 | Baseline status or pre-existing cohort link | 2 |
| 154 | Wrapper-only bytes or target counts | 2 |
| 161 | Missing lesson | 1 |
| 199 | Raw stroke identity | 1 |
| 201 | Preserved Japanese metadata | 1 |
| 203 | Retained source exclusions | 1 |
| 206 | Available source links | 1 |

- With the original checker, `python -X utf8 -B -m unittest discover -s tools -p test_w8_closure.py`
  passed all four tests in 7.252 seconds. The production proof file was not
  edited by either mutation run. The standard `tools` test discovery includes
  these cases; no skip, exclusion, or new CI threshold was introduced.

## W8-P1: optional inventory-surface clarification

In `w8-kanji-bookkeeping-recheck-001.md`, the delivered report's phrase
`runtime 11051` means the **pinned target English inventory**, not published RU
content. That target inventory includes 4,980 pending entries. The RU candidate
has 6,064 manifest file-map entries, three image entries and two scene catalogs,
and 6,069 adopted tracking entries. These are different counting surfaces.

This dated clarification makes that surface explicit without changing the
transcribed report or the generated report's field names. The recorded
checkpoint remains not ready, its authority remains null, and the accepted
work remains qualified source progress only.

The challenger noted that the original bullet already names the EN revision
range. The clarification is therefore optional, not a required fix or a new
publication gate.

## Proof-input binding

The challenger also asked whether uncommitted files could affect the proof:
the checker intentionally reads current RU files, not a candidate commit.
The author bound the saved proof output to `e1eeebbf` separately: all 187 input
raw hashes (127 inbound cards, 30 new lessons and 30 strokes) match that Git
tree and the working files; all 105 referenced availability inputs match the
tree. The `kanji`, `words` and `strokes` file sets contain exactly the same
6,039 paths, with no extra or missing file. No affected proof input was found.
This is a snapshot check, not a claim that the checker prevents later edits.

## Unchanged boundary

No learner text, stroke bytes, validator behavior, manifest, tracking values,
source-acceptance scope, device/media permission, pilot reference, or ordinary
Russian activation changes in these corrections. Current-head checks and the
independent test-seat recheck are separate evidence recorded by the run before
publication; this author record does not assert their result in advance.
