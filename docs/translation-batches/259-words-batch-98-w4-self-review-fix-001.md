# B259 (words batch 98) — W4 self-review fix 001

Date: 2026-12-05. Wave W4 of [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7), ticket [#149](https://github.com/stop-cran/learning-japanese-ru/issues/149), PR [#150](https://github.com/stop-cran/learning-japanese-ru/pull/150).
Finding source: the author's Full ada-review-pr self-review of PR #150 at head `aeaeee40dff3c1b41488eda80c5ed7bfa84c3fde` (the acceptance commit), target main `35cfcc552bd4236db99fdd6a7c7795d26030976f`.
Its verdict was "safe to approve", with one medium, non-blocking finding, C1, fixed here.
The self-review is the author's own review, not independent review evidence.

## Finding C1 and fix

- Location: `words/採る.md:49`, the first sentence of «Оттенки значения».
- Problem: the sentence read «Употребление определяет дополнение.» Both nouns are inanimate neuter, so their nominative and accusative forms coincide.
  The default subject-first reading is "the use determines the object".
- Impact: that reading inverts EN d63eadf `words/採る.md:49`, "The object identifies the use.".
  It also contradicts the card's own lesson (:16-26 and :49-50): the object (предложение, образец, человек) selects the use.
- Fix: «Употребление определяется дополнением.» The instrumental passive has one reading.
  `words/埋める.md:48` uses the same construction: «Значение определяется дополнением: …».
- Only line 49 changed. The Japanese text, readings, examples, title, metadata, `quiz_exclusions`, links and the rest of the card are unchanged.

| Item | Before (`aeaeee40`) | After (this fix) |
|---|---|---|
| `words/採る.md` raw SHA-256 | `35e80f289a67e8d44462870a86412bc609ea2bd7a1d5fb18432b94b2f7d3ee07` | `121ef004dce6edeed645a524eab07d206df48ad50de2aaf86f94d7254bad017b` |
| `words/採る.md` Git blob | `4ee84964e6a8600a0a339bbb4e9380d0de8bc830` | `4b740dc476b9b5f4ca65182bfbd7bc8f8f7765be` |
| `manifest.json` contentVersion | `1781e913352fd676` | `c951fee5ccd73cc8` |
| `manifest.json` raw SHA-256 | `ab9b5bc35c2970c16c6779cafd3be8427c63dba16979563f69f5f5b3311b79ba` | `e925a8644f843f3c301e0a0bf9387607beca078dffeae2736d27709db42bd009` |
| `manifest.json` `files` entries | 5,884 | 5,884 |

## Records updated

- `manifest.json`: rebuilt with `tools/build_manifest.py`; only the 採る hash and contentVersion changed.
- `docs/translation-tracking.json`: the 採る record's three RU hashes now equal the new raw bytes.
  This receipt is added to its `reviewEvidence`, and an `adaptations` note records the C1 change.
- `docs/translation-progress.json`: regenerated. Only the 採る hashes and evidence list and `russianContentVersion` changed.
  Status totals are unchanged: 4,884 reviewed-current / 1,005 source-changed / 7 reviewed runtime-blocked / 1 draft-review-stale / 5,154 pending of 11,051.
- `docs/translation-batches/259-words-batch-98-reviewed-source.json`: this receipt is added to `reviewEvidence`, and `qualifiedVerdicts.content` records C1.
- `docs/FULL-TRANSLATION-PLAN.md`: the B259 status note now cites manifest `c951fee5ccd73cc8` and links this receipt.

## Point-in-time values superseded

The earlier signed receipts stay unchanged as history. For the merged tree, this receipt supersedes:

- [reconciliation-001](259-words-batch-98-reconciliation-001.md) :11 and :92, content version `1781e913352fd676`, and the `words/採る.md` row at :67 (`35e80f289a67e8d4`);
- [intake](259-words-batch-98-intake.json) `candidateValidation.contentVersion` and `manifestRawSha256` (:877-878), the build summary (:893), and the 採る `candidateGitBlob` and `candidateRawSha256` (:1199-1200);
- [recheck-001](259-words-batch-98-w4-independent-recheck-001.md) :13, contentVersion `1781e913352fd676`, which is correct for `f4d07d27`.

## Out of scope

The self-review's challenger found the same object-first order in two cards that this PR does not touch:

- `words/種.md:40`: «Значение подсказывает соседнее существительное.» (Batch 198, `174d0cca`);
- `words/素直.md:24-25`: «Значение выбирает соседнее существительное:» (Batch 244 candidate, `c2159747`).

This wave does not change them; they are reported to the program coordinator as a follow-up.

## Checks

Run serially from the repository root on the tree of the commit that adds this receipt:

- `python -X utf8 -B tools/build_manifest.py`: exit 0, version `c951fee5ccd73cc8`; the rebuilt `manifest.json` has the raw SHA-256 above.
- `python -X utf8 -B tools/validate.py`: exit 0, "0 error(s)".
- `python -X utf8 -B -m unittest discover -s tools -p "test_*.py"`: exit 0, "Ran 125 tests", "OK".
- `python -X utf8 -B tools/check_content_budget.py`: exit 0, 5,898 files and 5,907 entries, the same counts as at `aeaeee40`.

These are author-run checks, not reviewer executions.

## Independent recheck

A recheck of the commit that adds this receipt was requested from the same native nested read-only app session as [review 001](259-words-batch-98-w4-independent-review-001.md) and [recheck 001](259-words-batch-98-w4-independent-recheck-001.md).
Its report will be reproduced here as returned, in a follow-up commit. Until then, this fix has no independent review.
