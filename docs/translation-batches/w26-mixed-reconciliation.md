# W26: 40 N2 fill kanji lessons and 20 word lessons

2026-12-09 · [Wave #193](https://github.com/stop-cran/learning-japanese-ru/issues/193) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

**Author candidate, not source acceptance.** English `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; Russian base
`fb4d57217edb1d4230da142f326e36dc75efa01f`; learner revision `39fde23587cfdf9ab397560d9065b819b5d00fa6`. The
[intake](w26-mixed-intake.json) holds one payload per new lesson and per stroke file, in code-point order, with the
evidence rows, the source and Russian hashes, and the proposed ledger changes. The
[candidate inventory](w26-closure-candidate-001.json) is the checker's output on `39fde235`. It identifies the 191
learner files by path, decision and raw SHA-256. For each file it lists the added links, deferred destinations,
exclusions, replaced distractors, extra links, Russian-only exclusions and restored fields. All 60 cohort lessons were
retained; no member was dropped. The English material was read from Git objects, not from a working English directory.

**After review 001 (2026-12-09).** The [independent review](w26-independent-review-001.md) of `eb2f14a9` found one
minor defect (F1, 磨 l46) and made optional notes. The revised learner candidate is
`a6ed69b6d6df1cf54ac27bce0c45c185b39d20e1`: it changes one line on each of eight cohort lessons, as the
[resolution](w26-review-resolution-001.md) lists. The checker's output on it is
[candidate inventory 002](w26-closure-candidate-002.json); against inventory 001 only the revision and the `ruRaw`
hashes of the eight lessons differ. The intake and inventory 001 are kept unchanged as records of `39fde235`. Below,
statements about `39fde235` stay as written, and the figures for `a6ed69b6` are added beside them.

## Cohort

The ticket fixes the cohort and its order: "At the base, exactly 20 absent N2 words are dependency-closed and declare
no media. Every other absent N2 word waits for an absent kanji or for another absent card. So the remaining 40 places
go to N2 fill kanji. These kanji need no reconciliation of a `source-changed` card: every existing card whose target
links them is reviewed-current. They are ranked by reviewed-current inbound links plus the absent words they block,
then by fewer curated-distractor restorations, then by character."

- **Kanji, in rank order:** 版 軽 焼 燃 爆 甘 磨 祈 綿 耕 肌 臣 荒 販 貿 跡 踊 郊 録 門 革 麦 旧 氷 沈 泥 滴 県 禁 緑 胸 誌
  陸 雇 岩 曇 肩 雲 巨 枝.
- **Words:** 下書き 中間 夕立 外部 夜行 大して 大学院 大工 大通り 夫妻 姪 孝行 定休日 実る 実感 実物 実習 客席 家主 容積.

姪 and 孝 have no kanji lesson at the target, so 姪 and 孝行 link no lesson for them. Every other kanji in the 20 words'
`kanji` metadata has a Russian lesson at the base or in this cohort and is linked from the word card.

| Decision | Files | What changed |
|---|---:|---|
| Author the whole lesson | 60 | 40 kanji and 20 word lessons: Russian prose, tables and labels; Japanese metadata retained apart from the documented quiz adaptations. |
| Keep stroke bytes | 40 | Raw equality with the corresponding target blob, including line endings. Existing KanjiVG attribution applies. |
| Restore links only | 66 | Wrappers on existing plain occurrences of cohort lessons (3 kanji cards, 63 word cards); removing them reproduces the base bytes. |
| Restore quiz fields | 25 | 21 distractor lists and 4 exclusion lists returned to the target; wrappers on 12 of these cards; the 11 registered line edits. |

No card is deferred. No `source-changed` card links a cohort lesson, so every link that the target has from an
existing kanji or word card to a cohort lesson is restored here.

Together the wrap and restore cards make **78 reviewed-current cards (15 kanji, 63 words) with 80 inbound wrappers**
to 41 distinct cohort destinations: the 40 kanji and 下書き. 稿 and 貝 each gain 2 links; every other card gains 1.

| Card | Added links |
|---|---|
| 15 kanji cards, 17 links | 催→雇; 卑→軽; 唇→郊; 噴→爆; 径→軽; 旬→旧; 永→氷; 激→滴; 片→版; 祝→祈; 稿→誌, 版; 結→緑; 貝→販, 貿; 骨→肩; 鷹→雲 |
| 63 word cards, 63 links | 出版→版; 大臣→臣; 大陸→陸; 小麦→麦; 岩→岩; 巨大→巨; 旧→旧; 曇り→曇; 曇る→曇; 木綿→綿; 枝→枝; 正門→門; 歯磨き→磨; 毛皮→革; 水滴→滴; 氷→氷; 沈む→沈; 沈める→沈; 泥→泥; 泥棒→泥; 清書→下書き; 溶岩→岩; 焼く→焼; 焼ける→焼; 燃える→燃; 燃やす→燃; 爆発→爆; 甘い→甘; 甘やかす→甘; 県→県; 県庁→県; 磨く→磨; 祈る→祈; 禁止→禁; 禁煙→禁; 綿→綿; 総理大臣→臣; 緑→緑; 耕す→耕; 耕地→耕; 肌→肌; 肌着→肌; 肩→肩; 胸→胸; 荒い→荒; 荒れる→荒; 蕎麦→麦; 記録→録; 販売→販; 貿易→貿; 足跡→跡; 跡→跡; 踊り→踊; 踊る→踊; 軽い→軽; 郊外→郊; 録音→録; 門→門; 陸→陸; 雇う→雇; 雑誌→誌; 雲→雲; 革→革 |

A wrapper turns an existing plain occurrence of a cohort lesson into a link: `[k](../kanji/k.md)` on a word card,
`[k](k.md)` on a kanji card and `[w](w.md)` between words. No other byte changes outside the 11 registered edits and
the restored list lines. The 13 restore cards without a wrapper are 島 暴 池 湯 炭 畳 祭 算 腰 詰 輸 階 零.

## Quiz and navigation decisions

### Restored distractors and exclusions

The inbound closure rule ([#7 comment 7430993713](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7430993713))
returns a restored lesson's whole distractor list to the target list in target order. A position whose target kanji
still has no Russian lesson keeps its base adaptation. This wave restores **22 distractor positions on 21 lessons**
and **5 exclusion values on 4 lessons**.

| Lesson | Field | Base | After W26 | Target |
|---|---|---|---|---|
| 催 | distractors | `[難, 傾, 集]` | `[雇, 傾, 集]` | `[雇, 傾, 集]` |
| 卑 | quiz_exclusions | `[低, 下, 貧, 悪, 近]` | `[低, 下, 貧, 悪, 近, 軽]` | `[低, 下, 劣, 汚, 謙, 凡, 粗, 貧, 悪, 近, 軽]` |
| 唇 | quiz_exclusions | `[口, 花, 震, 動, 恐, 怖, 側, 辺, 際, 境, 界, 岸, 音, 咲]` | `[口, 花, 震, 動, 恐, 怖, 側, 辺, 際, 境, 界, 岸, 音, 咲, 郊]` | `[口, 花, 震, 動, 恐, 怖, 側, 辺, 際, 境, 界, 岸, 畔, 音, 咲, 刃, 郊]` |
| 噴 | quiz_exclusions | `[吹, 発]` | `[吹, 爆, 発]` | `[吹, 吐, 爆, 発]` |
| 島 | distractors | `[鳥, 岸, 届]` | `[鳥, 岩, 届]` | `[鳥, 岩, 届]` |
| 旬 | distractors | `[準, 順, 早]` | `[準, 順, 旧]` | `[純, 順, 旧]` |
| 暴 | distractors | `[映, 景, 曜]` | `[映, 曇, 曜]` | `[映, 曇, 曜]` |
| 永 | distractors | `[泳, 水, 求]` | `[氷, 水, 求]` | `[氷, 水, 求]` |
| 池 | distractors | `[地, 他, 油]` | `[地, 他, 沈]` | `[地, 他, 沈]` |
| 湯 | distractors | `[場, 油, 港]` | `[場, 油, 泥]` | `[場, 油, 泥]` |
| 激 | distractors | `[敷, 漢, 洗]` | `[敷, 滴, 洗]` | `[撃, 滴, 漱]` |
| 炭 | distractors | `[岸, 灰, 坂]` | `[岸, 岩, 坂]` | `[岸, 岩, 坂]` |
| 片 | distractors | `[反, 平, 才]` | `[版, 反, 平]` | `[版, 反, 平]` |
| 畳 | distractors | `[置, 普, 量]` | `[置, 普, 曇]` | `[置, 普, 曇]` |
| 祭 | distractors | `[察, 際, 登]` | `[禁, 際, 登]` | `[禁, 際, 登]` |
| 稿 | quiz_exclusions | `[案, 写, 文, 書, 筆, 著, 記, 献]` | `[案, 写, 文, 書, 筆, 著, 記, 誌, 献, 版]` | `[案, 写, 文, 書, 筆, 著, 記, 誌, 献, 版]` |
| 算 | distractors | `[真, 具, 目]` | `[真, 具, 県]` | `[真, 具, 県]` |
| 結 | distractors | `[絵, 給, 線]` | `[絵, 緑, 線]` | `[絵, 緑, 線]` |
| 腰 | distractors | `[要, 服, 腹]` | `[要, 肩, 胸]` | `[要, 肩, 胸]` |
| 詰 | distractors | `[読, 計, 話]` | `[誌, 計, 話]` | `[誌, 計, 話]` |
| 輸 | distractors | `[輪, 論, 転]` | `[輪, 論, 軽]` | `[輪, 論, 軽]` |
| 階 | distractors | `[陽, 限, 院]` | `[陸, 限, 院]` | `[陸, 限, 隅]` |
| 零 | distractors | `[冷, 令, 雪]` | `[冷, 令, 雲]` | `[冷, 令, 雲]` |
| 骨 | distractors | `[有, 胃, 背]` | `[有, 胃, 肩]` | `[有, 胃, 肩]` |
| 鷹 | distractors | `[鳴, 島, 広]` | `[鳴, 島, 雲]` | `[鳴, 島, 雲]` |

- Three lessons keep adapted positions because the target kanji still has no Russian lesson: 旬 準 (target 純),
  激 敷 and 洗 (target 撃 and 漱) and 階 院 (target 隅).
- 片 returns to the target order and drops 才. 腰 restores two positions. 骨's list now equals the target.
- 18 restored lists now equal the target. The 4 exclusion lists gain only values whose lesson exists; 卑 still omits
  劣 汚 謙 凡 粗, 唇 omits 畔 and 刃, and 噴 omits 吐. 稿's list now equals the target.

### Registered line edits

The [register](w26-status-edits.json) (SHA-256 `f24d50b1cd7be2af6f79cfe18e534db13855a1b97a4f4ce2fc8512f35c5c8386`)
records 11 whole-line edits, each with the base line, the target line it now matches, the group and the operation.
Each edit is pre-ruled in the ticket. Before editing, every line was scanned again at `fb4d5721`: all 25 lines that
the ticket names (13 edited, 6 wrapper-only and 6 unchanged) sat at the ticket's numbers, each deletion matched the target bytes for that card, and the target
links none of the removed former distractors 難, 岸, 景, 港, 給, 漢 and 陽 on these cards. No other line became false.

| Lesson | Base line | Group | Edit |
|---|---:|---|---|
| 催 | 45 | absence sentence | Wrap 雇; delete `␠雇 пока отсутствует в этом наборе; вместо него отвлекающим вариантом выбран [難](難.md), «трудный», у которого 隹 тоже стоит справа.` |
| 島 | 42 | distractor bullet | Delete the [岸] bullet; the file goes from 45 to 44 lines. |
| 暴 | 45 | distractor bullet | Delete the [景] bullet; 48 to 47 lines. |
| 湯 | 45 | distractor bullet | Delete the [港] bullet; 48 to 47 lines. |
| 結 | 55 | distractor bullet | Delete the [給] bullet; 58 to 57 lines. |
| 激 | 57 | distractor bullet | Remove `[漢](漢.md) («китайский; сино-») и␠` and change «у 漢 и 洗» to «у 洗». |
| 階 | 46 | distractor sentence | Remove `[陽](陽.md) («солнце; солнечный свет»),␠`. |
| 卑 | 45 | exclusion sentence | «Пять из них — 低, 下, 貧, 悪 и 近» becomes «Шесть … 近 и 軽». |
| 唇 | 49 | exclusion sentence | Wrap 郊; add «, поэтому 郊 тоже осторожно исключён из вариантов ответа». The target line is 82. |
| 噴 | 49 | exclusion sentence | Wrap 爆; add «; 爆 тоже исключён из вариантов ответа». |
| 稿 | 48 | exclusion sentence | Wrap 誌 and 版; add «; они тоже исключены из вариантов ответа». |

In the code spans, ␠ marks a space that the edit removes.

- **Wrapper-only lines on restore cards:** 旬 l50 旧, 永 l44 氷, 激 l54 滴, 片 l46 版, 結 l54 緑, 骨 l44 肩, 鷹 l44 雲 and
  卑 l52 軽. These lines gain a wrapper and no other byte.
- **Unchanged comparison lines:** 池 l43 [油], 炭 l41 [灰], 算 l22 目, 腰 l46 [服] and [腹], 輸 l43 [輪] and [転],
  零 l48 [雪], 催 l44 (促) and l47 (挙). They compare by shape or meaning without calling the kanji a distractor, so
  they stay true after the restoration and are unchanged.

### Quiz readings

None. No cohort lesson has a quiz-reading field, and no restored lesson's quiz reading differs from the target.
`omittedQuizReadings` stays at 2 values on 2 records.

### Adapted distractors on cohort lessons

The 40 kanji lessons carry 120 target distractor positions: 112 are kept and 8 are replaced on 7 lessons. Each
replaced target kanji has no Russian lesson at the base or in this cohort. Each replacement is compared by shape in the
lesson; no lesson describes the substitution itself.

| Lesson | Target | Russian | Line | Note |
|---|---|---|---:|---|
| 軽 | 怪 | 径 | 47 | Same right-hand form; 怪 is still compared as plain text. |
| 燃 | 械 | 灯 | 44 | Same 火 on the left; 械 is compared as plain text. |
| 爆 | 替 | 暮 | 41 | 日 and a dense mass of strokes, as in 暴, the right part of 爆: 日 is on top in 暴 and below 莫 in 暮. Before review 001, l41 compared 暮 with 替. |
| 磨 | 歴 | 原 | 46 | Same 厂 canopy as 歴; l45 compares 歴, 庫 and [床]. Before review 001, l46 described the substitution (F1). |
| 磨 | 庫 | 座 | 46 | Same 广 canopy as 磨 and 床; l46 ends «Это разные кандзи.» |
| 肌 | 机 | 処 | 46 | Same 几 on the right; l45 mentions 机 as plain text. |
| 革 | 軍 | 草 | 45 | The target body does not mention 軍. |
| 沈 | 机 | 決 | 47 | Same 氵 and stroke count; the target body does not mention 机. |

### Omitted exclusions and deferred links

The cohort keeps all 86 target exclusions; none is omitted. Five outbound links on 4 cohort lessons point to absent
destinations. They stay plain text and are recorded as `omittedOptionalLinks`.

| Lesson | Line | Absent destination |
|---|---:|---|
| 版 | 39 | 板 |
| 磨 | 45 | 庫, 歴 |
| 肌 | 45 | 机 |
| 胸 | 41 | `../words/胸襟.md` |

### Base gaps

The ticket says: "Restore each link as many times as the target has it on that card, including links that earlier
waves left as plain text with no ledger omission."

- **Stale omissions removed:** 曇り `雲`, `霧`; 甘い `酸っぱい`; 門 `正門`. These links already existed at the base
  (added in batches 186, 231 and 255) while the ledger still listed them as omitted.
- **Unrecorded omission, now recorded:** 清書 `../kanji/清.md`. The target links it; 清 has no Russian lesson.
- **Unrecorded plain links:** at the base, 51 word cards left 52 target links as plain text with no ledger omission.
  51 are cohort links wrapped here: the 80 wrapped links minus the 29 with a recorded omission (all 17 on kanji
  cards and 12 on word cards). The 52nd is 清書's link to 清 above. The cards are
  出版 大臣 大陸 小麦 岩 巨大 旧 木綿 枝 正門 歯磨き 水滴 氷 沈む 沈める 泥 清書 焼く 焼ける 燃える 燃やす 爆発 甘やかす 県 祈る 禁止
  禁煙 綿 緑 耕す 耕地 肌 肌着 肩 胸 荒い 荒れる 記録 販売 貿易 足跡 跡 踊り 踊る 郊外 録音 陸 雇う 雑誌 雲 革. Why earlier
  records missed them was not investigated.

## Titles

The overlap rule was declared at 2026-12-09T10:36:38Z, after the Russian titles were written and before the scan ran.
It is W15's rule as W24 extended it:

- **Pools.** New kanji titles against all 1,015 kanji titles (975 at the base and 40 new); new word titles against all
  4,992 word titles (4,972 and 20).
- **Segments.** Split on `;` outside parentheses; lower-case; `ё`→`е`; words are runs of Cyrillic or Latin letters.
- **Classes.** S: a shared exact segment. E: equal whole-title word sets. A: proper containment in either direction.
  For words also B (a bare segment of the new title, parenthetical removed, at word boundaries inside a «…» span on
  a body line of an existing word card), R (a whole «…» span on a body line of a new card equal to a bare segment of
  an existing title) and O (a shared non-stop word, neither set containing the other; not adjudicated). The stop list
  is W24's: и а в на с о об по к у из за для от до не или что как то же ли бы т п д др при без под над про через
  это быть его ее их.
- **Verdict.** A pair passes when `quiz_exclusions` guards it on either side and conflicts when a curated distractor
  names it. A guard is needed when an unqualified segment correctly translates a sense the other card teaches or its
  pinned entry lists. A qualifier that excludes the sense, a marked function or a shared English gloss alone does not
  count. Doubtful pairs take a conservative guard on the cohort card, marked UNVERIFIED where necessity is not proven
  ([#7 comment 7467321932](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7467321932)).

Results on the final learner bytes:

| Pool | Pairs | Guarded | Unguarded | Conflicts |
|---|---:|---:|---:|---:|
| Kanji | 14 | 14 (all Russian-only) | 0 | 0 |
| Words, S/E/A/B/R | 85 | 23 (22 target, 1 Russian-only) | 62 | 0 |
| Words, O | 133 | 16 (target) | 117, not adjudicated | 0 |

### Kanji pairs

| Pair | Class | Shared | Guard |
|---|---|---|---|
| 旧/元 | S | «прежний» | 旧 l43 |
| 旧/古 | S | «старый» | 旧 l43 |
| 氷/凍 | S | «замерзать» | 氷 l46 |
| 磨/研 | S | «шлифовать» | 磨 l47 |
| 肌/皮 | S | «кожа» | 肌 l44 |
| 胸/乳 | S | «грудь» | 胸 l49 |
| 誌/記 | S | «запись» | 誌 l41 |
| 誌/録 | S | «запись» | 録 l47 |
| 録/記 | S | «запись» | 録 l47 |
| 緑/青 | S+A | «зелёный» | 緑 l46 |
| 貿/商 | S+A | «торговля» | 貿 l40 |
| 軽/易 | S+A | «лёгкий» | 軽 l48 |
| 陸/六 | S+A | «шесть» | 陸 l45 |
| 県/府 | A | «префектура» in «городская префектура» | 県 l44 |

### Ticket pairs

| Pair | Status | Basis |
|---|---|---|
| 旧/古 | guarded | Scan row S; 古 is JMdict 1265070's spelling. |
| 氷/凍 | guarded | Scan row S. |
| 焼/燃 | guarded | No scan row; conservative guard, UNVERIFIED (燃 sits in JMdict 1350600/1350610). |
| 磨/研 | guarded | Scan row S; 研く and 研磨 share the polishing sense. |
| 祈/願 | guarded | Shared Japanese sense: JMdict 1222770 sense 2 and 1217950. |
| 肌/皮 | guarded | Scan row S. |
| 肩/担 | unguarded | 担 «нести на плечах; брать на себя» is a carrying verb; it does not translate «плечо». |
| 胸/乳 | guarded | Scan row S. |
| 販/売 | guarded | Shared Japanese sense: JMdict 1481800 and 1473950. |
| 販/市 | unguarded | 販 «продажа; сбыт» does not translate 市 «город; рынок»; 市販 (JMdict 1308660) combines them. |
| 貿/換 | guarded | No scan row; conservative guard, UNVERIFIED. |
| 踊/舞 | guarded | Shared Japanese sense: JMdict 1538440, 1499100 and 1499220. |
| 録/籍 | guarded | No scan row; conservative guard, UNVERIFIED. |
| 陸/六 | guarded | Scan row S+A; 陸 is the formal six. |
| 革/改 | guarded | No scan row; 革 «реформа» against 改 «пересматривать; преобразовывать»; conservative guard, UNVERIFIED. |

The neighbours 曇/雲, 雇/仕, 雇/使, 州/県 and 晴/曇 stay unguarded: their titles share no segment, and the Russian
labels separate weather from the cloud, hiring from serving and using, a state from a prefecture, and clear from
cloudy weather. 揚 is not a scan row; 焼 l48 guards it as UNVERIFIED because Russian «жарить» also covers 揚げる.

### Word pairs

| Class | Guarded (target + Russian-only) | Unguarded |
|---|---:|---:|
| S | 5 (5 + 0) | 0 |
| S+A | 2 (2 + 0) | 0 |
| A | 1 (1 + 0) | 1 |
| B | 10 (9 + 1) | 30 |
| R | 5 (5 + 0) | 31 |
| O | 16 (16 + 0) | 117, not adjudicated |

- **Guarded by the target:** S 中間/中, 中間/中央, 中間/半ば, 容積/定員, 容積/量; S+A 下書き/原稿, 大して/あまり; A 実物/物;
  B 中間/中心, 中間/中旬, 中間/最中, 中間/真ん中, 大して/あんまり, 大して/それほど, 大して/そんなに, 大通り/通り, 実る/生る;
  R 外部/外, 夫妻/夫婦, 実習/練習, 家主/大家, 容積/分量.
- **Guarded Russian-only:** B 大して/なにも, in the front matter of 大して (l9), UNVERIFIED (JMdict 1188490 sense 3).

| New card | Class | Unguarded rows | Disposition |
|---|---|---|---|
| 大して | A | とても | とても «очень» is a positive intensifier; 大して is titled «(с отрицанием)». |
| 中間 | B | 17: なかなか 中世 中古 中学校 中年 中指 中身 仲 半分 夜 夜中 奥 正午 深夜 田中 端 竹 | Component glosses, quotes and contrasts; なかなか's is a folk reading. None teaches 中間's sense. |
| 大して | B | 6: こんなに ちっとも よく 全然 別々 決して | Quotes or contrasts of a negative degree, not those cards' senses. |
| 大して | R | 5: うんと どうも 実に 極 非常に | «очень» quotes the contrast with 大層; 大して does not mean «очень». |
| 大通り | B | 町 | A spelling note, not 町's sense. |
| 大通り | R | 2: 大きい 大きな | Component gloss of 大. |
| 実る | B | 満ちる | 満ちる l33 limits the shared word to its own context. |
| 容積 | B | 5: 全体 増える 増やす 要領 質 | Mentions of volume in other cards' text, not their senses. |
| 容積 | R | 3: 多少 数 能力 | «количество» belongs to the guarded 量 and 分量; 能力 is contrasted at l31. |
| 夕立 | R | 2: 夕べ 晩 | Component gloss of 夕. |
| 外部 | R | 2: 課 部分 | Component gloss of 部. |
| 夜行 | R | 2: 夜 晩 | Component gloss of 夜. |
| 大学院 | R | 2: 勉強 学習 | «учёба» describes the programme, not the card's sense. |
| 夫妻 | R | 3: 夫 女房 妻 | Component glosses of 夫 and 妻. |
| 姪 | R | 3: お嬢さん 娘 従姉妹 | Contrasts at l32: 姪 is not «дочь» or «двоюродная сестра». |
| 実物 | R | 写真 | Contrast: the thing itself, not a photograph. |
| 実習 | R | 自習 | A reading contrast. |
| 家主 | R | 5: ホーム 住民 夫 宅 家 | Component glosses and contrasts; 大家 is target-guarded. |

### Russian-only exclusions

31 values on 20 cards, counted from the card bytes value by value. Every value has a line in its card.

| Card | Values | Line | Basis |
|---|---|---:|---|
| 軽 | 易, 楽 | 48 | 易: scan row. 楽: UNVERIFIED. |
| 焼 | 燃, 揚 | 48 | UNVERIFIED. |
| 磨 | 研 | 47 | Scan row. |
| 祈 | 願 | 44 | Shared Japanese sense. |
| 肌 | 皮 | 44 | Scan row. |
| 販 | 売 | 40 | Shared Japanese sense. |
| 貿 | 商, 換 | 40 | 商: scan row. 換: UNVERIFIED. |
| 踊 | 舞 | 44 | Shared Japanese sense. |
| 録 | 記, 誌, 籍 | 47 | 記 and 誌: scan rows. 籍: UNVERIFIED. |
| 革 | 皮, 肌, 改 | 46 | UNVERIFIED. |
| 旧 | 古, 元 | 43 | Scan rows; JMdict 1265070 and 2219590. |
| 氷 | 凍 | 46 | Scan row. |
| 県 | 府 | 44 | Scan row. |
| 緑 | 青 | 46 | Scan row. |
| 胸 | 乳, 感, 情, 心 | 49, 50, 51 | 乳: scan row. 感, 情, 心: UNVERIFIED; 胸 says «сердце» at l21 and l46. |
| 誌 | 記 | 41 | Scan row. |
| 陸 | 六 | 45 | Scan row. |
| 巨 | 大 | 40 | UNVERIFIED. |
| 枝 | 支 | 41 | UNVERIFIED. |
| words/大して | なにも | 9 | UNVERIFIED (JMdict 1188490 sense 3). |

By basis: 14 scan collisions, 3 shared Japanese senses and 14 conservative UNVERIFIED guards. 心 on 胸 was added in
`39fde235` after a manual read caught a sense the scan missed. なにも on 大して was added in `f64aaa66`.

## Explanations

The adapted explanations were checked by the author for voice, transitivity, subject and object and reversed
comparisons, and against the ticket's clusters:

- meaning neighbours 焼/燃, 旧/古/昔/元, 氷/凍/水, 販/売/市, 録/記/誌/籍, 曇/雲 and 巨/大;
- shape neighbours 版/片/板/販/坂, 軽/経/径, 緑/録, 雇/戸/肩, 巨/臣, 沈/池/机, 滴/適/商 and 郊/効/校;
- two-sense kanji 陸, 革, 胸, 版, 甘, 荒 and 跡;
- the word senses and false friends the ticket names.

No comparison rests only on a shared English gloss. These six lines make a claim that the target line does not make.
They are flagged for the independent reviewer:

| Card | Line | Russian claim |
|---|---:|---|
| 大工 | 25 | The modern word means neither «большой завод» nor «большой рабочий». |
| 大学院 | 16, 29 | No single Russian word fits: 大学院 covers both магистратура and аспирантура; 大学院生 is «магистрант или аспирант». |
| 孝行 | 15 | The traditional rendering «сыновняя почтительность» applies to children of any gender. |
| 実習 | 31 | Russian «практика» is broader than 実習 (work experience, training as with 練習); the title means educational practice. |
| 大して | 21 | Russian «не» corresponds to the predicate's negative ending, not to 大して itself. |
| 姪 | 32 | 姪 means neither «дочь» nor «двоюродная сестра». |

The author also read these lines for the ticket's risk clusters:

- **Kanji, contrasts:**
  - 臣 l41: the English pun on *subject* is not carried.
  - 軽 l48: Russian «лёгкий» also means «нетрудный».
  - 胸 l21: bodily and emotional senses of むね.
  - 陸 l44: the formal numeral against 六.
  - 焼 l44: transitive 焼く, intransitive 焼ける.
  - 甘 l42: 甘える with に, 甘やかす with を.
  - 泥 l50: Russian «грязь» is broader than 泥.
- **Kanji, readings and glosses:** 氷 l44 (the rare spelling 氷る); 販 l34 (市販); 緑 l44 (the reading りょくしょう).
- **Words:** 下書き l29, 夕立 l31, 外部 l33, 大通り l33, 実物 l37 and 容積 l31.

## Absence prose

The reading in [#7 comment 7461897763](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7461897763)
applies to every new or changed learner line. The scan reads Git objects in seven learner directories and matches 13
phrases as lower-cased substrings.

- **Base `fb4d5721`:** 5,982 files; 405 lines in 351 files (articles 1, counters 1, grammar 4, kanji 69, words 330).
- **Learner revision `39fde235`:** 6,042 files; 404 lines in 350 files.
- **Removed:** kanji/催 l45 only, by its pre-ruling. **Added:** none of the 13 phrases; no cohort lesson has a hit.
- The five false positives the ticket lists keep their text. words/氷 l24, 泥 l24, 跡 l31 and 革 l24 gain only a
  wrapper, and stripping it gives the base line; 外出 l15 is byte-identical.
- **Revised candidate `a6ed69b6`:** 6,042 files; 404 lines in 350 files, the same lines as at `39fde235`.

The phrase scan cannot see substitution prose that has no absence word. Review 001 found such a line, kanji/磨 l46
(F1), and it was rewritten as a neutral shape comparison. A separate scan of the same directories for «заменён»,
«заменен», «вместо него», «вместо нее» and «вместо неё» finds 12 lines at `fb4d5721` and at `eb2f14a9`, and 11 at
`a6ed69b6`: from the base to `eb2f14a9`, 催 l45 went out and 磨 l46 came in; from `eb2f14a9` to `a6ed69b6`,
磨 l46 went out. Thus the net base-to-corrected-candidate change removes 催 and adds nothing. Both scans cover only these
phrase lists; the cohort lessons were also read whole by the reviewer.

## Accepted qualified accounting

[Recheck 002](w26-independent-recheck-002.md) confirms the corrected learner bytes at `a6ed69b6` and the records at
`fc7112a0`. The [precision adjudication](w26-review-resolution-002.md) retains the remaining optional notes.
The acceptance update grows the tracking ledger from 6,962 to 7,062 records: 100 new (60 lessons
and 40 stroke files) and 91 updated (66 wrap and 25 restore cards; 57 were pinned to `6af98cb7` and 34 to
`d63eadfa`). Every new and updated record carries `sourceCommit` `d63eadfa`, `reviewStatus` `accepted`, `coverage`
`complete`, this file as evidence and a W26 adaptation note. The [reviewed-source receipt](w26-reviewed-source.json)
binds all 191 records and the 32 records whose omission lists change. Against the target, reviewed-current goes
from 6,094 to 6,194 and pending from 4,087 to 3,987; source-changed remains 868 and draft-reviewed-runtime-blocked
remains 2. This is qualified source-progress acceptance, not release or activation approval.

- **Omitted optional links:** 658 values on 420 records become 631 on 407. 33 values leave 27 records: 29 closures to
  cohort lessons and 4 stale omissions. 6 values join 5 records: the 5 deferred links on 4 cohort lessons and 清書's
  link to 清.
- **Omitted exclusions:** 65 values on 24 records become 60 on 23. 卑 軽, 唇 郊, 噴 爆 and 稿 誌, 版 leave; 稿's field
  is removed.
- **Omitted quiz readings:** unchanged, 2 values on 2 records.

| Record | Field | Before | After |
|---|---|---|---|
| kanji/催.md | omittedOptionalLinks | 雇 | none |
| kanji/卑.md | omittedOptionalLinks | 凡 劣 汚 粗 謙 軽 | 凡 劣 汚 粗 謙 |
| kanji/卑.md | omittedQuizExclusions | 劣 汚 謙 凡 粗 軽 | 劣 汚 謙 凡 粗 |
| kanji/唇.md | omittedOptionalLinks | 刃 畔 辰 郊 | 刃 畔 辰 |
| kanji/唇.md | omittedQuizExclusions | 畔 刃 郊 | 畔 刃 |
| kanji/噴.md | omittedOptionalLinks | 吐 爆 | 吐 |
| kanji/噴.md | omittedQuizExclusions | 吐 爆 | 吐 |
| kanji/径.md | omittedOptionalLinks | 怪 軽 | 怪 |
| kanji/旬.md | omittedOptionalLinks | 句 季 旧 純 | 句 季 純 |
| kanji/永.md | omittedOptionalLinks | 氷 | none |
| kanji/激.md | omittedOptionalLinks | 摩 撃 滴 漱 | 摩 撃 漱 |
| kanji/片.md | omittedOptionalLinks | 版 | none |
| kanji/版.md | omittedOptionalLinks | new record | 板 |
| kanji/磨.md | omittedOptionalLinks | new record | 庫 歴 |
| kanji/祝.md | omittedOptionalLinks | 祈 | none |
| kanji/稿.md | omittedOptionalLinks | 版 誌 | none |
| kanji/稿.md | omittedQuizExclusions | 誌 版 | none |
| kanji/結.md | omittedOptionalLinks | `../words/結晶.md` 緑 | `../words/結晶.md` |
| kanji/肌.md | omittedOptionalLinks | new record | 机 |
| kanji/胸.md | omittedOptionalLinks | new record | `../words/胸襟.md` |
| kanji/貝.md | omittedOptionalLinks | 販 貿 | none |
| kanji/骨.md | omittedOptionalLinks | `../words/拳骨.md` 肩 | `../words/拳骨.md` |
| kanji/鷹.md | omittedOptionalLinks | 雲 | none |
| words/曇り.md | omittedOptionalLinks | `../kanji/曇.md` 雲 霧 | none |
| words/曇る.md | omittedOptionalLinks | `../kanji/曇.md` | none |
| words/毛皮.md | omittedOptionalLinks | `../kanji/毛.md` `../kanji/革.md` | `../kanji/毛.md` |
| words/泥棒.md | omittedOptionalLinks | `../kanji/泥.md` | none |
| words/清書.md | omittedOptionalLinks | none | `../kanji/清.md` |
| words/溶岩.md | omittedOptionalLinks | `../kanji/岩.md` | none |
| words/甘い.md | omittedOptionalLinks | `../kanji/甘.md` 酸っぱい | none |
| words/県庁.md | omittedOptionalLinks | `../kanji/県.md` | none |
| words/磨く.md | omittedOptionalLinks | `../kanji/磨.md` | none |
| words/総理大臣.md | omittedOptionalLinks | `../kanji/臣.md` | none |
| words/蕎麦.md | omittedOptionalLinks | `../kanji/麦.md` | none |
| words/軽い.md | omittedOptionalLinks | `../kanji/軽.md` | none |
| words/門.md | omittedOptionalLinks | `../kanji/門.md` 正門 | none |

The runtime `contentVersion` goes from `0d85472827549502` to `82039e0dbcb269b1`. The budget check at `39fde235`
reports 7,071 files, 7,080 entries, 21,822,224 retained and 21,840,388 inflated bytes, a 10,527,701-byte local
archive and no listening media. At `a6ed69b6` the `contentVersion` is `c06c51bf33187796`, and the budget check reports
7,071 files, 7,080 entries, 21,822,384 retained and 21,840,548 inflated bytes, a 10,527,734-byte local archive and no
listening media.

## Byte proof

The [register](w26-status-edits.json) holds the 11 pre-ruled edits. The checker pins its hash, so the audited
revision cannot extend its own exceptions.

[`w26-closure-check.py`](w26-closure-check.py) (322 lines, SHA-256
`cdfc702c2d256e844d17fc6d819286a212f80561ce129ca9092f30e5ab04bcbe`) reads every input from immutable Git objects.

- **New lessons.** Each stroke file equals its target blob byte for byte. Metadata equals the target apart from the
  free fields. Exclusions equal the target's values that have a lesson, plus the declared Russian-only values.
  Distractors equal the target with the declared replacements. All Japanese text, fragments and link destinations
  follow the target, apart from the declared extra links and the 麦 notation.
- **Existing cards.** The restored lists follow the target apart from the kept adaptations. Each registered edit is
  whole-line, unique and at its recorded line. Each restored list line is unique. Per-card link counts to each cohort
  lesson equal the target's. Removing the wrappers and applying the register gives the base bytes, and each wrapper's
  label equals the target's.
- **Everything else.** No link is broken, and no other runtime file changes.

```text
python -X utf8 -B docs/translation-batches/w26-closure-check.py --revision <revision> [--ledger] [--output <file>]
python -X utf8 -B -m unittest tools.test_w26_closure
```

Default mode verifies the candidate bytes, **not** the ledger. `--ledger` also compares every record's omission
fields, hashes, status and evidence with the ledger. On `39fde235` the default mode reports
`errors: []` for 191 records, as the [candidate inventory](w26-closure-candidate-001.json) shows; on `a6ed69b6` it
also reports `errors: []` for 191 records ([inventory 002](w26-closure-candidate-002.json)). Counts and byte equality
do not establish that a gloss is correct.

The author's separate mechanical script, which is not committed, compared `fb4d5721` with `39fde235` and found no
problem. The diff has 103 added files (the 100 cohort files, the checker, the register and the tests) and 91 modified
learner files, plus `manifest.json`. On all 91 modified cards, the script confirmed three things independently:

- the per-card link counts to cohort cards equal the target's;
- stripping the added wrappers reproduces the base bytes of the 66 closure-only cards;
- on the other 25 cards, every other changed base line is a `distractors:` or `quiz_exclusions:` line or a registered
  line.

Rerun from `fb4d5721` to `a6ed69b6`, the script again found no problem: 91 modified learner files (66 wrapper-only
and 25 restore cards) and 80 cohort wrappers.

Only the checker compares the list contents with the target and each pre-ruled line with its recorded text.
`tools/validate.py` reports 0 errors; the full test suite runs 408 tests, all passing.

[`tools/test_w26_closure.py`](../../tools/test_w26_closure.py) (27 methods, SHA-256
`df82abab8b60ba0216a93757adc288ab909d4f2f1537be21e84d9fe9021c5a85`) was mutation-checked. Campaign 003 ran at
2026-12-09T13:14:37+00:00 on `39fde235`: 148 mutants (43 expect-true, 12 drop-append and 93 semantic). None survived.
13 raised test errors, and 11 of them were killed only by those errors. 26 of the 27 methods kill at least one
mutant. The footer test kills none, because no mutant touches `raise SystemExit(main())` on line 322; supplementary
mutants S1 and S2 change that line, and both are killed. The [mutation sites](w26-mutation-sites-001.json) list each
mutant, its site and the tests that kill it. Campaigns 001 (`75d996ec`) and 002 (`f64aaa66`) gave identical results
on earlier checker bytes and are superseded. The campaigns are not exhaustive. The CLI tests call `main` with an
injected loader and with patched Git object reads; only the invocation above exercises real Git.

## Acceptance verification, 2026-12-09

The acceptance commit is `4a6834aa5fd5756e30285487e73eb4842d46900d`. It changes developer records only;
all learner files and the manifest equal the independently rechecked `a6ed69b6` bytes. The
[final closure receipt](w26-closure-final.json) reports 0 errors for 191 records with `verifiedLedger: true`,
and its second generation is byte-identical. As a negative control, the same learner bytes with the old ledger
at `fc7112a0` produce 557 errors and exit 1.

The [author validation](w26-author-validation-001.json) records the fresh full suite (408 tests), validator,
post-manifest budget, deterministic manifest and progress generations, accepted-tree historical replays and
informational live-checker differences. The acceptance audit confirms all RU and source hashes, all 32 omission-list
changes, the absence of unrelated ledger edits, and the existence of the referenced evidence files. It does not
convert conservative guards into proved necessities or extend the independent review's scope.

The same reviewer completed [acceptance recheck 003](w26-independent-recheck-003.md) on `6e04153f`.
It found no defect in the acceptance accounting and reproduced the full suite, deterministic generation,
closure and negative control. Its detailed limits remain in the report. The later transcript-and-reference-only
commit is not independently rereviewed; learner, manifest, tracking, progress and source-receipt bytes are unchanged.

The source receipt's `baseReviewedRawSha256` preserves the old ledger field: null for the 100 new records,
and a CRLF working-copy hash rather than a base-blob hash for 曇る, 磨く, 緑, 足跡, 軽い and 雑誌.
Current RU/source bindings use Git blobs. The intermediate `4a6834aa` evidence points forward to the final closure
receipt; every such path resolves in `6e04153f` and the final tree.

## Deviations and English observations

- **Absence count.** The base scan finds 405 lines; the ticket said 400.
- **Title-rule timing.** The rule was declared after the titles were written and before the scan ran.
- **Russian-only count.** The なにも and 心 guards raised it from 29 to 31 values.
- **Register.** It adds a delete-line operation that earlier registers did not have. 唇's edit records target line
  82: the target blob is CRLF, and 唇, 結 and 鷹 are the only CRLF target blobs among the 191 files. The Russian files
  are LF, and the checker compares them with the base bytes.
- **麦 notation.** Four target tokens written as glued kanji and kana use the Russian inline-reading form, such as
  `麦（むぎ）`; the checker declares them.
- **Example layouts.** The examples of 夜行, 定休日, 実物, 客席 and 家主 were fixed before the first commit.
- **Base gaps.** Three stale omissions, the unrecorded 清書 omission and the 51 cards with unrecorded plain links are
  described above.
- **Distractor bodies.** For 革 and 沈 the target body does not mention the dropped distractor; 噴 l49 quotes 爆 in
  the target's order.
- **臣 pun.** The English pun on *subject* is not carried.
- **History.** Commit 2 was amended from `1b4edeba` before any push. Campaigns 001 and 002 are superseded.
- **Intake order.** The intake lists the cohort in code-point order, not rank order.
- **Reviewer kickoff.** The nested reviewer session was created at 2026-12-09T16:47:15Z with the placeholder text
  "PLACEHOLDER" as its kickoff prompt, by the author's mistake. About a minute later an interrupt delivered the real
  kickoff, and PR comment 7558822216 disclosed it. The [review record](w26-independent-review-001.md) gives both
  hashes.
- **Absence prose outside the wave, for the coordinator only.** Four unchanged cards outside W26 carry set-absence
  prose at `fb4d5721` and at `a6ed69b6`: kanji/仮 l57 (板), 授 l51 (樹, «вместо него … [接]»), 施 l48 (旋, 旗) and 献
  l60 (独). W26 leaves them unchanged, because they are neither new nor changed lines.
- **English observation, for the coordinator only.** The target leaves 大して/なにも unguarded although JMdict 1188490
  sense 3 gives 大して a negative-polarity sense that overlaps なにも (words/大して.md and words/なにも.md at `d63eadf`).

No ordinary Russian entry, release, media, device or checkpoint authority is claimed.
