# W16: 37 kanji lessons, 23 whole word reconciliations and restored quiz fields

[Wave #173](https://github.com/stop-cran/learning-japanese-ru/issues/173) · [program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

**Author candidate, not source acceptance.** English `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`;
Russian base `e050b0a70668a03d048521506613af7f7b25ed3f`; first learner revision
`1836d7fdd9d4fa3750da5c87a259652d8ff80346`. All 37 planned kanji were retained. As in W14, the
[candidate inventory](w16-closure-candidate-001.json) is the per-file intake: it identifies the 217 learner files
(215 changed and the 2 unchanged deferred cards) by path, decision and raw SHA-256, and lists for each the added links, deferred navigation destinations,
exclusions and readings, replaced distractors, extra links, Russian-only exclusions and restored fields.
The revised learner revision `c8b70c9c652fee94435c04fa213608f2770ae50b` answers the
[initial review](w16-kanji-independent-review-001.md) as its [resolution](w16-kanji-review-resolution-001.md) records;
[candidate output 002](w16-closure-candidate-002.json) is the inventory for those bytes, and this record describes them.
The English material was read from Git objects, not from a working English directory.

| Decision | Files | What changed |
|---|---:|---|
| Author the whole kanji lesson | 37 | Russian prose, tables and labels; Japanese metadata retained apart from the documented quiz adaptations. |
| Keep stroke bytes | 37 | Raw equality with the corresponding target blob, including line endings. Existing KanjiVG attribution applies. |
| Reconcile the whole existing word | 23 | Source-changed cards that link a cohort kanji. 23 cohort links added; no prose change in the source delta. One Russian clarity edit on 結ぶ after review (below). |
| Restore links only | 96 | 88 words plus kanji 幹, 祭, 筆, 筋, 算, 管, 糸 and 脈: 97 added wrappers to 34 destinations; removing them reproduces the base bytes. |
| Restore quiz fields | 22 | 13 exclusion pairs on 10 lessons and 13 distractor positions on 12 lessons. 20 of them also gained 26 wrappers to 21 destinations; 混 and 溶 gained none. Nine comparison lines follow the coordinator's rulings (below). |
| Defer | 2 | kanji/疲 and words/作る: bytes and ledger records stay at the base. |

Together the wrap and restore cards make **118 reviewed-current cards with 123 inbound wrappers** to 36
destinations. The ticket counted 116 cards (88 words, 28 kanji) and 123 occurrences; the two extra cards are 混 and
溶, which restore only a distractor.

The 23 whole words are 中身, 保存, 保証, 出身, 基準, 検査, 標準, 派手, 独身, 立派, 結ぶ, 結婚, 結局, 結果, 結構, 結論,
自身, 誰, 誰か, 身, 身体, 身分 and 身長. Between their recorded `sourceCommit` `6af98cb7` and the target, each changed
only by one line that adds kanji links; none added prose. The [status register](w16-status-edits.json) has one
entry for them, added after review: in 結ぶ «Действие выбирает дополнение» read easily as the reverse of the
target's "The object selects the action", so lines 38–39 now say «Какое действие имеется в виду, зависит от
дополнения» (W16 review 001, F3). The Russian cards gained 23 links to cohort lessons (保, 査, 派, 準, 結, 誰 and 身). 基準 (準), 検査 (査)
and 標準 (準) already linked these at `6af98cb7`; the Russian cards had dropped those links without a ledger entry,
and now carry them. The target's new links to absent kanji are deferred: 保証→証, 基準→基, 検査→検, 標準→標 and
独身→独. The checker finds all 46 source example/reading pairs. All 51 target `quiz_exclusions` entries on these
cards name a word present at the base. The earlier Russian-only exclusions on 11 of them are unchanged: 中身
(内容, 要旨), 出身 (生まれ), 検査 (調査, テスト), 立派 (いい, 良い, きれい, 結構, 重い), 結局 (末), 結構 (いい, 良い,
大丈夫, 組織, 楽しい), 結論 (判断), 誰 (どなた, どちら, どっち), 身 (肉, 中心), 身体 (生物) and 身長 (成長, 増加).
Among the teaching points retained are 誰か, where か makes the reference indefinite rather than asking a question,
with the two か of 誰かいますか told apart; 独身, where 一人暮らし concerns living arrangements and the Russian
«холост / не замужем» depends on gender; the native reading むすぶ and 契約を結ぶ in 結ぶ; and 身長 as human height,
with 高さ for buildings. A matching example or hash does not establish semantic equivalence.

## Quiz and navigation decisions

The restored exclusions follow the target's order and keep every Russian-only exclusion already on those cards.
The ticket said nine lessons; its own list names ten:

| Lesson | Restored | Still deferred |
|---|---|---|
| 張 | 述 | — |
| 循 | 準 | 応 |
| 徳 | 豊 | 義, 功, 援 |
| 括 | 結 | — |
| 激 | 暴, 鋭 | 摩 |
| 系 | 派 | 隊 |
| 索 | 査 | 偵 |
| 統 | 結 | — |
| 維 | 結, 保 | — |
| 製 | 造, 築 | 創 |

Each restored distractor takes the target kanji at its position; a position whose target kanji is still absent
keeps the base value:

| Lesson | Base → current | Target, where different |
|---|---|---|
| 序 | 広 庭 店 → 広 庁 店 | 広 庁 預 |
| 挙 | 巻 探 手 → 巻 探 掃 | |
| 掲 | 景 押 担 → 景 損 掘 | |
| 揚 | 場 易 陽 → 場 湯 陽 | |
| 握 | 屋 打 掲 → 屋 掘 掲 | |
| 混 | 温 昇 済 → 根 昇 済 | 根 昇 泊 |
| 溶 | 欲 容 塔 → 浴 容 塔 | |
| 稚 | 木 私 秋 → 木 私 税 | |
| 童 | 重 意 音 → 重 章 音 | |
| 贈 | 増 則 敗 → 増 憎 敗 | 増 憎 層 (層 absent) |
| 農 | 曲 良 朝 → 曲 良 豊 | 濃 曲 豊 (濃 absent) |
| 鷹 | 鳴 黒 広 → 鳴 島 広 | 鳴 島 雲 (雲 absent) |

Restoring a distractor made a Russian-only comparison sentence false on five lessons. Under the coordinator's
pre-ruling in the ticket, which extends the #7 rulings
[7449564507](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7449564507) and
[7461897763](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7461897763), each of these lines
now carries the Russian adaptation of the target's comparison bullet: the absence and replacement wording is removed
and what stays true is kept. The register records the exact text and its SHA-256 is pinned in the checker:

- 挙 line 60. Before: «и 掃 — «мести; смахивать» — содержат 手 слева в форме 扌. Это разные кандзи. 掃 пока
  отсутствует в этом наборе; отвлекающие варианты — 巻, 探 и 手.» After: «и [掃](掃.md), «мести; смахивать»,
  содержат 手 слева в форме 扌. Это разные кандзи.»
- 揚 line 50. Removed: «湯 пока отсутствует в этом наборе; вместо него отвлекающим вариантом выбран [易](易.md),
  «лёгкий», в котором тоже есть 日 над 勿.» 湯 — «горячая вода» — becomes the link [湯](湯.md), «горячая вода».
- 稚 line 54. [秋](秋.md), «осень», becomes [税](税.md), «налог; пошлина»; the readings シュウ и あき become ゼイ and
  the meaning «осень» becomes «налог». Removed: «В источнике третьим отвлекающим вариантом был 税 — «налог; сбор»,
  тоже с 禾 слева; карточки 税 в этом наборе пока нет, поэтому вместо него выбран 秋.»
- 童 line 43 (target line 42). 章 becomes [章](章.md). Removed: «Карточки 章 в этом наборе пока нет; вместо него
  отвлекающим вариантом выбран [意](意.md), «смысл; намерение», у которого тоже 立 над 日, а внизу 心.»
- 贈 line 42. 憎 becomes [憎](憎.md). «憎 пока отсутствует в этом наборе; вместо него и вместо 層 — «слой» —
  отвлекающими вариантами выбраны [則](則.md), «правило; следовать образцу», и [敗](敗.md) … у которых» becomes
  «層 — «слой» — пока отсутствует в этом наборе; вместо него отвлекающим вариантом выбран [敗](敗.md) … у которого»,
  because 層 is still absent and 則 is no longer an option.

The links dropped from these lines (易, 秋, 意 and 則) point to existing lessons, so no link breaks. On 序, 掲, 握,
農 and 鷹 the comparison prose stays true and gains wrappers only.

Independent review 001 first reported (F1) that restoring an exclusion had made four further Russian-only sentences
false, because each listed exactly the base exclusions. Its replacement report withdrew F1: none of the four says
"only" or denies the other exclusions, so each stayed true. Before the withdrawal, the coordinator had approved the
four edits as proposed and pre-ruled a class for this wave
([7474455727](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7474455727)): a sentence, cell
or bullet that W16's restoration makes false gets the minimal edit that makes it true for the card's quiz data and
faithful to the target, with nothing else on the line changed. The four lines are not in that class. They are kept as
a separately approved synchronization with the target card, which names every current exclusion; on 索 the sentence
names only 査 and 究, and the card links the others elsewhere. Each line now follows the target sentence:

- 張 line 61 (target line 61). «伸, 引, 延 и 広 исключены…» becomes «Все пять исключены…»; the exclusions are now
  伸, 引, 延, 広 and 述.
- 括 line 49 (target line 45). «束, 包 и 囲 исключены…» becomes «結, 束, 包 и 囲 исключены…».
- 製 line 51 (target line 50). «作, 産, 建, 構 и 工 исключены…» becomes «作, 造, 産, 築, 建, 構 и 工 исключены…».
  創 stays plain text and unexcluded: its lesson is absent and 製→創 stays deferred.
- 索 line 47 (target line 47). «[究](究.md) … исключён осторожно…; такое же пересечение есть у [査](査.md)» becomes
  «[査](査.md) («проверять; расследовать») и [究](究.md) («основательно исследовать») исключены осторожно — из-за
  пересечения с выяснением фактов.» The following 糸 sentence is unchanged.

Class scan. The body lines of all 22 restore cards (序 張 循 徳 括 挙 掲 揚 握 混 溶 激 稚 童 系 索 統 維 製 贈 農 鷹) at
c8b70c9c were searched case-insensitively for «исключ», «отвлека», «отсутств», «вместо», «пока нет» and «нет в этом»:
24 lines (28 at base e050b0a7). The earlier count of 44 lines could not be reproduced and is withdrawn. All 27 body
lines that name the card's own restored kanji were read against the head's quiz fields. Apart from the five pre-ruled
distractor lines above, no line was made false by a restoration; the four exclusion lines changed only under the
separate approval. 挙 lines 62 and 64, 揚 lines 51–53, 稚 lines 52–53, 童 line 44 and 索 lines 45, 46 and 49 stay true;
贈 line 42 was already ruled (層 is still absent).

A second search covered every `kanji/` and `words/` Markdown file at c8b70c9c (5,647 files): a line containing any of
the 37 cohort characters and, case-insensitively, «отсутств», «пока нет» or «нет в этом». It finds 8 lines: 献 49,
筋 50, 納 40, 贈 42 and the words 不幸 19, 休日 32, 祝日 31 and 結論 21. None claims a cohort kanji is absent: 筋 50 and
贈 42 name the absent 筒 and 層, 納 40 says the word 納税 has no card, 献 49 has 身 inside 献身的, and the other four use
«отсутствие», «отсутствовать» or «пока нет» in their ordinary sense. Adding «вместо» gives five more lines (十 50, 疲 47,
基準 23, 竹 23, 自身 33), none an absence claim; 十 50 names 干 as plain text, as target line 45 does. The earlier
version of this record named only three of the hits and did not record its filter.

A new lesson keeps every available target distractor in position. 13 positions on 13 lessons use alternatives, each
explained by shape in the lesson and linked from it (the checker lists these as the only extra links):

| Lesson | Target → Russian | Shared shape | Lesson | Target → Russian | Shared shape |
|---|---|---|---|---|---|
| 結 | 緑 → 給 | 糸 on the left | 島 | 岩 → 岸 | 山 (above, not below) |
| 暴 | 曇 → 景 | 日 on top | 祝 | 況 → 神 | 礻 on the left |
| 派 | 泊 → 脈 | similar right part | 領 | 額 → 題 | 頁 on the right |
| 準 | 清 → 漢 | 氵 | 憎 | 層 → 贈 | 曽 on the right |
| 築 | 筒 → 箱 | ⺮ on top | 浴 | 池 → 活 | 氵 on the left |
| 税 | 況 → 鋭 | similar right part | 湯 | 泥 → 港 | 氵 on the left |
| 皮 | 波 → 破 | 皮 on the right | | | |

This does not assert equal difficulty. 岸's title is «берег; речной берег». The source spelling 領えり is written
領（えり） under the inline-reading notation. Two titles were chosen to avoid a shared segment: 述 «излагать;
высказывать» and 移 «перемещаться; перемещать» (not «переносить», which 運 uses).

### Russian-title overlap scan

The scan rule was declared before any W16 title was written and before the scan ran. The pool is every Russian
kanji title in the W16 tree (848 existing and 37 new); kanji meaning quizzes draw only on kanji titles. A title is
split into segments at «;» outside parentheses; each segment is lower-cased and split into Cyrillic and Latin words,
with ё folded to е and no stop list. Each new title is compared with every other title. Three classes are
adjudicated: **S**, the titles share an exact segment (the W14 rule); **E**, the whole-title word sets are equal; and
**A**, one set is a proper subset of the other (both W15). A flagged pair passes only if `quiz_exclusions` guards
it on at least one side; a flagged pair that is a curated distractor is a conflict. Pairs that only share a word
(class O) and segments quoted in a body line (class B) are not adjudicated. The scan is a search aid, not proof
that no other confusable pair exists.

After review 001 (O3) the 章 title changed from «глава (текста); знак отличия» to «глава (текста); значок», as in
words/章 and the target "badge": «знак отличия» leaned toward 賞, an award. The rerun on that tree gave the same result.
It flagged 12 pairs and found no unguarded pair and no conflict. 造~製 (S, «изготовлять») is guarded by the restored
target exclusion 製→造. The other 11 are guarded by Russian-only exclusions:

| Pair | Class | Shared |
|---|---|---|
| 干~乾 | S | «сушить» |
| 換~代 | S | «заменять» |
| 派~党 | S | «фракция» |
| 派~校 | A | «школа» |
| 湯~水 | A | «вода»; the target lesson compares 水 |
| 結~接 | S | «соединять» |
| 結~組 | S | «соединять» |
| 詞~語 | S | «слово» |
| 身~体 | S | «тело» |
| 身~自 | S | «сам» |
| 造~建 | S, A | «строить» |

33 further Russian-only exclusions guard doubtful pairs noticed while authoring. Each rests on the two Russian titles
or a shared compound, not on an English gloss (titles as in the tree):

| Lesson (title) | Guards (titles) |
|---|---|
| 造 «изготовлять; строить» | 作 «делать; создавать» |
| 豊 «обильный; богатый» | 富 «богатство; изобилие» |
| 述 «излагать; высказывать» | 言 «говорить; слова»; 話 «говорить; разговаривать» |
| 査 «проверять; расследовать» | 調 «исследовать; настраивать»; 験 «испытание; проверка» |
| 保 «оберегать; сохранять» | 守 «охранять; соблюдать»; 防 «защищать; предотвращать» |
| 派 «фракция; школа (направление)» | 流 «течение; течь», a school of thought as a current |
| 準 «норма; соответствовать» | 規 «стандарт; правило»; 則 «правило; следовать образцу» |
| 築 «возводить; выстраивать» | 建 «строить»; 造; 工 «ремесло; строительство»; 構 «построение; стойка» |
| 根 «корень; основа» | 元 «начало; прежний»; 本 «книга; исток»; 幹 «ствол дерева; основная часть» |
| 詞 | 言; 辞 «слова; уход с должности» |
| 祝 «праздновать; поздравлять» | 祭 «праздник; обряд; поклонение» |
| 細 «тонкий; мелкий; подробный» | 小 «маленький» |
| 庁 «государственное ведомство» | 局 «управление; отделение»; words/庁 adds «управление» |
| 掃 «подметать; сметать» | 除 «убирать; исключать»; 掃除 is cleaning. 払 «платить; отряхивать» (review 001, O1): JMdict lists the spelling 掃う under 払う with the sense "to brush off; to wipe away; to clear away", so «сметать» can fit 払 |
| 毒 «яд; отрава» | 害 «вред» (review 001, O2): JMdict 毒 sense 2 is "harm; evil influence"; the lesson already contrasts 害 |
| 掘 «копать; рыть» | 採 «срывать; добывать; применять»; 採掘 is mining |
| 損 «убыток; ущерб» | 害 «вред»; 失 «терять; потеря». The opposite 得 is not guarded |
| 浴 «купаться; подвергаться воздействию» | 受 «получать; подвергаться»; 泳 «плавать» (cf. 海水浴) |
| 移 «перемещаться; перемещать» | 動 «двигаться; движение» (cf. 移動); 運 «переносить; удача» |

Together these make 44 Russian-only exclusions on 24 lessons, appended after the available target exclusions. Every
touched ledger record gains a W16 adaptation note; restore records name the restored values. A
symmetric check across the whole tree finds no pair that is both an exclusion and a distractor. The test is
**pairwise** ([format reference](../content-format-reference.md)); it neither generates transitive exclusions nor
clears every semantic overlap in uncurated pools.

Near-synonym and opposite clusters: 造/製 is explained in the 製 lesson (line 51), and 製→造 is restored; the 造
lesson names 製 only inside 製造. 造/作 is explained and guarded; 創 is absent, named only as plain text in 製 line 51,
and 製→創 stays deferred. 結/括 and 結/維 are not discussed in the
結 lesson; the restored 括→結 and 維→結 guard them, and those lessons explain the difference. Likewise 暴/激 is
guarded by the restored 激→暴 and explained only in 激. 減/増 (増 is a distractor on 減), 損/得, 細/小, 換/替, 換/交,
皮/革 and 移/動 are explained in the new lessons. 根/元 is guarded but, as in the target, not discussed. 浴/湯 is in
neither body nor any exclusion on either side, as in the target, and their titles share no word.

No new lesson declares an exclusion it cannot satisfy: every target exclusion on the 37 lessons names an available
kanji. Three readings stay in their reading tables but leave the quiz lists until a Russian word uses them: 結
`ゆ.う` (結う) and `ゆ.わえる` (結わえる), and 保 `たも.つ` (保つ). The new lessons defer 42 navigation links: 保→保つ, 保健;
島→列島, 半島; 干→干潟, 潮干狩り; 庁→府; 換→the article kaeru-change-replace-and-return, 乗り換え, 代わる; 暴→乱暴, 暴露;
根→垣根, 根拠, 禍根; 毒→お気の毒に; 派→the article ways-arts-and-teachings, words/派, kanji 泊; 減→増減, 逓減; 皮→波;
祝→祈; 税→免税, 租税; 章→勲章; 竹→符; 築→筒; 細→細菌, 繊細; 結→結う, 結わえる, 結晶, kanji 緑; 詞→代名詞, 副詞,
名詞; 造→人造, 偽造; 鋭→鈍; 震→耐震, 辰. Unprefixed names are words unless marked kanji; 府, 波, 祈, 符, 筒, 鈍 and 辰
are kanji. No learner text says a question is disabled or a card is absent; a search of the 37 lessons for
«отсутств», «в этом наборе» and «пока нет» finds nothing.

Of the words waiting for a W16 kanji, only 耐震 is unblocked (by 震). 忍耐 and 模倣 also need the N1 kanji 忍 and 模;
the W15 record's statement that they wait for W16 is superseded here.

kanji/疲 and words/作る are source-changed and link cohort kanji; they wait for their own whole reconciliation.
疲's target links 皮 at line 26 inside a rewritten passage (lines 24–29). 作る keeps its base omission entries for 作
and 造; the target also added a 創 link at line 36.

## Ledger accounting

Records grow from 6,488 to 6,562 (37 lessons and 37 stroke files).

**Optional links: 627 → 623 (63 removed, 59 added).** 58 removed entries name a cohort kanji, on 53 records:
33 on 28 kanji records (幹→干; 序→庁; 張→述; 循→準; 徳→豊; 括→結; 挙→掃; 掲→掘, 損; 揚→湯; 握→掘; 激→暴, 鋭; 祭→祝;
稚→税; 童→章; 筆, 筋, 算 and 管→竹; 糸→細; 系→派; 索→査; 統→結, 領; 維→保, 結; 脈→派; 製→築, 造; 贈→憎; 農→豊;
鷹→島) and 25 on 25 word records (あびる, 大統領, 巡査, 干す, 建築, 形容動詞, 形容詞, 心身, 憎い, 憎む, 憎らしい, 掃く,
掃除, 掘る, 採掘, 換気, 損得, 改造, 文章, 構造, 細い, 製造, 課税, 諸島, 述語). The ticket counted 26 entries on 26
records: the 25 word records and 作る, which store `../kanji/<k>.md`; kanji records store the sibling form `<k>.md`.
Five removed entries were stale on cards this wave touches; each card already linked that existing destination at
the base (建築→建, 掃除→除, 文章→文, 立派→立, 結構→構). The 59 added are 42 on 22 new lessons (listed above), 5 on
whole words (保証→証, 基準→基, 検査→検, 標準→標, 独身→独) and 12 on 10 wrap cards whose target already linked an
absent destination that the base did not record (words/庁→府; 換える→kaeru-change-replace-and-return; 松竹梅→松, 梅;
毛皮→毛, 革; 気の毒→お気の毒に; 浴衣→衣; 清掃→清; 皮膚→膚; 県庁→県; 羽→kanji/羽).

**Omitted exclusions: 32 pairs on 16 records → 19 on 12 (13 removed, none added).** The removed 13 are the
restorations above; 張, 括, 統 and 維 leave the list. The 19 still deferred are on 司 (監, 督), 奨 (督), 循 (応), 盆 (器,
盤), 系 (隊), 堪 (抵), 徳 (義, 功, 援), 恩 (謝, 義), 激 (摩), 索 (偵), 耐 (忍, 抗, 抵) and 製 (創).

**Omitted quiz readings: 2 values on 2 records → 5 on 4** (倣 `ホウ`, 耐 `タイ`, and the three W16 values above).

## Byte proof and its limits

The [status register](w16-status-edits.json) binds the nine ruled lines and the 結ぶ clarity edit to the base and target. The
[checker](w16-closure-check.py) reads the pinned English and Russian commits from Git. For each cohort lesson it
requires the target metadata apart from title and the quiz fields, every Japanese run of the target body (with the
declared notation), each narrowed reading as a table row, every available target exclusion plus only the listed
Russian-only ones, the target distractors or the listed replacements, and the target outbound links to present
lessons plus only the listed extra links. Each stroke file must equal the target blob. For each wrap and restore card
it compares wrapper counts with the target. After unwrapping cohort links, the bytes must equal the base with only
the registered lines and the restored field lines applied, newlines included. Restored fields are derived from the
target and the base, so an unhandled cohort restoration is an error. Whole words must carry every available source
destination and every source example/reading pair; their prose is not covered by a wrapper-only claim. The two
deferred cards must keep their base bytes. Any other changed runtime path is an error.

```text
python -X utf8 -B docs/translation-batches/w16-closure-check.py --revision 1836d7fdd9d4fa3750da5c87a259652d8ff80346
python -X utf8 -B -m unittest discover -s tools -p test_w16_closure.py
```

Default mode verifies the candidate bytes, **not** the ledger. `--ledger` additionally compares each touched
record's omission fields and hashes with the source and the present destinations, including empty fields, requires
an accepted complete record with W16 evidence, requires that a wrap or restore record's source was unchanged at the
base, keeps the deferred records at the base, and rejects a change to any other record.
The candidate output has no errors (exit 0): 37 author, 37 copy-strokes, 23 whole, 96 wrap, 22 restore and 2 defer.
Counts and byte equality do not establish that a gloss is correct.

The 19 fixture tests pass with the unmodified checker. An earlier campaign left one survivor, the skip of a cohort
lesson already present at the base; it is now an error with its own test. The final campaign of 103 single-site
mutants replaced each `expect` condition with `True` (36), dropped each `errors.append` (11) or removed a named
semantic guard (56), including the exit status and the pinned register hash. None survived. One, removing the
ledger sweep's empty base default, was killed only by a test error (`AttributeError`), so that path fails closed.
The campaign is not exhaustive. The CLI tests call `main` with an injected loader and with patched Git object reads;
only the invocation above exercises real Git.

The W8–W15 checkers are historical receipts, not forward-compatible W16 gates. Each returned exit 0 with zero
errors on its own accepted tree, and W12–W15 also with `--ledger`: W8 `c9042d017c509e9e34b09b75ab365998936f913a`,
W9 `0d2a21d268687a5ecb7dc62acc0657e8adb1a287`, W10 `d9381479af052f59cfc39da44b4c87484baa3412`, W11
`8364ea0a24af1194fdae97db2fff7f0d808480eb`, W12 `1ea9a086ddee149ac23b7a4b034e702bd39d637f`, W13
`84f30c232864b979f6dd3ed8c51e6ff829963c9b`, W14 `88b00032bb52a06d598b63d04fef60570de1d2b6` and W15
`56344ff8bd78a56812118c99906233dbaec83056`. For W8–W10 the replay materialized the historical checker's own bytes
and raw `kanji`, `words` and `strokes` blobs from Git; W11–W15 accept `--revision`. On this candidate the live
results are informational, because W16 changed cards they covered. Validation 001 and an earlier version of this
record gave the W14 tree as `88b0003243d6a8ccf6dba3f0ff7c4b5bb7b40ef9`, which is not an object in the repository;
`88b00032bb52a06d598b63d04fef60570de1d2b6` is the W14 merge named in `w15-author-validation-001.json`, and
validation 002 reran the W14 checker there with exit 0 and no errors, with and without `--ledger`:

| Checker | Errors | Kinds |
|---|---:|---|
| W8 | 4 | wrapper or target-count mismatch (糸, 仮名, 四角, 改造) |
| W9 | 15 | 13 wrapper or target-count mismatches (仮, 仲, 凍, 各, 布, 房, 算, 線, 角, 遣, 氏名, 薬缶, 述語); dropped cohort word authored (わざわざ); card linking it edited (わざと) |
| W10 | 634 | 630 changes outside the W10 scope; 3 wrapper mismatches (普及, 課税, 諸島); 挙 restoration metadata differs |
| W11 | 1 | 催 bytes differ after unwrapping |
| W12 | 464 | 457 unexpected runtime changes; 7 unlisted byte changes (勧, 執, 揚, 混, 稚, 筋, 恩恵) |
| W13 | 424 | 421 unexpected runtime changes; 3 unlisted byte changes (司, 系, 級) |
| W14 | 273 | 264 unexpected runtime changes; 9 unlisted byte changes (循, 握, 糸, 系, 統, 維, 採る, 採掘, 製造) |
| W15 | 215 | 213 unexpected runtime changes; 2 unlisted byte changes (張, 激) |

All nine closure test modules (W8–W16, 90 tests) pass on this branch. The W15 record names 14 W15 tests; 16 exist
now. No historical checker or signed receipt was modified. None of these measurements demonstrates device behavior
or release readiness.

No ordinary Russian entry, release, media, device or checkpoint authority is claimed.
