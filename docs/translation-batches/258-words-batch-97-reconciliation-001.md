# B258 (words batch 97) — W3 recovery and reconciliation to d63eadf

Date: 2026-12-04. Wave W3 of program [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7), ticket [#147](https://github.com/stop-cran/learning-japanese-ru/issues/147).
No earlier B258 review exists. This record documents a new, dated W3 authoring and review execution; it does not reconstruct or relabel any earlier session.

## What was recovered

- The only remote copy of B258 is the unreviewed lane draft commit `1646940da43b8de37360a9746cc2dcce6698351f` (committed 2026-11-23, parent `56b1bb0d96d28932c707707845cd7c7da34fd7bd`) on `scratch/b253fix-b263-lane-chain-do-not-merge` (tip `2b1878132bd19a174f2f5c77e9b24ade0970e5a9`). The [handoff](ru-handoff-20261125.md) marks scratch branches as backups, not merge candidates, with no CI or review. The draft was read only through Git objects; the branch was not moved, rebased, merged or pushed.
- The draft's cohort: 30 new word cards and navigation-only link insertions in 11 existing files (14 insertions). It was used only as a seed. All 30 cards were re-authored against EN `d63eadf`; none of the 30 candidate files equals its draft bytes. The navigation insertions were re-applied to current `main` bytes with visible wording unchanged; nine of the 11 files are byte-identical to the draft, while 日の出 and 民間 differ because `main` changed them after the draft was written.
- The draft's `manifest.json` was stale and was not copied. `manifest.json` was regenerated: content version `128552be0a916cc1` → `0063d93a9c399f49` after the review fixes (the first candidate `90e03b9f` had `8505d983afef6aef`); manifest files 5824 → 5854.
- The private B258–B270 session drafts and the replay receipt `b258-b270-on-signed-b257-fix-001.json` are not on this host; they confer nothing and none is claimed.

The [intake](258-words-batch-97-intake.json) records every payload's EN source, draft and candidate Git blobs and SHA-256, the link-parity check, draft-to-final title and exclusion changes, and the serial candidate validation runs.

## Deviations from the draft

- **No historical review.** The draft carries no review, CI or validation evidence. Acceptance rests only on the W3 [independent review](258-words-batch-97-w3-independent-review-001.md) and its [recheck](258-words-batch-97-w3-independent-recheck-001.md), both listed in the [reviewed-source record](258-words-batch-97-reviewed-source.json).
- **Example layout restored.** All 30 draft cards rendered example items with full-width brackets (`（…）—`), 60 items in total. Each final card restores the EN byte-identical ` (reading) — ` layout; prose readings keep full-width brackets.
- **Draft-only links removed.** Three draft links have no EN counterpart and were removed for link parity: 外れる → 当たる, 日にち → 毎日, 日の入り → 日の出.
- **Titles and exclusions revised.** 19 titles and three quiz-exclusion lists changed from the draft (listed in the intake's `authorControls.draftReconciliation`). Russian-only exclusions beyond the EN prefix are 政党+党 and 文芸+小説 (kept from the draft), 教わる+知る, 敷地+区域 and 新幹線+特急/急行 (new). Each is a direct pair on the new card only, not a transitive group.
- **Source revision.** The draft was written against EN `6af98cb`; the candidate is reconciled to the program target `d63eadf`.

## Reconciliation to the fixed English target

The program target is `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. EN was read only from immutable Git objects. Eleven of the 41 cohort paths differ between EN `6af98cb` and `d63eadf`; in ten, the only change is a link to a kanji card that does not exist in RU, and 日の入り adds one 日没 synonym line. RU hashes below are SHA-256 prefixes of the candidate bytes.

| Path | Kind | EN 6af98cb→d63eadf | Decision | RU SHA-256 |
|---|---|---|---|---|
| `kanji/党.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `008491e8bba9b21a` |
| `kanji/放.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `0759efc7e148b0c1` |
| `words/たちまち.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `0e2fa96b165085e9` |
| `words/一斉.md` | new | changed | keep: d63eadf only links 斉; `kanji/斉.md` absent in RU, left plain; bind to d63eadf | `3f30ae3cb9e58083` |
| `words/公式.md` | new | identical | keep: EN unchanged; bind to d63eadf | `6f73bc82a44282fb` |
| `words/出来上がり.md` | new | identical | keep: EN unchanged; bind to d63eadf | `77f9863ecbfe7a33` |
| `words/出来上がる.md` | new | identical | keep: EN unchanged; bind to d63eadf | `783553c0c07ed78d` |
| `words/前後.md` | new | identical | keep: EN unchanged; bind to d63eadf | `c124f60f5b77f066` |
| `words/外れる.md` | new | identical | keep: EN unchanged; bind to d63eadf | `cc93eb9e23895cef` |
| `words/幹.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `44f827c559a4e64f` |
| `words/御中.md` | new | identical | keep: EN unchanged; bind to d63eadf | `417add24129d29a0` |
| `words/改めて.md` | new | identical | keep: EN unchanged; bind to d63eadf | `5b3eb49e4e91f622` |
| `words/改める.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `3c6bc0180f6a040b` |
| `words/改札.md` | new | identical | keep: EN unchanged; bind to d63eadf | `240f131fa2b357fd` |
| `words/放る.md` | new | identical | keep: EN unchanged; bind to d63eadf | `4bc182830f2bb465` |
| `words/放れる.md` | new | identical | keep: EN unchanged; bind to d63eadf | `7ccd3431ccc38b6c` |
| `words/政党.md` | new | identical | keep: EN unchanged; bind to d63eadf | `9ddf8dc399931372` |
| `words/教える.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `85d96bdf21e7a065` |
| `words/教わる.md` | new | identical | keep: EN unchanged; bind to d63eadf | `882c58fd53a8f6f0` |
| `words/敬語.md` | new | identical | keep: EN unchanged; bind to d63eadf | `a859dcaacfc65123` |
| `words/整う.md` | new | changed | keep: d63eadf only links 整; `kanji/整.md` absent in RU, left plain; bind to d63eadf | `1212a296a371080e` |
| `words/整数.md` | new | changed | keep: d63eadf only links 整; `kanji/整.md` absent in RU, left plain; bind to d63eadf | `21159a3c62662c58` |
| `words/敷く.md` | navigation-only | changed | keep: d63eadf only links 敷; `kanji/敷.md` absent in RU, left plain; rebind to d63eadf | `408e24aeea60e990` |
| `words/敷地.md` | new | changed | keep: d63eadf only links 敷; `kanji/敷.md` absent in RU, left plain; bind to d63eadf | `8342f8137d1579b6` |
| `words/文体.md` | new | identical | keep: EN unchanged; bind to d63eadf | `9c0ce6c897e444c4` |
| `words/文房具.md` | new | changed | keep: d63eadf only links 房; `kanji/房.md` absent in RU, left plain; bind to d63eadf | `9bc1efd4b84eb8c2` |
| `words/文献.md` | new | changed | keep: d63eadf only links 献; `kanji/献.md` absent in RU, left plain; bind to d63eadf | `09b1971d50fce333` |
| `words/文脈.md` | new | changed | keep: d63eadf only links 脈; `kanji/脈.md` absent in RU, left plain; bind to d63eadf | `78fd48318e21ff7c` |
| `words/文芸.md` | new | identical | keep: EN unchanged; bind to d63eadf | `e752be1546de01bb` |
| `words/斜.md` | new | changed | keep: d63eadf only links 斜; `kanji/斜.md` absent in RU, left plain; bind to d63eadf | `08aa9a6407f968f4` |
| `words/斬る.md` | new | identical | keep: EN unchanged; bind to d63eadf | `78a2911adb192b3e` |
| `words/断定.md` | new | identical | keep: EN unchanged; bind to d63eadf | `b73dfe69597949bc` |
| `words/新幹線.md` | new | identical | keep: EN unchanged; bind to d63eadf | `2496f94d6ded00df` |
| `words/方程式.md` | new | identical | keep: EN unchanged; bind to d63eadf | `6b1e7607e6e1af4c` |
| `words/方言.md` | new | identical | keep: EN unchanged; bind to d63eadf | `9defee5c30e1623d` |
| `words/日にち.md` | new | identical | keep: EN unchanged; bind to d63eadf | `9e3272f9c2a189ea` |
| `words/日の入り.md` | new | changed | keep: d63eadf adds the 日没 synonym line; rendered with 日没 plain because `words/日没.md` is absent in RU; bind to d63eadf | `bab9348f3042d9ff` |
| `words/日の出.md` | navigation-only | identical | keep: EN unchanged; binding stays d63eadf (B257) | `72be8cbfda501ff5` |
| `words/民間.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `3a730d71fb7a4c70` |
| `words/習う.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `b2592a14e71be3cc` |
| `words/言葉遣い.md` | navigation-only | changed | keep: d63eadf only links 遣; `kanji/遣.md` absent in RU, left plain; rebind to d63eadf | `3669260052724829` |

Binding: the 30 new cards bind to `d63eadf` source hashes. 敷く and 言葉遣い rebind to `d63eadf`, because their only EN delta links an absent kanji. 日の出 keeps its B257 `d63eadf` binding. The other eight navigation-only files keep their earlier `6af98cb` binding, which is identical to `d63eadf` for those paths, with updated Russian hashes and appended B258 evidence. Existing evidence links are retained.

Deferred (not counted as adopted): links to the absent kanji 斉, 整, 敷, 遣, 房, 献, 脈, 斜, 敬, 改, 札, 芸, 幹 and 線, and to the absent words 小数 and 日没. They follow the existing convention of leaving absent targets plain and wait for those Russian cards.

## Progress frame

At candidate stage `docs/translation-progress.json` was unchanged and still reported B257 (content version `128552be0a916cc1`); no source progress was promoted. At acceptance it is regenerated from the committed W1 receipts `w1-en-6af98cb-inventory.json` (before) and `w1-en-d63eadf-inventory.json` (after) with the updated ledger. It reports content version `0063d93a9c399f49` and **4,851 reviewed-current / 1,008 source-changed / 7 draft-reviewed-runtime-blocked / 1 draft-review-stale / 5,184 pending of 11,051** entries, up from B257's 4,819 / 1,010 / 7 / 1 / 5,214: the 30 new cards leave pending, and 敷く and 言葉遣い leave source-changed. The ledger's `targetCommit` keeps its historical value.

## Authority

This record grants no runtime, device, media, voice, release or ordinary-activation approval. Acceptance of the learner content rests on W3 independent review 001 and recheck 001 (all three facets CLEAN at `a8b14662`), recorded in the reviewed-source record.
