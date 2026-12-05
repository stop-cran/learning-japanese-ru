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

Reviewer: the same native nested read-only app session as [review 001](259-words-batch-98-w4-independent-review-001.md) and [recheck 001](259-words-batch-98-w4-independent-recheck-001.md) ("W4 B259 independent review"); the underlying model was selected by Auto mode and is not identified.
Recheck target: RU `770c55b1cbd09d64cab215c6aacae71255de4bd4`, the commit that added this receipt while this section still said the recheck was pending. The report below is reproduced as returned.

## Recheck report

Snapshot: 770c55b1cbd09d64cab215c6aacae71255de4bd4; parent aeaeee40dff3c1b41488eda80c5ed7bfa84c3fde. EN target: d63eadfadc0f2615c8266870c5c8a3d61ddf273f. Immutable Git objects only; no uncommitted changes included.
Scope: Independent read-only recheck of exactly the seven changed paths: words/採る.md; manifest.json; docs/translation-tracking.json; docs/translation-progress.json; docs/FULL-TRANSLATION-PLAN.md; docs/translation-batches/259-words-batch-98-reviewed-source.json; docs/translation-batches/259-words-batch-98-w4-self-review-fix-001.md. Read the full RU/EN 採る cards, the full new receipt and all changed lines. Checked the cited 埋める:48 construction and the specified historical receipt ranges. The acceptance commit itself and the rest of the PR were not re-reviewed. Reviewer model: Auto mode; the concrete underlying model is not known.
Fresh byte/record checks: 採る differs from its parent by exactly the one sentence replacement at line 49; every other card byte is unchanged. Its new raw and LF-normalized SHA-256 both equal 121ef004dce6edeed645a524eab07d206df48ad50de2aaf86f94d7254bad017b; Git blob is 4b740dc476b9b5f4ca65182bfbd7bc8f8f7765be. The receipt's old/new card hashes, blob IDs, manifest raw hashes and versions all match the objects. The new manifest raw SHA-256 is e925a8644f843f3c301e0a0bf9387607beca078dffeae2736d27709db42bd009. Only its 採る hash and contentVersion change; version recomputes to c951fee5ccd73cc8, with 5,884 files entries retained.
Structured comparison confirms that tracking changes only 採る's three RU hashes, the appended receipt evidence and adaptation note. Progress changes only 採る's two hashes/evidence and russianContentVersion. Recounted statuses match the unchanged totals: 4,884 reviewed-current; 1,005 source-changed; 7 draft-reviewed-runtime-blocked; 1 draft-review-stale; 5,154 pending; total 11,051. The plan's B259 note agrees. The reviewed-source record changes only the appended evidence path and C1 wording, which attributes the finding to the author's self-review rather than independent review.
The superseded-values list matches reconciliation :11,67,92; intake :877-878,893,1199-1200; and recheck-001 :13. Those historical files remain byte-identical to the parent. All five relative links in the new receipt resolve. Its pending independent-report section is expected at this snapshot.
Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN
Findings:
- C1 — resolved; reported severity medium; Russian comprehensibility; words/採る.md:49. The previous «Употребление определяет дополнение» permits an object-first intended reading but also the natural subject-first reading that reverses the relationship. «Употребление определяется дополнением» removes that role ambiguity: употребление is what is determined, while instrumental дополнением identifies what determines it. This agrees with EN :49-50, «The object identifies the use», and the proposal, sample and hiring uses explained at RU :16-26. It does not introduce a new Japanese rule. The same passive construction is present at words/埋める.md:48. The exact one-sentence diff preserves all Japanese text, readings, examples, title, front matter, exclusions and links. Evidence: direct RU/EN reading plus byte comparison against the parent. Confidence: high.
- No new defect was found in the seven-path delta or the checked receipt claims. The hash/evidence updates consistently identify the corrected card; older review results remain tied to their historical snapshots rather than being retroactively rewritten.
Optional: none. Keeping 種 and 素直 as separate follow-up work is appropriate for this bounded fix; neither card was reviewed here.
Limits: CLEAN applies only to this delta and the stated evidence, not the whole PR, corpus or acceptance commit. The author-reported validator, 125-test, budget and serial-execution results were not rerun or independently traced; no reviewer execution of them is claimed. The author's self-review process/verdict, commit signatures and delivery of the out-of-scope follow-up were not independently audited. Manifest verification covers the changed card hash, unchanged mapping comparison and recomputed mapping digest, not a fresh hash audit of every other payload. No app/device, native-speaker, learner-outcome or release approval is implied. This report reviews 770c55b1 only; appending it in a future commit is outside the checked snapshot. No checkout, edit, push, GitHub comment, additional agent or worker was performed.

## Author disposition

- C1: resolved; no further change.
- Optional: none was raised. 種 and 素直 stay a separate follow-up, as [Out of scope](#out-of-scope) says.
- The report reviews `770c55b1` only. The follow-up commit that reproduces it changes this receipt only from [Independent recheck](#independent-recheck) onward and appends one sentence to `qualifiedVerdicts.content` in the [reviewed-source record](259-words-batch-98-reviewed-source.json).
  No card, manifest, tracking or progress byte changes; the four checks above were rerun on that commit's tree with the same results.
