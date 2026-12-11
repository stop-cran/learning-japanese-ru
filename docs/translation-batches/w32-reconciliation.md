# W32 — 47 N1 kanji and 12 words

Author reconciliation for [#205](https://github.com/stop-cran/learning-japanese-ru/issues/205), part of [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7). It records what the author did. It is not a review, a source acceptance, a checkpoint or a release approval, and it does not replace the coordinator-owned register, ledger, manifest or closure checker.

The fixed English target is `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The Russian base is W31 `9513d7bb3c899e52a024ce29d9e59552a577d76f`, and the pre-authoring inventory is [`w32-intake.json`](w32-intake.json) at `e00472ba398fa706b691e358640a073ce8e2b77e`. No English working tree was an input. Mechanical locators from `375d2f535744a0c82650741226ebc05ae83737b2:docs/translation-batches/w32-source-locators.json` helped find cited evidence. They are not semantic approval. Every sense quoted below was read in the named XML at the fixed English commit.

The author commits are, in order:

| Commit | Content |
|---|---|
| `db516928951a9d2270361ed392ef582236a8fbc5` | kanji 較 冶 惜 亭 巳 松 桃 畝 |
| `d911ffd1db1d007fac813e631457ccc0fb51771a` | kanji 稲 緊 蚊 蛍 蛇 豚 隼 鶏 |
| `55915fa99aa51a6ac9f99ae729a309166f7dab0d` | kanji 呈 隊 珠 乃 倉 偵 冴 寅 |
| `5025f26e34ca0c9cffa4bb3fbf2accd92564d64c` | kanji 峠 懐 柳 椎 漠 獣 砲 糖 |
| `471c414a97377ee054dc27d866c2992f1ee6be72` | kanji 羊 鯨 鴻 鹿 昆 倹 卸 岬 |
| `327b100723fd7d5c39cdbc1317e6ebe238bb2135` | kanji 崎 慰 抽 街 鉛 宜 拙 |
| `3322b8e23c96baa774d8f5e48830789637587ca0` | words 倹しい 倹約 兵隊 冴える 冶金 探偵 料亭 昆虫 珠算 真珠 稚拙 贈呈 |
| `635b8dee92d3e5a55e2f4c19cdf58d1fcd5bebcd` | existing-card links, quiz metadata and coupled prose |
| `a3dd20cbd4f478018eb4ee57cddd2f374cf09148` | Russian-only guards from the title screen |

Stroke files are not part of these commits; the coordinator copies them raw.

## Title rule declared before comparison

The W15 screen is applied to the Russian titles, not the English headwords. Each title is split at semicolons outside parentheses, and every segment of one title is compared with every segment of the other. Segments are lowercased, ё is folded to е, and runs of Cyrillic or Latin letters and digits become tokens. S means two equal normalized segments. E means two segments with equal token sets. A means that the token set of one segment is a proper subset of the other's, in either direction. Identical full titles are listed separately. Every cohort kanji is compared with every other kanji in the tree, and every cohort word with every other word, including fellow cohort members. A hit is a candidate, not an inferred synonym. The client deduplicates equal displayed titles and applies direct exclusions in either direction; a chain of exclusions is not a guard. Named Japanese meaning neighbours are examined even when no Russian token matches.

## New cards

The 59 cards are all 47 kanji and all 12 words of the intake cohort. All kanji keep `jlpt: 1` (community list). 兵隊 keeps its source `jlpt: 2`, and the other eleven words have no level, as in the source. Front-matter readings, practised readings and stroke counts equal the source. The only metadata differences are the nine distractor substitutions, the 17 omitted absent exclusions and the Russian-only guards below.

Every Japanese token of each source card is present in the Russian card except one: the source sentence on 較 that lists its distractors 選, 証 and 抜 now names the actual Russian list 選, 軽 and 抜. Teaching comparisons that name absent distractors (on 珠, 昆, 懐, 崎 and 拙) are kept as plain text.

The source has 37 link occurrences from these cards to 37 absent lessons: 丁, 丑, 削, 勁, 哀, 善, 堅, 壊, 士, 奇, 妥, 宙, 宣, 密, 寸, 射, 愉, 慢, 憧, 憩, 抄, 把, 択, 撃, 旨, 朱, 株, 殊, 穂, 端, 素, 絞, 締, 縮, 虎, 鯛 and word 艦隊. Each one is plain text; no Russian link points to a missing file. For every present target, the Russian link count per target equals the source count on all 59 cards. The only added links are the eight to substitute distractors named in comparisons: 崎→峠, 懐→怖, 拙→抽 and 掘, 昆→混, 珠→未, 末 and 理. 較's 軽 is in a sentence whose source distractors are plain text, so it stays plain.

A reading not selected for questions is marked «для вопросов здесь не выбрано» or with an equivalent neutral phrase. A scan of the new cards for absence wording found no line telling the learner that a card, article or exercise is missing. 卸:25 says that the Weblio Daijisen page has no character entry for 卸, which is a statement about a source page. 畝:34–35 say that no verified word example was established for モ and ム.

Adaptations that go beyond translation:

- 鉛 drops the source's remark that 鉛 is not the English verb *lead*. It is an English-only homonym with no Russian counterpart.
- 倹しい keeps the source caution that «простой» (simple) does not mean «лёгкий» (easy), because the Russian word has the same ambiguity.
- 倹約 keeps the distinction between «экономия» (thrift) and 経済 «экономика» (economy). 探偵 keeps the ambiguity of «сыщик/детектив» as a role name.
- 緊 restates claims about the absent cards 締, 絞, 縮, 堅 and 厳 as spelling facts. 慰 replaces the quiz-mechanics claims for absent 愉 and 憩 with «Не считайте … значением только одного знака».
- 街 counts seven excluded cards instead of the source's eight; its 丁 overlap stays as a separate plain sentence. The title-screen guard 街→都 then made the count eight again (below).
- 懐 keeps the 憧 comparison as plain text. The exclusion that the source records on absent 憧 cannot act, so the Russian card makes no quiz claim about it.
- 隊 states its exclusions 体, 身, 秒, 勢 and 協 with the Japanese senses available, without relying on the English gloss words *body*, *unit* or *force*. See the English concerns below.

## Distractor substitutions

The source lists nine distractors whose lessons are absent. Each substitute is a present card. It has no direct exclusion, in either direction, with the target or with the target's other distractors. These substitutes are Russian adaptations, not English metadata.

| Card | Absent → present | Reason |
|---|---|---|
| 較 | 証 → 軽 | 軽 «лёгкий; незначительный» shares 車 on the left; its meaning is far from comparison. 校 was rejected: Kanjipedia 校 ② くらべる (校合, 校閲) is a comparison sense. |
| 珠 | 朱, 株, 殊 → 未, 末, 理 | 未 «ещё не» and 末 «конец; кончик» resemble the right part 朱; 理 «принцип; логика» has the same 王 «jewel» side. None means pearl, bead or gem. |
| 懐 | 慢 → 怖 | 怖 «страшный» has the same 忄 on the left with a distant meaning. 情 and 慣 were avoided because they overlap feeling and habituation. |
| 昆 | 旨 → 混 | 混 «смешивать; смешиваться» contains all of 昆 on the right after 氵. |
| 崎 | 奇 → 峠 | 峠 «перевал; пик; кульминация» has 山 on the left; a pass is not a cape. |
| 拙 | 抄 → 抽 | 扌 + 由 against 扌 + 出; 抽 «извлекать; вытаскивать; абстрагировать» replaces 抄 "extract; excerpt". |
| 拙 | 把 → 掘 | 掘 «копать; рыть» is 扌 + 屈, which contains the same 出. 技 (the antonym "skill") and 抜 (excluded by 抽) were avoided. |

## Omitted exclusions

The 17 source exclusions to absent cards are omitted from the Russian metadata: 惜/哀; 緊/密, 勁, 堅, 縮; 呈/顕; 隊/士; 卸/削; 岬/端; 慰/憩; 抽/択; 街/丁; 鉛/素; 宜/善, 妥; 拙/劣, 愚. In the notes, quiz claims name only present cards («Поэтому карточки … не попадают в варианты ответа к этому знаку»). The absent neighbour stays as a plain-text comparison or as «Не считайте … значением только одного знака». Its meaning overlap is still taught, but no question behaviour is claimed for it.

## Existing cards

76 existing cards change: the 75 reviewed-current inbound sources of the intake and 准, which has no inbound link but receives a distractor restoration and coupled prose. The seven deferred source-changed cards, kanji 停, 探, 料, 真, 約, 金 and words/刑事, are byte-identical to the base.

**Links.** 77 cohort link occurrences are restored on the 75 inbound cards. For every card, the added links per resolved target equal the intake's `reviewedCurrentInbound` target counts. Each wrapper marks the occurrence that the English source links, not just the first matching string. Three placements were corrected after the automatic proposal: 張:59 wraps the standalone 緊 at the end, not the one inside 緊張; 辰:48 wraps the standalone 巳, not the one inside 辰巳; and words/李 wraps 桃 on line 30 («Знак 桃 в них…»), not on line 29. The optional-link values of `removeOptionalValues` (47 values on 45 records) belong to the coordinator's ledger and are not edited here.

The following links leave three coupled cards because their substitute targets are no longer distractors: 凌→冬, 創→刻 and 皇→全. None of them is in the English source. 皇 keeps 泉 (the W24 substitute for 星, already retained by W30) and 理 (still needed for absent 旺). 創 keeps 割 (still needed for absent 剣).

**Reverse projection.** Each cohort link added to a line was stripped. Every line with any other change was compared with the raw before/after text below. After both steps, every other line equals the base byte for byte. Line endings are LF and unchanged.

**Restored metadata**, in English target order:

- distractors: 准 [集, 進, 難] → [冴, 冶, 隼]; 凌 [准, 次, 冬] → [准, 冶, 冴]; 創 [割, 刻, 験] → [割, 倹, 験]; 皇 [星, 全, 理] → [星, 呈, 理];
- exclusions: 寮 +亭 (after 館), 悔 +惜, 系 +隊 (after 組), 索 +偵 (after 究), 荘 +亭 (after 寮), 鑑 +較 (after 比). The other omitted values on these cards stay omitted.

**Coupled prose.** The ticket authorizes five cards:

- 准:45 is not a Russian adaptation. It translates the English 准 note, which compares 集, 進 and 難 while the English metadata lists 冴, 冶 and 隼 (see the English concerns). The sentence and its three links are kept. A new line 准:46 compares the restored distractors in plain text: 冴 and 冶 share the left 冫 but have 牙 and 台 on the right, and 隼 has 隹 over a 十-like base and no 冫. The line adds no links, because the English 准 links none of them.
- 凌:45 links 冶 and aligns its gloss to the 冶 title. 凌:46 was the Russian note on substitutes 次 and 冬, which called them «варианты». It now compares 冴 (冫 on the left, 牙 on the right) and keeps its final sentence. 冴 stays plain, because the English 凌 links only 冶.
- 創:57 drops 刻, links 倹 and keeps 割.
- 皇:43 drops the 全 clause, links 呈 and aligns its gloss to the 呈 title. The 泉, 理 and 旺 clauses are unchanged.
- 荘:46 counts six cards. 荘:50 adds 亭 to the listed exclusions, together with its KANJIDIC2 "cottage" evidence. 荘:52 removes 亭 and that evidence from the overlap paragraph about 厳 and 凜. The paragraph's final caution is unchanged.

Raw base and final text of every non-wrapper line, numbered as in the base and final files. A final line may also contain a restored wrapper.

`kanji/准.md`, base line 13, final line 13:

```text
base:
distractors: [集, 進, 難]
final:
distractors: [冴, 冶, 隼]
```

`kanji/准.md`, inserted after base line 45, final line 46:

```text
base:
(none)
final:
- На 准 похожи и 冴, 冶 и 隼. У 冴 и 冶 слева те же две черты 冫, но справа у них 牙 и 台, а не 隹. У 隼 есть 隹, но под ним стоит основание, похожее на 十, а слева нет 冫. Их значения — «ясный; острый (об уме)», «выплавлять; обрабатывать металл» и «сокол; сапсан» — не связаны ни с младшим рангом, ни с одобрением.
```

`kanji/凌.md`, base line 13, final line 13:

```text
base:
distractors: [准, 次, 冬]
final:
distractors: [准, 冶, 冴]
```

`kanji/凌.md`, base line 45–46, final line 45–46:

```text
base:
- Сравните [准](准.md) («квази-; младший ранг»), у которого справа 隹, 冶 («плавить; обрабатывать металлы») с [台](台.md) справа и [次](次.md) («следующий») с [欠](欠.md). Похожие левые части не означают одинакового смысла.
- Варианты 次 и [冬](冬.md) («зима») помогают различать короткие штрихи и остальную форму: у 冬 два штриха находятся внизу. Эти знаки не обозначают превосходство или преодоление трудности.
final:
- Сравните [准](准.md) («квази-; младший ранг»), у которого справа 隹, [冶](冶.md) («выплавлять; обрабатывать металл») с [台](台.md) справа и [次](次.md) («следующий») с [欠](欠.md). Похожие левые части не означают одинакового смысла.
- У 冴 («ясный; острый (об уме)») слева тоже две черты 冫, а справа стоит 牙. Эти знаки не обозначают превосходство или преодоление трудности.
```

`kanji/創.md`, base line 13, final line 13:

```text
base:
distractors: [割, 刻, 験]
final:
distractors: [割, 倹, 験]
```

`kanji/創.md`, base line 57, final line 57:

```text
base:
- У [割](割.md) («делить; доля») и [刻](刻.md) («гравировать; время») справа тот же 刂, но левые части и значения другие. У 倹 («бережливый; экономный») и [験](験.md) («испытание; проверка») другие левые части и другие значения. Это разные кандзи.
final:
- У [割](割.md) («делить; доля») справа тот же 刂, но левая часть и значение другие. У [倹](倹.md) («бережливый; экономный») и [験](験.md) («испытание; проверка») другие левые части и другие значения. Это разные кандзи.
```

`kanji/寮.md`, base line 14, final line 14:

```text
base:
quiz_exclusions: [宿, 宅, 住, 家, 室, 房, 館, 官, 局, 署, 府, 庁, 部, 課]
final:
quiz_exclusions: [宿, 宅, 住, 家, 室, 房, 館, 亭, 官, 局, 署, 府, 庁, 部, 課]
```

`kanji/悔.md`, base line 14, final line 14:

```text
base:
quiz_exclusions: [恨, 悲, 苦]
final:
quiz_exclusions: [恨, 悲, 苦, 惜]
```

`kanji/皇.md`, base line 13, final line 13:

```text
base:
distractors: [星, 全, 理]
final:
distractors: [星, 呈, 理]
```

`kanji/皇.md`, base line 43, final line 43:

```text
base:
- У [泉](泉.md) («источник; родник») 白 стоит над 水, у [全](全.md) («весь; целый») основа, похожая на 王, стоит под крышей, а у [理](理.md) («принцип; логика») 王 стоит слева. [星](星.md) («звезда»), 呈 («подносить; представлять») и 旺 («процветающий») тоже напоминают 皇 формой. Это разные кандзи.
final:
- У [泉](泉.md) («источник; родник») 白 стоит над 水, а у [理](理.md) («принцип; логика») 王 стоит слева. [星](星.md) («звезда»), [呈](呈.md) («преподносить; предлагать; проявлять») и 旺 («процветающий») тоже напоминают 皇 формой. Это разные кандзи.
```

`kanji/系.md`, base line 14, final line 14:

```text
base:
quiz_exclusions: [統, 制, 孫, 祖, 族, 派, 党, 団, 組, 類, 係, 型, 種, 般, 番, 線, 並, 列, 弧, 校, 級, 課, 仲, 姓, 氏, 親, 封, 総, 全, 連, 順]
final:
quiz_exclusions: [統, 制, 孫, 祖, 族, 派, 党, 団, 組, 隊, 類, 係, 型, 種, 般, 番, 線, 並, 列, 弧, 校, 級, 課, 仲, 姓, 氏, 親, 封, 総, 全, 連, 順]
```

`kanji/索.md`, base line 14, final line 14:

```text
base:
quiz_exclusions: [緒, 捜, 探, 求, 問, 聞, 伺, 調, 散, 査, 究, 頼, 願]
final:
quiz_exclusions: [緒, 捜, 探, 求, 問, 聞, 伺, 調, 散, 査, 究, 偵, 頼, 願]
```

`kanji/荘.md`, base line 14, final line 14:

```text
base:
quiz_exclusions: [家, 宅, 宿, 寮, 館]
final:
quiz_exclusions: [家, 宅, 宿, 寮, 亭, 館]
```

`kanji/荘.md`, base line 46, final line 46:

```text
base:
Эти пять карточек исключены из вариантов при выборе значения:
final:
Эти шесть карточек исключены из вариантов при выборе значения:
```

`kanji/荘.md`, base line 50, final line 50:

```text
base:
- [寮](寮.md) («общежитие; служебные помещения») и [館](館.md) («зал; крупное здание»): KANJIDIC2 даёт "villa" — «вилла» — для 寮, а JMdict толкует 館（やかた）как "mansion; palace; manor house; castle" — «особняк; дворец; помещичья усадьба; замок».
final:
- [寮](寮.md) («общежитие; служебные помещения»), [亭](亭.md) («беседка; здание ресторана») и [館](館.md) («зал; крупное здание»): KANJIDIC2 даёт "villa" — «вилла» — для 寮 и "cottage" — «домик, коттедж» — и для 荘, и для 亭, а JMdict толкует 館（やかた）как "mansion; palace; manor house; castle" — «особняк; дворец; помещичья усадьба; замок».
```

`kanji/荘.md`, base line 52, final line 52:

```text
base:
Со значениями 荘 пересекаются и знаки 厳 («строгий; суровый; торжественный»), 凜 («исполненный достоинства; бодрящий холод») и 亭 («беседка; здание ресторана»): у 厳 есть «торжественный»; KANJIDIC2 даёт 荘 значение "dignified" — «исполненный достоинства», а первое значение 荘 в Kanjipedia — おごそか・いかめしい (торжественный; исполненный достоинства); KANJIDIC2 даёт "cottage" — «домик, коттедж» — и для 荘, и для 亭. Не считайте «торжественный», «вилла» или «усадьба» значением только одного знака.
final:
Со значениями 荘 пересекаются и знаки 厳 («строгий; суровый; торжественный») и 凜 («исполненный достоинства; бодрящий холод»): у 厳 есть «торжественный»; KANJIDIC2 даёт 荘 значение "dignified" — «исполненный достоинства», а первое значение 荘 в Kanjipedia — おごそか・いかめしい (торжественный; исполненный достоинства). Не считайте «торжественный», «вилла» или «усадьба» значением только одного знака.
```

`kanji/鑑.md`, base line 14, final line 14:

```text
base:
quiz_exclusions: [例, 則, 判, 査, 比, 習, 警, 本, 冊, 巻, 印]
final:
quiz_exclusions: [例, 則, 判, 査, 比, 較, 習, 警, 本, 冊, 巻, 印]
```

## Russian quiz decisions

The screen compared 112,671 unordered same-family pairs touching the cohort: 52,593 kanji pairs and 60,078 word pairs, from pools of 1,143 kanji and 5,013 words. It returned 44 candidate pairs with at least one S, E or A hit: 27 kanji and 17 words. There is no identical full title, and every new kanji title is distinct. After this round, 19 kanji hits are guarded (12 by source exclusions and 7 by Russian-only guards) and 8 are not. Nine word hits are guarded by source exclusions and 8 are not.

Source-guarded hits: 倉/庫, 卸/商, 呈/提, 宜/良, 宜/適, 岬/崎, 抽/抜, 昆/兄, 昆/孫, 昆/虫, 街/市, 較/比; words 倹約/節約, 兵隊/兵士, 兵隊/軍隊, 探偵/調査, 料亭/レストラン, 昆虫/虫, 稚拙/下手, 稚拙/幼い, 稚拙/幼稚. Each title was rechecked in its Russian wording. The ticket's other named source guards are also present on the Russian cards: 倉/蔵, 呈/献 and 現, 珠/玉.

**Source support versus practical need.** "Source" below means a dictionary or card sense that shows the overlap. The necessity of a guard in actual practice is a separate claim. Wherever it is not shown by the quiz construction itself, it is **UNVERIFIED**.

| Card → Russian-only guard | Direct support | Need in practice |
|---|---|---|
| 隼→鷹 | Shared S segment «сокол»: 隼 «сокол; сапсан», 鷹 «ястреб; сокол». JMdict 1415510 鷹 "hawk; falcon"; 1478360 隼 "falcon (esp. the peregrine falcon)". | Shown: by the Russian label, the 鷹 option names the 隼 answer. The word 隼 already excludes 鷹. |
| 鶏→鳥; 蚊→虫; 蛍→虫; 椎→骨 | The English cards themselves say that the broader 鳥, 虫 or 骨 would not be an unambiguous wrong answer, but they record no exclusion. KANJIDIC2: 鶏 "chicken", 蚊 "mosquito", 蛍 "lightning-bug; firefly", 椎 "chinquapin; mallet; spine". | Supported by the source's own statement; actual learner impact UNVERIFIED. |
| 隼→鳥 | The same hypernym relation as 鶏→鳥 (KANJIDIC2 隼 "falcon"); the existing words 隼 and 鷹 both exclude 鳥. The English 隼 card makes no such statement. | UNVERIFIED |
| 鴻→鳥, 大 | A hit «большая птица» ⊃ «птица». KANJIDIC2 鴻 "large bird; wild goose; large; great; powerful; prosperous"; 鴻:23 teaches greatness and large scale in compounds, against 大 «большой». | UNVERIFIED |
| 巳→蛇 | KANJIDIC2 巳 "sign of the snake or serpent"; the word 巳 already excludes 蛇. | UNVERIFIED |
| 珠→宝 | «самоцвет» against 宝 «сокровище; драгоценность»; KANJIDIC2 珠 "pearl; gem; jewel". W30 made the same decision for 玉→宝. | UNVERIFIED |
| 冴→明, 鋭 | S «ясный» with 明 «светлый; ясный»; A «острый (об уме)» ⊃ 鋭 «острый». JMdict 1297050 冴える: to be clear or bright; to be clear-headed. KANJIDIC2 冴 "be clear". | Shown for 明 (equal segment); UNVERIFIED for 鋭 |
| 卸→貿 | 貿 «торговля; обмен» shares «торговля» with the source-guarded 商 «торговля»; wholesale is a kind of trade. | UNVERIFIED |
| 卸→摩 | 摩 «тереть; натирать»: Russian «натирать» can also mean grating («натирать на тёрке»). KANJIDIC2 摩 "chafe; rub; polish; grind; scrape"; the source already guards 擦 for this overlap. | UNVERIFIED |
| 街→都 | A «город» ⊂ «большой город». KANJIDIC2 街 "town"; 都 is taught through 都会 «город; городская местность»; the source guards 市 for the same city sense. | UNVERIFIED |
| 宜→合 | 合 «соединяться; подходить» against «подходящий»; JMdict 1284430 合う sense 2 "to fit; to match; to suit; to agree with; to be correct". | UNVERIFIED |
| 懐→愛 | 愛 «любовь; привязанность» against «привязываться». KANJIDIC2 懐 "become attached to"; JMdict 1150410 愛 "love; affection; care" and sense 2 "attachment". The source guards 恋 and 付. | UNVERIFIED |
| 偵→査 | 査 «проверять; расследовать» against «тайное расследование». JMdict 1418380 探偵 sense 2 "detective work; secret investigation". The source 索 excludes both 偵 and 査 as investigation neighbours. | UNVERIFIED |
| 獣→畜 | 畜 «скот; домашние животные» against «зверь; животное». JMdict 1422200 畜生 sense 2 "beast; animal". | UNVERIFIED |
| Words 冴える→はっきり | JMdict 1010150 はっきり sense 2 "to be clear; to be definite" and sense 3 "to feel clear-headed", against 冴える «быть ясным (об уме); быть отчётливым…». The source already guards すっきり. | UNVERIFIED |
| Words 贈呈→賞 | 賞 «премия; награда» (JMdict 1351910 "prize; award") against «вручение подарка или награды». The source guards the gift nouns 贈り物 and プレゼント in the same way. | UNVERIFIED |

These are 21 direct Russian-only values: 19 on 15 kanji and one each on 冴える and 贈呈. Each pair rests on the bound card and the named opposite card, not on a transitively connected third card. The cards explain them; any mention added only for a Russian-only guard is plain text, so the links per target still equal the source.

**Consequence for 蛇.** The source distractors of 蛇 are [虫, 蚊, 蛍]. The guards 蚊→虫 and 蛍→虫 mean the client will not show 虫 together with 蚊 or 蛍 among the 蛇 options. The validator reports no error. The curated set therefore cannot appear complete. This trade-off is accepted in favour of correctness for the 蚊 and 蛍 questions.

**Unguarded hits.**

- 乃/及: «и тогда» is the sequential "whereupon" (KANJIDIC2 乃 "whereupon; accordingly"), while 及's «и» is coordinating "and".
- 冶/処: 処 «обрабатывать» means handling a matter, fixed by «разбираться с чем-либо». 冶 is only "melting, smelting" (KANJIDIC2).
- 寅/印, 寅/符, 巳/印, 巳/符: «знак» means a mark or token there, not a zodiac sign.
- 畝/程: 程's «мера» means degree or limit, not a unit of area.
- 鴻/荒: «дикий» is wild as in rough or desolate, not a wild goose.
- Word hits: «быть» in いらっしゃる; «группа» inside 昆虫's parenthetical «(биологическая группа)» against 団体, 組 and 集団; «или» against あるいは, それとも, または and 乃至.

**Other neighbours checked.** Neither the ticket's preflight nor this screen found these by token:

- 冴/晴: 晴 is clear weather; 冴 has no weather sense.
- 柳, 松 and 桃 against 木 «дерево; древесина»: a species kanji does not mean "tree", and no card claims otherwise. Likewise 羊, 鹿, 豚 and 鯨 against 獣.
- 贈呈/発表: the shared English "presentation" has no Russian overlap.
- 料亭/旅館: a restaurant is not an inn.
- 稲/米: plant against grain.
- 冴える/さわやか: mind and sound against a refreshing quality and voice.
- 倹しい/謙遜: lifestyle against self-deprecation. The source guards 謙虚.
- 倹約/省く: «экономить (силы)» means effort, not money.
- 亭/館 and 亭/軒: different buildings and a counter.
- 崎/凸: a convex shape is not a cape.
- 慰/安 and 慰/静: consoling, not being calm.
- 冶金/金属: a field against a material.

A supplementary five-letter stem screen was used only to find these candidates. It is not the declared rule. Title screening is not a semantic search of every sense in the corpus.

## Residual and English concerns for the coordinator

No new English issue is filed. For the coordinator's notes:

1. The English 准 note compares 集, 進 and 難, but the English 准 metadata lists 冴, 冶 and 隼. The ticket calls the Russian 集/進/難 text an adapted set. At the base it is a translation of the English note. The Russian card keeps it and adds a plain-text comparison for the restored distractors.
2. The English cards 蚊, 蛍, 鶏 and 椎 say that 虫, 鳥 or 骨 would not be an unambiguous wrong answer, yet record no exclusion. The Russian cards add one.
3. The English 隊 exclusions 体, 身, 秒, 勢 and 協 rest partly on the English gloss words *body*, *unit* and *force* (JMdict 1956610, 1499430).
4. The English 呈/現 overlap was described through the homonym "present". The Russian 呈 explains it through 現れる «появляться».
5. The English 鴻 "large bird" shares "bird" with 鳥 without an exclusion. Its sense "large; great" overlaps 大.
6. The existing Russian kanji 鷹 has no 鳥 guard, unlike the word 鷹. It was not edited, because it is outside this wave's authorized changes.
7. The existing 索:48 glosses 偵 as «шпион; разведывать», which differs from the new 偵 title «шпионаж; тайное расследование». Existing 贈:28 and 36, 算:45 and 兵:36 gloss 贈呈, 珠算 and 兵隊 contextually («вручение подарка или премии», «вычисление на счётах», «солдаты; войска»). These lines were left unchanged under the wrapper-only rule; the meanings agree.

## Checks performed and limits

These checks were run by the author:

- `python -X utf8 -B tools\validate.py` reported `0 error(s)` on the candidate tree, with the 47 English stroke files copied temporarily, each hash checked against `strokeRaw`. The copies were then removed.
- Author scripts checked: link counts per target against the English source on the 59 cards and against the intake on the existing cards; the reverse projection; untouched deferred cards; exclusion and distractor integrity; absent link targets; and missing Japanese tokens.

These checks are not CI and not independent review. No manifest, budget, archive, register, ledger, device or reader check was run. The Russian-only guards and their prose are new learner content and need the independent review. Their practical necessity is UNVERIFIED except where shown above.

## Addendum 2026-12-11: example fragments and guard order

This dated addendum corrects two integration findings. The record above is otherwise unchanged.

**Example fragments.** The first word round rewrote the Japanese example fragments of 11 word cards: every word except 料亭. It replaced the source's ASCII parentheses and separator (one space, or a newline plus two spaces) with attached full-width parentheses. The Japanese sentences and readings were otherwise unchanged. All 22 example lines on those 11 cards now repeat the sentence, separator and parenthesized reading exactly as in the fixed English blob, followed by ` — ` and the unchanged Russian translation. The English blobs of 冴える and 冶金 use CRLF. Their separator is compared after normalizing that CRLF to LF, which is the line ending of the Russian files. 料亭's two examples already matched its source, which uses full-width parentheses. All 24 sentence–separator–reading triples on the 12 words occur exactly once in the Russian cards, in source order.

**Guard order.** The Russian-only word guards are appended after the fixed, source-ordered lists, so each source list is an exact prefix of the Russian list:

- 冴える: `[澄む, 透き通る, 明るい, 鋭い, 覚める, すっきり, 上手, 上手い, 器用, 優れる, 光る, 輝く, 冷える, 凍える, 寒い, はっきり]`
- 贈呈: `[贈る, 贈り物, プレゼント, 差し上げる, あげる, 与える, 寄付, 渡す, くれる, 賞]`

The other ten words' lists equal their source lists. The eight linked substitute comparisons on 崎, 懐, 拙, 昆 and 珠 are unchanged.
