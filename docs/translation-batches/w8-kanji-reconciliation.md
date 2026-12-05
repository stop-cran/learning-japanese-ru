# W8: 30 kanji lessons and inbound navigation

2026-12-05 · [Wave #157](https://github.com/stop-cran/learning-japanese-ru/issues/157) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

RU baseline: `0d4b31de3650f333e4995b60ef0d3c1f22cdff7b`.
EN target: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
The author read immutable Git objects, not an English checkout. Later English
changes are outside this wave. This document currently describes an **unaccepted
author candidate**; independent review and source-acceptance records follow
separately. No old draft review accepts these new bytes.

## Cohort and decisions

All 30 decisions are **change**: author a Russian lesson against the target, retain
its Japanese metadata and reading qualifications, and copy its stroke blob without
changing any byte. [The intake](w8-kanji-intake.json) binds each lesson and stroke
to separate raw and LF-normalized source/Russian hashes, lists changed distractors,
and lists every deferred link and exclusion per card.

| Group | Kanji | Decision |
|---|---|---|
| Old held seeds | 塗 央 境 | Re-author against the target; propose adoption with direct RU exclusions 塗–刷, 央–中, 境–界. Old drafts and receipts remain historical, not acceptance of W8. |
| W3 deferred navigation | 斉 整 敷 遣 房 献 脈 斜 敬 改 札 芸 幹 線 | New target-based Russian lessons. |
| W4 deferred navigation | 湿 挙 片 仮 | New target-based Russian lessons. |
| Other high-link targets | 温 角 接 混 農 防 算 鉄 布 | New target-based Russian lessons. |

The held seeds were written against `6af98cb`. In particular, 央 now links 中央
and keeps the target's 英/夫 comparison; 境 includes 境遇 and its additional
JMdict citation, but leaves the absent RU word unlinked. The Japanese stroke
bytes are copied from the current pinned target, not accepted on the strength
of an old review.

## Exclusion support and the amended scope

The coordinator amended W8 rather than holding the exclusion-bearing lessons.
The separate first commit `52ed8777a0dad998ae68aae62ee8d98e937d95ce` ports the
target's kanji `quiz_exclusions` checks into `tools/validate.py`: declaration shape,
list typing, allowed Android header key, unique safe one-character IDs, no self
reference, existing target, and no intersection with curated distractors.
The focused tests fail against the baseline validator in 26 subcases and pass
with the port; the full tooling suite at that commit has 127 passing tests.

There is no RU `docs/content-format.md`; the contract and absent-target rule were
added to the existing `docs/content-format-reference.md`. No client was changed.
The coordinator's Android inspection at `c253e65` established source-scoped
choices and symmetric exclusions, and that unresolved exclusion references
remove whole cards. That is code-reading evidence, **not a device test**.
Consequently, absent targets must not be copied into the runtime metadata.

The 10 source declarations contain **68 target occurrences**: **41 kept** and
**27 deferred**, naming **24 distinct absent kanji**. This corrects the author's
initial informal message saying 22 distinct targets; it does not amend an
accepted receipt.

| Card | Kept source exclusions | Deferred source exclusions |
|---|---|---|
| 斉 | 等 同 均 整 共 合 皆 全 | 総 諸 |
| 整 | 調 並 備 正 直 制 | 順 |
| 敷 | 布 散 | 普 床 |
| 遣 | 使 送 与 用 費 | 致 贈 授 施 |
| 房 | 室 部 束 | 群 |
| 献 | 供 与 給 仕 杯 | 贈 授 施 納 幣 |
| 脈 | 望 糸 | 希 筋 |
| 斜 | 傾 坂 悪 | 阪 |
| 挙 | 上 例 式 持 捕 | 揚 催 儀 執 逮 勧 提 推 |
| 仮 | 借 許 | 装 |

Deferred pairs will be recorded as `omittedQuizExclusions` on the corresponding
tracking record. A later wave that introduces a target must restore its direct
pair; this is not transitive closure of the exclusion graph. Existing tracking
tools do not restrict record keys, so no production tracking-schema change is
needed.

### Additional direct Russian pairs

These ten declarations are proposed on the new card only. Each uses the actual
current RU title, not a remembered or translated English caption. They need the
fresh independent review; matching strings alone are not semantic acceptance.

| New card and title | Existing card and title | Direct evidence and limit |
|---|---|---|
| 塗 «красить; покрывать» | 刷 «печатать; наносить кистью» | 刷く（はく）in the existing lesson means lightly applying with a brush; 塗る covers applying a coating. This protects the overlap, not an equivalence between printing and painting. |
| 央 «центр; середина» | 中 «середина; внутри» | Both characters express the middle in 中央; the shared answer is «середина». |
| 境 «граница; рубеж» | 界 «мир; граница» | Both carry the boundary meaning; the shared answer is «граница». |
| 敬 «уважать; почитать» | 尊 «почитать; уважать» | Both lessons teach respect and 尊敬; word spellings are not freely interchangeable. |
| 芸 «искусство; сценическое мастерство; ремесло» | 工 «ремесло; строительство» | The existing 工 lesson teaches skilled manufacture; 工芸 in the new lesson supplies the craft context. |
| 線 «линия; путь» | 路 «путь; маршрут» | The existing 路 lesson teaches transport routes/lines in 路線; 線 teaches railway paths in 線路. |
| 線 «линия; путь» | 途 «путь; ход» | Its existing lesson explicitly gives a path/route; the broad Russian «путь» fits both. This is a separate direct pair, not inferred through 路. |
| 線 «линия; путь» | 道 «дорога; путь» | Its existing lesson teaches the road/path meaning in 道 and 近道; the broad Russian «путь» fits both. |
| 温 «тёплый; мягкий» | 優 «мягкий; превосходный» | Both lessons teach gentleness of manner, not just temperature or superiority. |
| 接 «соприкасаться; соединять» | 組 «группа; соединять» | 接ぐ and 組む both support joining parts in their respective lessons. |

The exact semicolon-segment scan covers all 30 new titles against all RU kanji
titles, not the word pool. It leaves no unpaired exact overlap after these
declarations and the retained source pairs. Semantic overlaps beyond that scan
remain part of the independent review.

### Curated distractors

**13 cards**, not 14, needed replacements. The author's earlier informal count
of 14 cards was inaccurate. All replacements below exist in baseline RU or this
cohort and are disjoint from the card's exclusions. They retain a visual
comparison where practical, but no claim of equal distractor difficulty is made.

| Card | Source list | Candidate list | Comparison basis |
|---|---|---|---|
| 献 | 猫 独 状 | 猫 状 犬 | Retain the two available dog-form comparisons; add the dog key itself. |
| 札 | 礼 机 村 | 礼 木 才 | Retain 礼; use the tree shape and a simple distinct stroke pattern. |
| 線 | 泉 紙 総 | 紙 終 絵 | Three available thread-component signs. |
| 湿 | 温 昇 泊 | 温 混 済 | Three available water-component signs. |
| 挙 | 巻 探 掃 | 巻 探 手 | Retain the available comparisons; add the hand component itself. |
| 片 | 版 反 平 | 反 平 才 | Retain two available signs; add a simple distinct stroke pattern. |
| 仮 | 板 坂 返 | 反 坂 返 | All three compare the 反 shape. |
| 温 | 昇 混 涙 | 湿 混 満 | Three available water-component signs. |
| 混 | 根 昇 泊 | 温 湿 済 | Available distinct water-component signs. |
| 農 | 濃 曲 豊 | 曲 良 朝 | Retain 曲; compare distinct stacked stroke patterns. |
| 算 | 真 具 県 | 真 具 目 | Retain 真/具; add the eye-shaped component. |
| 鉄 | 銅 銀 失 | 銀 失 夫 | Retain 銀/失; compare the additional stroke in 失 against 夫. |
| 布 | 市 師 希 | 市 師 存 | Retain the available cloth-form comparisons; compare the top/left outline of 存. |

## Existing cards and the mechanical closure proof

At the baseline, the target links cohort kanji from **127 existing cards**:
106 `reviewed-current` and 21 `source-changed`. The
[read-only checker](w8-closure-check.py) reads raw blobs through `ls-tree` and
`cat-file --batch`. For the 106 closure-only cards, it strips the added wrappers
and compares **exact raw baseline bytes**, and checks each cohort destination's
count against the target. Result: **106 cards, 110 added wrappers, all reversible,
all counts equal**. It also verifies that those baseline cards had no links to
the new cohort, so unwrapping cannot remove an older link. This is a byte/link
proof, not a new semantic review of 106 whole lessons.

### Nineteen required whole reconciliations

The first full validator run returned 19 errors from
`check_word_kanji_links`: once a kanji card exists, a word listing it in `kanji`
metadata must link it. Deferring all 21 source-changed cards would therefore
leave an invalid tree. Under the ticket's whole-reconciliation option, the
author read the complete target and Russian bodies for these 19 cards:

`仮定 冷房 応接 改善 整備 整理 斜め 暖房 温暖 片寄る 献立 環境 算盤 脱線 街角 調整 貢献 鉄砲 風呂敷`.

They add **19 cohort wrappers** and preserve existing RU-only quiz exclusions.
Their 39 listed Japanese sentences/readings use the target's exact example
layout (including the separate reading lines where present). The target's
source delta is otherwise navigation except for these coupled passages:

- `整備`: remove the obsolete statement that 整 has no card.
- `片寄る`: retain the target's explicit explanation that the alternative
  spelling 偏る uses 偏; that absent kanji remains plain text.
- `算盤`: add the target's warning that rare 珠盤 does not establish a general
  reading そろ for 珠.

The other newly source-linked, noncohort kanji remain absent and unlinked:
応 善 暖 偏 環 盤 珠 脱 街 貢 砲 呂. They are listed per word in the intake.
This is **49 authored/whole-reconciled cards**, within the owner's approximate
60-card bound, plus the 106 mechanically bounded navigation edits.

`暖まる` and `暖める` remain byte-identical to baseline and are deferred whole.
They link 温 in the target but list 暖 in metadata, so the validator does not
require a 温 link. Their source changes are not partially adopted.

### Omission accounting

The proposed tracking delta is **67 link-omission entries on the 30 new lessons**,
**24 additions on touched existing records**, and **19 removals on touched
existing records**. These are per-card destination entries, not link occurrences.
The intake also identifies 134 previously unlisted source-link omissions among
the touched existing cards; many are the cohort links now restored, not new
deferrals.

One removal is stale bookkeeping: `words/地下鉄.md` already linked 地 at baseline.
The other 18 removed entries correspond to newly restored cohort links.
Two additions, `words/光線.md` → `桁.md` and `軽い.md`, are **not absent targets**:
they record the already-reviewed RU adaptation that replaces English-only
homonym comparisons (“beam” and “light”) with Russian explanations of the
examples. The word body remains wrapper-only in W8. All other new omission
entries describe absent destinations. The historical records are not rewritten;
the current ledger is updated only after review.

## Byte domains and limits

An initial author checker used `git archive` for source bytes. On this Windows
configuration, the EN attributes do not pin most stroke endings, and inherited
`core.autocrlf=true` made the local archive convert 29 of the 30 stroke files.
For example, 塗's immutable blob is 3,140 bytes with LF, while that local archive
member was 3,141 bytes with CRLF. The copied RU file matched the blob already;
it was **not** changed to match the transformed archive. The checker now reads
raw Git blobs for both repositories. This observation is about a local export,
not the public GitHub archive or the application download.

The initial manifest file map grows from **6,004 to 6,064** paths: 30 lessons
and 30 strokes; 125 existing runtime files change. The generator's printed
“6,069 files” additionally counts three images and two scene catalogs. These
two surfaces must not be conflated.

The author noted a source qualification issue in EN `kanji/挙.md`: the opening
section records a dated child-rearing sense of 挙げる, but a later paragraph
calls 育/養 ordinary wrong options without carrying that qualification.
RU retains the dated sense and the normal 育てる/養う distinction without the
unconditional wrong-option claim. This observation was sent to the coordinator
for later owner review; no English issue or edit was made.

No runtime option draw, native-speaker study, device test, paid media generation,
pilot-ref movement, ordinary RU activation, or release acceptance is claimed.
Structural checks and hashes do not establish language correctness. Source
acceptance, current progress and checkpoint/release authority remain separate.
