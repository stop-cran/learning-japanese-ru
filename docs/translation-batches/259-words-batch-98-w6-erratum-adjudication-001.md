# B259 erratum: the fourth W4 ledger omission (片 on 片仮名)

2026-12-05 · [Wave ticket #153](https://github.com/stop-cran/learning-japanese-ru/issues/153) · [B259 ticket #149](https://github.com/stop-cran/learning-japanese-ru/issues/149) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

This receipt corrects three merged W4 receipts. Those receipts stay unedited. No learner card and no ledger record changes: the tracking ledger was already correct.

## Verified facts

The author checked each fact against immutable Git objects at RU `f8c2d28f4fe06cb74aad197e8e97f7c2581394f9` (the W4 merge), its first parent `35cfcc552bd4236db99fdd6a7c7795d26030976f` (B258), EN `6af98cb717755690a9ca793e5454a96ebd7a8f9f` and EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

| Object | Evidence |
|---|---|
| EN `words/片仮名.md` at `6af98cb` (blob `e9083607`) | Already links `../kanji/片.md`; EN `kanji/片.md` exists (blob `28604b6e`). It does not link `../kanji/仮.md`. |
| EN `words/片仮名.md` at `d63eadf` (blob `3c3230f9`) | Links both `../kanji/仮.md` and `../kanji/片.md`. The only link added since `6af98cb` is `../kanji/仮.md`. |
| RU `kanji/片.md` and `kanji/仮.md` at `f8c2d28f` | Both absent, so both links stay plain on the RU card. |
| RU ledger record `words/片仮名.md` at `35cfcc55` | Bound to `6af98cb`, with no `omittedOptionalLinks`. The 片 omission was already present but not listed. |
| RU ledger record `words/片仮名.md` at `f8c2d28f` | Bound to `d63eadf`, `omittedOptionalLinks` `["../kanji/仮.md", "../kanji/片.md"]`. W4 therefore newly listed 片 as well as 仮. |
| RU `words/片仮名.md` at `f8c2d28f` (blob `ae6662f5`) | 片 is plain text; no link to `../kanji/片.md`. |

So W4 added four omissions that were already present at EN `6af98cb` but not listed before: 乾杯 in `kanji/乾.md`, 湿 in 湿気, ブラシ in 箒 **and 片 in 片仮名**. The 仮 entry on 片仮名 is a new `d63eadf` delta, not a pre-existing omission.

## Corrections to the merged receipts

| Merged receipt at `f8c2d28f` (unchanged at RU `0f1d7eae`) | Blob | As merged | Correct reading |
|---|---|---|---|
| [`259-words-batch-98-reconciliation-001.md`](259-words-batch-98-reconciliation-001.md) line 82 | `8846ae01` | “d63eadf only links 仮, 片” | `d63eadf` adds only the 仮 link; the 片 link was already in `6af98cb`. Both targets are absent in RU and stay plain. |
| `259-words-batch-98-reconciliation-001.md` line 88 | `8846ae01` | “Three of these were already absent at EN `6af98cb` but were not listed before: 乾杯 …, 湿 … and ブラシ …” | Four: add 片 in 片仮名 (`../kanji/片.md`). |
| [`259-words-batch-98-reviewed-source.json`](259-words-batch-98-reviewed-source.json) `scope.ledgerOmissionAdditions` (lines 48–58) | `089d805a` | Lists `kanji/乾.md`, `words/湿気.md`, `words/箒.md` | Also `"words/片仮名.md": ["../kanji/片.md"]`. The same file's `navigationOmittedOptionalLinks` already lists both 片仮名 entries correctly. |
| [`259-words-batch-98-w4-independent-recheck-001.md`](259-words-batch-98-w4-independent-recheck-001.md) line 34 | `f25e0886` | Pre-existing omissions added to `kanji/乾.md`, `words/湿気.md` and `words/箒.md` | Also `words/片仮名.md`. That recheck explicitly did not certify the ledger actions, so this is a description error, not a false certification. |

The B259 intake is accurate: its `words/片仮名.md` entry lists both `kanji/仮.md` and `kanji/片.md` under `sourceLinksStillPlain`, and its binding note names only 挙 and 仮 as the EN deltas.

## Scope of this erratum

- The four affected tracking records and learner cards were correct at `f8c2d28f` and are unchanged at RU `0f1d7eae`. The tracking file as a whole did change in W5.
- No acceptance, binding, progress count or content version changes.
- The W6 independent reviewer checks this receipt; see the [W6 reconciliation](w6-b262-reconciliation.md).
