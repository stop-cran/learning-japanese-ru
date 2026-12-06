# W11: 54 word lessons, four reconciliations, and three quiz readings

2026-12-06 · [Wave #163](https://github.com/stop-cran/learning-japanese-ru/issues/163) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

This is the **author's initial candidate**, `b547963f25ec10e8b355fa523d6684655837a57c`, not an independent verdict. Its predecessor is RU `d9381479af052f59cfc39da44b4c87484baa3412`; the fixed EN target is `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The [intake](w11-words-intake.json) records the decision, source and candidate blob IDs, raw and LF-normalized hashes, titles, outgoing links and actual quiz exclusions for each of the 73 learner files. Source reads were from immutable Git objects.

## New lessons and Russian answer labels

All 54 words are **change** (author the whole Russian lesson); none was dropped. They preserve 114 ordered Japanese example/reading blocks, the original source URLs and all 338 target `quiz_exclusions` occurrences. Every target kanji, word exclusion and outbound lesson link used by this cohort exists in the candidate; no new card declares curated distractors or image metadata. There are 51 N2 entries, one N1 (わざわざ), and two without a level (大阪 and 阪神). リットル was not in the cohort; its numbers-and-counters article and the age-counter data are untouched.

For each new word the intake points to its pinned JMdict record in the EN source tree: the N2 batch entry families, batch 45's `reviewEvidence.comparisonEntryFamilies.1606710` for わざわざ, or the supplement XML (大阪 2078800; 阪神 1297130). These are evidence for forms, readings and senses, not evidence of frequency or of every editorial comparison. The source's secondary dictionary links were preserved; this receipt does not claim a new visit to each external page.

The only exact full-title collision involving the new Russian labels is **もしかしたら / もしかすると** («может быть; возможно»). Their respective JMdict entries 1012510 and 1012530 and their reciprocal source comparisons support the same tentative-possibility sense. W11 adds the direct exclusion to もしかしたら only; it does not turn all words about probability into an exclusion group. No other Russian-only exclusion was introduced. The current touched cards also retain five pre-existing Russian-only declarations: 催→挙, 儀→式, 阪→坂, 礼→恩 and 製作→作製. A scan of the target front matter for the 5,377 words and kanji already in RU found no `quiz_exclusions` naming a cohort word. These are scoped comparisons, not an exhaustive clearance of every possible distractor or a device test.

## Existing cards

| Operation | Decision |
|---|---|
| 味 | Restore both 味わう links; add the target's 吟味 entry with its reading/gloss but no link, because the word card is absent. |
| 辞 | Add links in the new 辞典 and お辞儀 entries, and restore the wrapper on the existing 辞める entry. The continuation's 1318950 refers to 辞める; cite 1595270 for 辞典. |
| わざと | Restore わざわざ, closing the explicit `deferredInboundLinks` entry in [W9's accepted receipt](w9-words-reviewed-source.json). Both わざわざ and its required exclusion せっかく are now present. |
| 製作 | Restore the 制作 link. Keep kanji 製 as plain text: word 製作 does not satisfy the missing kanji dependency. |
| 13 navigation-only cards | Add wrappers on 仲, 儀, 凍, 券, 各, 角, ずれる, プラスチック, 先週, 再来月, 引き分け, 次ぐ and 礼. In 角 the displayed word is 折角; the destination is せっかく. |
| 阪 and 催 | Restore links and target quiz fields (阪: ハン and さか; 催: もよお.す). Remove 阪's obsolete status paragraph and blank line, and replace 催's obsolete status sentences with the selected readings. Its full list still contains もよう.す; the text does not call it rare or incorrect. 勧 retains the deferred カン pending 勧告, outside W11. |

The coordinator authorized exactly these two status-text changes: retaining the previous statements that practice was disabled and the words absent would contradict the restored cards. A search of the touched existing cards for absence/disabled language identified no other obsolete status passage about a cohort member. The references on 催 to absent 促 and 雇 still apply.

## Reproduce the mechanical proof

```text
python -X utf8 -B docs/translation-batches/w11-closure-check.py --revision b547963f25ec10e8b355fa523d6684655837a57c
python -X utf8 -B -m unittest discover -s tools -p test_w11_closure.py
```

With the pinned English and Russian commits available, the [checker](w11-closure-check.py) finds **34 inbound occurrences on 19 cards**: 29 on the 15 navigation/reading cards and five on the four whole reconciliations. It compares counts per destination, not only totals. For the 13 wrapper-only cards the unwrapped bytes equal the base bytes; for the two reading cards they equal the base after applying only the enumerated status edits and target quiz field lines. Four whole reconciliations have no byte-reversal claim. The [candidate output](w11-closure-candidate-001.json) has no errors (exit 0). Counts and byte equality do not establish that a gloss is correct.

In the author's six fixture tests, independent in-memory removal of each of the six failure signals (missing cohort card, absent required target, missing inbound card, mismatched counts, changed unwrapped bytes, nonzero CLI return) produced one or more failing assertions and no test errors. All six tests passed with the unmodified checker. The earlier fixture for a missing inbound card also lacked an outbound destination: that mutant initially survived. The final fixture removes only the card under test. The CLI test exercises `main` with an injected snapshot; the real candidate invocation above separately covers Git I/O.

W9's checker is historical, not a forward-compatible W11 gate. On the accepted W9 tree `0d2a21d268687a5ecb7dc62acc0657e8adb1a287` it returned exit 0 (`errorCount: 0`). On untouched W10 it already reported five later changes (仮, 布, 房, 線, 遣). On this candidate it returned exit 1 (`errorCount: 11`): the five W10 changes, four W11 link restorations (仲, 凍, 各, 角), and the now-obsolete checks that わざわざ stay absent and わざと unchanged. W9's seven fixture tests pass. By coordinator ruling this live result is informational; its checker and signed receipts have not been rewritten.

## Proposed accounting, not yet acceptance

Nine optional-link entries close on eight ledger records: 仲→仲良し, 凍→冷凍, 各→各自, 引き分け→勝敗, 角→せっかく, 催→催し, 儀→お辞儀, 阪→大阪 and 阪→阪神. Add two entries, 味→吟味 and 製作→製. Of the touched records, 催 still omits links to 促 and 雇 and an exclusion to 促. No omitted quiz exclusion is added or removed. Remove the three restored quiz readings from the two records; make no change to 勧. The intake records both sides of every proposed omission change; acceptance and progress require separate evidence.

No ordinary Russian entry, release, media, device or checkpoint authority is claimed.
