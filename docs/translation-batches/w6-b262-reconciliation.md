# W6: reconciling B262 to the pinned English source

2026-12-05 · [Wave ticket #153](https://github.com/stop-cran/learning-japanese-ru/issues/153) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

The baseline is RU `0f1d7eae5d858ab53a967250778ed587fc4de76a`, after W5 (B260 and B261). The translation target is EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. Later English content is not part of W6.

| Author intake | Unreviewed lane input | New words | Existing cards | Decision against **draft** bytes |
|---|---|---:|---:|---|
| [B262: paths, source rows, hashes, edits and deferred links](262-words-batch-101-w6-intake.json) | `4d07c786`, parent `2f67d61b` | 30 | 7 | Change all 30 new cards and `kanji/児.md`; keep six navigation edits. |

The lane commit was read as immutable objects, not merged. Its manifest was discarded. The later commits on the same scratch branch (`54f36554`, `2b187813`) only re-copy B252/B253 fixes already on RU main; that chain contains no B263 payload. A separate unreviewed B263 backup (`33724b0a`, followed by `29073865`) is recorded in the [dated handoff](ru-handoff-20261125.md#scratch-branches-and-local-stack-checks) and remains outside W6. All 30 new articles were compared with the target articles, their N2 source rows and primary JMdict families. The intake binds the source, lane and candidate separately and distinguishes raw from LF-normalized hashes. A matching blob establishes identity, not an independent review. There is no earlier B262 review to transfer.

## What changed

- **Examples follow the target layout.** The 61 listed sentence/reading fragments in the 30 new cards match the target exactly: parentheses, inline spacing and indented line breaks. That count does not cover examples embedded in prose; after review, the 12 sentence/reading pairs that the target supplies in prose (10 cards) also keep its space and ASCII parentheses. Where the target gives a Japanese phrase in prose without a reading, RU adds a full-width reading aid in seven places (`幾分`, `広場`, `建つ` ×2, `引き受ける`, `引っ掛かる`, `引っ込む`); the recheck accepted them as accurate reading help, not as source text. Single-word reading notes in prose also keep the full-width RU style. At the author candidate, 28 cards differ from the draft only in example layout: 27 inline-layout changes and `座布団`, whose two bullets become separate paragraphs with spacing before the glosses. In existing `盆地` and `級`, the merged reviewed text writes the reading brackets full-width （）. Their four fragments otherwise match the target and were not reformatted.
- **Two new cards changed beyond layout.**
  - `引き分け`: the draft dropped the target's note that English “tie” also names a necktie, ネクタイ. RU adapts it for a Russian reader: dictionaries such as JMdict gloss the word as *draw; tie*, and English *tie* also means «галстук», the unrelated word ネクタイ. The ネクタイ link follows the target.
  - `学年`: the draft linked 年度 in the comparison with 学期 and クラス. The target leaves 年度 plain there, so RU does too, although `年度` is a card in this cohort.
- **Rebind to the merged W5 cards, not to the lane's base.** The draft was written on top of the unreviewed B260/B261 drafts. Its one link into a W5-merged card, `引き返す` → `バック`, resolves to the reviewed card. No quoted W5 title was carried over from a draft.
- **Reconcile the whole changed-source cards.**
  - `kanji/児.md` changed in content between `6af98cb` and `d63eadf`. RU adds the 胎児 word item (RU `words/胎児.md` is absent, so it stays plain), extends the JMdict metadata line, and places the new 児童 and 幼児 links where the target places them.
  - In `words/盆地.md` and `words/級.md`, the only target change since `6af98cb` is a link to an absent kanji card (`盆`, `級`), deferred. Their only RU edit is the draft's link to a new card of this cohort: `盆地` → `平野`, `級` → `学年`. Their visible text is unchanged.
- **Navigation edits on unchanged sources.** `kanji/団.md` → `座布団`, `kanji/幼.md` → `幼児`, `幼稚`, `幼稚園`, `words/発つ.md` → `建つ` and `words/育児.md` → `児童`. 幼児 is linked at each of the three places the target links it. The target bytes of these four cards are identical at `6af98cb` and `d63eadf`. Their visible text is unchanged.
- **One older omission is now listed.** `kanji/団.md` already linked the absent `words/団地.md` at EN `6af98cb`, but its ledger record did not list the omission. W6 records it. This is the same kind of description gap as the one the [B259 erratum](259-words-batch-98-w6-erratum-adjudication-001.md) corrects for 片 on 片仮名.

## Russian quiz choices

The English exclusions remain in order. Each additional pair is direct, not transitive, and is declared on the new card:

| Bare prompt | Additional excluded option | Origin | Evidence and boundary |
|---|---|---|---|
| 差し引き | 差 | draft | 差し引き includes «итоговая разница»; 差 is «разница; разрыв». |
| 座布団 | 枕 | draft | 座布団 is «напольная подушка»; 枕 begins with «подушка». The Japanese objects differ, but the bare Russian word fits both. |
| 引き返す | 帰り | draft | 引き返す includes «возвращаться тем же путём»; 帰り is «обратный путь; возвращение». |
| 張り切る | ぴんぴん | draft | «быть полным энергии» and «полный сил» are near-synonymous Russian answers, though ぴんぴん describes physical vigour, not eagerness. |
| 店屋 | 書店, 洋品店, 八百屋 | review F262-4 | The broad answer «магазин; лавка» also fits the narrower prompts «книжный магазин», «магазин одежды и аксессуаров западного стиля» and «овощная лавка; продавец овощей и фруктов». This does not claim every 店屋 is each kind of shop. |
| 差し引き | 違い | review F262-5 | «итоговая разница» can take «различие; разница»; the 違い card itself covers numerical differences. |
| 強引 | うるさい | review F262-6 | «навязчивый» overlaps «назойливый» in the pestering sense; no general Japanese synonymy is claimed. |

The draft's 客間–応接 pair was removed (F262-7): «приём посетителей (гостей)» names the activity, not a room, so it is not a valid answer for «комната для приёма гостей; гостевая комната». The reviewer's optional 店屋–レストラン/食堂 safeguard for the dictionary-attested てんや eating-place reading, illustrated by a literary example, was not added: the evidence establishes neither its modern frequency nor that the extra protection is needed. Its necessity is unestablished, not disproved. A scan of the new titles against all RU titles found no exact-label overlap needing a further pair. No runtime option draw or device behavior was observed.

## Changes after the first B262 review

The [initial review](262-words-batch-101-w6-independent-review-001.md) of `708e096a` found eight issues. The intake remains a record of `708e096a`, not a substitute for a review of the fixes.

| Finding | Author disposition |
|---|---|
| F262-1 | `引っ掛かる`: the closing sentence no longer offers «ловить» (the catcher's action) as an equivalent. It now warns that «зацепиться» and «попасться» do not cover every use, like the target's warning against one unrestricted “catch”. |
| F262-2 | `幼稚`: calling a proposal 幼稚 «может прозвучать пренебрежительно», as the target's “can be dismissive”; it no longer says this means rejecting the proposal. |
| F262-3 | `幼稚園`: 保育園 and 保育所 are «учреждения дневного присмотра за детьми дошкольного возраста». The equation with «ясли», which implies children under three, is gone. |
| F262-4 | Add `店屋`–`書店`, `店屋`–`洋品店` and `店屋`–`八百屋` (see the quiz table). |
| F262-5 | Add `差し引き`–`違い`. |
| F262-6 | Add `強引`–`うるさい`. |
| F262-7 | Remove `客間`–`応接` and its rationale. |
| F262-8 | Restore the target's space and ASCII parentheses in all 12 sentence/reading pairs that the target supplies in prose: the eight named spans in `幾分`, `座敷`, `引き分け`, `引き算`, `引っ掛かる`, `張り切る` and `強気` (2), and the same pattern in `学年`, `差し引き` (2) and `当日`. `幾分` keeps the target's line break between sentence and reading. Japanese wording, readings and Russian glosses are unchanged. |

The optional erratum wording note was adopted: the erratum now names the four affected tracking records and learner cards, not the whole tracking file.

The same reviewer [rechecked](w6-b262-independent-recheck-001.md) the fix commit `0c249970`: correctness, coverage/source fidelity, Russian comprehensibility and Russian quiz choices CLEAN; F262-1 to F262-8 resolved; no new regression. Its optional wording notes are adopted above: the 12-pair count names target-supplied pairs only, the seven RU-added reading aids are listed, and the てんや wording is narrowed. These edits change only this note, not learner bytes.

## Measured ledger delta on source acceptance

| Records | Omissions (path occurrences) | Detail |
|---|---:|---|
| 30 new | 12 | `児童` → `童`; `幼稚`, `幼稚園` → `稚`; `床の間` → `床`; `座布団` → `布`; `座敷` → `敷`; `引き分け` → `勝敗`; `引き算` → `算`; `引き返す` → `帰す`; `引っ掛かる` → `だます`, `はめる`; `張り切る` → `張` |
| Existing, added | 4 | `kanji/児.md` → `胎児`; `kanji/団.md` → `団地`; `words/盆地.md` → `盆`; `words/級.md` → `級` |
| Existing, removed | 0 | — |

No placeholder kanji or word cards were added. The other English cards that link to the new words (kanji 布, 床, 張, 敷, 稚, 童, 算; words バランス, マイナス, 企てる, 伯仲, 割り算, 学級, 小学生, 平衡, 稚拙) are absent in RU, so no further reciprocal edits are due.

## Binding and checks

The [reviewed-source receipt](262-words-batch-101-w6-reviewed-source.json) binds the 37 payloads to the rechecked revision `0c249970` and EN `d63eadf`. `tools/translation_progress.py report` was run twice from the bound ledger; the two outputs were byte-identical.

| Measure | W5 baseline `0f1d7eae` | After W6 |
|---|---:|---:|
| Manifest files / contentVersion | 5,944 / `2ea7991fd65a2583` | 5,974 / `0bb5ba7e8fbe251f` |
| Tracking records / omitted-link entries | 5,949 / 437 | 5,979 / 453 |
| Progress: reviewed-current | 4,945 | 4,978 |
| Progress: source-changed | 1,004 | 1,001 |
| Progress: pending | 5,094 | 5,064 |
| Progress: draft-reviewed-runtime-blocked / draft-review-stale | 7 / 1 | 7 / 1 |

The 33 new reviewed-current entries are the 30 new words plus the three source-changed cards `kanji/児.md`, `words/盆地.md` and `words/級.md`. The total stays at 11,051. `docs/translation-ledger.json` is unchanged.

On the binding tree: `tools/validate.py` reports 0 errors; the unit tests pass (125); `tools/grammar_vocabulary.py check` reports 4/4 reviewed prompts; `tools/check_content_budget.py` passes with 5,988 files, 5,997 entries, 17,355,797 retained bytes and 8,708,374 local ZIP bytes. Binding changes no manifest entry.

## Self-review adjudication — 2026-12-05

The PR self-review of `dfb3023b` identified three documentation corrections. They change no learner content, source acceptance, tracking, progress or runtime manifest.

- **P1, recovery scope:** the earlier categorical “no B263 draft exists” is withdrawn. It described only the `2b187813` chain. The separate backup at `33724b0a0255eaabf1fe4d4ec5d74d60c86ad7a3`, followed by `290738658fae4e14654821fb243775dfc5ea4d57`, adds 30 unreviewed words and is documented by the handoff. No B263 file or acceptance is imported here.
- **P2, recheck scope:** the editorial introduction to [the recheck](w6-b262-independent-recheck-001.md), line 3, incorrectly excludes “the manifest that includes” later acceptance metadata. The runtime manifest contains no such documentation and was explicitly checked by the reviewer. Its Git blob is `d99fb4bc702b68ade2c27c3f272d2405d83ff16e` at both `0c249970` and `dfb3023b`. Only the later reviewed-source, tracking and progress records were outside that recheck. This adjudication corrects the introduction without rewriting the signed receipt or the reviewer's returned report.
- **P3, draft-change tally:** `座布団` is a paragraph-layout change, not a third non-layout change. The corrected author note therefore counts 28 layout-only cards and two other cards at `708e096a`. The original intake and initial review remain historical records; their 27-plus-three classification is qualified here, not silently rewritten.
