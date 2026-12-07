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

The report follows verbatim. It has no Markdown headings, so none are demoted. The only change is that one local path is replaced by `[local temporary path]`.

W17 recheck report (read-only; 7,884 bytes)

Snapshot: RU 8afefeb1df952a473f535d4248631a471c8f1355 (records head; local, unpushed), whose learner bytes = 0966d09c5d064f5a9d5a94e0627f518e0591efba; previous reviewed head 8aed8823 (learner bd72827b); EN target d63eadf. No uncommitted content included.

Scope: git diff 8aed8823..0966d09c = only 7 words/ files (9+/9-), no manifest/existing-card/register/checker/test change; 0966d09c..8afefeb1 = 4 records + manifest.json; no other learner change 8aed8823..8afefeb1. Read every changed line against EN d63eadf (Git objects): めまい 16,25 (EN 16, 27-28); 列島 18; テーマ 27; よこす 16 (EN 16-17); シャッター title,16,33; 代名詞 21,35; ダブル 4,12 + body 21,23,35 (EN 46-47). Records read in full: w17-words-review-resolution-001.md (46 lines), w17-words-independent-review-001.md (66 lines) vs my original report text; reconciliation lines 18-22 (new) and 62-95; candidate 002 vs 001. Scripts in temp detached worktree [local temporary path] (removed + pruned): checker --revision 0966d09c exit 0 (author 60, wrap 16, restore 3, errors []), my regenerated output byte-identical to w17-closure-candidate-002.json; diff vs 001 = revision + 7 ruRaw lines; checker SHA-256 fef7f4d6..., test 6463507b... as stated; at 8afefeb1: 17 W17 tests OK, full discover 234 tests OK, validate.py 0 errors (also 0 at 0966d09c), check_content_budget exit 0 (6631 files, 6640 entries, 19601098 retained, 19619262 inflated), build_manifest reproduces committed manifest (contentVersion 544093d29f75ebd7). ダブル title rescan with my own script over 4822 word titles at bd72827b and 0966d09c: S/E/A rows: または A (one of the 5 reported unguarded A) and ベッド A (guarded) - same before/after; R row: 倍 («вдвое» in ダブル body) guarded by target exclusion - unchanged; B none; O: ダイヤル, ナンバー, 番, 番号, 番地 («номер»), 寝台 («кровать») - same six before/after. Total 2A+1R+6O = 9 rows, consistent with resolution "nine rows with ダブル". New token «отеле» != ホテル «отель» / ボーイ «отеля». No new plausible-correct-answer title in either direction.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN; records NEEDS FIX (minor, R1-R2).

Findings (statuses of my initial findings):
F1 resolved: めまい:16 «ощущение вращения, покачивания или лёгкости в голове» is grammatical and faithful to EN "a sensation of spinning, swaying, or becoming light-headed".
F2 resolved: 列島:18 «Я посмотрел на Японский архипелаг на карте.» natural; the two «на» now have distinct functions.
F3 resolved: テーマ:27 «Это заимствование из немецкого *Thema*, записывается катаканой.» grammatical and faithful.
O1 resolved: めまい:25 «Запоминайте чтение целиком и не придумывайте для него регулярное сочетание онных чтений.» matches EN 27-28.
O2 resolved: よこす:16 «…в сторону говорящего или его круга» matches EN "toward the speaker or the speaker's side", removes repetition; direction toward the speaker kept.
O3 resolved: シャッター:16 «защитная штора (часто рольставня)»; title «затвор фотоаппарата; рольставня» kept, consistent with line 33 and EN title.
O4 partially resolved: ダブル:4/12 «двойной; двуспальная кровать или номер в отеле» removes the bare «номер», but the title still does not say "double room" («двуспальная» does not distribute to «номер»); body (21,23) clear; line 35 follows EN 46-47. Remainder optional.
O5 resolved: 代名詞:21 «олицетворением» consistent with line 35.
O6 optional - declined, defensible. O7 optional - pre-existing, deferred. O8 withdrawn - hypothesis only, no change needed.
No Japanese text changed in any of the 9 edited lines; no new learner prose claiming an absent/disabled card or question.

New findings:
R1; minor; records; w17-words-review-resolution-001.md:31 cites the overlap rule as "[reconciliation](…) (lines 64-88)"; in the reconciliation at 8afefeb1, lines 62-64 are the collision table and the scan section is lines 71-94 (rule bullets with O at 87), shifted by the added paragraph 18-22. Fix: cite lines 71-94 or the heading "Russian-title overlap scan". Evidence: git show 8afefeb1:docs/translation-batches/w17-words-reconciliation.md; confidence high.
R2; minor; records/process; w17-words-review-resolution-001.md:40 and your recheck request: 0966d09c commits a stale manifest (contentVersion ac7be2dbde03ab8d, blob f1e23a36; regenerating there changes 16 lines); the regenerated manifest (544093d29f75ebd7, blob 5d5b90b7) is committed only in 8afefeb1. Your message called 8afefeb1 "records only ... manifest.json unchanged", which is inaccurate, and the resolution says build_manifest output 544093d2 without saying which commit carries it. Consequence: a reader checking out 0966d09c (the revision candidate 002 names) gets a manifest that does not match its content; validate.py still reports 0 errors there; the final head is consistent and reproducible. Fix: state that the regenerated manifest is committed in 8afefeb1 (or fold it into the learner commit before merge). Evidence: manifest blobs/versions at 8aed8823, 0966d09c, 8afefeb1; build_manifest on both. Confidence high.
Review-001 faithfulness: faithful. Verdicts, F1-F3 with fixes, positives, existing-card results, record counts, title/exclusion analysis, O1-O8 and limits match my report; no model attributed; nothing added, dropped or misattributed beyond optional notes below.
Resolution accuracy: quotes, old/new texts, statuses, EN line references, 574 pairs/classes claim (conditional, see Limits), 234 tests, budget, manifest version, checker/test hashes accurate apart from R1-R2.

Optional: ダブル title «двойной; двуспальная кровать или номер с ней» or «…номер с двуспальной кроватью» would name the room sense in the quiz label. Review-001 omits my suggested wordings for O1-O4; its CLEAN caveat adds "learning-effectiveness" (I said only native-speaker naturalness not claimed) - harmless, conservative. O3's evidence column could credit the reviewer (adopted wording is the suggested one verbatim). Record the stop list used for class O in the reconciliation (line 87 says only "outside a stop list").

Limits: O-count equality holds if «в» is a stop word; otherwise the new title adds about 257 O rows sharing «в» (none plausible answers). R rows computed only for ダブル. Absence-marker scan not rerun beyond reading the 9 changed lines. No live dictionary fetch; no Japanese text changed. Mutation campaign not rerun; applicability accepted from checker/test hash identity. No native-speaker or learning-effectiveness claim. 8afefeb1 is local only; push/CI not checked.

Model: cannot be determined; Auto mode selects the model.
