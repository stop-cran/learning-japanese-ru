# W10: 34 kanji lessons, W8 restorations and inbound navigation

Ticket: #161 (program #7). Fixed English target `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; Russian base `0d2a21d268687a5ecb7dc62acc0657e8adb1a287`.
The mechanical proof is `w10-closure-check.py`; its output is `w10-kanji-intake.json` (`errorCount` 0, `unexpectedChanges` 0).
English bytes were read only from immutable Git objects at the target.

## Cohort and decisions

The 34 lessons are the 24 exclusion targets W8 deferred (催 儀 勧 執 希 幣 床 授 推 提 揚 施 普 筋 納 総 群 致 装 諸 贈 逮 阪 順),
the W6 deferrals 稚 童, and 測 貨 油 溶 灯 課 象 量. 測 and 貨 make the W8 pairs 推–測 and 幣–貨 restorable.
張, 盆 and 級 are deferred to a later kanji wave. Every lesson is a new Russian translation (`decision: change`) of the target lesson;
metadata other than titles, exclusions, distractors and the quiz-reading narrowing below is preserved exactly.
Each `strokes/<kanji>.json` is a byte-identical copy of the target blob (`strokeByteIdentical: true` for all 34).

| Lesson | RU title | Kept target exclusions | Deferred target exclusions | Added RU exclusions | Distractors (target → RU) | Omitted links |
|---|---|---|---|---|---|---|
| 催 | проводить мероприятие; организовывать | — | 促 | 挙 | 雇傾集 → 難傾集 | 3 |
| 儀 | церемония; формальное поведение | — | — | 式 | 億優倍 → 億優倍 | 1 |
| 勧 | рекомендовать; побуждать | 供 勉 支 | 励 | — | 観確権 → 観確権 | 2 |
| 執 | браться; исполнять; цепляться | 取 持 捕 | 握 履 司 | — | 報幸熱 → 報幸熱 | 4 |
| 希 | надежда; редкий | — | — | 望 | 布市師 → 布市師 | 0 |
| 幣 | деньги; синтоистское подношение | 貨 金 札 供 贈 | — | — | 中南雨 → 中南雨 | 0 |
| 床 | пол; постель | — | — | 性 | 店府広 → 店庭広 | 1 |
| 授 | даровать; передавать; обучать | 与 贈 教 給 受 | 訓 | 伝 渡 | 投樹押 → 投接押 | 5 |
| 推 | выводить умозаключение; рекомендовать; продвигать | 押 進 察 測 勧 提 | 憶 奨 | — | 唯維雑 → 集難雑 | 5 |
| 提 | предлагать; подавать; нести в руке | 供 示 持 運 | 案 | — | 揚探招 → 揚探招 | 2 |
| 揚 | поднимать; жарить во фритюре | 上 起 飛 賛 | 掲 昇 | 挙 | 場湯陽 → 場易陽 | 4 |
| 施 | осуществлять; давать; милостыня | 執 与 贈 給 授 | 履 恵 設 | — | 旋旗旅 → 族放旅 | 5 |
| 普 | повсеместный; широко распространённый | — | — | — | 暗昨昔 → 暗昨昔 | 1 |
| 筋 | мышца; сухожилие; линия; сюжет | 肉 線 糸 理 | 維 系 統 | — | 勤筒箱 → 勤答箱 | 5 |
| 納 | платить; доставлять; убирать; принимать | 払 給 収 承 入 | 届 蔵 貯 | 除 | 本休来 → 本休来 | 4 |
| 総 | целое; общий; итог | — | — | 共 果 全 | 窓紙線 → 窓紙線 | 0 |
| 群 | стая; скопление; толпа | — | — | — | 君洋美 → 君洋美 | 0 |
| 致 | делать скромно; приводить к; посылать | 送 到 達 招 因 | 届 至 及 | — | 話買学 → 話買学 | 3 |
| 装 | наряд; снаряжение; притворяться | — | — | — | 型袋表 → 型依表 | 2 |
| 諸 | различные; многие; вместе | — | — | 共 | 者著署 → 者緒都 | 3 |
| 贈 | дарить; вручать | — | — | — | 増憎層 → 増則敗 | 2 |
| 逮 | арестовывать; преследовать | 捕 追 到 達 着 止 停 取 接 留 得 持 収 押 | 届 至 握 触 循 凌 | — | 休人本 → 休人本 | 6 |
| 阪 | склон; Осака в составных словах | — | — | 坂 | 降除険 → 降除険 | 2 |
| 順 | порядок; последовательность | — | — | 番 | 川顔額 → 川顔題 | 0 |
| 稚 | незрелый; ребяческий; юный | 幼 若 児 童 子 | 苗 嬢 | — | 木私税 → 木私秋 | 6 |
| 童 | ребёнок; детский | — | — | 児 子 | 重章音 → 重意音 | 1 |
| 測 | измерять; замерять | — | — | 計 | 則側池 → 則側活 | 0 |
| 貨 | товары; груз; валюта | — | — | 品 金 | 貸貧責 → 貸貧責 | 1 |
| 油 | масло; жир | — | — | — | 由界届 → 由界神 | 1 |
| 溶 | таять; растворяться | — | — | — | 浴容塔 → 欲容塔 | 0 |
| 灯 | лампа; свет лампы | — | — | — | 町打村 → 町打頂 | 0 |
| 課 | урок; отдел | — | — | 部 科 局 | 果菓諸 → 果調諸 | 2 |
| 象 | слон; образ; форма | — | — | 形 状 体 像 | 家弟衣 → 家弟表 | 0 |
| 量 | количество; объём | — | — | 数 | 童黒普 → 童黒普 | 0 |

"Omitted links" counts target links to cards absent in Russian, kept as plain text (71 entries in total).

### Quiz-reading narrowing

Four readings are kept in the reading tables but removed from quiz fields, because the word card that the validator requires for them is absent:
催 `quizKunyomi` もよお.す (催し), 勧 `quizOnyomi` カン, 阪 `quizOnyomi` ハン and `quizKunyomi` さか.
Each is recorded as `omittedQuizReadings` in the intake and the ledger.

## Exclusion support

Kept target exclusions: 68 occurrences. Deferred target exclusions (absent kanji): 31 occurrences, recorded one per pair in
`omittedQuizExclusions`. Exclusions are direct symmetric pairs (`docs/content-format-reference.md`); no pair below is derived transitively.

### Additional direct Russian pairs

27 Russian-only exclusion occurrences. Each rests on the current Russian titles of both cards (read from this tree), not on a chain of pairs.

| Lesson | Added | Lesson RU title | Other RU title | Basis |
|---|---|---|---|---|
| 催 | 挙 | проводить мероприятие; организовывать | поднимать; приводить пример; проводить мероприятие | EN 挙 excludes 催; RU titles overlap in organising/holding sense |
| 儀 | 式 | церемония; формальное поведение | церемония; формула | exact «церемония»; EN note itself says 式 overlaps in ceremony sense |
| 希 | 望 | надежда; редкий | надежда | exact «надежда» |
| 床 | 性 | пол; постель | натура; пол | Russian homonym «пол» (floor vs sex) in 性 title; note added |
| 授 | 伝 | даровать; передавать; обучать | передавать; сообщать | exact «передавать»; 伝授 |
| 授 | 渡 | даровать; передавать; обучать | пересекать; передавать | exact «передавать»; 渡す |
| 揚 | 挙 | поднимать; жарить во фритюре | поднимать; приводить пример; проводить мероприятие | exact «поднимать»; Joyo table cross-refers 揚げる/挙げる; EN 挙 excludes 揚 |
| 納 | 除 | платить; доставлять; убирать; принимать | убирать; исключать | exact RU label overlap «убирать» (除 «убирать; исключать»): put away vs remove; explained in notes |
| 総 | 共 | целое; общий; итог | вместе; общий | exact «общий» (共 «вместе; общий») |
| 総 | 果 | целое; общий; итог | плод; итог | exact «итог» (果 «плод; итог») |
| 総 | 全 | целое; общий; итог | весь; целый | «целое» vs 全 «весь; целый» near-identical; EN notes call 全 a semantic comparison, RU adds exclusion only for label overlap |
| 諸 | 共 | различные; многие; вместе | вместе; общий | exact «вместе» (共 «вместе; общий»); もろ = both/together |
| 阪 | 坂 | склон; Осака в составных словах | склон; наклонная дорога | exact «склон» (坂 «склон; наклонная дорога»); EN notes already contrast 坂 |
| 順 | 番 | порядок; последовательность | очередь; номер в последовательности | 番 «очередь; номер в последовательности»; JMdict 順 includes 'turn'; both in 順番 |
| 童 | 児 | ребёнок; детский | ребёнок; юный | RU title 児 «ребёнок; юный» exact «ребёнок»; 児童 |
| 童 | 子 | ребёнок; детский | ребёнок | RU title 子 «ребёнок» exact match |
| 測 | 計 | измерять; замерять | измерять; планировать | RU title 計 «измерять; планировать» exact «измерять»; both read はかる |
| 貨 | 品 | товары; груз; валюта | товары; изящество | RU title 品 «товары; изящество» exact «товары» |
| 貨 | 金 | товары; груз; валюта | золото; деньги | 金 «золото; деньги» overlaps «валюта» (通貨, 硬貨) — semantic near-match |
| 課 | 部 | урок; отдел | часть; отдел | 部 «часть; отдел» exact «отдел» |
| 課 | 科 | урок; отдел | отделение; учебный предмет | 科 «отделение; учебный предмет» near-synonym of «отдел»/«урок» |
| 課 | 局 | урок; отдел | управление; отделение | 局 «управление; отделение» near-synonym of «отдел» |
| 象 | 形 | слон; образ; форма | форма; очертания | 形 «форма; очертания» exact «форма» |
| 象 | 状 | слон; образ; форма | состояние; форма | 状 «состояние; форма» exact «форма» |
| 象 | 体 | слон; образ; форма | тело; форма | 体 «тело; форма» exact «форма» (weaker sense) |
| 象 | 像 | слон; образ; форма | изображение; статуя | 像 «изображение; статуя» close to «образ»; also read ゾウ |
| 量 | 数 | количество; объём | число; количество | 数 «число; количество» exact «количество»; 数量 |

Notes on the weaker pairs: 総–全 («целое» against «весь; целый»), 貨–金 («валюта» against «деньги»), 課–科/局 and 象–体/像 are near-synonym
guards rather than exact label matches; they are conservative and listed for review. 床–性 guards the Russian homonym «пол».

### Curated distractors

23 target distractors name absent kanji; each was replaced by an available kanji with a shared shape component, then checked against
the lesson's Russian title and exclusions so that the replacement is not a correct answer.

| Lesson | Removed (absent) | Replacement | Replacement RU title | Basis |
|---|---|---|---|---|
| 催 | 雇 | 難 | трудный | 雇 absent; 難 shares 隹 on the right |
| 床 | 府 | 庭 | сад; двор | 府 absent; 庭 shares 广. EN notes do not discuss distractors, so not explained in notes |
| 授 | 樹 | 接 | соприкасаться; соединять | 樹 absent; 接 has 扌 on the left; explained in notes |
| 推 | 唯 | 集 | собирать; собираться | absent; 隹 shape |
| 推 | 維 | 難 | трудный | absent; 隹 shape |
| 揚 | 湯 | 易 | лёгкий | 湯 absent; 易 shares 日 over 勿; explained in notes |
| 施 | 旋 | 族 | родственная группа; народ | absent; 方 on the left |
| 施 | 旗 | 放 | отпускать; выпускать | absent; 方 on the left |
| 筋 | 筒 | 答 | ответ; отвечать | 筒 absent; 答 shares ⺮ on top; notes explain |
| 装 | 袋 | 依 | полагаться; зависеть | 袋 absent; 依 contains 衣; 状 rejected («форма» could be read as uniform) |
| 諸 | 著 | 緒 | шнур; начало | 者 on right, 糸 left |
| 諸 | 署 | 都 | столица; большой город | 者 + right 阝 |
| 贈 | 憎 | 則 | правило; следовать образцу | 貝 on left |
| 贈 | 層 | 敗 | неудача; поражение | 貝 on left |
| 順 | 額 | 題 | тема; вопрос | 頁 on right |
| 稚 | 税 | 秋 | осень | absent; 秋 shares 禾 on the left like 稚/税 (substitution explained in Примечания) |
| 童 | 章 | 意 | смысл; намерение | absent; 意 = 立 over 日 with 心 below, like the 立/日 top of 童/章 (note added) |
| 測 | 池 | 活 | жизнь; деятельность | absent; 活 = 氵 + simple right part, same visual role |
| 油 | 届 | 神 | божество | absent; 神 = 礻 + 申, resembling 氵 + 由 (note added) |
| 溶 | 浴 | 欲 | желание | absent; 欲 shares 谷 |
| 灯 | 村 | 頂 | вершина; получать | absent; 頂 has 丁 on the left (灯 has 丁 on the right) |
| 課 | 菓 | 調 | исследовать; настраивать | absent; 調 has 言 on the left like 課 (note added) |
| 象 | 衣 | 表 | поверхность; таблица | absent; 表 has the 衣-like lower sweeping strokes |

## Restorations of W8 deferrals

All 27 exclusion pairs W8 deferred are restored on the 10 lessons that W8 recorded: 仮→装; 房→群; 挙→揚 催 儀 執 逮 勧 提 推; 整→順;
敷→普 床; 斉→総 諸; 斜→阪; 献→贈 授 施 納 幣; 脈→希 筋; 遣→致 贈 授 施. Their `omittedQuizExclusions` entries are removed.
Two adapted distractor lists return to the target where now possible: 布 `[市, 師, 希]` (was 市 師 存);
線 `[紙, 総, 絵]` (target 泉 紙 総: 総 restored, 泉 is still absent, so 絵 stays). The checker verifies that no other metadata changed.
Nine of these lessons (仮 房 挙 整 敷 斉 斜 献 遣) also regain 25 link wrappers to cohort lessons; their other omissions are unchanged.
A sentence about «поднимать»/«держать» that W8 omitted from 挙 is outside this wave and was not restored.

## Existing cards and the mechanical closure proof

95 existing cards link the cohort at the target: 72 reviewed-current and 23 source-changed. No other non-current card links it.

- 63 reviewed-current words: link wrappers only (66 occurrences). Each change is reversible to the exact base bytes, and per-destination
  link counts equal the target's. Their accepted semantics are retained; W10 claims no new whole-body review of them.
- 9 reviewed-current kanji: the restorations above.
- 23 source-changed words: whole reconciliation to the target (below).

### Twenty-three required whole reconciliations

These words link a cohort kanji at the target, and most list it in `kanji` metadata, which `check_word_kanji_links` then requires to be linked.
Each card was reconciled whole against the target bytes. The checker verifies that its links and examples match the target's active links
(`activeTargetCountsMatch`) and that no available target link is omitted.

| Word | Cohort link added | Deferred plain-text link (absent kanji) | Target examples |
|---|---|---|---|
| 一致 | 致 | — | 2 |
| 催促 | 催 | 促 | 2 |
| 儀式 | 儀 | — | 2 |
| 勧める | 勧 | — | 2 |
| 執筆 | 執 | 筆 | 2 |
| 実施 | 施 | — | 2 |
| 授業 | 授 | — | 2 |
| 推定 | 推 | — | 2 |
| 推薦 | 推 | 薦 | 2 |
| 提出 | 提 | — | 2 |
| 提案 | 提 | 案 | 2 |
| 教授 | 授 | — | 2 |
| 礼儀 | 儀 | — | 2 |
| 筋 | 筋 | — | 3 |
| 筋肉 | 筋 | — | 2 |
| 納める | 納 | — | 2 |
| 納得 | 納 | — | 2 |
| 紙幣 | 幣 | — | 2 |
| 致す | 致 | — | 2 |
| 行儀 | 儀 | — | 2 |
| 逮捕 | 逮 | — | 2 |
| 順序 | 順 | 序 | 2 |
| 鷹揚 | 揚 | 鷹 | 2 |

Russian-only exclusions kept after reconciliation: 承知 (納得), する and やる (致す), 決まり (順序).

**Correction to the dispatch sizing.** It said the target's 逮捕 and 鷹揚 have empty `kanji` metadata. They do not: the target lists
`[逮, 捕]` and `[鷹, 揚]`. Both target files use CRLF line endings, so a parser that splits only on LF reads the metadata as empty.
In 逮捕, 66 of the 68 changed lines in the target's own diff are line-ending changes. The Russian metadata, which already matched, is kept.

### Omission accounting

The proposed tracking delta on touched existing records is **32 removals** and **16 additions** of per-card destination entries
(not link occurrences). The new lessons add **71 entries**. Total `omittedOptionalLinks` entries: 538 → 583.

- **32 removals** close entries whose cohort link is now restored: 25 on the restored kanji (仮 房 挙 整 敷 斉 斜 献 遣) and 7 on wrapper
  words (児童→童, 分量→量, 幼稚→稚, 幼稚園→稚, 床の間→床, 抽象→象, 揚げる→揚). No recorded entry on a touched card was stale at the baseline.
- **16 additions** describe absent destinations not previously listed on touched cards. 6 are on reconciled words: 催促→促, 執筆→筆,
  推薦→薦, 提案→案, 順序→序, 鷹揚→鷹. 10 are on wrapper words, whose recorded source commits already contain the links:
  普及→及, 溶岩→岩 and 噴火, 硬貨→硬, 総理大臣→臣, 総額→額, 蛍光灯→蛍, 課税→税, 諸島→島, 銅貨→銅.
  Every added destination was checked to be absent in this tree; W10 changes no prose on the wrapper words.
- `omittedQuizExclusions`: 27 restored entries removed from the 10 W8 records; 31 added on the new lessons (27 → 31).

Historical records are not rewritten; the current ledger is updated only after review.
## Byte domains and limits

- Hashes in the intake are SHA-256 of raw bytes and of LF-normalised bytes; target CRLF files are compared after normalisation only.
- Russian titles, examples and explanations are new Russian text and need an independent review. A matching hash or count is not semantic acceptance.
- Unchanged prose on the 23 reconciled cards was not re-read by their authors; the independent review must read whole cards.
- No paid media, device checks or release are claimed.