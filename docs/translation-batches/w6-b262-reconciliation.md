# W6: reconciling B262 to the pinned English source

2026-12-05 · [Wave ticket #153](https://github.com/stop-cran/learning-japanese-ru/issues/153) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

The baseline is RU `0f1d7eae5d858ab53a967250778ed587fc4de76a`, after W5 (B260 and B261). The translation target is EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. Later English content is not part of W6.

| Author intake | Unreviewed lane input | New words | Existing cards | Decision against **draft** bytes |
|---|---|---:|---:|---|
| [B262: paths, source rows, hashes, edits and deferred links](262-words-batch-101-w6-intake.json) | `4d07c786`, parent `2f67d61b` | 30 | 7 | Change all 30 new cards and `kanji/児.md`; keep six navigation edits. |

The lane commit was read as immutable objects, not merged. Its manifest was discarded. The later commits on the same scratch branch (`54f36554`, `2b187813`) only re-copy B252/B253 fixes already on RU main, and no B263 draft exists. All 30 new articles were compared with the target articles, their N2 source rows and primary JMdict families. The intake binds the source, lane and candidate separately and distinguishes raw from LF-normalized hashes. A matching blob establishes identity, not an independent review. There is no earlier B262 review to transfer.

## What changed

- **Examples follow the target layout.** The 61 listed sentence/reading fragments in the 30 new cards match the target exactly: parentheses, inline spacing and indented line breaks. That count does not cover examples embedded in prose. For 27 cards the layout of the examples is the only difference from the draft. In existing `盆地` and `級`, the merged reviewed text writes the reading brackets full-width （）. Their four fragments otherwise match the target and were not reformatted.
- **Three new cards changed beyond layout.**
  - `引き分け`: the draft dropped the target's note that English “tie” also names a necktie, ネクタイ. RU adapts it for a Russian reader: dictionaries such as JMdict gloss the word as *draw; tie*, and English *tie* also means «галстук», the unrelated word ネクタイ. The ネクタイ link follows the target.
  - `学年`: the draft linked 年度 in the comparison with 学期 and クラス. The target leaves 年度 plain there, so RU does too, although `年度` is a card in this cohort.
  - `座布団`: the target writes both examples as separate paragraphs; RU restores that layout.
- **Rebind to the merged W5 cards, not to the lane's base.** The draft was written on top of the unreviewed B260/B261 drafts. Its one link into a W5-merged card, `引き返す` → `バック`, resolves to the reviewed card. No quoted W5 title was carried over from a draft.
- **Reconcile the whole changed-source cards.**
  - `kanji/児.md` changed in content between `6af98cb` and `d63eadf`. RU adds the 胎児 word item (RU `words/胎児.md` is absent, so it stays plain), extends the JMdict metadata line, and places the new 児童 and 幼児 links where the target places them.
  - In `words/盆地.md` and `words/級.md`, the only target change since `6af98cb` is a link to an absent kanji card (`盆`, `級`), deferred. Their only RU edit is the draft's link to a new card of this cohort: `盆地` → `平野`, `級` → `学年`. Their visible text is unchanged.
- **Navigation edits on unchanged sources.** `kanji/団.md` → `座布団`, `kanji/幼.md` → `幼児`, `幼稚`, `幼稚園`, `words/発つ.md` → `建つ` and `words/育児.md` → `児童`. 幼児 is linked at each of the three places the target links it. The target bytes of these four cards are identical at `6af98cb` and `d63eadf`. Their visible text is unchanged.
- **One older omission is now listed.** `kanji/団.md` already linked the absent `words/団地.md` at EN `6af98cb`, but its ledger record did not list the omission. W6 records it. This is the same kind of description gap as the one the [B259 erratum](259-words-batch-98-w6-erratum-adjudication-001.md) corrects for 片 on 片仮名.

## Russian quiz choices

At the author candidate the English exclusions remain in order. Each additional pair was in the draft and is kept as a direct pair, not a transitive one:

| Bare prompt | Additional excluded option | Evidence and boundary |
|---|---|---|
| 客間 | 応接 | 客間 is «комната для приёма гостей»; 応接 is «приём посетителей (гостей)». A learner can reasonably pick the reception answer for a reception room. |
| 差し引き | 差 | 差し引き includes «итоговая разница»; 差 is «разница; разрыв». |
| 座布団 | 枕 | 座布団 is «напольная подушка»; 枕 begins with «подушка». The Japanese objects differ, but the bare Russian word fits both. |
| 引き返す | 帰り | 引き返す includes «возвращаться тем же путём»; 帰り is «обратный путь; возвращение». |
| 張り切る | ぴんぴん | «быть полным энергии» and «полный сил» are near-synonymous Russian answers, though ぴんぴん describes physical vigour, not eagerness. |

These pairs rest on the actual Russian titles, not on transitive grouping. A scan of the new titles against all RU titles found no exact-label overlap needing a further pair. The stem matches were hypernyms or other senses that the target already handles. No runtime option draw or device behavior was observed.

## Measured ledger delta on source acceptance

| Records | Omissions (path occurrences) | Detail |
|---|---:|---|
| 30 new | 12 | `児童` → `童`; `幼稚`, `幼稚園` → `稚`; `床の間` → `床`; `座布団` → `布`; `座敷` → `敷`; `引き分け` → `勝敗`; `引き算` → `算`; `引き返す` → `帰す`; `引っ掛かる` → `だます`, `はめる`; `張り切る` → `張` |
| Existing, added | 4 | `kanji/児.md` → `胎児`; `kanji/団.md` → `団地`; `words/盆地.md` → `盆`; `words/級.md` → `級` |
| Existing, removed | 0 | — |

No placeholder kanji or word cards were added. The other English cards that link to the new words (kanji 布, 床, 張, 敷, 稚, 童, 算; words バランス, マイナス, 企てる, 伯仲, 割り算, 学級, 小学生, 平衡, 稚拙) are absent in RU, so no further reciprocal edits are due.
