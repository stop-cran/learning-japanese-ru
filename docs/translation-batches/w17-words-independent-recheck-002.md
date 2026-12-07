# W17 independent recheck 002 — 2026-12-07 UTC

**Snapshot:** records commit `8afefeb1df952a473f535d4248631a471c8f1355`, learner commit `0966d09c5d064f5a9d5a94e0627f518e0591efba`, compared with the previously reviewed `8aed88235b0320c8ae25f15e6951e40a2b55a260`. Base `c53399a1f20d292737f01e397f47ac5fce537ac4`; English target `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

The same read-only native reviewer session that wrote the [initial review](w17-words-independent-review-001.md) did this recheck in Auto mode; no model or model family is attributed. Its scope is the delta from `8aed8823` to `8afefeb1`: the learner fixes in [resolution 001](w17-words-review-resolution-001.md), the records, and the manifest. It also rescanned the title overlap for ダブル. It found no learner defect. Its two findings, R1 and R2, concern the records only.

## Author disposition

**R1 (minor; records): accepted and fixed.** [Resolution 001](w17-words-review-resolution-001.md) now cites the overlap rule by the heading of the [reconciliation's section](w17-words-reconciliation.md#russian-title-overlap-scan), not by line numbers.

**R2 (minor; records and process): accepted and fixed.** Resolution 001 now says that the regenerated manifest is committed in `8afefeb1` and that `0966d09c` keeps the manifest of `8aed8823`. The author's recheck request was wrong to call `8afefeb1` records-only. The final learner commit `f7aa756804d02a7053b5fd8bfb4e3e43444f850c` carries its own regenerated manifest, so the mismatch does not recur.

**Optional ダブル title: adopted** in `f7aa7568` as «двойной; двуспальная кровать или номер с ней».

**Other optional points: applied.**

- [Review 001](w17-words-independent-review-001.md) now quotes the suggested wordings for O1–O4, and its CLEAN caveat follows the reviewer's words.
- Resolution 001 credits the reviewer for the O3 wording.
- The [reconciliation](w17-words-reconciliation.md) lists the class O stop list. The list contains «в», which meets the condition in the report's Limits.

[Resolution 002](w17-words-review-resolution-002.md) gives each change, the rerun overlap scan (575 pairs; the one new row, ダブル/下宿, is class O and unguarded) and the validation of `f7aa7568`.

The report below is the text the reviewer sent, as received. It sits in a fenced text block, so GitHub shows it as sent instead of rendering it as Markdown; the fence lines are not part of the text. The only change is that one local path is replaced by `[local temporary path]`. Before that replacement the text is 7,930 UTF-8 bytes with LF line ends and no final newline, the size [recheck 003](w17-words-independent-recheck-003.md) gives for the sent text. The "7,884 bytes" in its first line is the reviewer's own figure and is kept as sent. Commit `0ef014d2` embedded a condensed rendering here and called it verbatim; recheck 003 found this (R3), and this record now carries the received text instead. [Recheck 004](w17-words-independent-recheck-004.md) compared it byte for byte with the reviewer's session log.

````text
W17 recheck report (read-only; 7,884 bytes):

Snapshot: RU 8afefeb1df952a473f535d4248631a471c8f1355 (records head; local, not pushed). Its learner bytes are those of 0966d09c5d064f5a9d5a94e0627f518e0591efba. Previous reviewed head 8aed8823 (learner bytes bd72827b); EN target d63eadf. No uncommitted content is included.

Scope:
- Diffs:
  - 8aed8823..0966d09c changes only 7 words/ files (9 insertions, 9 deletions); no manifest, existing card, register, checker or test change.
  - 0966d09c..8afefeb1 changes 4 records and manifest.json.
  - No other learner content changed between 8aed8823 and 8afefeb1.
- Every changed line was read against EN d63eadf (Git objects): めまい 16 and 25 (EN 16, 27-28); 列島 18; テーマ 27; よこす 16 (EN 16-17); シャッター title, 16 and 33; 代名詞 21 and 35; ダブル 4 and 12, plus body lines 21, 23 and 35 (EN 46-47).
- Records read in full: w17-words-review-resolution-001.md (46 lines) and w17-words-independent-review-001.md (66 lines), the latter compared with my original report text. Also read: reconciliation lines 18-22 (new) and 62-95, candidate 002 against 001.
- Scripts, run in a temporary detached worktree [local temporary path], since removed and pruned:
  - Checker --revision 0966d09c: exit 0; author 60, wrap 16, restore 3; errors []. My regenerated output is byte-identical to w17-closure-candidate-002.json. Its diff from 001 is the revision plus 7 ruRaw lines.
  - Checker SHA-256 fef7f4d6..., test 6463507b..., as the resolution states.
  - At 8afefeb1:
    - 17 W17 tests OK; full discover suite 234 tests OK;
    - validate.py 0 errors (also 0 at 0966d09c);
    - check_content_budget exit 0 (6631 files, 6640 entries, 19601098 retained, 19619262 inflated bytes);
    - build_manifest reproduces the committed manifest (contentVersion 544093d29f75ebd7).
- ダブル title rescan with my own script over 4822 word titles at bd72827b and 0966d09c:
  - S/E/A rows: または A (one of the 5 unguarded A rows already reported) and ベッド A (guarded). Same before and after.
  - R row: 倍 («вдвое» in the ダブル body), guarded by the target exclusion. Unchanged.
  - B: none.
  - O: ダイヤル, ナンバー, 番, 番号, 番地 («номер») and 寝台 («кровать»). Same six before and after.
  - Total 2 A + 1 R + 6 O = 9 rows, consistent with the resolution's "nine rows with ダブル".
  - The new token «отеле» does not equal ホテル «отель» or ボーイ «отеля». No new title is a plausible correct answer for another card, or the reverse.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN; records NEEDS FIX (minor; R1, R2 below).

Findings (statuses of my initial findings):
- F1 resolved. めまい:16 «ощущение вращения, покачивания или лёгкости в голове» is grammatical and faithful to EN "a sensation of spinning, swaying, or becoming light-headed".
- F2 resolved. 列島:18 «Я посмотрел на Японский архипелаг на карте.» is natural; the two «на» now have different functions.
- F3 resolved. テーマ:27 «Это заимствование из немецкого *Thema*, записывается катаканой.» is grammatical and faithful.
- O1 resolved. めまい:25 «Запоминайте чтение целиком и не придумывайте для него регулярное сочетание онных чтений.» matches EN 27-28.
- O2 resolved. よこす:16 «…в сторону говорящего или его круга» matches EN "toward the speaker or the speaker's side" and removes the repetition. The direction toward the speaker is kept.
- O3 resolved. シャッター:16 «защитная штора (часто рольставня)». The title «затвор фотоаппарата; рольставня» is kept, which is consistent with line 33 and the EN title.
- O4 partially resolved. ダブル:4/12 «двойной; двуспальная кровать или номер в отеле» removes the bare «номер». The title still does not say "double room": «двуспальная» does not carry over to «номер». The body (21, 23) is clear, and line 35 follows EN 46-47. The remainder is optional.
- O5 resolved. 代名詞:21 «олицетворением» is consistent with line 35.
- O6 optional: declined, and the reason is defensible.
- O7 optional: pre-existing, deferred.
- O8 withdrawn: hypothesis only, no change needed.
- No Japanese text changed in any of the 9 edited lines. No new learner prose says a card or question is absent or disabled.

New findings:
- R1; minor; records; w17-words-review-resolution-001.md:31.
  - Defect: the line cites the overlap rule as "[reconciliation](…) (lines 64-88)". In the reconciliation at 8afefeb1, lines 62-64 are the collision table; the scan section is lines 71-94 (rule bullets, with O at 87). The added paragraph 18-22 shifted it.
  - Fix: cite lines 71-94, or the heading "Russian-title overlap scan".
  - Evidence: git show 8afefeb1:docs/translation-batches/w17-words-reconciliation.md. Confidence: high.
- R2; minor; records/process; w17-words-review-resolution-001.md:40 and your recheck request.
  - Defect: 0966d09c commits a stale manifest (contentVersion ac7be2dbde03ab8d, blob f1e23a36; regenerating there changes 16 lines). The regenerated manifest (544093d29f75ebd7, blob 5d5b90b7) is committed only in 8afefeb1. Your message called 8afefeb1 "records only … manifest.json unchanged", which is inaccurate. The resolution says build_manifest output is 544093d2 but does not say which commit carries it.
  - Consequence: a reader checking out 0966d09c, the revision candidate 002 names, gets a manifest that does not match its content. validate.py still reports 0 errors there. The final head is consistent and reproducible.
  - Fix: state that the regenerated manifest is committed in 8afefeb1, or fold it into the learner commit before merge.
  - Evidence: manifest blobs and versions at 8aed8823, 0966d09c and 8afefeb1; build_manifest on both commits. Confidence: high.
- Review-001 faithfulness: faithful.
  - Verdicts, F1-F3 with fixes, positives, existing-card results, record counts, title and exclusion analysis, O1-O8 and limits match my report.
  - No model is attributed.
  - Nothing is added, dropped or misattributed beyond the optional notes below.
- Resolution accuracy: quotes, old and new texts, statuses, EN line references, the 574 pairs and classes claim (conditional; see Limits), the 234 tests, budget, manifest version and checker/test hashes are accurate, apart from R1 and R2.

Optional:
- ダブル title: «двойной; двуспальная кровать или номер с ней» or «…номер с двуспальной кроватью» would name the room sense in the quiz label.
- Review-001 omits my suggested wordings for O1-O4.
- Review-001's CLEAN caveat adds "learning-effectiveness"; I said only that no native-speaker naturalness was claimed. Harmless and conservative.
- O3's evidence column could credit the reviewer, since the adopted wording is the suggested one verbatim.
- Record the stop list used for class O in the reconciliation (line 87 says only "outside a stop list").

Limits:
- The O-count equality holds only if «в» is a stop word; otherwise the new title adds about 257 O rows sharing «в», none a plausible answer. R rows were computed only for ダブル.
- The absence-marker scan was not rerun beyond reading the 9 changed lines.
- No live dictionary fetch; no Japanese text changed.
- Mutation campaign not rerun; its applicability is accepted from the checker and test hash identity.
- No native-speaker or learning-effectiveness claim.
- 8afefeb1 is local only; push state and CI not checked.

Model: cannot be determined; Auto mode selects the model.
````
