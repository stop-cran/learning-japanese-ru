# W24: 30 kanji lessons and 30 word lessons

2026-12-09 · [Wave #189](https://github.com/stop-cran/learning-japanese-ru/issues/189) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

**Author candidate, not source acceptance.** English `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; Russian base
`3a3d151eadcd1e59e06877a29e774dbd1b3a6c6a`; learner revision `ad0e15f70ae8b1922eeb65165a11a2d0ccfdb091`. The
[intake](w24-mixed-intake.json) holds one payload per new lesson and per stroke file, with the evidence rows, the
source and Russian hashes, and the proposed ledger changes. The [candidate inventory](w24-closure-candidate-001.json)
is the checker's output on `ad0e15f7`: it identifies the 127 learner files by path, decision and raw SHA-256 and lists
for each the added links, deferred destinations, exclusions, replaced distractors, extra links, Russian-only
exclusions and restored fields. All 60 cohort lessons were retained; no member was dropped. The English material was
read from Git objects, not from a working English directory.

After the independent review, the revised learner revision `af8b53d7e8f6a987fe9ce57e58093203bf644378` changes seven
of these lessons (kanji 稿 垣 塊 墨 荘 卑 and the word 原稿); [candidate output 002](w24-closure-candidate-002.json) is
the checker's output on it. The [review resolution](w24-review-resolution-001.md) lists the changes; this record's
counts and decisions are unchanged by them.

The cohort, in the ticket's rank order, is 22 blocker kanji (威 旬 皇 兼 冠 噴 鼓 創 娯 径 籍 辛 鑑 但 侵 卑 唇 垣 塊
墨 稿 荘; 籍 and 辛 are N2, the rest N1), 8 N2 fill kanji (胃 棒 欧 河 沸 液 涼 湖) and 30 words: the 25 N2 words the
blockers unblock, the three reading companions 皇子, 兼任 and 王冠 (no target `jlpt`), and the two extra N2 words 口紅
and インキ. The intake lists the cohort in code-point order.

| Decision | Files | What changed |
|---|---:|---|
| Author the whole lesson | 60 | 30 kanji and 30 words: Russian prose, tables and labels; Japanese metadata retained apart from the documented quiz adaptations. |
| Keep stroke bytes | 30 | Raw equality with the corresponding target blob, including line endings. Existing KanjiVG attribution applies. |
| Restore links only | 28 | 5 kanji (固, 塩, 張, 根, 紅) with 8 added wrappers and 23 words with 24: 32 added wrappers; removing them reproduces the base bytes. |
| Restore quiz fields | 3 | 嬢 and 骨 distractor lists, the 製 exclusion list and the ruled 製 sentence; one wrapper each. |
| Defer | 6 | `kanji/任.md`, `kanji/作.md`, `kanji/天.md`, `kanji/子.md`, `kanji/王.md` and `words/作る.md`: source-changed, bytes and ledger records stay at the base. |

Together the wrap and restore cards make **31 reviewed-current cards (8 kanji, 23 words) with 35 inbound wrappers**
to 25 distinct cohort destinations: 16 kanji (創 威 娯 径 旬 棒 欧 河 沸 液 涼 湖 籍 胃 辛 鑑) and 9 words (インキ
口紅 噴火 垣根 塊 塩辛い 墨 威張る 娯楽). Three cards gain more than one wrapper: 張 (威張る twice, 威), 紅 (口紅
twice) and the word インク (インキ, 墨).

| Card | Added links |
|---|---|
| kanji | 固→塊 (word); 塩→塩辛い; 嬢→娯; 張→威張る ×2, 威; 根→垣根; 紅→口紅 ×2; 製→創; 骨→胃 |
| words | インク→インキ, 墨; 下旬→旬; 書籍→籍; 棒→棒; 欧州→欧; 欧米→欧; 河→河; 沸かす→沸; 沸く→沸; 泥棒→棒; 液体→液; 涼しい→涼; 涼む→涼; 湖→湖; 湖畔→湖; 溶岩→噴火; 直径→径; 胃→胃; 血液→液; 辛い→辛; 遊園地→娯楽; 運河→河; 鑑賞→鑑 |

A wrapper turns an existing plain occurrence of a cohort lesson into a link: `[k](../kanji/k.md)` on a word card,
`[k](k.md)` on a kanji card, `[w](../words/w.md)` from a kanji card to a word and `[w](w.md)` between words. No other
byte outside the registered edit and the three restored list lines changes.

The six deferred cards each have exactly one target link to a cohort lesson, which stays unwrapped: 任→兼任, 作→創作,
天→天皇, 子→皇子, 王→王冠 and 作る→創. Their target sources changed after their Russian records, so linking them would
re-bind a source this wave did not reconcile (coordinator decision in the dispatch). Each card's base raw SHA-256
equals its candidate raw SHA-256 in the candidate inventory.

## Quiz and navigation decisions

### Restored distractors and exclusion

The inbound closure rule ([#7 comment 7430993713](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7430993713))
returns a restored lesson's whole distractor list to the target list in target order. One position on each of the two
restored distractor lessons keeps its base adaptation because the target kanji still has no Russian lesson:

| Lesson | Base | Target | Russian after W24 | Wrapper |
|---|---|---|---|---|
| 嬢 | `[好, 姉, 始]` | `[娯, 妙, 始]` | `[娯, 姉, 始]` (妙 absent, 姉 kept at 1) | l50 `娯` → `[娯](娯.md)` |
| 骨 | `[有, 育, 背]` | `[有, 胃, 肩]` | `[有, 胃, 背]` (肩 absent, 背 kept at 2) | l44 `胃` → `[胃](胃.md)` |
| 製 | exclusions `[作, 造, 産, 築, 建, 構, 工]` | `[作, 造, 産, 創, 築, 建, 構, 工]` | equal to target | l51 `創` → `[創](創.md)` and the ruled sentence |

On 嬢 and 骨 the explanation lines are wrapper-only: 嬢 l50 already named 娯, 妙 and 始 as 女-left neighbours and
好 and 姉 as visual comparisons; 骨 l44 already named 胃, 肩, 育 and 背 as 月-bottom shapes. Neither line says
anything about which kanji are answer choices, so the restored lists make no sentence false.

製 l51 (target line 50) listed the excluded kanji. The [status register](w24-status-edits.json) records its one
`replace-line` edit, pre-ruled in the ticket: `作, 造, 産, 築, 建, 構 и 工 исключены` becomes
`作, 造, 産, 創, 築, 建, 構 и 工 исключены`, and the line's plain `創` becomes `[創](創.md)`. Before editing, the three
pre-ruled lines (製 l51, 嬢 l50, 骨 l44) and the list lines (製 l14, 嬢 l13, 骨 l11) were re-scanned at the base:
none had shifted, and no other line on the three cards states the old list. 嬢 keeps 妙 and 骨 keeps 肩 in
`omittedOptionalLinks`.

### Quiz reading

The target's 皇 has `quizOnyomi: [コウ, オウ]`. Its linked example for コウ is the word 皇帝, which needs the absent
kanji 帝 and is out of scope; オウ is linked through the cohort word 皇子 (おうじ). As W20 did for 倣, the lesson
narrows to `quizOnyomi: [オウ]` (l11) and the ledger records `omittedQuizReadings: {quizOnyomi: [コウ]}`. コウ stays
in `onyomi` and in the reading table with 皇帝 as a plain example (l31, l34). No ノウ reading was invented: l32 and
l46 say that 天皇 has the whole-word reading てんのう and that no general ノウ reading of 皇 follows from it. Every
other quiz reading of the 30 new kanji has a linked example word in the Russian tree or the cohort; this was
rechecked at the base.

### Adapted distractors on the new lessons

The 30 kanji lessons carry 90 target distractor positions. 72 name a kanji that has a Russian lesson and stay. The other
18, on 12 lessons, name an absent kanji and are replaced in the same position by an available kanji with a comparable
visual or sound relation. The Russian explanation describes the replacement instead of the absent kanji and links it;
the checker's `EXTRA_LINKS` lists those links.

| Lesson | Target → Russian | Where the explanation says it |
|---|---|---|
| 塊 | 魅→境 | l51 |
| 墨 | 墓→塩 | l58 |
| 液 | 板→泳 | not explained (the target body does not link 板 either) |
| 涼 | 涙→洗, 汗→港 | not explained (the target body does not link 涙 or 汗) |
| 旬 | 純→準, 旧→早 | l50 |
| 皇 | 星→泉, 呈→全, 旺→理 | l45 |
| 兼 | 典→真 | l45 |
| 冠 | 冗→写 | l44 |
| 鼓 | 笛→喜, 琴→技 | l51 |
| 創 | 剣→割, 倹→刻 | l57 |
| 娯 | 妙→姉 | l43 |
| 径 | 怪→待 | l57 |

辛 also links 鋭 as its Russian-only guard (below). The replaced English distractors stay in the lesson as plain
mentions where the target explained them (冠 l44 冗, 創 l57 倹, 鼓 l51 笛 and 琴). On 墨 the replacement 塩 is a
visual neighbour; whether a non-土 replacement was needed because 塗 is adjacent through 墨を塗る is UNVERIFIED.
The plain extras 卑 (勇 賢 鋭) and 鼓 (筆) are unlinked in the target as well.

### Omitted exclusions and navigation

A target exclusion naming an absent kanji is omitted from `quiz_exclusions` and recorded in `omittedQuizExclusions`:
47 values on 13 lessons. Each omitted kanji stays mentioned as plain text where the target explanation used it.

| Lesson | Omitted exclusions |
|---|---|
| 侵 | 冒 攻 撃 討 徹 |
| 創 | 樹 |
| 卑 | 劣 汚 謙 凡 粗 軽 |
| 唇 | 畔 刃 郊 |
| 噴 | 吐 爆 |
| 垣 | 塀 壁 |
| 威 | 厳 慢 |
| 旬 | 季 |
| 皇 | 帝 |
| 稿 | 誌 版 |
| 荘 | 厳 凜 寮 亭 |
| 鑑 | 鏡 範 模 評 弁 踏 審 裁 検 比 較 慮 典 暦 証 (kept: 例 則 判 査 習 警 本 冊 巻 印) |
| 鼓 | 撃 拍 扇 |

A target link to an absent lesson becomes plain text and is recorded in `omittedOptionalLinks`: 77 destinations on 22
cards.

| Card | Count | Deferred destinations |
|---|---:|---|
| kanji/侵 | 5 | 冒 徹 撃 攻 討 |
| kanji/兼 | 1 | 典 |
| kanji/冠 | 1 | 冗 |
| kanji/創 | 3 | 倹 刀 剣 |
| kanji/卑 | 6 | 凡 劣 汚 粗 謙 軽 |
| kanji/唇 | 4 | 刃 畔 辰 郊 |
| kanji/噴 | 2 | 吐 爆 |
| kanji/垣 | 2 | 塀 壁 |
| kanji/塊 | 2 | 鬼 魅 |
| kanji/墨 | 1 | 墓 |
| kanji/威 | 5 | words 威嚇 脅す 脅威; kanji 厳 慢 |
| kanji/娯 | 1 | 妙 |
| kanji/径 | 2 | 怪 軽 |
| kanji/旬 | 4 | 句 季 旧 純 |
| kanji/皇 | 5 | word 皇帝; kanji 呈 帝 旺 星 |
| kanji/稿 | 2 | 版 誌 |
| kanji/胃 | 1 | word 胃腸 |
| kanji/荘 | 6 | 亭 凜 厳 士 寮 舎 |
| kanji/鑑 | 16 | 典 審 弁 慮 暦 検 模 比 監 範 裁 証 評 踏 較 鏡 |
| kanji/鼓 | 6 | word 鼓膜; kanji 士 扇 拍 撃 豆 |
| words/天皇 | 1 | 皇帝 |
| words/皇子 | 1 | 皇帝 |

The 鑑 lesson keeps the target's explanations of its absent exclusions as plain text: the note bullets name 踏, 弁,
比較, 暦 and 証 (値踏み and 鑑札, JMdict entries 1600200 and 1215180), 審, 裁 and 検 in the 査 bullet, 慮 in the 習
bullet and 典 in the 本 bullet. Words 皇帝, 威嚇, 脅威, 鼓膜 and 胃腸 are out of this wave's scope.

### Base gaps

Two existing word records omit a target link without recording it: `words/泥棒.md` links `../kanji/泥.md` and
`words/湖畔.md` links `../kanji/畔.md` in the target, but neither kanji has a Russian lesson and neither record lists the
omission (both records carry `sourceCommit` `6af98cb7`, whose source bytes equal the target's). Re-binding these two
records for their W24 wrappers records the gap: +1 destination on each.

Seventeen wrap cards (`kanji/塩.md` and 16 words) gain 18 wrappers with no ledger omission to remove: their records do
not list the cohort destination as an omitted link, although the base text left it as plain text. The ticket's
closure rule covers these links ("including links that earlier waves left as plain text with no ledger omission");
why the earlier records did not record them was not investigated. The wrappers: 塩→塩辛い, インク→インキ and 墨,
下旬→旬, 書籍→籍, 棒→棒, 欧州→欧, 欧米→欧, 沸かす→沸, 沸く→沸, 泥棒→棒, 液体→液, 涼む→涼, 湖→湖, 湖畔→湖, 胃→胃,
遊園地→娯楽 and 運河→河. The intake lists the 17 cards as `unrecordedBaseGaps`.

## Russian titles and the overlap scan

The titles of the 30 new kanji and 30 new words are listed in the intake. Equal target titles keep equal Russian titles:
インキ and インク are both «чернила»; 上旬 and 初旬 are both «первая декада месяца». 娯楽 was first written as
«развлечение; досуг» and changed to «развлечение; забава» before the final scan, because «досуг» is closer to 暇
(«свободное время»); kanji/娯 l23, l31, l37 and l44 were aligned with it.

The overlap rule was declared at 2026-12-08T23:02:27Z, before the scan ran and after the titles were written. It restates
the rules of W18 (kanji) and W20/W22 (words) unchanged:

- **Pools.** Every Russian kanji title in the candidate (945 + 30 = 975), kanji against kanji only; every Russian word
  title (4,942 + 30 = 4,972), words against words only.
- **Segments.** Split on `;` outside parentheses; lower-case; `ё`→`е`; words are runs of Cyrillic or Latin letters.
- **Classes.** S: a shared exact segment. E: equal whole-title word sets. A: proper containment in either direction.
  For words also B (a bare segment of the new title, parenthetical removed, at word boundaries inside a «…» span on a
  body line of an existing word card), R (a whole «…» span on a body line of a new card equal to a bare segment of an
  existing title) and O (a shared non-stop word, neither set containing the other; not adjudicated). Stop list: и а в на
  с о об по к у из за для от до не или что как то же ли бы т п д др при без под над про через это быть его ее их.
- **Verdict.** A pair passes when `quiz_exclusions` guards it on either side and conflicts when a curated distractor
  names it. A guard is needed when an unqualified segment correctly translates a sense the other card teaches or its
  pinned entry lists; a qualifier that excludes the sense, a marked function or a shared English gloss alone does not
  count. Doubtful pairs take a conservative guard on the cohort card, marked UNVERIFIED where necessity is not proven
  ([#7 comment 7467321932](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7467321932)).

Results on the final learner bytes:

| Pool | Class | Guarded (target + Russian-only) | Unguarded |
|---|---|---:|---:|
| kanji | S+A | 1 (0 + 1: 河/川) | 0 |
| kanji | A | 0 | 1 (但/何) |
| words | S | 5 (5 + 0) | 0 |
| words | S+E | 0 | 2 (インキ/インク, 上旬/初旬) |
| words | A | 2 (1 + 1) | 1 (但し/何) |
| words | B | 12 (11 + 1) | 19 |
| words | R | 14 (12 + 2) | 25 |
| words | O | 3 | 62 (not adjudicated) |

No pair conflicts with a curated distractor.

- **Equal titles (S+E).** インキ/インク and 上旬/初旬 have equal target titles; the Russian keeps them equal, and the
  target has no exclusion between either pair. An identical label is the same correct answer for both prompts, so no
  guard is added.
- **河/川 (S+A).** 河 «река; водоток» shares «река» with 川 «река». Both are written かわ for the native word «river»;
  the target lists no exclusion because its English titles differ. The Russian-only exclusion 川 on 河 is required and
  explained at l43.
- **但/何 and 但し/何 (A).** 何 «что» is a pronoun; in «при условии, что» the «что» is a conjunction. Not a guard.
- **The five S pairs** (但し/しかし, 但し/だが, 但し/でも, 垣根/塀, 娯楽/遊び) are guarded by target exclusions.
- **Unguarded B and R rows.** 但し's rows quote conjunction or adverb glosses (かえって, しかも, それでも, それなのに,
  それに, ですから, 一方, 更に, 第一, だけ, もし, 正しい, 無料, デモ) that do not translate a proviso; the component and
  contrast rows (半径/半, 半径/直径, 口紅/口, 唇/口, 噴水/水, 噴火/火, 国籍/国, 国籍/人種, 垣根/根, 皇子/子, 皇子/子供,
  墨/角, 墨/隅, 塩辛い/鋭い, 塩辛い/食塩, 創作/する, なさる, やる, 致す, 兼ねる/勤める, 兼任/勤める, 兼任/就任,
  威張る/謙虚, 太鼓/叩く, インキ/流れる, 侵入/じゃま, 口紅/唇, 塊/布団) name a component, a contrast or a different
  sense, and no unqualified segment of one title translates a sense the other card teaches.

Russian-only exclusions are counted from the card bytes, value by value: **6 values on 6 cards.**

| Card | Guard | Class | Basis |
|---|---|---|---|
| kanji/河 | 川 | S+A | Required: equal segment «река»; l43. |
| kanji/辛 | 鋭 | B-type, kanji | Documented at l50: Russian «острый» also fits the taste sense of 辛, though 鋭 teaches blade and wit. |
| words/皇子 | 息子 | A | UNVERIFIED conservative: «сын» is contained in «принц (сын императора)». |
| words/冠 | 国王 | B | UNVERIFIED conservative: 国王 l42–43 quotes the dictionary sense «корона, престол». |
| words/上旬 | 開始 | R | UNVERIFIED conservative: a body «…» span equals 開始's segment «начало». |
| words/初旬 | 開始 | R | UNVERIFIED conservative: as 上旬. |

As in W22, the four word guards are recorded here and in the checker's `RU_ONLY_EXCLUSIONS`, not in card note lines.

## Explanations adapted for Russian

Every adapted explanation was checked for voice, transitivity, subject and object, and the direction of each
comparison. Comparisons that rested only on a shared English gloss were meant not to be carried over unless the Japanese
meanings support them. The reviewer's superseding report ([review record 002](w24-independent-review-002.md), F2) found
one that was: 稿 l48 tied 写 to 稿 and 原稿 through a Russian
«копия» that stood only for the English gloss "copy". The revised learner revision bounds it (the 稿 row below; see
[review resolution 001](w24-review-resolution-001.md)). Line numbers are on `ad0e15f7` and stay the same in the revised
bytes.

| Card | Line | Target wording | Russian adaptation |
|---|---|---|---|
| kanji/河 | l21, l43 | English "river" titles differ for 河 and 川 | One native word «река»; 河川 gives the カ reading; 川 is excluded and the "big river means 河" rule is denied as a general spelling rule. |
| kanji/辛 | l50 | (no guard in the target) | Russian «острый» covers taste and blade; 鋭 excluded. |
| kanji/沸 | l42 | が/を contrast of 沸く and 沸かす | The water heats itself with が; the thing heated takes を; both verbs godan. |
| kanji/唇 | l47 | An English sentence about the gloss "blossom" for 咲 | Rewritten against the Russian title of 咲, «цвести; распускаться». |
| kanji/唇 | l49 | Links to 畔, 刃 and 郊 as guarded comparisons | Plain mentions (the lessons are absent); the guard reasoning is kept for the present kanji. |
| words/国籍 | l20, l32 | Vessel registration; English "nationality" | Vessel sense kept; **new Russian claim**: Russian «национальность» often means ethnicity, so «гражданство» is safer for 国籍. |
| words/インキ | l32 | Printing terminology | **New Russian claim**: printing インキ is usually called «краска» in Russian. |
| words/別荘 | l30 | English "villa" / "cottage" | Russian «дача» fits only sometimes: it carries plot and seasonal-work associations that 別荘 does not. |
| words/創作 | l12, l16, l19, l29, l33 | English "work" is ambiguous | Russian «произведение» names the creative result, not any manufactured item; 制作, 作品, 作る and 発明 contrasted. |
| words/原稿 | l16, l23, l27, l31 | English "copy" and "contribution" | Russian «копия» is a duplicate, not a manuscript: l27 bounds コピー to its «копия; копировать» sense. After the review (F1), l31 calls the contributed text one sent or commissioned for publication, without the «вклад» contrast. |
| kanji/稿 | l34, l48 | JMdict's kana label for 藁; 写 and 献 among the kanji sharing "copy" and "contribution" | After the review (F3, F2): l34 keeps the label «обычно пишется только каной» apart from the dictionary's kanji spelling 藁. l48 says 写 and 献 meet 原稿 only through the English glosses "copy" and "contribution", which mean typeset text and material for publication there, and keeps both exclusions as conservative only. |
| words/噴水 | l16, l23, l27, l31 | English "fountain" covers drinking fountains | 泉 is a spring; 水飲み場 for a drinking fountain; the word does not imply drinkable water. |
| words/兼ねる | l16, l22 | Suffix -かねる | Attaches to the stem before ます (同意しかねる, 答えかねる), not to the dictionary or て form. |
| words/天皇 | l29 | 皇帝 as the general title | Kept; 国王 and 王 are king or monarch and do not replace the national title. |
| words/皇子 | l28 | 王子 has the same reading | 王子 «принц» is broader, especially a king's son; 皇太子 is the heir. |
| words/冠 | l29 | 帽子 broader | 帽子 is everyday headwear; 冠 also names a sponsor's name on an event. |
| words/上旬 | l29 | 中旬 and 下旬 ranges | 11th–20th and 21st–end; 初め «начало» is less precise. |
| words/墨 | l29 | インク and インキ broader | Overlap, but printer ink is not a calligrapher's material. |
| words/卑怯 | l29 | ずるい, 汚い, 勇気, 公平 | Overlaps and contrasts stated; none is an antonym of 卑怯. |

The ticket's neighbour clusters were checked: 皇/王/帝, 創/作/造/製, 鑑/鏡/観, 旬/句/旧 and 唇/辰; the two-sense
kanji 兼, 冠, 創, 鑑, 荘 and 辛; 兼ねる against -かねる; 威張る; 侵入 against 侵略; 上旬/中旬/初旬 against 下旬; 但し as
a proviso; 卑怯/ずるい; インキ/インク; 墨/インク; 天皇/皇帝; 皇子/王子; 王冠; 冠/帽子; 創作 against 制作 and 製作; and
the false friends 別荘, 図鑑 and 娯楽. The fragments of 但し, 兼任 and 冠 (five examples) were reflowed to the target's
separator layout so that the checker compares them strictly.

The two new Russian-language claims (国籍 l32, インキ l32) are the author's statements about Russian usage, not
dictionary evidence; they are flagged for the independent reviewer.

## Absence prose

The reading in [#7 comment 7461897763](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7461897763)
applies to every new learner line. A scan of every marker phrase ("нет", "не выбрано", "отсутству" and similar) over
5,921 base files found 643 lines; on the candidate, 5,981 files and 685 lines, 44 of them on cohort cards. Every cohort
hit either says that a reading is not selected for questions or reports what a named source contains. One states a
card absence: 唇 l34 "связанной статьи 口唇 здесь нет", which is faithful to the target (口唇 has no lesson in either
tree). 但 l25 (Digital Daijisen has no entry for the character) and 塊 l42 (ケ and つちくれ are not in the jōyō table)
report source contents. No marker line on a non-cohort card was made stale by this wave.

## Proposed accounting, not yet acceptance

The ledger is unchanged at this stage. On acceptance it would grow from 6,871 to 6,961 records: 90 new records (60
lessons and 30 stroke files) and 31 updated records (the wrap and restore cards). The six deferred records stay at the
base. Every new and updated record would carry `sourceCommit` `d63eadfa`, `reviewStatus` `accepted`, `coverage`
`complete`, this file as evidence and a W24 adaptation note; 17 updated records move from `6af98cb7` and one
(`words/河.md`) from `3196c3a2`, while their source bytes already equal the target's.

- **Omitted optional links: 594 on 405 records → 658 on 420.** −15 closed on 14 records (9 records leave the list:
  固, 紅, 製, words 河, 涼しい, 直径, 血液, 辛い, 鑑賞; 嬢, 張, 根, 骨 and 溶岩 keep shorter lists), +77 on the 22 new
  cards, and +2 base gaps on 泥棒 and 湖畔.
- **Omitted exclusions: 19 values on 12 records → 65 values on 24 records.** 製 (創) leaves; 47 values on 13 new
  lessons join.
- **Omitted quiz readings: 1 value on 1 record → 2 values on 2 records.** 倣 ホウ stays; 皇 コウ joins.

| Record | Field | Before | After |
|---|---|---|---|
| kanji/固 | omittedOptionalLinks | `../words/塊.md` | none |
| kanji/嬢 | omittedOptionalLinks | 妙, 娯 | 妙 |
| kanji/張 | omittedOptionalLinks | `../words/威張る.md`, 威, 拡, 緊 | 拡, 緊 |
| kanji/根 | omittedOptionalLinks | `../words/垣根.md`, `../words/根拠.md`, `../words/禍根.md` | `../words/根拠.md`, `../words/禍根.md` |
| kanji/紅 | omittedOptionalLinks | `../words/口紅.md` | none |
| kanji/製 | omittedOptionalLinks; omittedQuizExclusions | 創; 創 | none; none |
| kanji/骨 | omittedOptionalLinks | `../words/拳骨.md`, 肩, 胃 | `../words/拳骨.md`, 肩 |
| words/河 | omittedOptionalLinks | `../kanji/河.md` | none |
| words/涼しい | omittedOptionalLinks | `../kanji/涼.md` | none |
| words/溶岩 | omittedOptionalLinks | `../kanji/岩.md`, 噴火 | `../kanji/岩.md` |
| words/直径 | omittedOptionalLinks | `../kanji/径.md` | none |
| words/血液 | omittedOptionalLinks | `../kanji/液.md` | none |
| words/辛い | omittedOptionalLinks | `../kanji/辛.md` | none |
| words/鑑賞 | omittedOptionalLinks | `../kanji/鑑.md` | none |
| words/泥棒 | omittedOptionalLinks | none | `../kanji/泥.md` (base gap) |
| words/湖畔 | omittedOptionalLinks | none | `../kanji/畔.md` (base gap) |

The other 18 quiz-exclusion deferrals on 11 records and 倣's `omittedQuizReadings` stay as they are.

Acceptance and progress require separate evidence. The acceptance revision
`60807e548c3cefd895e8330d19d4e2bbaa7b98ac` records these counts: 90 new and 31 updated records, each with
`sourceCommit` `d63eadfa`, W24 evidence and a W24 adaptation note; the six deferred records are unchanged. The
checker's `--ledger` run on that revision reports no errors, and its output ([closure final](w24-closure-final.json))
equals candidate 002 apart from `revision` and `verifiedLedger`. [Validation 002](w24-author-validation-002.json)
records the audit and the negative control: the same `--ledger` run on `98e4b5de`, before acceptance, fails with 285
errors, among them 90 missing records. Progress moves from 6,003 reviewed-current and 4,178 pending to 6,093 and 4,088.

## Byte proof and its limits

The [status register](w24-status-edits.json) (raw SHA-256
`386e9cae2764cab59aca7f113aee7fc4b79ee374c9edce785856f9dc74a3ff50`) holds the one ruled line edit. The checker pins
that hash, so the audited revision cannot extend its own exceptions.

The [W24 checker](w24-closure-check.py) reads every input from immutable Git objects. For a new lesson it requires the
metadata other than the title, exclusions, distractors and quiz readings to equal the target; the exclusions to be the
available target list followed by the Russian-only guards; for kanji, the distractors to be the target list with only
the declared replacements, each an available kanji and none excluded; for words, the target's example and reading
fragments in text, separator and order; the link destinations to be the available target destinations plus the
declared extra links; every target Japanese text to be present; and the stroke file to equal its target blob. For an
existing card it restores the distractor and exclusion lists (keeping the two adapted positions), applies the registered
edit to the base bytes after requiring its before text to occur exactly once, requires the number of cohort links per
destination to equal the target's, requires the current bytes with every cohort wrapper removed to equal that result,
newlines included, and requires each wrapper's visible label to equal the target's label for that destination. A
deferred card must be source-changed and byte-unchanged; any other runtime change is an error.

```text
python -X utf8 -B docs/translation-batches/w24-closure-check.py --revision <revision> [--ledger] [--output <file>]
python -X utf8 -B -m unittest tools.test_w24_closure
```

Default mode verifies the candidate bytes, **not** the ledger. `--ledger` additionally compares each touched record's
omission fields and hashes with the source and the present destinations, including empty fields, requires an accepted
complete record with `sourceCommit` `d63eadfa`, W24 evidence and a W24 adaptation note, requires that a wrap or restore
record's source was unchanged at the base, keeps the deferred records at the base, and rejects a change to any other
record. The candidate output has no errors (exit 0): 127 records, of which 60 author, 30 copy strokes, 28 wrap,
3 restore and 6 defer ([candidate output 001](w24-closure-candidate-001.json), on `ad0e15f7`). Counts and byte
equality do not establish that a gloss is correct.

Before the checker was written, an author script made the ticket's mechanical closure check directly on the working
tree, with the same result: for each of the 31 cards, removing the added wrappers reproduces the base bytes and the
changed lines are only the wrapper lines plus the registered and restored lines; the per-card cohort link counts equal
the target's and the base had none; the only changed tracked files outside the cohort are those 31 cards; the 嬢 and
骨 distractor lists and the 製 exclusion list equal their recorded after-values; and 製 l51 contains the ruled
sentence and no longer the old one.

The 25 fixture tests in [the W24 test module](../../tools/test_w24_closure.py) pass with the unmodified checker
(SHA-256 `ab9173a920e0ed825f2f06bab7aa722d168dab7413ce7ebf9e94eecdb9662447`; tests
`5f3a4956e58f26e0ffc2ad9847e76146cae9cbf9adc666fea9a2076607467e27`). Campaign 002 on `ad0e15f7` ran 137 single-site
mutants: each `expect` condition replaced with `True` (40), each `errors.append` dropped (12), and each named semantic
guard removed (85), including the exit status, the pinned register hash, the kept-adaptation bound and the label check.
None survived. Eleven raised a test error; ten of them were killed only by test errors, so those paths fail closed.
24 of the 25 test methods kill at least one mutant; the footer test kills none because no mutant touches
`raise SystemExit(main())`, and two supplementary footer mutants were each killed.
[`w24-mutation-sites-001.json`](w24-mutation-sites-001.json) lists each mutant with its checker line, the mutation and
the test methods it fails. Campaign 001 ran the same 137 mutants on the uncommitted working tree before the commit
and gave identical results; three survivors of earlier drafts (M073, M092, M111) were fixed before either campaign
was recorded. The campaigns are not exhaustive. The CLI tests call `main` with an injected loader and with patched Git
object reads; only the invocation above exercises real Git.

### Historical closure checkers

The W8–W23 closure checkers are receipts bound to their own accepted trees and are not edited. Each was replayed
from its own Git blob, first on its accepted tree and then live on the base `3a3d151e` and on `ad0e15f7`, in a
temporary detached worktree that was removed afterwards. W8–W11 ran without the ledger, W12–W23 with `--ledger` on
their accepted trees, and the live runs ran without it. W8–W10 were read with `core.autocrlf=false`, as at their
acceptance.

| Checker | Accepted tree | Errors there | Live on base `3a3d151e` | Live on `ad0e15f7` | New errors on `ad0e15f7` |
|---|---|---|---|---|---|
| W8 | `c9042d01` | 0 | 8 | 8 | none |
| W9 | `0d2a21d2` | 0 | 18 | 18 | none |
| W10 | `d9381479` | 0 | 1,086 | 1,198 | 111 changed outside scope; 1 wrapper count (溶岩) |
| W11 | `8364ea0a` | 0 | 1 | 1 | none |
| W12 | `1ea9a086` | 0 | 929 | 1,041 | 112 unexpected runtime changes |
| W13 | `84f30c23` | 0 | 902 | 1,015 | 113 unexpected runtime changes |
| W14 | `88b00032` | 0 | 759 | 873 | 113 unexpected; 1 unlisted byte change (鑑賞) |
| W15 | `56344ff8` | 0 | 700 | 815 | 114 unexpected; 1 unlisted byte change (固) |
| W16 | `4e3af28c` | 0 | 514 | 630 | 115 unexpected; 1 unlisted byte change (張) |
| W17 | `8ce19763` | 0 | 437 | 554 | 117 unexpected runtime changes |
| W18 | `0816548a` | 0 | 132 | 253 | 117 unexpected; 2 unlisted byte changes (製, 血液); 2 on 骨's distractors (胃 available) |
| W19 | `1bf9f9fe` | 0 | 192 | 316 | 124 changed outside scope |
| W20 | `17c88490` | 0 | 68 | 189 | 121 unexpected runtime changes |
| W21 | `d0286c14` | 0 | 94 | 218 | 124 changed outside scope |
| W22 | `df10e4b5` | 0 | 3 | 124 | 121 unexpected runtime changes |
| W23 | `ff7e82b5` | 0 | 0 | 124 | 124 changed outside scope |

Every replay on its accepted tree has no errors. The live counts on the base equal those recorded at W23's acceptance
except W19 (190 → 192) and W21 (92 → 94). Those two checkers count every changed path, and the base adds two W23
records after W23's accepted tree (`w23-author-validation-002.json`, `w23-closure-final.json`).

The live counts are informational. Each historical checker compares the tree with its own wave's scope, so a later
wave's work counts against it. On `ad0e15f7`, every new error names one of the 125 paths W24 changed, and no base
error disappears. Checkers that count only runtime cards see W24's 121 changed cards (53 word files, 38 kanji, 30
strokes), less those they check under their own rules. The three that count every path (W19, W21, W23) also see the
W24 checker, status register and test module, giving 124 (`manifest.json` is allowed). The specific errors are the
W24 closure and restoration edits on cards those waves authored: the added wrappers change their byte proof or link
count (溶岩, 鑑賞, 固, 張, 製, 血液), and 骨's restored 胃 replaces the adaptation W18 recorded while 胃 was absent.
W8, W9 and W11 check only their own cards and gain nothing.

On the acceptance revision `60807e54` the live counts are the same except W19 (327), W21 (229) and W23 (135). Each
gains exactly 11 errors and loses none: one per W24 record file added after `ad0e15f7`, each reported as a change
outside that wave's scope. The W24 checker reports none. [Validation 002](w24-author-validation-002.json) lists the
counts and the files.

All 17 closure test modules (W8–W24, 233 tests) pass on `ad0e15f7` and on `60807e54`, the second time within the full
suite of 360 tests.

## Deviations and English observations

- Two base gaps (泥棒→泥, 湖畔→畔) are recorded by re-binding, and 18 base-gap wrappers on 17 cards have no omission to
  remove; both are described above.
- The intake lists the cohort in code-point order, not the ticket's rank order.
- Seven target lesson files use CRLF line endings (kanji 侵, 兼, 冠, 創, 唇; words 兼任, 王冠). The checker normalizes
  CRLF when it compares fragments; the Russian files use LF.
- `words/河.md` was recorded at `3196c3a2` at the base, not `6af98cb7`; its bytes equal the target's.
- The title rule was declared before the scan, as the coordinator asked, but after the titles were written.
- Mutation campaign 001 ran on the uncommitted tree; campaign 002 on `ad0e15f7` is the one recorded.
- The acceptance ledger was written by a helper before `w24-closure-final.json` existed; the `--ledger` run then
  verified it, and the commit adding validation 002 adds that file, after which every cited evidence path exists.
- Recheck 003's optional polish of `words/原稿.md` l27 was not applied.
- The independent reviewer rechecked the records commit `9afdbe9e` in recheck 003. It did not recheck the records-only
  commits `98e4b5de` (the recheck record and the F4/O1 fixes) and `6049bbf3` (the superseding recheck message), the
  acceptance commit `60807e54` or the commit adding validation 002 and this acceptance text; these are checked by
  script and, before merge, by the self-review, not by the independent reviewer.
- No English observation: no target inconsistency was found in this wave's scope.

No ordinary Russian entry, release, media, device or checkpoint authority is claimed.
