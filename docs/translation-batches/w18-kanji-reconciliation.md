# W18: 60 N2 kanji lessons, restored distractors and inbound link closure

[Wave #177](https://github.com/stop-cran/learning-japanese-ru/issues/177) · [program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

**Author candidate, not source acceptance.** English `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; Russian base
`964f534b7c58b40ba9887f8f2062d915f9234d55`; learner revisions `a18e85625591f36821f25a01154bb9e252daaa80` (lessons,
strokes, wrappers, restorations and ruled edits), `1badd7b82bfa3814c726aed5bad818ec3ee43a8a` (eight Russian-only
exclusion pairs on six lessons) and `b7a05e3f0ca4ebeb65a6bf561c577e4aff493507` (fixes for
[independent review 001](w18-kanji-independent-review-001.md) on 16 new lessons; see the
[resolution](w18-kanji-review-resolution-001.md); [recheck 002](w18-kanji-independent-recheck-002.md) found the
learner fixes clean and two record defects, fixed as [resolution 002](w18-kanji-review-resolution-002.md) says;
the records-only [recheck 003](w18-kanji-independent-recheck-003.md) found no open finding). All 60 planned kanji were retained. As in W14, the
[candidate inventory](w18-closure-candidate-002.json) is the per-file intake at `b7a05e3f`; it supersedes
[candidate 001](w18-closure-candidate-001.json) at `1badd7b8`, from which only the 16 fixed lessons differ. It
identifies the 306 learner files (305 changed and the one unchanged deferred card) by path, decision and raw SHA-256,
and lists for each the added links, deferred navigation destinations, exclusions and readings, replaced distractors,
extra links, Russian-only exclusions and restored fields. The English material was read from Git objects, not from a
working English directory.

| Decision | Files | What changed |
|---|---:|---|
| Author the whole kanji lesson | 60 | Russian prose, tables and labels; Japanese metadata retained apart from the documented quiz adaptations. |
| Keep stroke bytes | 60 | Raw equality with the corresponding target blob, including line endings. Existing KanjiVG attribution applies. |
| Restore links only | 157 | 149 words and 8 kanji (凝, 庁, 皿, 竹, 管, 納, 貨, 鋭): 162 added wrappers to all 60 destinations; removing them reproduces the base bytes. |
| Restore quiz fields | 28 | 34 distractor positions returned to the target list in target order; 13 ruled prose edits; 17 added wrappers to 15 destinations on 14 of these lessons. Quiz exclusions unchanged. |
| Defer | 1 | `words/こぼす.md`: bytes and ledger record stay at the base. |

Together the wrap and restore cards make **171 reviewed-current cards (149 words, 22 kanji) with 179 inbound
wrappers** to the 60 new lessons. The ticket's 180 occurrences include the one link on the deferred `words/こぼす.md`.
Four of the 179 arrive inside group-A edits (筒 on 筋, 著 and 署 on 諸, 菓 on 課). Seven cards gain more than one
wrapper: 製 (衣 twice, 袋), 諸 (著, 署) and the words 森林 (森, 林), 炭鉱 (炭, 鉱), 省略 (省, 略), 輸血 (輸, 血) and
鉱石 (鉱, 銅). The 185 modified existing cards are the 171 plus the 14 restore lessons that gained no wrapper.

A wrapper turns an existing plain occurrence of a cohort kanji into a link: `[k](../kanji/k.md)` on a word card,
`[k](k.md)` on a kanji card. No other byte outside the registered edits changes.

## Quiz and navigation decisions

### Restored distractors

The inbound closure rule ([#7 comment 7430993713](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7430993713))
returns a restored lesson's whole distractor list to the target list in target order. Two positions keep their base
adaptation because the target kanji still has no Russian lesson: 札 position 1 keeps 木 (target 机) and 統 position 0
keeps 流 (target 充).

| Lesson | Base → current | Target, where different | Positions |
|---|---|---|---:|
| 床 | 店 庭 広 → 店 府 広 | | 1 |
| 序 | 広 庁 店 → 広 庁 預 | | 1 |
| 憎 | 増 贈 晴 → 増 層 晴 | | 1 |
| 札 | 礼 木 才 → 礼 木 村 | 礼 机 村 | 1 |
| 極 | 吸 急 横 → 吸 急 橋 | | 1 |
| 派 | 泳 洗 脈 → 泳 洗 泊 | | 1 |
| 浴 | 欲 容 活 → 欲 容 池 | | 1 |
| 混 | 根 昇 済 → 根 昇 泊 | | 1 |
| 測 | 則 側 活 → 則 側 池 | | 1 |
| 湿 | 温 昇 済 → 温 昇 泊 | | 1 |
| 灯 | 町 打 頂 → 町 打 村 | | 1 |
| 皮 | 破 彼 坂 → 波 彼 坂 | | 1 |
| 筋 | 勤 答 箱 → 勤 筒 箱 | | 1 |
| 築 | 筆 箱 算 → 筆 筒 算 | | 1 |
| 統 | 流 線 紙 → 流 練 紙 | 充 練 紙 | 1 |
| 線 | 紙 総 絵 → 泉 紙 総 | | 3 |
| 蔵 | 草 歳 感 → 臓 歳 感 | | 1 |
| 装 | 型 依 表 → 型 袋 表 | | 1 |
| 製 | 世 声 表 → 世 声 袋 | | 1 |
| 課 | 果 調 諸 → 果 菓 諸 | | 1 |
| 諸 | 者 緒 都 → 者 著 署 | | 2 |
| 象 | 家 弟 表 → 家 弟 衣 | | 1 |
| 貯 | 頂 打 貨 → 頂 打 貝 | | 1 |
| 贈 | 増 憎 敗 → 増 憎 層 | | 1 |
| 農 | 曲 良 豊 → 濃 曲 豊 | | 2 |
| 鉄 | 銀 失 夫 → 銅 銀 失 | | 3 |
| 順 | 川 顔 題 → 川 顔 額 | | 1 |
| 領 | 冷 題 顔 → 冷 額 顔 | | 1 |

The 34 changed positions bring in 29 new cohort values (21 distinct kanji); the other 5 positions only move existing
values into target order (線 2, 農 1, 鉄 2). No target exclusion on these lessons names a cohort kanji, so no exclusion
was restored. Where a restore lesson's exclusions differ from the target, the difference is a pre-existing Russian-only
guard that this wave leaves unchanged: 床 性; 序 元; 派 党, 校, 流; 浴 受, 泳; 測 計; 築 建, 造, 工, 構; 線 路, 途, 道;
蔵 貯, 収; 課 部, 科, 局; 諸 共; 象 形, 状, 体, 像; 順 番. 製 differs only by the absent 創, which stays in
`omittedQuizExclusions`.

### Ruled prose edits

Under the coordinator's pre-ruling in the ticket, which extends the #7 rulings
[7474455727](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7474455727) and
[7461897763](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7461897763), 13 Russian-only lines
that the restorations make false were edited. Group A removes absence or replacement wording inside an adapted bullet
and links the restored kanji as the target bullet does; group B deletes a whole absence bullet; group C deletes a whole
bullet that explains an adapted distractor as a quiz option. The [status register](w18-status-edits.json) records the
exact text and its SHA-256 is pinned in the checker. Line numbers are base lines. Quoted card text is
byte-verbatim, so its links are relative to `kanji/` and do not resolve from this file.

Group A (line replaced):

- 筋 line 50 (target line 50). Before: «- [竹](竹.md), «бамбук», — ключ вверху; у [箱](箱.md), «коробка; ящик», то же ⺮ вверху над другой частью. [勤](勤.md), «работа; усердие», тоже оканчивается на 力 и тоже читается キン. 筒 — «цилиндр; трубка» — пока отсутствует в этом наборе; вместо него отвлекающим вариантом выбран [答](答.md), «ответ; отвечать», у которого тоже ⺮ вверху над другой частью. Всё это разные кандзи.» After: «- [竹](竹.md), «бамбук», — ключ вверху; у [筒](筒.md), «цилиндр; трубка», и [箱](箱.md), «коробка; ящик», то же ⺮ вверху над другой частью. [勤](勤.md), «работа; усердие», тоже оканчивается на 力 и тоже читается キン. Всё это разные кандзи.»
- 課 line 45 (target line 44). Before: «- Правая часть похожа на [果](果.md), но 課 отличает 言 слева. У 菓 — «сладости» — вместо этого 艹 над 果. Карточки 菓 в этом наборе пока нет; вместо него отвлекающим вариантом выбран [調](調.md), «исследовать; настраивать», у которого тоже 言 слева.» After: «- Правая часть похожа на [果](果.md), но 課 отличает 言 слева. У [菓](菓.md) — «сладости» — вместо этого 艹 над 果.»
- 諸 line 43 (target line 42). Before: «- Сравните [者](者.md), «человек в определённой роли», с 著 — «писать; выдающийся» — и 署 — «подписывать; учреждение». Окружающие части меняют знак. 著 и 署 пока отсутствуют в этом наборе; вместо них отвлекающими вариантами выбраны [緒](緒.md), «шнур; начало», у которого 者 тоже справа, но слева 糸, и [都](都.md), «столица; большой город», где к 者 добавлено 阝 справа.» After: «- Сравните [者](者.md), «человек в определённой роли», с [著](著.md) — «писать; выдающийся» — и [署](署.md) — «подписывать; учреждение». Окружающие части меняют знак.»
- 贈 line 42 (target line 42). Before: «- Сравните [増](増.md), «увеличиваться», и [憎](憎.md), «ненавидеть»: слева у них 土 и 忄, а не 貝. 層 — «слой» — пока отсутствует в этом наборе; вместо него отвлекающим вариантом выбран [敗](敗.md), «неудача; поражение», у которого, как у 贈, слева 貝, но правая часть другая.» After: «- Сравните [増](増.md), «увеличиваться», и [憎](憎.md), «ненавидеть»: слева у них 土 и 忄, а не 貝.»

Group B (line deleted):

- 装 line 48: «- 袋 — «мешок» — пока отсутствует в этом наборе; вместо него отвлекающим вариантом выбран [依](依.md), «полагаться; зависеть», в котором тоже есть 衣. Это разные кандзи.»
- 順 line 47: «- 額 — «лоб; сумма; рамка» — пока отсутствует в этом наборе; вместо него отвлекающим вариантом выбран [題](題.md), «тема; вопрос», у которого, как у 順 и [顔](顔.md), «лицо; выражение», справа 頁.»

Group C (line deleted):

- 憎 line 49: «- Вариант [贈](贈.md) («дарить; вручать») тоже помогает различать форму: справа у него тоже 曽, но слева стоит 貝, а не 忄. Этот знак не означает ненависть.»
- 極 line 55: «- Для сравнения формы: у 橋 («мост») слева тоже 木, но правая часть другая. Варианты [吸](吸.md) («вдыхать; всасывать»), [急](急.md) («срочность; внезапность») и [横](横.md) («горизонталь; бок») тоже помогают различать форму: у 横, как у 極, слева 木, а 吸 и 急 не содержат 木. Ни один из этих знаков не означает крайность или полюс.»
- 派 line 46: «- Вариант [脈](脈.md) («пульс; вена») тоже помогает различать форму: правая часть у него похожа на правую часть 派, но слева стоит ⺼, а не 氵. Этот знак не означает фракцию.»
- 浴 line 47: «- Вариант [活](活.md) («жизнь; деятельность») тоже помогает различать форму: слева у него тоже 氵, а справа — 舌. Этот знак не означает купание.»
- 皮 line 44: «- Вариант [破](破.md) («разрывать; ломать») тоже помогает различать форму: справа в нём тоже есть 皮, а слева — 石. Этот знак не означает кожу или шкуру.»
- 築 line 44: «- Вариант [箱](箱.md) («коробка; ящик») тоже помогает различать форму: у него тот же верх ⺮, а внизу 相. Этот знак не означает строительство.»
- 領 line 46: «- Вариант [題](題.md) («тема; вопрос») тоже помогает различать форму: справа у него тот же 頁, а слева — 是. Этот знак не означает территорию.»

The links dropped from these lines (憎→贈; 極→吸, 急, 横; 派→脈; 浴→活; 皮→破; 筋→答; 築→箱; 装→依; 課→調; 諸→緒, 都;
贈→敗; 順→題, 顔; 領→題) point to existing lessons, so no link breaks. On 序 l46, 派 l45, 皮 l42, 築 l43, 統 l49,
蔵 l46, 製 l49, 貯 l22, 線 l54, 農 l44 and 鉄 l45 the comparison prose stays true and gains wrappers only; 製 l27 also
gains a wrapper. On 製 the three wrappers are 製:27 (衣 once; the second 衣 on that line stays plain) and 製:49 (衣 and
袋). 製 l50, 貯 l43 and 線 l23 are true comparisons that stay byte-unchanged. 順's 番 exclusion
bullet stays; after the deletion above it is line 47.

**Class scan.** The rule was declared before the run. The body lines (after the closing front-matter `---`) of all 28
restore lessons at `1badd7b8` (byte-identical at `b7a05e3f`) were searched case-insensitively for «исключ», «вариант», «отвлека», «отсутств», «вместо»,
«пока нет», «нет в этом», «в этом наборе» and «выбран», and for any kanji in the symmetric difference between the base and
current distractor lists: 35 lines on 21 lessons (45 lines on 24 lessons at the base). None is false at the current
revision:

- 9 document a quiz exclusion: 床 l45, 測 l47, 筋 l51, 線 l55, 製 l51, 課 l47, 諸 l44, 象 l46, 順 l47;
- 17 are true comparisons: 序 l46, 派 l45, 皮 l42, 筋 l50, 築 l43, 統 l49, 線 l23, 線 l54, 蔵 l46, 製 l49, 製 l50,
  課 l45, 諸 l43, 貯 l22, 貯 l43, 農 l44, 鉄 l45 (筋 l50, 課 l45 and 諸 l43 are the group-A results; 線 l23, 製 l50 and
  貯 l43 are byte-unchanged; the other 11 gained wrappers only);
- 9 match a marker by coincidence: 憎 l48 and 極 l53 («вместо» in a shape or spelling note), 筋 l40 («выбраны», chosen
  readings), 統 l36, 蔵 l30, 蔵 l45 and 領 l43 («вариант» of a spelling or reading), 蔵 l35 («отсутствия» of examples) and
  貯 l16 (its radical 貝).

**Absence scan.** The .md and .json files under `words/`, `kanji/`, `grammar/`, `articles/` and `counters/` were searched
for 26 absence markers: «пока нет», «ещё нет», «еще нет», «пока отсутств», «не включ», «нет отдельн», «отключ», «здесь
нет», «не добавлен», «появится», «нет статьи», «нет карточки», «отсутствует», «пока не добав», «нет собственной», «в
коллекции нет», «в коллекции пока», «отсутству», «нет карточ», «пока не», «в этом наборе», «вместо него», «вместо них»,
«выбран», «заменён», «заменен». `reading/` and `curriculum/` do not exist in this tree. At the base (5,732 files) 632
lines match and 19 of them name a cohort kanji. Exactly six of those call a cohort kanji absent, and they are the six
pre-ruled lines: 筋 l50, 装 l48, 課 l45, 諸 l43, 贈 l42, 順 l47. The other 13 are coincidences: kanji 及 l41, 筋 l27,
筋 l40, 蔵 l46, 電 l32 and words ゼロ l26, 宿泊 l29, 濃い l25, 略す l35, 省く l16, 衣食住 l35, 辺り l25, 預ける l25. At
`1badd7b8` (5,792 files) 627 lines match, 14 name a cohort kanji, and none calls one absent; the only new hit is 永 l42
(«выбранная запись», the JMdict entry for 永い). At `b7a05e3f` the scan returns the same 5,792 files, 627 marker lines
and 14 cohort hits, with identical paths and line numbers; the review-001 fixes add or remove no marker line. Outside
that scope, `README.md`, `scenes/きらきら.json` and `scenes/にこにこ.json` have one marker line each, and none names a
cohort kanji.

### Adapted distractors on the new lessons

Of the 180 target distractor positions on the 60 new lessons, 17 name another cohort kanji, 149 an existing lesson and 14
a kanji with no Russian lesson. A new lesson keeps every available target distractor in position. The 14 positions on 12
lessons use alternatives, each explained by shape in the lesson with a meaning contrast and linked from it (the checker
lists these as the only extra links: 13 occurrences on 11 lessons; 炭 already links 灰 in the target). Line numbers are at
`b7a05e3f`:

| Lesson | Target → Russian | Shared shape | Lesson | Target → Russian | Shared shape |
|---|---|---|---|---|---|
| 永 l44 | 氷 → 泳 | 永 on the right of 泳 | 腰 l46 | 肩 → 服, 胸 → 腹 | 月-shaped part on the left |
| 輸 l43 | 軽 → 転 | 車 on the left | 鈍 l51 | 純 → 鋭 | narrow 金 on the left |
| 骨 l44 | 胃 → 育, 肩 → 背 | lower 月-shaped part | 鉱 l44 | 械 → 鉄 | narrow 金 on the left |
| 委 l41 | 季 → 秋 | 禾 | 零 l48 | 雲 → 雪 | 雨 on top |
| 炭 l41 | 岩 → 灰 | 灰 is the lower part of 炭 | 濃 l43 | 浅 → 混 | 氵 on the left |
| 池 l43 | 沈 → 油 | 氵 on the left | 練 l46 | 純 → 続 | 糸 on the left |

鈍/鋭 is an antonym pair and the lesson says so. At `1badd7b8` 腰 used 背 («спина; рост») for 肩; review 001 (F2) showed
that bare «спина» is a doubtful answer for 腰 (Russian `words/腰.md` l32–34 contrasts the whole back with its lower part;
JMdict 1288340 sense 1 “lower back”). It is replaced by 服 («одежда»), and 背 is now a Russian-only exclusion on 腰; there
is no curated 腰–背 edge left. 背 remains a distractor on 骨, whose title «кость; скелет» it cannot answer. For 濃, 深 («глубокий»)
was rejected as a distractor because a dark, deep colour can be described with either word; since `b7a05e3f` it is also a
Russian-only exclusion on 濃. Each explanation states the distractor's own meaning; none rests on a shared English gloss,
and none states a voice, transitivity or subject/object relation. This does not assert equal difficulty.

### Russian-title overlap scan

The scan rule was declared on 2026-12-07, before any W18 title was written and before the scan ran. The pool is every
Russian kanji title in the W18 tree (885 existing and 60 new); kanji meaning quizzes draw only on kanji titles, so word
titles are out of scope. Tokenization follows the W15 rule
([resolution 002](w15-words-review-resolution-002.md)): a title is split into segments at «;» outside parentheses; each
segment is lower-cased and split into Cyrillic and Latin words, with ё folded to е and no stop list. Each new title was
compared with every other title. Three classes are adjudicated: **S** (W14 rule,
[w14-kanji-reconciliation.md:90-94](w14-kanji-reconciliation.md)) the titles share an exact segment; **E** (W15) the
whole-title token sets are equal; **A** (W15) one token set is a proper subset of the other. A flagged pair passes only
if one side guards it with `quiz_exclusions`; a flagged pair that is a curated distractor on either side is a conflict.
Class O (a shared word, neither set containing the other) and class B (a segment quoted in a body line) are not
adjudicated. The scan is a search aid, not proof that no other confusable pair exists.

The scan printed 19 rows, all guarded and none a conflict; rerun at `b7a05e3f`, after the round-1 fixes, it printed the
same 19 rows (no title changed). They are 18 unordered pairs: 略/省 appears once from each new lesson.

| Pair | Class | Titles |
|---|---|---|
| 委~任 | S | «поручать; комитет» / «ответственность; поручать» |
| 略~減 | S | «сокращать; опускать» / «уменьшаться; сокращать» |
| 略~省, 省~略 | S | «сокращать; опускать» / «министерство; опускать» |
| 硬~固 | S | «твёрдый; жёсткий» / «твёрдый; твердеть» |
| 符~印 | S | «знак; талон; амулет» / «печать; знак» |
| 紅~赤 | A | «алый; тёмно-красный» / «красный» |
| 脂~油 | S | «жир; сало» / «масло; жир» |
| 薄~細 | S | «тонкий; разбавленный» / «тонкий; мелкий; подробный» |
| 衣~服 | S, A | «одежда; одеяние» / «одежда» |
| 被~受 | S | «покрывать; подвергаться» / «получать; подвергаться» |
| 被~塗 | S | «покрывать; подвергаться» / «красить; покрывать» |
| 裏~側 | A | «обратная сторона; подкладка» / «сторона» |
| 超~凌, 超~勝 | S | «превышать; превосходить» / «выдерживать; превосходить», «побеждать; превосходить» |
| 超~越, 超~過 | S | «превышать; превосходить» / «пересекать; превышать», «проходить; превышать» |
| 辺~周 | S | «окрестность; край» / «окружность; окрестность» |
| 辺~際 | S | «окрестность; край» / «край; случай» |

Beyond the scan, doubtful semantic pairs noticed while authoring are guarded on the new lesson with a documented
Russian-only exclusion ([#7 comment 7467321932](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7467321932)):

| Lesson (title) | Guards (titles) | Evidence |
|---|---|---|
| 永 (вечность; долгий срок) | 久 (долгое время) | target 永 l42; Russian `words/永久.md` «постоянство; вечность» |
| 泊 (ночевать; стоять на якоре) | 宿 (ночлег; гостиница) | target 泊 l46 (Russian l47) |
| 材 (лесоматериал; материал) | 木 (дерево; древесина), 料 (материалы; плата) | target 材 l39 calls 木 a useful comparison, not reliably wrong; Russian `words/木材.md` «древесина; лесоматериал»; target 材 l20 and l28 for 料 |
| 林 (роща; лесистая местность) | 森 (лес) | target 林 l40 |
| 府 (городская префектура; администрация) | 庁 (государственное ведомство), 局 (управление; отделение), 署 (подпись; госучреждение) | 府→庁: target 府 l37 compares 庁 directly. 府→局 and 府→署 are a conservative design choice, not a claim of lexical identity: «администрация» against «управление» and «госучреждение», all naming a government body; target 府 l37 does not compare 局 or 署 |
| 署 (подпись; госучреждение) | 院 (учреждение), 庁, 局 | 署→院: the segment «госучреждение» against «учреждение». 署→庁 and 署→局: conservative title-segment design, as for 府→局 (no direct target comparison) |
| 著 (сочинять (книгу); заметный) | 書 (писать), 筆 (кисть для письма; написание текстов) | 著→書: Russian `words/著す.md` excludes 書く. 著→筆: conservative design on the segment «написание текстов» against «сочинять (книгу)»; the 著す–書く word guard does not by itself justify it |
| 預 (отдавать на хранение; принимать на хранение) | 蔵 (хранилище; хранить), 収 (собирать; хранить), 保 (оберегать; сохранять) | 預→収 and 預→蔵: 預かる, pinned JMdict 1544970 sense 1 “to look after; to keep; to hold on to”, against the segment «хранить». 預→保: conservative design on «сохранять»; the cited evidence does not establish its necessity (UNVERIFIED, not disproved). Russian `words/預かる.md` excludes 保存, a word-level guard that does not itself justify these kanji pairs |
| 逆 (обратный; противоположный) | 反 (противоположность; обратное направление) | Russian 反 title; `words/反対.md` |
| 照 (освещать; светить) | 光 (свет) | target 照 l44 |
| 筒 (цилиндр; трубка) | 管 (труба; надзирать) | target 筒 l41; Russian 管 l43 |
| 輸 (перевозить; транспортировать) | 運 (переносить; удача) | Russian `words/運ぶ.md` «нести; перевозить» |

The second learner revision `1badd7b8` added eight guard pairs on six lessons: 逆 反, 材 料, 府 庁 局 署, 照 光, 筒 管 and
輸 運. Review 001 (F3) then showed that title matching misses defensible answers in bare or custom pools, and the learner
revision `b7a05e3f` added 16 more guards on 14 lessons. In each row below the arrow runs from the prompt to another card's
label that could answer it; it does not assert synonymy, and a guard on either side suffices because the test is
pairwise:

| Lesson (guard) | Direction and label segment | Evidence |
|---|---|---|
| 輪 (円, 丸) | 輪（わ）→ «круг» in 円 «иена; круг» and in 丸 «круглый; круг» | pinned JMdict 1555710 sense 1 “ring; circle; loop”; Russian 輪 l21, l30 |
| 鈍 (遅) | 鈍い → «медленный» in 遅 «опаздывать; медленный» | JMdict 1582430 sense 4 “slow; sluggish”; Russian `words/鈍い.md` l9 already excludes 遅い |
| 符 (札) | 札（ふだ）→ «амулет» in 符 «знак; талон; амулет» | JMdict 1298970 sense 5 “charm; talisman”; Russian 札 l41 |
| 郵 (便) | 便（びん）→ «почта» in 郵 «почта; почтовая служба» | Russian 便 l59–60 |
| 辺 (岸) | ほとり → «берег» in 岸 «берег; речной берег» | JMdict 2842190 sense 1 “side (esp. of a waterbody); edge; bank; shore”; Russian 辺 l21, l33, l44 |
| 脳 (頭) | 頭（あたま）→ «разум» in 脳 «мозг; разум» | JMdict 1582310 sense 3 “mind; brains; intellect”, restricted to あたま: EN `docs/n2-batch-sources/batch-19.json` l649–651, l692–702 at `d63eadfa`, and the entity-expanded capture of [045 source adjudication](045-body-health-safety-source-adjudication.json); Russian 脳 l46 |
| 層 (階) | 層 → «этаж» in 階 «этаж; лестница» | EN batch-06 KANJIDIC2 meanings of 層 include “story, floor”; JMdict 1164340 sense 3 (一層 “lowest floor (of a building)”); Russian 階 l3, l20 |
| 練 (習) | 練 → «практиковаться» in 習 «учиться; практиковаться» | JMdict 1559140 (練る) sense 3 “to train; to drill”; Russian 練 l21, l45 |
| 衣 (装) | 装（装い）→ «одежда» in 衣 «одежда; одеяние» | JMdict 1855190 sense 1 “dress; outfit; …”: EN `docs/n2-batch-sources/batch-20.json` l5203–5205, l5220–5233 at `d63eadfa`; Russian 装 l30–33 (装い «одежда; наряд; облик») |
| 柱 (支) | figurative 柱 → «поддержка» in 支 «поддержка; ответвление» | JMdict 1426480 sense 2 “support; prop; mainstay”; Russian `words/柱.md` l32–33 |
| 預 (委, 任) | 預ける → «поручать» in 委 «поручать; комитет» and in 任 «ответственность; поручать» | JMdict 1544990 sense 2 “to put (someone) in charge of; to leave (a matter) in someone's hands”; the existing 委–任 guard covers neither pair |
| 永 (長) | temporal 長い → «долгий срок» in 永 «вечность; долгий срок» | JMdict 1429750 sense 2 “long (time); protracted; prolonged”, no sense-level spelling restriction, entry spellings 長い and 永い: EN `docs/n2-batch-sources/batch-12.json` l1015–1017, l1031–1052 at `d63eadfa` (pinned JSON, not the original XML); Russian 長 l22, l29 and 永 l38 (永い, studied with 長い); [028 source adjudication](028-colour-shape-size-source-adjudication.json) l64 |
| 濃 (深) | 濃 ↔ 深 «глубокий» for a dark colour only, not depth generally | JMdict 濃い 1469890 sense 1 “deep (colour); dark”: EN `docs/n2-batch-sources/batch-14.json` l2428–2436; 深い 1362640 sense 8 “deep (color); dark”: EN `docs/n2-vocabulary-batch-sources/batch-35.json` l14473–14483, both at `d63eadfa`; see also the adapted-distractor note above |
| 腰 (背) | 腰 → «спина» in 背 «спина; рост» | JMdict 1288340 sense 1 “lower back; waist; hips”; Russian `words/腰.md` l32–34 |

Together these make **54 Russian-only exclusions on 33 lessons** (18 from the scan, 36 beyond it), appended after the
available target exclusions: 筒 管 · 裏 側 · 輸 運 · 逆 反 · 衣 服 装 · 泊 宿 · 委 任 · 材 木 料 · 林 森 · 永 久 長 ·
照 光 · 略 省 減 · 硬 固 · 符 印 札 · 紅 赤 · 脂 油 · 脳 頭 · 腰 背 · 薄 細 · 被 受 塗 · 超 越 過 勝 凌 · 輪 円 丸 ·
辺 周 際 岸 · 郵 便 · 鈍 遅 · 府 庁 局 署 · 濃 深 · 練 習 · 署 院 庁 局 · 著 書 筆 · 預 蔵 収 保 委 任 · 層 階 · 柱 支.
Several titles were chosen to avoid overlaps: 永 avoids 久, 著 avoids class A with 書, 預 avoids 取, 森 is «лес» rather
than «лес; чаща». 鈍 drops «медлительный» because of 遅; as review 001 noted, that alone only hid the match, so 遅 is now
also excluded. A symmetric check across all 945 kanji lessons at `b7a05e3f` finds 145 lessons with exclusions, 587
directed exclusion entries (585 distinct unordered pairs) and 2,573 distinct unordered distractor pairs, and no pair that
is both an exclusion and a distractor. (At `1badd7b8` the figures were 136 lessons, 571 entries, 569 unordered pairs and
the same 2,573 distractor pairs; the earlier text here mislabelled 569 as lessons and 2,573 as exclusion pairs.) The test
is **pairwise** ([format reference](../content-format-reference.md)); it neither generates transitive exclusions nor
clears every semantic overlap in uncurated pools.

Near-synonym and shape clusters named in the ticket: 筒/管/箱 (筒→管 excluded; 管 compares 筒 in its body); 編/練/組
(編 compares 組 in its body); 輸/送/運 (輸→運 excluded; 送 on three 輸 body lines); 逆/反, 泊/宿, 材/料, 永/久, 略/省,
硬/固, 紅/赤, 被/受, 超/越, 辺/周, 府/庁, 著/書, 脳/頭, 濃/深, 練/習 and 層/階 are excluded; 林/森/村 (林→森 excluded;
村 is a 森 distractor); 灰/炭 (灰 is a 炭 distractor); 照/明/光 (照→光 excluded; 明 on two 照 body lines); 脳/頭 and 濃/厚
are also body comparisons; 鈍/鋭 is a distractor pair; 黄/色 appears on five 黄 body lines and 署/署名 on five 署 body
lines; 臓 is a restored 蔵 distractor; 菓/果 are compared in both bodies; 貝/具 and 柱/住 are distractor pairs. For
袋/包, 薄/厚, 複/重, 預/頂 and 額/顔 only the current titles were compared: the scan did not flag them and neither title
offers a label that answers the other's prompt, so no guard was added. This is not a claim that the kanji are unrelated
(薄 and 厚 are opposites in thickness).

Every target exclusion and quiz reading on the 60 new lessons is available, so none is omitted. 21 optional navigation
destinations on 17 new lessons have no Russian card and stay plain text, each recorded in the candidate and proposed as
an `omittedOptionalLinks` entry: 委 `../words/委託.md`, `季.md`; 橋 `../words/桟橋.md`; 永 `氷.md`; 波
`../words/津波.md`; 炭 `../words/薪炭.md`; 省 `../words/反省.md`; 競 `../words/競艇.md`; 紅 `../words/口紅.md`; 練
`純.md`; 脂 `../words/脂肪.md`; 臓 `../words/肝臓.md`; 衣 `補.md`; 貝 `販.md`, `貿.md`; 辺 `../words/周辺.md`; 駐
`../words/駐屯.md`; 骨 `../words/拳骨.md`, `肩.md`, `胃.md`; 黄 `../words/硫黄.md`. No learner text says a question
is disabled or a card is absent; a search of the 60 lessons for «отсутств», «в этом наборе», «пока нет», «вместо
него», «вместо них» and «не включ» finds nothing, as the absence-prose reading of
[#7 comment 7461897763](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7461897763) requires.

English-dependent wording was re-expressed for Russian readers (lines at `b7a05e3f`):

| Lesson | Line | Adaptation |
|---|---|---|
| 泉 | 41 | The target's note on English *spring* as a season becomes «泉 — родник, источник; весна — 春», with 春 linked. At `1badd7b8` the note still explained the English gloss; review 001 (O1) suggested dropping that detour. |
| 紅 | 49 | «names black tea in English» becomes «紅茶 — это чёрный чай»; the JMdict 紅い/赤い comparison is kept. |
| 脂 | 45 | The «broad English oil label» becomes a direct statement that 石油 is not a synonym for food fat. |
| 脳 | 47 | English *brains* becomes colloquial Russian «мозги» (line 46 at `1badd7b8`). |
| 預 | 45 | «two English glosses» becomes «значений двух частей». |
| 硬 | 21 | «English hard also means difficult» becomes a direct statement that 硬い is not a general adjective for difficult questions. |
| 符 | 42 | «The English word sign is broad» becomes «Русское «знак» тоже широкое». |
| 柱 | — | The target's l40 note (English *post* is not postal mail) is dropped; «столб; опора» has no such ambiguity. |
| 橋 | 40 | 桟橋 has no Russian word card, so the note refers to the reading shown on this card rather than to the linked article. Since `b7a05e3f` (review 001, F4) it says that only the initial は of はし voices to ば. |

On 骨 and 黄 the target's glued kanji-and-kana tokens (骨こつ, 骨ほね, 骨折こっせつ, 骨格こっかく, 黄色きいろ, 黄金こがね) are
written in the Russian inline-reading notation, for example 骨折（こっせつ）; the checker lists each as a notation pair.

**Deferred card.** `words/こぼす.md` is source-changed: between `6af98cb7` and the target its source changed only at
line 20 (an 愚痴 link). The target links 零 at line 26, where the Russian card has plain 零. Under the inbound-closure
rule a source-changed card waits for its whole-word reconciliation, so its bytes (raw SHA-256
`01bd134c130976b6bca00015191c5f3814114ab3b21cbb214b46f47fa00640cb`) and ledger record stay at the base; the candidate
records the one deferred link to `kanji/零.md`. The base record has no `omittedOptionalLinks` field, although its source
at `6af98cb7` already linked 零; that gap stays with the deferred record for its reconciliation.

## Proposed accounting, not yet acceptance

The ledger is unchanged at this stage. On acceptance it would grow from 6,622 to 6,742 records: 120 new records (60
lessons, 60 stroke files) and 185 updated ones (157 wrap, 28 restore), each with this record as evidence and a W18
adaptation note. `words/こぼす.md` stays at the base.

- **Omitted optional links: 603 on 423 records → 570 on 403 (57 removed, 24 added; 40 records leave the list, 20
  join).** The 57 closed entries are on 50 records; 52 of them name a cohort kanji, matching the ticket's 52 on 50. The
  other 5 were stale: the base cards 切符 (切), 郵便局 (便, 局), 黄色 (色) and 黄色い (色) already linked those existing
  kanji. The 24 added entries are the 21 on new lessons above and 3 that the base records of wrap cards lacked although
  their sources link an absent kanji: `words/椎骨.md` `../kanji/椎.md`, `words/樹脂.md` `../kanji/樹.md`,
  `words/血液.md` `../kanji/液.md`.
- **Omitted quiz exclusions: 19 pairs on 12 records, unchanged.** 製's 創 stays.
- **Omitted quiz readings: 1 value on 1 record, unchanged** (倣 ホウ).
- **Source commit:** 132 wrap records move from `6af98cb7` to the target; the other 25 wrap and 28 restore records are
  already at the target. `words/こぼす.md` stays at `6af98cb7`.

Entries kept on updated records: 凝 (冗, 准), 管 (`../words/管轄.md`), 床 (底), 序 (秩序), 派 (the ways-arts-and-teachings
article), 統 (充), 蔵 (庫), 装 (舗装, 装甲), 製 (創), 課 (賦課), 諸 (諸侯), 贈 (贈呈) and 農 (辰). Acceptance and
progress require separate evidence.

The acceptance revision `744678402ac6485fa783a09d818222e263e5d9e9`, made after
[recheck 003](w18-kanji-independent-recheck-003.md), records these counts for the learner bytes of `b7a05e3f`. All 305
new and updated records are accepted and complete; each cites this record, the status register, the
[final closure output](w18-closure-final.json), the three review records, both resolutions and the
[reviewed source](w18-kanji-reviewed-source.json), and carries a W18 adaptation note.
On the 132 wrap records it moves `sourceCommit` from `6af98cb7` to the target `d63eadfa`, as the checker's `--ledger`
mode requires; their source hashes are unchanged, because those English blobs are identical at both commits. The
generated progress report moves reviewed-current from 5,753 to 5,873 and pending from 4,427 to 4,307; source-changed
stays at 869 and draft-reviewed-runtime-blocked at 2. [Validation 003](w18-author-validation-003.json) records the audit.

**Correction, 2026-12-07.** In validation 003, `manifest.entries` is 6,742. That is the total `tools/build_manifest.py`
prints: 6,737 entries in the `files` map, 3 images and 2 scene catalogs. The record's note instead says that `entries`
counts the `files` map and that the total is 6,747. Both statements are wrong. The signed record stays unchanged. Its
manifest hash, its content version `601a5deda0dea3d4` and its byte-identical regeneration are unaffected.

## Byte proof and its limits

The 13 ruled edits are recorded in the [status register](w18-status-edits.json) (raw SHA-256
`8b561e7199720c5755c07d43bd91fdcce452f930965fae16041010379a4a8530`). The checker pins that hash, so the audited revision
cannot extend its own exceptions.

The [W18 checker](w18-closure-check.py) reads every input from immutable Git objects. For a new lesson it requires the
metadata other than the title, exclusions, distractors and quiz readings to equal the target, the exclusions to be the
available target list followed by the Russian-only guards, the distractors to be the target list with only the declared
replacements, the link destinations to be the available target destinations plus the declared extra links, every target
Japanese text to be present, and the stroke file to equal its target blob. For an existing card it sets the restored
distractor list (keeping the two adapted positions), applies each registered edit to the base bytes after requiring its
before text to occur exactly once, requires the number of cohort links to equal the target's, and requires the current
bytes with every cohort-link wrapper removed to equal that result, newlines included. Since review 001 (F7) it also
requires each cohort wrapper on an existing card to show exactly its destination's glyph as its visible label, so
`新 и [старое](../kanji/新.md)` fails even though stripping it reproduces the expected bytes. It does not compare link
positions with the target, so it does not show which of several occurrences of the correct glyph was linked. The
deferred card must be source-changed and byte-unchanged. Any other change is an error only within the tree that
the W13 helpers enumerate: the eight namespaces `words`, `kanji`, `strokes`, `articles`, `reading`, `grammar`,
`curriculum` and `counters` (so not, for example, `scenes`, `images` or `audio`); the ledger checks, including the
deferred record, run only with `--ledger`.

```text
python -X utf8 -B docs/translation-batches/w18-closure-check.py --revision <revision> [--ledger] [--output <file>]
python -X utf8 -B -m unittest discover -s tools -p test_w18_closure.py
```

Default mode verifies the candidate bytes, **not** the ledger. `--ledger` additionally compares each touched record's
omission fields and hashes with the source and the present destinations, including empty fields, requires an accepted
complete record with W18 evidence and a W18 adaptation note, requires that a wrap or restore record's source was
unchanged at the base, keeps the deferred record at the base, and rejects a change to any other record. The candidate
output has no errors (exit 0): 306 records, of which 60 author, 60 copy strokes, 157 wrap, 28 restore and 1 defer
([candidate output 002](w18-closure-candidate-002.json), on `b7a05e3f`; [candidate output 001](w18-closure-candidate-001.json)
on `1badd7b8` is kept as history). With `--ledger` on the acceptance revision `74467840` it also has no errors
([final output](w18-closure-final.json); apart from `revision` and `verifiedLedger` it equals candidate output 002); on
`b7a05e3f`, whose ledger is still the base's, `--ledger` fails with 1,062 errors. Counts and byte equality do not
establish that a gloss is correct.

The 22 fixture tests in [the W18 test module](../../tools/test_w18_closure.py) pass with the unmodified checker. The first
campaign of 118 single-site mutants left one survivor: a restoration that ignored whether the target distractor is a
cohort kanji. A test case for a non-cohort adaptation now kills it. The second campaign (checker SHA-256 prefix
`89f8fe27`) and the third (`e8bed088`) ran 118 mutants each: 67 semantic, 39 that force a check to pass and 12 that drop
an error. None survived. After review 001 (F7) added the visible-glyph check and its negative test, a fourth campaign on
the current checker (SHA-256 `96b1d569f39ad8de09f931286a559e80517c00ea2aa4b24421b868344862f8f1`) ran 123 mutants: the
same 118 plus five on the glyph check (four semantic: loop skipped, any destination accepted, destination compared
with itself, only multi-character labels checked; one forcing it to pass). None survived. In every campaign two were
killed only by a test error, so those paths fail closed: removing the kept-index bound (an index error) and removing the
ledger sweep's empty base default. The campaigns are not exhaustive. The CLI tests call `main` with an injected loader
and with patched Git object reads; only the invocation above exercises real Git.

The W8–W17 checkers are historical receipts, not forward-compatible W18 gates. Each returned exit 0 with no errors on its
own accepted tree (W12–W17 also with `--ledger`): W8 `c9042d01`, W9 `0d2a21d2`, W10 `d9381479`, W11 `8364ea0a`, W12
`1ea9a086`, W13 `84f30c23`, W14 `88b00032`, W15 `56344ff8`, W16 `4e3af28c` (merge `c53399a1` keeps its tree) and W17
`8ce19763` (signed head `475cd7e3` adds only records; merge `964f534b` keeps that tree). For W8–W10 the replay
materialized the historical checker's bytes and raw blobs from Git. On `b7a05e3f` each reports the W18 changes, as
expected (informational, exit 1); every count and error list is identical to the run on `1badd7b8`:

| Checker | Errors | What they report |
|---|---:|---|
| W8 | 8 | wrappers on 糸, 仮名, 四角, 改造, 消防署, 温泉, 農村, 鉄橋 |
| W9 | 17 | 15 wrappers; わざわざ authored; わざと edited |
| W10 | 965 | 958 files outside its scope; 6 wrappers (普及, 硬貨, 総額, 課税, 諸島, 銅貨); 挙 restoration metadata |
| W11 | 1 | 催 |
| W12 | 808 | 798 outside its scope; 10 unlisted changes |
| W13 | 770 | 767 outside its scope; 司, 系, 級 |
| W14 | 627 | 610 outside its scope; 12 unlisted; distractors 極, 製; replaced-available 橋 on 極, 袋 on 製; links 極 |
| W15 | 568 | 563 outside its scope; 凝, 張, 極, 激, 耐 |
| W16 | 382 | 353 outside its scope; 11 unlisted; distractors and links 憎, 派, 浴, 皮, 築, 領; replaced-available 層 on 憎, 泊 on 派, 池 on 浴, 波 on 皮, 筒 on 築, 額 on 領 |
| W17 | 305 | 304 outside its scope; 派 |

All eleven closure test modules (W8–W18, 129 tests) pass on this branch. No historical checker or signed receipt was
modified. None of these measurements demonstrates device behavior or release readiness.

## Deviations and English observations

- 179 wrappers, not the ticket's 180: the one link on `words/こぼす.md` is deferred with the card.
- 54 Russian-only exclusions on 33 lessons, not about 30 on 19. The first candidate had 38 on 24: 20 guards beyond the
  scan, eight of them (on six lessons) added in `1badd7b8`. Review 001 added 16 more on 14 lessons in `b7a05e3f`: 14
  pairs that a title scan cannot find (F3), 濃–深 (F1) and 腰–背 (F2).
- 腰's adapted shape distractor is 服, not the first candidate's 背: review 001 (F2) showed that «спина» can answer 腰.
  背 is now a Russian-only exclusion.
- Review 001 (F6) corrected several labels in the first records: the eight `1badd7b8` pairs were on six lessons, not
  six pairs; the wrapper lines on 製, 貯 and 線; and the exclusion and distractor-pair totals.
- 57 omitted-link entries close, not 52: the 52 match the ticket and 5 were stale. Three base gaps are added.
- 185 updated ledger records, not 171: the 14 restore lessons without a wrapper are updated too.
- 森's title is «лес», not the first draft «лес; чаща».
- The class scan found 35 lines; an exploratory run before the marker list was declared found 34. The only difference
  is 筋 l40, a coincidence.
- The absence scan found no absence line beyond the six pre-ruled ones. 順's exclusion bullet moved from line 48 to 47.
- `reading/` and `curriculum/` do not exist in this tree.
- English observations, sent to the coordinator and not filed: English 逆 «reverse; opposite» and 反 «oppose; reverse»
  share «reverse» with no English exclusion; English 材 «timber; material» and 料 «materials, fee» have no English
  exclusion, although English 材 l39 calls 木 a useful comparison rather than a reliably wrong answer.

No ordinary Russian entry, release, media, device or checkpoint authority is claimed.
