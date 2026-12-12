# W34 — 60 existing cards reconciled with the changed English source

Author reconciliation for [#211](https://github.com/stop-cran/learning-japanese-ru/issues/211), part of [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7). It records what the single learner author did. It is not a review, a source acceptance, a checkpoint or a release approval, and it does not replace the coordinator-owned register, ledger, manifest or closure checker.

The fixed English target is `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; the accepted source of every card was `6af98cb717755690a9ca793e5454a96ebd7a8f9f`. The Russian base is public main `775636a72d2116492462b40579d37375ddbb0815` (W33 merge), and the pre-authoring inventory is [`w34-intake.json`](w34-intake.json) at the controller's intake commit `97d3e6d2bed5475af5d28574fda6a3b6826d8996`. For each card the author read the English Git diff between the two English revisions and the full target file, and edited the Russian working copy of the base. No later English main and no English working tree were inputs.

The initial learner-card commits are, in order:

| Commit | Content |
|---|---|
| `52a6655b87680a5fdf63a41a1524f763e34c5974` | tiers A and B: 停 探 料 真 約 金 刑事; こぼす 任 作 天 子 王 疲 作る 国 教 また または 澄む |
| `f3d09a73b25ac9e434533c31997283c4f952eec3` | tiers C and D: いす 帽子 ガラス 事 百 科; 番 号 目 回 度 道 途 路 式 礼 行 候 定 非 ぜひ 勘 勘定 除 削る 削除 談 冗談 言 付 暖まる 暖める 全 平 |
| `f705ad5091c6648729e8079881306b43114e0e85` | C2 prose cards 様子 冊子 調子 障子 柚 and tier E 刈る |

The records ([this file](w34-reconciliation.md) and [`w34-author-decisions.json`](w34-author-decisions.json)) followed in commit `0449e3064b88741407e522a6c41b677d4cb04242`; the first presence-wording correction was `d5b200565cb1acb343e2e099880038d75695ab21`. The independent-review corrections are recorded below. No file outside the 60 cards and these two records was changed; in particular `manifest.json`, `docs/translation-tracking.json`, `docs/translation-progress.json` and the four intake files are untouched.

## Common rules applied

- **Whole-card reading.** Every English hunk of every card was translated or mapped, not only links. Unchanged English text was not routinely re-translated: accepted Russian adaptations stay, except for the specific inherited defects corrected after independent whole-card review below.
- **Japanese exactness.** Every new Japanese word, reading, example sentence and JMdict entry number is copied from the target. Readings in kanji example lists follow each card's existing Russian format (`слово чтение — перевод` or `слово（чтение）— перевод`).
- **Titles.** No Russian title changed. Metadata keys the target left unchanged keep their Russian values; `quiz_exclusions` follow the target order, followed by Russian-only base guards in base order.
- **Absent destinations.** A target link whose destination card or article is absent from the Russian tree is plain text. Plain text alone does not establish presence-neutral prose. For 教 and 道, the target's *Ways, arts, and teachings* pointers became standalone comparison prompts in `d5b200565cb1acb343e2e099880038d75695ab21`, superseding the earlier inaccurate W30-based rationale. At the independently reviewed revision `b73c6088901441a86168e3d10887505af0d55005` (the same tree as `d5b20056`), the general presence-neutrality claim was still inaccurate for 事 and 柚: one named an absent overview and the other a linked kanji question. After independent review, 事 states the grammatical/lexical distinction directly and 柚 states only the word's primary reading. No new card, link, dependency or media was added; metadata and link-count expectations are unchanged.
- **Metadata lines.** JMdict "Word pairs / Additional word pair … continuation snapshot 2026-12-01, entries N" is rendered with the existing Russian convention «пары слов / дополнительная пара слов — [JMdict](…), снимок-продолжение от 2026-12-01, запись N». "Existing references retained: …" is rendered «Прежние ссылки (на словарные записи) сохранены: …». *Nihon Kokugo Daijiten* via Kotobank, Kanjipedia and Tae Kim's guide are cited with their original URLs; Tae Kim is marked «(на английском)».
- **Line endings.** All Russian files are LF. Seven English targets are CRLF (事 国 子 目 行 金 柚); no CR was copied. A byte scan of the 60 cards found no CR.
- **Russian link excess.** The 19 Russian-added link occurrences of the base and the 路 → 道路 excess are kept: 付 → 付く ×3, 候 → 兆候, 号 → 信号 ×3 and 記号, 天 → 犬, 子 → 字, 式 → 式 ×2, 目 → 白, 言 → 言葉 ×2, 道 → 北海道, 金 → 今 and 銀, 削除 → 追加; 路 → 道路 (+1).
- **Russian-only quiz guards.** The 12 Russian-only exclusions are kept on 8 cards: こぼす 流す; ぜひ どうぞ; また もう一度; または また; 作る 料理, 書く, 作文, 入れる; 勘定 請求; 様子 具合, 場合; 障子 雨戸.

## Per-card reconciliation

Abbreviations: **+** an added example line or sentence; **link** a restored link to a present Russian card; **plain** a target link kept as plain text because the destination is absent in the Russian tree. The English-change column describes actual accepted-EN-to-target deltas; the Russian column separately identifies restoration of links that already existed in the accepted EN (零, 造, 清 and 温 on the five named word cards).

### Tier A — link restoration and short additions

| Card | English change | Russian reconciliation |
|---|---|---|
| 停 | Mnemonic links 亭. | link [亭] in the mnemonic. |
| 探 | + 探偵 たんてい (reading タン). | + «[探偵] たんてい — детектив; сыщик (здесь 探 читается タン)». |
| 料 | + 料亭, + 肥料, JMdict pair 1484310. | + [料亭] «традиционный японский ресторан, особенно дорогой»; + 肥料 «удобрение» plain; metadata sentence appended to the existing source line. |
| 真 | + 真剣, + 真珠, JMdict pair 1363810. | both links with Russian glosses (真剣 also «настоящий (боевой) меч»); metadata line. |
| 約 | + 倹約, + 約款, JMdict pair 1538110, existing references retained. | link [倹約]; 約款 やっかん «условия договора» plain; metadata line. |
| 金 | + 冶金. | link [冶金] «металлургия». Russian excess links 今 and 銀 kept. |
| 刑事 | quiz_exclusions + 警察, 巡査, おまわりさん; 探偵 linked; 刑 linked. | exclusions adopted (see below); [探偵] link restored; 刑 plain (kanji card absent). |

### Tier B — link restoration, added examples, two rewrites

| Card | English change | Russian reconciliation |
|---|---|---|
| こぼす | 愚痴 newly linked. | Restore [零](../kanji/零.md) in the spelling paragraph: this target link already existed in accepted EN, so it is Russian restoration debt, not an English delta. The new 愚痴 link stays plain. Russian-only guard 流す kept. |
| 任 | + 兼任, + 赴任, JMdict pair 1498200. | link [兼任]; 赴任 «отъезд к месту новой службы; вступление в должность на новом месте» plain; metadata line. |
| 作 | + 凶作, + 創作, + 佳作. | 凶作 «неурожай» plain; link [創作] «творчество; оригинальное произведение»; 佳作 «удачное произведение; поощрительная премия (на конкурсе)» plain. |
| 天 | + 天然痘, + 天皇, JMdict pairs 1439670, 1582030. | 天然痘 «натуральная оспа» plain; link [天皇] «император Японии»; metadata line. Russian excess link 犬 kept. |
| 子 | Meaning section rewritten as three roles (child/person; Chinese-derived nominal ending; technical "particle"), new explanatory paragraph on the nominal ending, + 嫡子, 皇子, 硝子 (→ ガラス), 胞子, ス as a later on reading (唐音), new 硝子 paragraph, Daijisen and Gogen-yurai sources, JMdict metadata. | The whole meaning section was rewritten from the target as a three-item list with links [女の子], [王子], [女子], [帽子], [椅子](../words/いす.md), [様子], [電子], and the paragraph «Именное окончание — суффикс в составе существительного…». + 嫡子 plain, [皇子], [硝子](../words/ガラス.md), 胞子 plain; «ス — более позднее онное чтение (唐音, тоон)»; 硝子 paragraph; sources and metadata. Default kept: Russian-only distractor 字 in `distractors` and its comparison link [字]. The target header "Phonetic: none" was already omitted by the base and was not changed by the target. |
| 王 | + 王冠, + 王妃, "Word evidence" JMdict line. | link [王冠] «королевская корона; также кронен-пробка»; 王妃 «королева, супруга короля» plain; metadata line. The target keeps both the new line and the older "Words:" line with a subset of the same entries; the Russian card mirrors both. |
| 疲 | New mnemonic: 疒 as a frame of illness or sickbed, 皮 "skin" sagging with exhaustion; external radical link to japandict. | The mnemonic was retranslated in full, keeping the label «не этимология», the japandict URL, link [皮], and both cautions (memory aid only; tiredness is not always illness). |
| 作る | 創 newly linked to kanji. | Restore [造](../kanji/造.md), already linked in accepted EN, separately from the new [創](../kanji/創.md) link. Russian-only guards 料理, 書く, 作文, 入れる kept. |
| 国 | + 帝国, JMdict metadata. | link [帝国] «империя»; metadata line. |
| 教 | Pointer to the *Ways, arts, and teachings* article; + 儒教, 准教授, 教諭; JMdict pair 1237360. | standalone comparison prompt «Сопоставляйте „учение“ с „путём“ и „искусством“ в названиях традиций, дисциплин и областей знаний.»; no article reference or link; 儒教 «конфуцианство» plain; link [准教授] «доцент (в японском вузе)»; 教諭 «школьный учитель с официальной лицензией» plain; metadata. |
| また | 又 linked. | link [又](../kanji/又.md). Russian-only guard もう一度 kept. |
| または | 又 linked inside a rephrased sentence. | «встречается и написание 又は — со знаком [又](../kanji/又.md)». Russian-only guard また kept. |
| 澄む | 澄 newly linked. | Restore [清](../kanji/清.md), already linked in accepted EN; the new 澄 link stays plain (kanji card absent). |

### Tier C — 子-family cards and 百科事典

| Card | English change | Russian reconciliation |
|---|---|---|
| いす | 子 in 椅子 is a Chinese-derived nominal ending, read す; compare 帽子. | two sentences translated; link [帽子](帽子.md). |
| 帽子 | Noun-forming element → Chinese-derived nominal ending; 帽 already names a head covering; compare 椅子. | sentence rewritten; link [椅子](いす.md). |
| ガラス | 硝子 rewritten: rare spelling of the whole loanword; do not split ガ / ラス; separate reading しょうし "glass"; JMdict 2855337. | rewritten in four short sentences; link [子](../kanji/子.md); 硝 plain (kanji card absent); dictionary line extended with entry 2855337. |
| 事 | + 百科事典, 刑事, 不祥事; JMdict pair 1492930. Other hunks are CRLF-only. | links [百科事典], [刑事] «полицейский сыщик; уголовные дела»; 不祥事 «скандал; неблаговидный поступок» plain; metadata line. After independent review, replace the inherited *koto/wake* overview reference with a direct grammatical/lexical distinction. The claim that the earlier handling was presence-neutral at `b73c6088` was inaccurate. |
| 百 | 百科事典 linked. | link [百科事典](../words/百科事典.md). |
| 科 | + 百科事典, 眼科; JMdict pair 1217150, existing references retained. | link [百科事典]; 眼科 «офтальмология» plain; metadata line. |

### Tier D — new comparisons, rewritten notes, quiz metadata

| Card | English change | Russian reconciliation |
|---|---|---|
| 番 | New comparison of 番, 号 and ordinal 目 (一番, 一番目, 三人目, 三つ目, 三号室 vs 三番目の部屋); *Nihon Kokugo Daijiten* and Tae Kim sources. | paragraph translated with links [号], [目]; every example and reading kept; source lines with original URLs. After independent review, correct the inherited reversed component description: 男 has 田 above 力, as the fixed EN target states. Link multiplicities unchanged. |
| 号 | Same comparison from the 号 side. | translated with links [番], [目]; sources. Russian excess links 信号 ×3, 記号 kept. |
| 目 | Ordinal -目 paragraph (三番目, 三人目, 三つ目), 番/号 overlap; sources; JMdict pair 1604890. | translated with links [番], [号]; sources; metadata. Russian excess link 白 kept. |
| 回 | + 回忌, 撤回; comparison with 度 (もう一回 / もう一度, 第三回, 三十度); usage source; JMdict metadata. | 回忌, 撤回 plain; comparison translated with link [度]; usage and metadata lines. |
| 度 | + 尺度; the same comparison with 回; usage source; JMdict "word evidence". | 尺度 «мерило; критерий; шкала измерения» plain; comparison with link [回]; usage line; JMdict entries appended to the existing metadata line. |
| 道 | Meaning rewritten (道徳; arts and disciplines 柔道, 剣道, 茶道; not necessarily a religion); article pointer; + 坑道, 軌道; comparison with 途 and 路; standalone みち and joyo readings; self-link; JMdict and Kanjipedia lines. | all translated; links [道徳], [柔道], [途], [路]; standalone comparison prompt «Сопоставляйте значение „путь“ со значениями „искусство“ и „учение“ в названиях дисциплин.» without an article reference or link; 坑道 «специальный горный термин: подземный ход в шахте» and 軌道 plain; target self-link [道](道.md) restored (default). Russian excess link 北海道 kept. |
| 途 | Meaning rewritten (途中 in 仕事の途中; 前途; 用途 is not "in progress"); みち row; + 前途; notes comparison with 道 and 路; Kanjipedia line. | all translated; [用途] linked twice as in the target; みち row with [道](../words/道.md); new notes paragraph with [道], [路]; Kanjipedia line. |
| 路 | 進路 (台風の進路; future direction); -じ (旅路) and みち rows; + 進路; notes comparison with 道 and 途; Kanjipedia line. | all translated; みち row with [道](../words/道.md); comparison with [道], [途]. Default kept: three 道路 links (target two + Russian excess one). |
| 式 | + 儀式. | link [儀式] «церемония; обряд; ритуал». Russian excess links 式 ×2 kept. |
| 礼 | + 礼儀. | link [礼儀] «манеры; этикет». |
| 行 | アン row rewritten (行脚 pilgrimage / walking tour; 行灯 paper lamp); + 行儀, 行脚; notes bullet on learning each compound's reading and the non-religious use of 行脚; JMdict pair 1281900. | translated; the old «редкое чтение из старого слоя» remark removed as in the target; link [行儀]; 行脚 plain in both places; notes bullet rewritten; metadata line. |
| 候 | Distractors 値, 借, 使 → 休, 何, 供; comparison sentence rewritten (right sides 木, 可, 共; 候's extra vertical stroke). | source-driven change followed (default): `distractors: [休, 何, 供]`; links to 値, 借, 使 removed; new comparison with links [休], [何], [供]. Russian excess link 兆候 kept. |
| 定 | + 勘定 (ジョウ), 暫定; JMdict pair 1304450, existing references retained. | link [勘定]; 暫定 plain; metadata line. |
| 非 | + 是非 (→ ぜひ), 是非とも; JMdict pairs 1374530, 1610700. | link [是非](../words/ぜひ.md); 是非とも plain (word card absent); metadata line. |
| ぜひ | 是非 sentence: 是 supplies ゼ and 非 supplies ヒ, both linked. | «是 даёт онное чтение ゼ, а [非](../kanji/非.md) — ヒ»; 是 plain (kanji card absent). Russian-only guard どうぞ kept. |
| 勘 | quiz_exclusions + 感覚; 勘 linked. | exclusion adopted; 勘 plain (kanji card absent). |
| 勘定 | quiz_exclusions + 支払う, 給与, 払う, 代金, 料金; 勘 linked. | exclusions adopted in target order, then Russian-only 請求; 勘 plain. |
| 除 | + 削除, 排除, 控除; JMdict pairs 1279080, 1472370. | link [削除]; 排除, 控除 plain; metadata appended to the existing line. |
| 削る | quiz_exclusions + 除く, 外す, 縮める; 削 linked. | exclusions adopted; 削 plain. |
| 削除 | quiz_exclusions + 省く; 削 linked. | exclusion adopted; 削 plain. Russian excess link 追加 kept. |
| 談 | + 冗談, 懇談; JMdict pairs. | link [冗談] «шутка»; 懇談 plain; metadata line. |
| 冗談 | quiz_exclusions + ユーモア; 冗 linked; 冗談ではありません literal "I'm not joking" vs colloquial 冗談じゃない "Give me a break!"; JMdict 2403910. | exclusion adopted; 冗 plain; «В прямом употреблении 冗談ではありません значит „Я не шучу“ или „Это не шутка“. Разговорное 冗談じゃない（じょうだんじゃない）может выражать и возмущённое несогласие: „Ещё чего!“»; dictionary line extended. «Ещё чего!» is a natural Russian equivalent of the indignant rejection, not a word-for-word rendering of *Give me a break!* |
| 言 | + 言付ける; JMdict pair 1593330. | link [言付ける]; metadata line. Russian excess links 言葉 ×2 kept. |
| 付 | + 添付, 言付ける; JMdict pairs 1440880, 1593330. | 添付 «приложение (к письму, документу)» plain; link [言付ける]; metadata line. Russian excess links 付く ×3 kept. |
| 暖まる | 暖 newly linked. | Restore [温](../kanji/温.md), already linked in accepted EN; the new 暖 link stays plain. |
| 暖める | 暖 newly linked. | Restore [温](../kanji/温.md), already linked in accepted EN; the new 暖 link stays plain. |
| 全 | 全て linked. | link [全て](../words/全て.md). |
| 平 | + 平凡, 平衡; JMdict pair 1507310, existing references retained. | link [平凡]; 平衡 «равновесие; баланс» plain; metadata line. |

### C2 — prose only

| Card | English change | Russian reconciliation |
|---|---|---|
| 様子 | 子 is a Chinese-derived nominal ending, not a reference to a child; the use is not limited to physical objects. | two sentences translated. Russian-only guards 具合, 場合 kept. |
| 冊子 | noun-forming ending → Chinese-derived nominal ending. | «именное окончание китайского происхождения». |
| 調子 | Chinese-derived nominal ending; does not restrict 調子 to something small or physical. | two sentences translated. |
| 障子 | 障 linked; 子 a nominal ending in Chinese-derived word formation; the written components do not by themselves specify the modern translucent-paper fitting. | sentence rewritten; 障 plain (kanji card absent). Russian-only guard 雨戸 kept. |
| 柚 | "native noun" → "established noun"; new paragraph: the `wago` label follows Japanese Wiktionary's grouping of 柚子 as a spelling of a native word, not a settled origin claim; Gogen-yurai derives ゆず from Chinese 柚子; keep the attributed account separate; 柚子 is no proof of a general rule for adding 子. | «устоявшееся существительное»; the paragraph translated with both URLs unchanged, the attribution to each source, the explicit uncertainty («не является окончательным утверждением…») and the closing caution. 柚 remains a plain character (kanji card absent). The author read both pages on the fixed URLs as data: Japanese Wiktionary lists 柚子 under 和語の漢字表記; Gogen-yurai derives ユズ from Chinese 柚子 (ユウヅィ). After independent review, remove the inherited linked-kanji-question claim, state only that the word's primary reading is ゆず and retain the outdated ゆ/ゆう qualification. |

### Tier E

| Card | English change | Russian reconciliation |
|---|---|---|
| 刈る | quiz_exclusions + 収穫; 刈 linked. | exclusion adopted after 切る; 刈 plain. |

## The 15 new target exclusions

Each was checked against the actual Russian titles of both cards. An exclusion only removes the pair from each other's distractors; it never makes a wrong answer correct. All 15 were adopted (the default).

| Card (Russian title) | New exclusion (Russian title) | Assessment |
|---|---|---|
| 刑事 «сыщик (в полиции); уголовный (о делах)» | 警察 «полиция» | A 刑事 is a police officer; «полиция» is a plausible answer for a learner. Adopt. |
| 刑事 | 巡査 «полицейский; рядовой полицейский» | Both are police officers. Adopt. |
| 刑事 | おまわりさん «полицейский (разговорно)» | Same. Adopt. |
| 勘 «интуиция; чутьё» | 感覚 «чувствительность; восприятие» | «чутьё» and «восприятие» overlap as a sense or feel for something. Adopt. |
| 勘定 «подсчёт; счёт (к оплате)» | 支払う «платить; оплачивать» | 勘定 includes paying the bill. Adopt. |
| 勘定 | 給与 «заработная плата; предоставление (денег, вещей)» | Keep the target pair conservatively; necessity for these exact Russian labels is UNVERIFIED and no unsafe answer was demonstrated in the reviewed quiz context. JMdict 1210750 sense 3, "consideration; allowance", is not a monetary allowance. Separate historical pay-for-work evidence is qualified below. |
| 勘定 | 払う «платить» | As 支払う. Adopt. |
| 勘定 | 代金 «плата за покупку; сумма к оплате» | «сумма к оплате» ≈ «счёт (к оплате)». Adopt. |
| 勘定 | 料金 «плата (за услугу); тариф» | Overlaps with a bill or charge. Adopt. |
| 削る «строгать, точить (карандаш); урезать (бюджет, текст)» | 除く «удалять; исключать» | 削る also means deleting or striking out text. Adopt. |
| 削る | 外す «снимать (прикреплённое); расстёгивать» | JMdict 1203270 sense 2 records exclusion/removal, but that does not establish overlap for these exact Russian labels. Keep the target pair conservatively; necessity is UNVERIFIED and no unsafe answer was demonstrated in the reviewed quiz context. |
| 削る | 縮める «укорачивать; сокращать (срок, расстояние)…» | «урезать» vs «сокращать». Adopt. |
| 削除 «удаление (файла, записи, текста)» | 省く «пропускать; экономить (силы)» | Omitting something from a text overlaps with deletion. Adopt. |
| 冗談 «шутка» | ユーモア «юмор» | Adopt. |
| 刈る «косить; стричь; жать (урожай)» | 収穫 «урожай; плоды (усилий)» | «жать (урожай)» vs «урожай». Adopt. |

No reverse guard was added: the client applies direct exclusions in either direction, and the closure checker accepts only the target order plus the Russian-only base guards.

## C2 prose changes

The target replaces descriptions of 子 as a "noun-forming element" or "part of the established noun" with "a Chinese-derived nominal ending" on 様子, 冊子, 調子, 帽子, いす and 障子, and adds the matching explanation on 子 itself. The Russian term is «именное окончание китайского происхождения»; 子 defines it once («суффикс в составе существительного»), and the word cards use the same phrase. The cautions added by the target were translated with each card: the ending does not make the thing small or physical (様子, 調子), the preceding part may already be a noun (帽子), and the written parts do not specify the modern fitting (障子). 柚 is the only C2 card with a new attributed etymology; see its entry above.

## Decisions and overrides

[`w34-author-decisions.json`](w34-author-decisions.json) has `"cards": {}`: no checker expectation is overridden. Every default of the intake was applied: 子 keeps 字; 道 restores its self-link; the 12 Russian-only exclusions, the 19 Russian-added link occurrences and the 路 → 道路 excess are kept; 候 follows the source; all 15 new exclusions are adopted.

## Independent-review correction round

The independent learner/source review of `b73c6088901441a86168e3d10887505af0d55005` found F1–F3. The statuses below are author dispositions, not an independent recheck or a new acceptance. F1 and F3 were inherited from Russian base `775636a7`; F2 corrects the author's reconciliation rationale.

| Item | Author disposition |
|---|---|
| F1 | resolved: 番 now places 田 above 力 in 男, matching the fixed EN target at lines 52–53. The existing 男 link is unchanged. |
| F2 | resolved as a record correction: remove the monetary reading of "consideration; allowance"; retain 勘定–給与 and 削る–外す conservatively with the exact-label necessity explicitly UNVERIFIED. No exclusion or title changed. |
| F3 | resolved: 事 directly distinguishes the grammatical role from lexical 事; 柚 states only the word's primary reading and preserves the outdated-reading qualification. The inaccurate general presence-neutrality claim and the 事/柚 rows are corrected above. |
| Link-history clarification | resolved: accepted EN already linked 零 in こぼす, 造 in 作る, 清 in 澄む and 温 in 暖まる/暖める. Their restoration is now distinguished from the actual source deltas (new 愚痴, 創, 澄 and 暖 links). Runtime links remain unchanged. |
| Optional 子 wording | applied: «смыслово лёгкого окончания существительного» becomes «окончания без самостоятельного лексического значения». The defined term «именное окончание» and all Japanese text are unchanged. |

For F2, the author read [Jisho's JMdict 勘定 entry 1210750](https://jisho.org/word/%E5%8B%98%E5%AE%9A), sense 3 ("consideration; allowance"), and the named **Digital Daijisen** sense 3 on [Kotobank](https://kotobank.jp/word/%E5%8B%98%E5%AE%9A-470158), which describes anticipating circumstances (its example takes train waiting time into account). This agrees with `words/勘定.md`'s explanation of 勘定に入れる and does not establish a financial allowance. The author also read [Jisho's JMdict 外す entry 1203270](https://jisho.org/word/%E5%A4%96%E3%81%99), whose sense 2 concerns dropping or excluding someone from a team or position; the Russian title «снимать (прикреплённое); расстёгивать» does not state that sense.

**Separate historical evidence, not the rejected gloss:** the **精選版 日本国語大辞典** section on the same Kotobank 勘定 page, sense ④, explicitly records 「仕事の報酬としての金銭」 (money as remuneration for work), with a 1925 example from 女工哀史. That is a direct dictionary basis for conservatively protecting the pair against 給与's «заработная плата» label; it is not JMdict's "allowance" sense. The old example does not establish contemporary frequency or necessity in an ordinary quiz. Those claims remain UNVERIFIED, and no unsafe answer was demonstrated in the reviewed quiz context. These are live page observations on 2026-12-12, not historical captures of the fixed EN revision.

## Verification by the author

Self-checks only, not an independent review. The initial summary did not retain completed-run output bound to its final commit; the `d5b20056` correction handoff supplied it. The independent-review correction handoff likewise records the final full tested revision and completed output of each command; the decisions file remains byte-identical to `0449e3064b88741407e522a6c41b677d4cb04242`:

- `python -X utf8 -B docs/translation-batches/w34-closure-check.py --revision HEAD --decisions-revision 0449e3064b88741407e522a6c41b677d4cb04242` — exit 0, `"errors": []`, 60 cards.
- `python -X utf8 -B tools/validate.py` — 0 errors.
- `python -X utf8 -B -m unittest tools.test_w34_closure` — OK.
- Targeted correction checks cover the component order, direct grammatical/lexical distinction, primary-reading statement, qualified guard rationales and optional 子 wording. The final closure run checks LF and Japanese preservation for all 60 cards. These mechanical checks do not establish semantic acceptance.
