# W7: reconciling B263 to the pinned English source

2026-12-05 · [Wave ticket #155](https://github.com/stop-cran/learning-japanese-ru/issues/155) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

The baseline is RU `4b888753c881ed2cb1822a0244f520488c616fad`, after W6 (B262). The translation target is EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. Later English content is not part of W7.

| Author intake | Unreviewed lane input | New words | Existing cards | Decision against **draft** bytes |
|---|---|---:|---:|---|
| [B263: paths, source rows, hashes, edits and deferred links](263-words-batch-102-w7-intake.json) | `33724b0a`, parent `54f36554` | 30 | 11 | Change all 30 new cards, `kanji/帯.md` and three existing cards whose draft carried older RU text (`引き返す`, `整数`, `構造`); keep seven navigation edits. |

The lane commit was read as immutable objects, not merged. Its manifest was discarded. The later commit on the same scratch branch (`29073865`) only re-copies B253 fixes already on RU main and is outside W7. All 30 new articles were compared with the target articles. The intake binds the source, lane and candidate separately and distinguishes raw from LF-normalized hashes. A matching blob establishes identity, not an independent review. There is no earlier B263 review to transfer.

## What changed

- **Examples follow the target layout.** The 62 listed sentence/reading fragments in the 30 new cards match the target exactly. The draft wrote each pair as `。（…）—`; the target uses a space and ASCII parentheses, sometimes with the reading on its own indented line. A separate scan of the whole target text of these cards found 83 sentence or phrase spans with an ASCII-parenthesized reading, listed examples included; each appears in RU unchanged once whitespace and link markup are collapsed. That scan does not compare line breaks in prose. Single-word reading notes in prose keep the RU full-width style. At the author candidate, 24 cards differ from the draft only in this layout. In `平日` a link also moves across a line break; the rendered text is unchanged.
- **Six new cards changed beyond layout.** Each change follows the target line named.
  - `体積`: the draft linked 面積 in the comparison. The target leaves it plain there, so RU does too, although `面積` has an RU card.
  - `寝台`: adds the target's warning that JMdict's “couch” belongs to the bed/lying-down meaning and is not a rule that every living-room ソファー is ordinarily called 寝台. RU renders “couch” as «кушетка как ложе для лежания».
  - `小遣い`: the draft linked 渡す; the target leaves 渡す（わたす）plain.
  - `尖る`: the draft rendered the study-list gloss “sour” as «кислый вид» and cited Kuznetsov for «кислый». The target says this gloss concerns a displeased expression or manner, not a sour taste, which is 酸っぱい. RU now describes the displeased manner and drops «кислый» and its citation.
  - `岬`: adds the target's statement that 崎 is another recorded spelling for みさき and 岬 is the spelling to learn here.
  - `巡る`: «Замок окружён рвом» becomes «Ров окружает замок». The target's gloss is “a moat surrounds the castle”: the moat is the subject of 巡る, so RU keeps it as the grammatical subject.
- **Rebind to the merged W6 cards, not to the lane's base.** The draft was written on top of the unreviewed B262 draft, which W6 re-authored. The draft's link `引き返す` → `帰す` is applied to W6's merged `引き返す` text; nothing else in the draft's older `引き返す` text is kept. `小学生` links W6's `児童` and quotes its merged title «дети; младшие школьники».
- **Reconcile the whole changed-source card.** `kanji/帯.md` changed in content between `6af98cb` and `d63eadf`. RU adds the 携帯 word item (RU `words/携帯.md` is absent, so it stays plain) and extends the JMdict metadata line with the continuation snapshot 2026-12-01, entry 1250680, as the target does.
- **Navigation edits.** Each adds links to new cards of this cohort at the places the target links them: `kanji/寺.md` → `寺院`; `kanji/専.md` → `専制` (2); `kanji/将.md` → `将棋` (2); `kanji/帯.md` → `寒帯`; `words/外.md` → `屋外`; `words/対立.md` → `対照`; `words/引き返す.md` → `帰す`; `words/整数.md` → `小数`; `words/構造.md` → `工事`; `words/職人.md` → `工員`; `words/面積.md` → `体積`. Apart from 帯 and 整数, the target bytes of these cards are identical at `6af98cb` and `d63eadf`. `整数` was already bound to `d63eadf` at the baseline. Except for 帯, the visible text is unchanged.
- **Three older omissions are now listed.** At the baseline, `kanji/帯.md` left `words/包帯.md` plain and `words/構造.md` left `kanji/造.md` plain, although the target already linked both at `6af98cb`. `words/整数.md` was bound to `d63eadf` in W3 with `kanji/整.md` plain; the [W3 reconciliation](258-words-batch-97-reconciliation-001.md) states that deferral, but the ledger record did not list it. W7 lists all three. This is the same kind of description gap that W6 recorded for 団 → 団地.

## Russian quiz choices

The English exclusions remain in order. Each additional pair is direct, not transitive, and is declared on the new card. All three were already in the draft:

| Bare prompt | Additional excluded option | Evidence and boundary |
|---|---|---|
| 分量 | 多少 | 分量 «количество (ингредиентов и т. п.); объём (текста, работы)» and 多少 «немного; количество» share the answer «количество». The Japanese words are not synonyms. |
| 寄せる | くっつける | 寄せる «придвигать; собирать; присылать; прибавлять» and くっつける «приклеивать; придвигать вплотную»: «придвигать» fits both prompts. |
| 寝台 | ベッド | In EN both titles are exactly “bed”, and the [word quiz](https://github.com/stop-cran/learning-japanese/blob/d63eadfadc0f2615c8266870c5c8a3d61ddf273f/docs/content-format.md#word-article) deduplicates exact titles. RU «кровать; спальное место» and «кровать» differ as strings but not as answers, so the pair must be declared. |

An exact-label scan compared each `;`-separated label of the 30 new titles with every RU `words/` and `kanji/` title. Each word–word overlap it found is already a declared pair: 寄せる–拾う and 寄せる–集める («собирать»), 寄せる–足す («прибавлять»), 寝台–ベッド, 巡る–関わる and 巡査–警官. It also found «собирать» in the kanji titles 収, 拾 and 集. The [target format](https://github.com/stop-cran/learning-japanese/blob/d63eadfadc0f2615c8266870c5c8a3d61ddf273f/docs/content-format.md) declares word exclusions by word ID and kanji exclusions by kanji ID; it has no word–kanji pair, so none is declared. The scan matches strings only; semantic overlaps are left to the independent review. No runtime option draw or device behavior was observed.

## Measured ledger delta on source acceptance

| Records | Omissions (path occurrences) | Detail |
|---|---:|---|
| 30 new | 15 | `分量` → `量`; `寮` → `寮`; `対照` → `照`; `将棋` → `棋`; `小遣い` → `遣`; `少なくとも` → `せめて`; `就任` → `就`; `岬` → `岬`, `崎`, `半島`; `峠` → `峠`; `巡る` → `巡`; `巡査` → `巡`, `査`; `工芸` → `芸` |
| Existing, added | 4 | `kanji/帯.md` → `包帯`, `携帯`; `words/整数.md` → `整`; `words/構造.md` → `造` |
| Existing, removed | 2 | `words/外.md` → `屋外`; `words/引き返す.md` → `帰す` (both now linked) |

The 19 added entries name 18 distinct targets: 14 kanji cards (寮, 就, 岬, 峠, 崎, 巡, 整, 査, 棋, 照, 芸, 造, 遣, 量) and four word cards (せめて, 包帯, 半島, 携帯). Each is absent from RU at the baseline and from the W7 tree. W7 adds no kanji cards.

`words/整う.md` has the same unlisted `kanji/整.md` omission as `整数` at the baseline. It is not a W7 card, so its record is unchanged here.
