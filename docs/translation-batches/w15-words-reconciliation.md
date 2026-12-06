# W15: 55 word lessons, five whole reconciliations and 16 restored quiz readings

2026-12-06 · [Wave #171](https://github.com/stop-cran/learning-japanese-ru/issues/171) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

**Author candidate, not source acceptance.** English `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`;
Russian base `4f9ce57a1ce9c4a602dd734df7ce3a813afe78cb`; first learner revision
`e4e4d2757889a992cfe647e7b75c4a2720d4c489`. All 55 planned words were retained; none was dropped. The
[intake](w15-words-intake.json) covers the 78 learner files. For each it records the decision and review scope,
the Russian and English titles, an adaptation note, the Git blob and raw and LF SHA-256 of the reviewed and
source bytes, the internal links of both sides, the added links and restored fields, the quiz exclusions (the
Russian-only ones also listed separately) and the three omission fields. It also lists both sides of the
18 proposed omission changes. The [candidate output](w15-closure-candidate-001.json) is the checker's per-file
inventory on the first learner revision: decision, raw hashes, added links, restored fields and the omissions
that remain. The English material was read from Git objects, not from a working English directory.

| Decision | Files | What changed |
|---|---:|---|
| Author the whole word lesson | 55 | Russian titles, prose, glosses and labels. Japanese metadata, examples, source URLs and links retained; five Russian-only exclusions added (below). |
| Restore quiz readings | 10 | 16 values on 且, 享, 凌, 凝, 凹, 励, 勧, 堪, 的 and 耐; 46 wrappers; 11 ruled status edits on 且, 享, 凌, 励, 勧 and 堪. |
| Restore links only | 8 | Kanji 張, 極, 激, 般 and words におい, 引き出す, 応援, 採る: 17 wrappers; removing them reproduces the base bytes. |
| Reconcile the whole existing card | 5 | Kanji 受, 告 and 固 gain the example line the target added; words 学問 and 慰める gain one wrapper each. |

Together the wrap and restore cards make **18 reviewed-current cards with 63 inbound wrappers**. With the
whole cards, W15 adds **68 inbound links on 23 existing cards**: 65 wrappers and three links in inserted lines.

## New lessons and Russian answer labels

All 55 are new whole lessons. 42 carry `jlpt: 2` in both trees; 13 have no `jlpt` key in either tree. The
lessons keep the target's 114 ordered Japanese example/reading fragments, its 40 distinct source URLs and all
351 target `quiz_exclusions` occurrences. Every target exclusion and outbound link destination of the cohort
exists in the candidate: 227 outbound link occurrences, none broken. No new card declares curated
distractors, image metadata or media, and none carries an omission. The metadata also names kanji 駕, 嗅, 吊,
儲 and 塞, and 躓 appears in prose; none of them has a card at the target either, so no link is owed.

The intake names each word's evidence files in the English repository at the target: 25 of its N2 vocabulary
batches (`docs/n2-vocabulary-batch-sources/batch-NN.json`) and eight JMdict extracts, 33 files in all, none of
them copied here. Each of the 55 citations' raw SHA-256 equals the target blob, and each named batch field or
JMdict `ent_seq` occurs in it. The 13 words without a level rest on these extracts:

| Words | Evidence | JMdict entries |
|---|---|---|
| 且つ | `docs/n1-sources/batch-054-jmdict.xml` | 1208840 |
| 享受 | `docs/n1-sources/batch-059-jmdict.xml` | 1233280 |
| 凌ぐ, 凌駕 | `docs/n1-sources/batch-083-jmdict.xml` | 1554200, 1606270 |
| 凝らす, 凝る, 凝固 | `docs/n1-sources/batch-085-jmdict.xml` | 1239010, 1239070, 1239120 |
| 励ます, 励む, 激励 | `docs/n1-sources/batch-103-jmdict.xml` | 1557350, 1557390, 1253760 |
| 勧告 | `docs/n1-sources/batch-108-jmdict.xml` | 1210970 |
| たえる | `docs/n1-sources/batch-161-jmdict.xml` | 1211310 |
| 的 | `docs/n3-n2-supplement-jmdict.xml` | 1437270 |

These files are evidence for forms, readings and senses, not of frequency or of every editorial comparison.
The JMdict project page is cited on all 55 cards. The other source links were preserved; this receipt does
not claim a new visit to each external page.

No new Russian title equals an existing one: the scan covered all 4,762 Russian word titles in the candidate.
35 pairs share a whole label segment (the text between semicolons). Every one of them is excluded at the
target, and the candidate carries the exclusion: for example 励む/努める «стараться», 凌ぐ/たえる
«выдерживать», 凌ぐ/凌駕 «превосходить», 勧告/推薦 «рекомендация», 吊る/吊るす «вешать» and «подвешивать»,
どうぞよろしく/宜しく «передайте привет», まもなく/もうすぐ «скоро» and まれ/珍しい «редкий».

W15 adds five **Russian-only exclusions**, each declared on the new card only. The client treats an exclusion
as symmetric for the pair; it is not transitive ([format reference](../content-format-reference.md)).

| Exclusion | Russian labels | Evidence |
|---|---|---|
| 享受 → 利用 | «пользование (благами, правами)» / «использование; пользоваться» | JMdict 1233280 gives 享受 "enjoyment (of freedom, beauty, etc.)", "reception (of a right, privilege, rank, etc.)" and "having"; 1549660 (`docs/n1-sources/batch-173-jmdict.xml`) gives 利用 "use; utilization; utilisation; application". Russian «пользоваться» covers both: in [ru.wiktionary](https://ru.wiktionary.org/wiki/пользоваться), sense 1 «привлекать к помощи кого-чего-нибудь для достижения какой-либо цели» is 利用's sense; sense 3, marked «с абстрактн. сущ., обозначающими нечто хорошее», «получать что-либо, обладать чем-нибудь, быть в положении объекта, на который распространяется действие чего-либо», is 享受's. The English titles do not overlap. |
| はじめまして → どうぞよろしく | «приятно познакомиться (при первой встрече)» / «рад знакомству; передайте привет» | JMdict 1625780 sense 1 "nice to meet you; I'm glad to make your acquaintance; how do you do?" and 1008960 sense 1 "pleased to meet you; how do you do": either greeting answers «приятно познакомиться». The target has no exclusion for the pair (an English-side observation for the coordinator). Same pattern as W11's 各自 → 一人一人. |
| ひとりでに → 自分 | «сам по себе; самопроизвольно» / «себя; сам» | Bare «сам» can mean "by itself": [ru.wiktionary «сам»](https://ru.wiktionary.org/wiki/сам) sense 6 is «в знач. наречия: непроизвольно, невольно» («Рука сама тянется за гармошкой — и сама отдёргивается.»), while the Russian 自分 card's example «Это блюдо я приготовил сам» uses sense 4, «в знач. наречия: лично, без посторонней помощи; собственными силами и средствами». JMdict 1455660 sense 1 for ひとりでに: "by itself; automatically; naturally". |
| まあまあ → 一応 | «так себе; сносно; ну-ну (успокаивая)» / «пока что; более-менее; на всякий случай» | Both describe something incomplete but acceptable. In デジタル大辞泉 on Kotobank, [まあまあ](https://kotobank.jp/word/まあまあ) ［形動］ is 「十分ではないが、一応は満足できるさま。」 and [一応](https://kotobank.jp/word/一応) ［副］ sense 1 is 「十分ではないが、ひととおり。大略。」. |
| まれ → ぱらぱら | «редкий; редко бывающий» / «редко накрапывать; рассыпчатый (о рисе)» | ぱらぱら sense 3 is "sparse; scattered; sporadic" (JMdict 1102580, as stored in the target's `docs/n2-vocabulary-batch-sources/batch-54.json`); its Russian card says «редкое расположение» and «люди разбросаны редко». [ru.wiktionary «редкий»](https://ru.wiktionary.org/wiki/редкий) covers both: sense 1 «состоящий из далеко друг от друга расположенных однородных единиц или частиц; не частый, не густой» ("sparse") and sense 5 «не часто встречающийся; не обычный» ("infrequent"). |

The ru.wiktionary and Kotobank pages were read on 2026-12-06; the sense numbers above are those shown on that
date. The test is **pairwise**; it neither generates transitive exclusions nor clears every semantic overlap in
uncurated pools. Other comparisons did not need a new exclusion:

- **Already excluded at the target**, besides the 35 pairs above: 呼び出す/呼ぶ, 塞がる/忙しい, つまずく/転ぶ.
- **Inherited without a Russian-only guard**, because the target shows the same proximity: 全般 against 大体
  and 範囲; 取り入れる «собирать урожай» against 拾う and 寄せる; 呼び掛ける against 訴える, 話しかける, 勧める,
  招く, 誘う and 呼ぶ; 呼び出す against 電話, 開く, 取り出す and 呼び掛ける; 儲かる against 儲ける and 利益;
  儲ける against 得る and 利益; はしご against 訪問 and 次々; ふざける against いじめる; まあまあ against
  よろしい and 妥当.
- **Kept apart by grammar or meaning**: 塞がる «быть занятым» against the noun 満員; 塞がる «закрываться»
  against transitive 締め切る and 畳む; ほどく against intransitive 解ける; つまずく against 滑る, a different
  movement.
- **Worded to avoid an overlap**: ばつ «крестик (отметка неверного ответа)» names the specific cross, not a
  generic mark like 印, 記号 or チェック, which the target also leaves unexcluded; the ばね example says
  «движущую силу», not «стимул» (刺激); ひとまず avoids bare «пока» (かぎり, バイバイ) and «на данный момент»
  (現在); ひとりでに avoids «само собой»; ぶらさげる keeps the manner, apart from 運ぶ, 担ぐ and 背負う; ほどく
  «распаковывать» follows JMdict 1198900 sense 1 "unpack" and the example 荷物をほどいて; まあまあ
  «(успокаивая)» mirrors the target, with no guard against 慰める or 落ち着く; またぐ «пролегать над» avoids 通る;
  まれ does not say «нечастый», which is in たま's label; むく avoids «снимать» and «чистить», and its homophones
  向く and 椋 are different words.
- **Observed, not adjudicated**: the existing 珍しい «редкий; необычный» and たま «нечастый; редкий» share
  «редкий» with ぱらぱら's third sense. W15 does not change these cards.

The touched existing cards keep their earlier Russian-only declarations: 凌 [勝]; 凝 [凍, 固] (W14); におい
[気, 気持ち, 気分, 空気]; 引き出す [引く, 取る, 呼ぶ, 連れる]; 慰める [落ち着く]; 採る [応ずる, 承る]. A scan of the
target front matter of the 5,555 words and kanji present at the base found no `quiz_exclusions`,
`quiz_distractors` or `distractors` entry naming a cohort word. 耐震, 忍耐 and 模倣 wait for kanji wave W16;
リットル waits for the counters and articles wave. These are scoped comparisons, not an exhaustive clearance
of every possible distractor or a device test.

## Existing cards

### Whole reconciliations

All five were source-changed at the base: each base record's `sourceSha256` is the LF hash of the card at
`6af98cb7`. Between that revision and the target each gained links only.

- **受** adds target line 39 `- [享受](../words/享受.md) きょうじゅ — enjoyment of benefits or rights`.
  Russian line 45, after the 受付 line: `- [享受](../words/享受.md) きょうじゅ — пользование благами или правами.`
  The Russian-only link to words/受付 is unchanged.
- **告** adds target line 37 `- [勧告](../words/勧告.md) かんこく — recommendation; advice; 告 has the on reading コク here`.
  Russian line 54, after the 告げる line: `- [勧告](../words/勧告.md)（かんこく）— рекомендация; совет; здесь 告 читается онным чтением コク.`
- **固** adds target line 40 `- [凝固](../words/凝固.md) ぎょうこ — coagulation; solidification`. Russian line 40,
  after the 固体 line: `- [凝固](../words/凝固.md)（ぎょうこ）— свёртывание; затвердевание`. The target links
  塊 at both revisions; words/塊 is absent, so Russian line 33 stays plain and the omission is recorded now
  (the base record lacked it).
- **学問** wraps 励む in place (target line 21). Russian line 22:
  `学問に[励む](励む.md) значит «усердно учиться, отдаваться занятиям»; 学問をする — «постигать науки».`
- **慰める**: the target wraps 慰 (line 26) and 励ます (line 33). Russian line 34 wraps only 励ます:
  `[励ます](励ます.md)（はげます）, «ободрять», может подталкивать человека вперёд;`. kanji/慰 is absent, so
  Russian line 27 «慰 записывает なぐさ, а める пишется каной. Это один исконный глагол, а не» stays plain and
  the link becomes a new optional omission.

The three kanji insertions are edits 6–8 of the [status register](w15-status-edits.json). The checker's
example/reading pair matcher describes word-card layouts and finds no pairs on these three kanji; their proof
is the presence of every available source destination plus the byte comparison. It finds both pairs on each of
学問 and 慰める. A matching example or hash does not establish semantic equivalence.

### Restored readings and ruled status text

The coordinator's ruling in the [W15 ticket](https://github.com/stop-cran/learning-japanese-ru/issues/171)
extends [#7 comment 7449564507](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7449564507)
and the 司 ruling in [#7 comment 7450790285](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7450790285):
as each narrowed reading returns, the Russian adaptation of the target's practice-selection and
reading-status wording returns in the affected sentence, table cell or bullet only. The
[status register](w15-status-edits.json) binds the exact text of all 14 edits: the 11 below and the three
insertions above.

The 11 ruled edits follow. "Target" is the line of the pinned English card at `d63eadf`; Russian line numbers
are those of the edited card.

- 且, Russian line 36 (target line 37: "Practice selects only **か.つ**. The other readings remain available
  for lookup; this is not a claim that they never occur."). Before: «Чтения ショ, ソ и ショウ сохранены для
  справки». After: «Для вопросов выбрано только **か.つ**. Чтения ショ, ソ и ショウ сохранены для справки».
- 享, Russian line 34 (target line 34: "Practice selects キョウ. The character dictionary 字通 also recognizes
  コウ, but that does not make it interchangeable with キョウ in 享受."). Before: «Словарь знаков 字通 также
  признаёт コウ». After: «Для вопросов выбрано キョウ. Словарь знаков 字通 также признаёт コウ».
- 凌, Russian line 34 (target line 39: "Both readings in the frozen KANJIDIC2 record are selected for
  practice."). Before: «Таблица сохраняет оба чтения из закреплённой записи KANJIDIC2.» After: «Оба чтения из
  закреплённой записи KANJIDIC2 выбраны для вопросов.»
- 励, Russian line 35 (target line 35: "All three sourced readings are retained in the practice selections.
  The app groups kun-readings with the same stem before the dot, so はげ.む supplies the はげむ question;
  はげ.ます remains in the reading table but does not create a separate question. The on-reading question is
  れい."). Before: «Все три чтения сохранены из источника.» After: «Все три чтения из источника выбраны для
  вопросов. Приложение группирует кунные чтения по одинаковой основе до точки, поэтому はげ.む задаёт вопрос с
  ответом はげむ, а はげ.ます остаётся в таблице чтений, но отдельного вопроса не создаёт. В вопросе на онное
  чтение ответ — れい.»
- 勧, Russian line 35 (target line 35: "Practice selects カン and すす.める; the full source list also retains
  ケン."). Before: «Для вопросов выбрано только すす.める; полный список источника сохраняет также カン и ケン.
  Вопросы на カン в русской редакции пока отключены: статьи 勧告 здесь ещё нет.» After: «Для вопросов выбраны
  カン и すす.める; полный список источника сохраняет также ケン.» This removes the only Russian absence
  sentence that named a cohort word.
- 堪, Russian lines 31 and 32, the table cells for カン (堪忍) and タン (堪航能力) (target lines 31 and 32:
  "retained but not selected"). Before: «(JMdict 1211350, без помет)» and «(JMdict 2721450, без помет)». After:
  each cell gains «; сохранено, но для вопросов здесь не выбрано».
- 堪, Russian lines 34 and 36, the table cells for たま.る and こた.える (target lines 34 and 36: "not
  selected"). Before: «(JMdict 2262080; обычно пишется каной)» and «как обычно записываемое каной)». After:
  each cell gains «; для вопросов здесь не выбрано».
- 堪, Russian line 47 (target line 47: "They are preserved in the reading inventory but not all selected for
  questions."). Before: «Все они сохранены в перечне чтений.» After: «Все они сохранены в перечне чтений, но
  для вопросов выбраны не все.»
- 堪, new Russian line 49 (target line 49: "The card selects the two directly supported kun readings with
  linked examples. Other KANJIDIC2 readings remain recorded but are not selected."). Before: no such bullet.
  After: «В карточке для вопросов выбраны два кунных чтения, у которых есть прямое подтверждение и примеры со
  ссылками на статьи. Остальные чтения KANJIDIC2 сохранены, но для вопросов не выбраны.»

The 堪 sentence adapted for the still-deferred 抵 exclusion is unchanged (Russian line 50 after the inserted
bullet): it names 堪, 凌 and 抵 and ends «Такие смысловые пересечения не следует считать однозначно неверными
только потому, что это другой знак.», while the target's line 50 links 抵 and excludes those direct
ambiguities. 凝, 凹, 的 and 耐 change only by wrappers and reading lines; 凝 keeps W14's Russian-only
`quiz_exclusions: [凍, 固]`, and 励 already had its 激励 sentence on ゲキ and レイ. Two Russian lines stay
shorter than the target, as they were at the base: the 堪 table rows for た.える and こら.える do not repeat
the kana after the link, and 耐 line 45 wraps たえる without the target's note that the link goes to the
existing kana-headed article. Russian-only links from earlier waves are unchanged: 凌 → 冬, 冷; 凝 → 写, 欠, 次;
凹 → 出; 励 → 助; 極 → 吸, 急, 横; 激 → 敷, 洗, 漢; 耐 → 付; 受 → words/受付.

## Quiz and navigation decisions

The restored fields follow the target's order and keep every Russian-only exclusion already on those cards:

| Lesson | Restored | Still deferred |
|---|---|---|
| 且 | kun か.つ | – |
| 享 | on キョウ | – |
| 凌 | on リョウ; kun しの.ぐ | optional links 冶, 准 |
| 凝 | on ギョウ; kun こ.る, こ.らす | optional links 冗, 准, 硬 |
| 凹 | kun へこ.む, before the existing ぼこ | optional link 凸 |
| 励 | on レイ; kun はげ.む, はげ.ます | optional link 劣 |
| 勧 | on カン | – |
| 堪 | kun た.える, こら.える | exclusion and optional link 抵 |
| 的 | kun まと | – |
| 耐 | kun た.える | on タイ; exclusions 忍, 抗, 抵; optional links 忍耐, 耐震, 寸, 忍, 抗, 抵 |

No learner text says a question is disabled or a card is absent, apart from three faithful translations the
coordinator ruled to keep ([#7 comment 7461897763](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7461897763)):
つまずく line 27 «Карточки кандзи 躓 в коллекции пока нет.», 塞がる line 23 and 塞ぐ line 24 «Карточки кандзи
塞 пока нет.». They translate target lines 29, 23 and 24, which are true in both trees, as in the earlier 崩す,
斬る, 矢印 and 釘 lessons. A case-insensitive scan for 17 Russian absence markers («пока нет», «ещё нет»,
«еще нет», «пока отсутств», «не включ», «нет отдельн», «отключ», «здесь нет», «не добавлен», «появится»,
«нет статьи», «нет карточки», «отсутствует», «пока не добав», «нет собственной», «в коллекции нет»,
«в коллекции пока») over the `.md` and `.json` files in words, kanji, grammar, articles, counters, reading and
curriculum found one base line naming a cohort word: 勧 line 35, which edit 5 removes. In the 78 learner files
it matches seven lines: the three ruled sentences and four «здесь нет» sentences about word structure or
antonyms (激励 line 26, 的 line 24, どうぞよろしく line 27, 且つ line 26).

## Proposed accounting, not yet acceptance

The ledger is unchanged at this stage. On acceptance it would grow from 6,433 to 6,488 records (55 new, 23
updated), with omission changes on 18 records:

- **Optional links: 648 → 627 (23 removed, 2 added)**, on 431 → 426 records. Removed: 且 → 且つ; 享 → 享受;
  凌 → 凌ぐ, 凌駕; 凝 → 凝らす, 凝る, 凝固; 凹 → 凹む; 励 → 励ます, 励む, 激励; 勧 → 勧告; 堪 → こらえる, たえる;
  張 → 出張; 極 → 北極, 南極; 激 → 激励; 的 → 的; 耐 → たえる; 般 → 全般; 応援 → 励ます; 採る → 取り入れる. Added:
  固 → words/塊 and 慰める → kanji/慰. Seven records lose their last optional omission (且, 享, 勧, 極, 的, 般,
  採る); 固 and 慰める gain their first.
- **Omitted exclusions: unchanged at 32 pairs on 16 records.** 堪 → 抵 and 耐 → 忍, 抗, 抵 stay, as do the
  earlier 張 → 述 and 激 → 暴, 摩, 鋭.
- **Omitted quiz readings: 11 records with 18 values → 2 with 2**: 耐 on タイ and 倣 on ホウ, which wait for
  忍耐, 耐震 and 模倣.

Three gaps predate W15. The target links 固 → 塊, におい → 嗅ぐ and 引き出す → 取り出す at both `6af98cb7` and the
target, but the base records did not list them as omissions. W15 records 固's as a deferral and closes the
other two, as W12 did for 庫 and 練. The other five updated records (受, 告, 学問, におい, 引き出す) change hashes
and evidence only. The intake records both sides of every proposed omission change. Acceptance and progress
require separate evidence.

## Byte proof and its limits

The [W15 checker](w15-closure-check.py) loads the W10 and W13 checkers for the pinned source and their parsing
helpers, and compares one Git revision of this tree with the base `4f9ce57a`:

- **New lessons.** Each must be absent at the base. Its front matter equals the target's apart from `title`
  and `quiz_exclusions`; the exclusions equal the target's list plus the registered Russian-only guards, whose
  targets must exist. Every required destination exists, the outgoing link set equals the target's, and the
  Japanese example fragments (sentence, separator and kana in parentheses) equal the target's in text,
  separator and order.
- **Existing cards.** Each cohort word is linked as often as in the target. A target exclusion or distractor
  that names a same-group cohort card absent at the base fails as an unhandled restoration. `quizOnyomi` and
  `quizKunyomi` take the target values that exist at the base or have a cohort reading link, each replacing
  exactly one base line. Each registered edit's `before` text must occur exactly once in the base card. With
  the registered edits and restored lines applied to the base and the cohort links unwrapped on both sides, the
  card must match byte for byte ("unlisted byte change after removing wrappers"), and no outgoing link may
  break. The five whole reconciliations must also link every source destination that exists here and keep the
  target's example and reading pairs.
- **The tree.** An unaudited whole reconciliation, a registered edit outside a whole or restored card, and any
  other changed, added or deleted file under words, kanji, strokes, articles, reading, grammar, curriculum or
  counters all fail. The manifest and docs are outside this scan.
- **The register.** The checker reads [the register](w15-status-edits.json) at the audited revision; any bytes
  other than SHA-256 `245f97501fa532c4fa60cd1d2c201a3997797591c6c48673f7ba38a15f886ac6` give the single error
  "status edit register differs from the reviewed bytes".
- **`--ledger`.** For each W15 record it also compares the omission fields (empty ones included), the raw and LF
  hashes of both sides and `sourceCommit` with the tree and the target, and requires accepted, complete status,
  this document among the review evidence and an adaptation note starting with "W15". A wrapped or restored
  card needs a base record whose source hash already equals the target's; no record outside W15 may change.

Without `--ledger` the checker verifies the candidate bytes, not the ledger, and reports `verifiedLedger` false.
It exits 1 on any error.

```text
python -X utf8 -B docs/translation-batches/w15-closure-check.py --revision e4e4d2757889a992cfe647e7b75c4a2720d4c489 --output <file>
python -X utf8 -B -m unittest discover -s tools -p test_w15_closure.py
```

On the learner commit `e4e4d275`, [candidate 001](w15-closure-candidate-001.json) has no errors. It audits 55
authored, 10 restored, 8 wrapped and 5 whole-reconciled cards; the existing cards gain 46, 17 and 5 links
respectively. Counts and byte equality do not establish that a gloss is correct.

[The 14 tests](../../tools/test_w15_closure.py) were measured by four mutation campaigns. Each used checker
`66cb95a9` and 92 single-edit mutants (24 inverted expectations, 10 dropped appends and 58 removed guards), ran
each mutant in its own temporary copy and left the tracked tree unchanged:

| Campaign | Tests | Survivors | Killed by failures only | Mutants with test errors |
|---|---|---|---|---|
| 001 | 12 | 3 | 83 | 6 |
| 002 | 13 | 0 | 89 | 3 |
| 003 | 13 | 0 | 91 | 1 |
| 004 | 14 | 0 | 91 | 1 |

Campaign 001's survivors were "restore kunyomi", "decision precedence whole first" and "quiz guard same group";
tests were added or tightened until none survived. The final campaign ran tests `532f41ed` from an unmodified
baseline with no failures or errors; its one mutant with test errors, "skip files absent from source", also
failed a test. The removed guards include the exit status, the register hash, the base ledger read from the
base, the coverage and W15 adaptation checks, runtime additions and deletions, and record additions and
removals outside W15. The campaign is not exhaustive. The command-line tests call the checker with an injected
loader and patched Git reads; only a real invocation reads Git.

The earlier checkers are receipts for their own accepted trees, and each of W8–W14 exits 0 with no errors there:
W8 `c9042d01`, W9 `0d2a21d2`, W10 `d9381479`, W11 `8364ea0a`, W12 `1ea9a086`, W13 `84f30c23` and W14 `88b00032`.
W8–W10 run on their own checker bytes with the kanji, words and strokes blobs materialized from Git; W11–W14
take `--revision`, and W12–W14 also pass with `--ledger`. On `e4e4d275` each exits 1, because W15 edits cards
they cover; these live results are informational:

| Checker | Errors on `e4e4d275` | Kinds |
|---|---|---|
| W8 | 3 | wrapper or target-count mismatch: 糸, 仮名, 四角 |
| W9 | 13 | 11 wrapper or target-count mismatches; dropped cohort word authored: わざわざ; card linking it edited: わざと |
| W10 | 448 | 447 changes outside the W10 scope; wrapper or target-count mismatch: 普及 |
| W11 | 1 | bytes differ after removing wrappers: 催 |
| W12 | 270 | 267 unexpected runtime changes; unlisted byte change: 勧, 執, 恩恵 |
| W13 | 226 | 223 unexpected runtime changes; unlisted byte change: 司, 系, 級 |
| W14 | 67 | 66 unexpected runtime changes; unlisted byte change: words/採る |

The fixture tests of all eight checkers pass on this branch: 69 tests (W8 4, W9 7, W10 9, W11 6, W12 8, W13 9,
W14 12 and W15 14). No historical checker or signed receipt was modified. None of these measurements
demonstrates device behavior or release readiness.

No ordinary Russian entry, release, media, device or checkpoint authority is claimed.
