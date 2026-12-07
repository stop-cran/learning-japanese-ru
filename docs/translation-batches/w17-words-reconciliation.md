# W17: 60 word lessons, inbound link closure and restored quiz readings on 耐, 保 and 結

2026-12-07 · [Wave #175](https://github.com/stop-cran/learning-japanese-ru/issues/175) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

**Author candidate, not source acceptance.** English `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`;
Russian base `c53399a1f20d292737f01e397f47ac5fce537ac4`; first learner revision
`bd72827b8c7fb4ac7f2a8cd4c21650d1bcfe3d03`. All 60 planned words were retained; none was dropped. The
[intake](w17-words-intake.json) covers the 79 learner files. For each it records the decision and review scope,
the Russian and English titles, an adaptation note, the Git blob and raw and LF SHA-256 of the reviewed and
source bytes, the internal links of both sides, the added links and restored fields, the quiz exclusions (the
Russian-only ones also listed separately) and the three omission fields. It also lists both sides of the
15 proposed omission changes. The [candidate output](w17-closure-candidate-001.json) is the checker's per-file
inventory on the first learner revision: decision, raw hashes, added links, restored fields and the omissions
that remain. The English material was read from Git objects, not from a working English directory.

The revised learner revision `0966d09c5d064f5a9d5a94e0627f518e0591efba` answers the
[initial review](w17-words-independent-review-001.md) as its [resolution](w17-words-review-resolution-001.md)
records: it changes one or two lines in seven of the new lessons and nothing else. [Candidate output 002](w17-closure-candidate-002.json)
is the inventory for those bytes. The final learner revision `f7aa756804d02a7053b5fd8bfb4e3e43444f850c` then
changes only the ダブル title and heading, after the [recheck](w17-words-independent-recheck-002.md), as
[resolution 002](w17-words-review-resolution-002.md) records. [Candidate output 003](w17-closure-candidate-003.json) is
the inventory for those bytes, and this record describes them; the intake and candidate output 001 keep the hashes
of the first revision.

| Decision | Files | What changed |
|---|---:|---|
| Author the whole word lesson | 60 | Russian titles, prose, glosses and labels. Japanese metadata, examples, source URLs and links retained; 28 Russian-only exclusions on nine cards (below). |
| Restore quiz readings | 3 | 耐 `quizOnyomi` タイ; 保 `quizKunyomi` たも.つ; 結 `quizKunyomi` ゆ.う and ゆ.わえる after the kept むす.ぶ: four values, 10 wrappers and one ruled status edit on 保. |
| Restore links only | 16 | Kanji 乱, 刺, 副, 島, 換, 暴, 毒, 派, 減, 詞, 造 and 震 and words 出入口, 増大, 岬 and 気の毒: 30 wrappers; removing them reproduces the base bytes. |

Together the wrap and restore cards make **19 reviewed-current cards with 40 inbound links**, all of them
wrappers around text that was already on the card. No whole existing card is reconciled, and no
`source-changed` card was edited.

## New lessons and Russian answer labels

All 60 are new whole lessons. 55 carry `jlpt: 2` in both trees; 保つ, 派, 結う, 結わえる and 耐震 have no
`jlpt` key in either tree. The lessons keep the target's 124 ordered Japanese example/reading fragments, its 44
distinct source URLs and all 197 target `quiz_exclusions` occurrences. Every target exclusion and outbound link
destination of the cohort exists in the candidate: 197 outbound link occurrences to 182 distinct destinations,
none broken. No new card declares curated distractors, image metadata or media, and none carries an omission.
Every kanji named in the cohort metadata has a Russian kanji card, so no link is deferred.

The intake names each word's evidence file in the English repository at the target: 36 of its N2 vocabulary
batches (`docs/n2-vocabulary-batch-sources/batch-NN.json`) and two JMdict extracts, 38 files in all, none of them
copied here. Each of the 60 citations' raw SHA-256 equals the target blob, and each named batch field or JMdict
`ent_seq` occurs in it. The five words without a level rest on these extracts:

| Words | Evidence | JMdict entries |
|---|---|---|
| 保つ, 派, 結う, 結わえる | `docs/n3-n2-supplement-jmdict.xml` | 1513250, 1471120, 1254600, 1254680 |
| 耐震 | `docs/n1-sources/batch-187-jmdict.xml` | 1410370 |

These files are evidence for forms, readings and senses, not of frequency or of every editorial comparison.
The JMdict project page is cited on all 60 cards. The other source links were preserved; this receipt does
not claim a new visit to each external page.

### Title collisions

The ticket lists three cohort words whose **English** target title equals an existing word's. In Russian two of
them are exact full-title collisions; each is adjudicated:

| Russian title | Words | Resolution |
|---|---|---|
| «женщина» | ウーマン, 女の人 | Same meaning ("woman"); kept equal and guarded by the Russian-only exclusion ウーマン → 女の人. |
| «школа» | スクール, 学校 | Same core meaning ("school"); kept equal and guarded by the Russian-only exclusion スクール → 学校. |
| — | めいめい, 各々 | Not a Russian collision: めいめい «каждый (из людей); у каждого свой», 各々 «каждый; по отдельности». The target exclusion めいめい → 各々 is kept. |

At the target neither ウーマン/女の人 nor スクール/学校 is excluded in either direction. The pinned English format
reference (`docs/content-format.md` lines 190–192 at `d63eadf`) says the word-quiz candidate builder deduplicates
exact titles, so an identical title should not appear as a choice beside the answer; the Russian-only guards follow
W13's practice for exact collisions and do not rely on that client behavior, which was not run here.

### Russian-title overlap scan

The scan rule was declared on 2026-12-07, after the 60 cards were authored and before the scan ran. It follows the
W15 criterion (resolution 001, line 24) and classes (resolution 002, lines 94–96), the W16 class S and the
coordinator's ruling that class O is out of wave scope. The pool is every Russian word title in the candidate (4,762
existing and 60 new, 4,822); word meaning quizzes draw only on word titles, so kanji titles are out of scope. A title
is split into segments at «;» outside parentheses; each segment is trimmed and lower-cased, with ё folded to е.
Words are runs of Cyrillic or Latin letters. Each new title is compared with every other word title:

- **S**: the two titles share an exact segment.
- **E**: the two whole-title word sets are equal.
- **A**: one whole-title word set is a proper subset of the other.
- **B**: a bare segment of the new title (its parenthetical removed) occurs at word boundaries inside a «…» span on
  a body line of an existing word card, and the pair is not already S, E or A.
- **R** (reverse B): a whole «…» span on a body line of a new card equals a bare segment of an existing title,
  and the pair is not already S, E, A or B.
- **O**: the titles share a word outside a stop list and neither set contains the other. Not adjudicated. The
  stop list is и, а, в, на, с, о, об, по, к, у, из, за, для, от, до, не, или, что, как, то, же, ли, бы, т, п, д,
  др, при, без, под, над, про, через, это, быть, его, ее and их.

A flagged pair needs a direct guard when an unqualified segment of one label correctly translates a sense the
other card teaches or its pinned dictionary entry lists. A broader, superordinate or manner-free label still
counts. A segment whose qualifier excludes the sense does not count, nor a marked function, nor an overlap that
rests only on a shared English gloss. A pair passes when `quiz_exclusions` guards it on either side; a pair that is
a curated distractor on either side is a conflict. New guards go on the new card only, as documented Russian-only
exclusions. The scan is a search aid for shared Russian wording, not proof that every semantic overlap was found.

On the final learner revision the scan found 575 pairs, 81 guarded and 494 unguarded, and no conflict:

| Class | Guarded | Unguarded |
|---|---:|---:|
| S | 11 | 0 |
| S and A | 5 | 0 |
| S and E | 2 | 0 |
| A | 8 | 5 |
| B | 26 | 133 |
| R | 18 | 52 |
| O (not adjudicated) | 11 | 304 |

The 11 S pairs are 9 target exclusions (めでたい/単純, やむをえない/しょうがない, エチケット/礼儀, ダイヤグラム/図表,
テーマ/題, 乱暴/荒い, 列島/諸島, 別々/各々, 結う/結ぶ) and two new guards (めでたい/有利, 保つ/支える). The five SA pairs
(ウーマン/女, 女性 and 婦人; シーズン/季節; ジャーナリスト/記者) and the two SE pairs (the collisions above) are all
guarded.

W17 adds 28 **Russian-only exclusions** on nine new cards, appended after the target list. The client treats an
exclusion as symmetric for the pair; it is not transitive ([format reference](../content-format-reference.md)).

| Card | Exclusion | Evidence |
|---|---|---|
| ウーマン | 女の人 | Exact title collision «женщина» (SE). |
| ウーマン | おばあさん | «бабушка; пожилая женщина» contains the whole title «женщина» (A). |
| ウーマン | お姉さん, 奥さん, 女の子, 娘 | Each Russian card teaches a sense for which bare «женщина» is a broader label: お姉さん line 33 (a young woman who is not a relative), 奥さん line 16 (address to a married woman), 女の子 line 29 (a young adult woman), 娘 line 20 «девушка; молодая незамужняя женщина». The last two were also class B rows. |
| ウーマン | 子 | JMdict 1307770 lists "young woman" for 子 (`docs/n1-reviews/batch-131-closure/review/preparation-001/source-contract/original/jmdict-supplemental-families.xml` at the target); the Russian 子 card already excludes 女, 女性, 女の人, 女の子, 女子, 婦人, お姉さん and 娘. |
| スクール | 学校 | Exact title collision «школа» (SE). |
| スクール | 小学校, 中学校, 中学, 高校, 高等学校 | Each Russian title names a kind of school, for which «школа» is a broader label (A). 小学校, 中学校, 高校 and 高等学校 already exclude 学校; 中学 excludes only 中学校. |
| スクール | 校舎 | «здание школы» (B); 校舎 already excludes 学校 and 建物. |
| スクール | 門 | JMdict 1584800 sense 2 "branch of learning based on the teachings of a single master; school" (`docs/n2-vocabulary-batch-sources/batch-12.json` lines 10947–10948); the Russian 門 card already excludes 学校. Conservative. |
| めでたい | 有利 | Shared segment «благоприятный» (S). |
| めでたい | 幸運 | 幸運 lines 16–17 teach the な-adjective «удачливый; благоприятный» (B). Doubtful; conservative. |
| 保つ | 支える | Shared segment «поддерживать» (S); 支える already excludes 持つ, 助ける and 賛成. |
| 保つ | 賛成, 援助 | 賛成 «одобрение; поддержка», with «Я поддерживаю этот план» on line 21; 援助 «помощь; содействие; поддержка». Bare «поддерживать» can name their support of a plan or person. 援助 is doubtful; both are conservative, and 支える already excludes 賛成 while 援助 excludes 支える and 賛成. |
| シーズン | 梅雨 | «сезон дождей (в Восточной Азии)» contains «сезон» (A). Conservative. |
| 派 | 流れ | JMdict 1552130 for 流れ lists "descent; ancestry; school" (`docs/n2-vocabulary-batch-sources/batch-16.json` lines 12016–12018), and its Russian title begins «течение», the bare segment of 派's «течение (направление)» (B). |
| 派 | 学校, スクール | 派 line 18 translates 派 as «школа» (a school of painters) and line 32 warns that an educational institution is 学校. Bare «школа» is a title of both 学校 and スクール (R for 学校). |
| 結う | 繋げる | 繋げる line 16 «может означать и „привязывать, закреплять“»; its title «подсоединять; связывать воедино» contains «связывать», 結う's bare segment (B). |
| 結わえる | 繋げる, 包帯 | The same 繋げる line; 包帯 line 37 gives 包帯する «перевязывать», which is 結わえる's first segment (B). |
| カロリー | 活気 | 活気 «оживление; энергия»; カロリー teaches «единица энергии» (line 16) and quotes «энергия» (line 29) (R). Doubtful; it follows the target's exclusion of 活力. |

The test is **pairwise**; it neither generates transitive exclusions nor clears every semantic overlap in
uncurated pools. Other comparisons did not need a new exclusion:

- **Already excluded at the target.** お気の毒に/気の毒; めいめい/いちいち, それぞれ, 一人一人, 各々 and 各自;
  めでたい/単純; もたれる/寄る; やっつける/破る and 討つ; やむをえない/しょうがない; よこす/送る; よそ/外;
  ウーマン/女, 女性 and 婦人; エチケット/作法, 礼儀 and 行儀; カロリー/エネルギー and 活力; ギャング/組;
  コンセント/承知; シーズン/季節; ジャーナリスト/記者; ダイヤグラム/スケジュール, 図表 and ダイヤ; テーマ/題 and 話題;
  ダブル/倍 and ベッド; テニスコート/コート; 人造/人工; 保つ/保存, 持つ and 維持; 列島/諸島; 結う/結ぶ and 繋ぐ;
  結わえる/結ぶ; 乱暴/荒い; 別々/各々. Eleven guarded class O pairs are also among the target exclusions, such as
  お気の毒に/残念, よこす/くれる and 寄せる, サイレン/サイン, 信号 and 合図, and 増減/増加.
- **Kept apart by a qualifier or part of speech.** The five unguarded A pairs: よこす/こっち (a verb against a
  demonstrative; «сюда» is inside よこす's qualifier), スクール/出身 and 私立 (school only in a qualifier), ダブル/または
  («или» inside ダブル's second segment) and 保つ/状態 («состояние» only in 保つ's qualifier).
- **Kept apart by meaning.** Most unguarded B rows find a new label inside a definition on another card rather than
  as a sense it teaches: «каждый» in 27 cards, mostly time words such as 毎日 and 毎週; «существительное» in
  part-of-speech notes on 17 cards; «течение» in 10 cards, mostly duration words such as 半年 and 年間, and 波;
  «женщина» in 14 cards, ten for particular women, such as 夫人, 女優, 妻, 少女, 彼女, 美人, 女王 and 祖母, none of
  which is answered by bare «женщина» more than by its own title, and four contrasts such as 男性; «школа» in 12 cards
  such as 幼稚園, 校庭 and 大学; «поддерживать» or «сохранять» in 17 cards such as 応援 and 柱 (support of a person or
  structure, not keeping a state) and 健康 and 現状; «грубый» or «безрассудный» in ごつごつ, 丁寧, 粗, 細かい and のんき.
  The unguarded R rows quote a contrasting label on the new card, such as 刺身 line 16 (a noun, not an adjective
  meaning «сырой») against 生, ダム line 34 (*dumb* «глупый») against 馬鹿, and 半島 line 24 («остров») against 島.
  Seven further pairs considered without a scan row were also left unguarded: スクール/学部 and
  群れ ("school of fish" exists only in English), and 保つ/バック, 励ます, 激励, 助ける and 地盤.
- **Worded to avoid an overlap.** やっつける's title avoids «побеждать»; 耐震 (lines 20 and 32) treats 耐震性 and
  耐震工事 as noun compounds and recasts the target's English-gloss comparison as a warning against over-strong
  translation; ダム line 34 explains the *dumb* source error; スピーカー line 32 covers a speaker as a person and
  the chair of a parliament as «спикер»; ダイヤグラム lines 23, 33 and 37 separate the transport schedule from 予定,
  計画 and スケジュール; シーツ lines 22 and 30 separate *sheet* from シート (*sheet*/*seat*); コンセント line 25 names
  the васэй-эйго source **concent(ric plug)**; ギャング lines 16 and 31 warn against a friendly «наша банда»;
  スチュワーデス line 18 places the word in an old film; カロリー line 25 gives «1 kcal равна 1000 cal»; テーマ lines
  16, 31 and 35 warn that «предмет» also means a school subject; 結う line 15 and 結わえる lines 22 and 26 give the
  conjugation class (годан, итидан) and transitivity; お気の毒に lines 16, 25 and 29 give the register («сочувствую»,
  «как жаль», «соболезную»), its 気の毒 base and the contrast with かわいそう, お見舞い and 残念.
- **Observed, not adjudicated.** 304 unguarded class O pairs only share a word. The 304th, ダブル/下宿, appeared
  with the final ダブル title and shares only the pronoun «ней»; on the earlier revisions the count was 303.

The cards these new lessons link to keep their earlier Russian-only declarations: exclusions on 保 (守, 防),
換 (代), 毒 (害), 派 (党, 校, 流), 結 (接, 組), 詞 (言, 語, 辞) and 造 (作, 建), and the extra links 島 → kanji/岸,
暴 → kanji/景, 派 → kanji/脈, 結 → kanji/給 and 耐 → kanji/付.

The front matter of every `kanji/` and `words/` card present at both the base and the target (5,647 cards, 535 of
them CRLF at the target) was parsed for a field naming a cohort word. Its only hit is the kanji 系, whose
`quiz_exclusions` names the kanji 派, a kanji-to-kanji pair outside this wave. No word card's front matter at the
target names a cohort word that the base lacks.

Still deferred, outside the cohort because they are not dependency-closed: 忍耐 (needs the N1 kanji 忍) and 模倣
(needs 模), for later N1 kanji waves, and リットル, for the counters and articles wave.

These are scoped comparisons, not an exhaustive clearance of every possible distractor or a device test.

## Existing cards

Each of the 19 cards gains only wrappers around existing text, plus the restored quiz fields and one ruled line on
保. The line numbers are those of the first learner revision; they equal the base's.

| Card | Added links | Restored | Omissions left | Changed lines |
|---|---|---|---|---|
| 乱 | 乱暴 1 | – | – | 44 |
| 保 | 保つ 3 | `quizKunyomi` たも.つ | 保健 | 12 (field), 23, 33, 38, 45 (ruled) |
| 刺 | 刺身 2, 名刺 1 | – | – | 34, 42, 43 |
| 副 | 副詞 2 | – | – | 30, 36 |
| 島 | 半島 2, 列島 1 | – | – | 28, 35, 36 |
| 換 | 乗り換え 2 | – | articles/kaeru-change-replace-and-return, 代わる | 33, 43 |
| 暴 | 乱暴 1 | – | 暴露 | 36 |
| 毒 | お気の毒に 1 | – | – | 38 |
| 派 | 派 3 | – | articles/ways-arts-and-teachings, 泊 | 23, 31, 35 |
| 減 | 増減 2 | – | 逓減 | 30, 39 |
| 結 | 結う 2, 結わえる 2 | `quizKunyomi` ゆ.う, ゆ.わえる | 結晶, 緑 | 12 (field), 34, 35, 40, 41 |
| 耐 | 耐震 3 | `quizOnyomi` タイ | links 忍耐, 寸, 忍, 抗, 抵; exclusions 忍, 抗, 抵 | 11 (field), 23, 31, 37 |
| 詞 | 代名詞 2, 副詞 2, 名詞 1 | – | – | 29, 34, 36, 39 |
| 造 | 人造 2 | – | 偽造 | 31, 43 |
| 震 | 耐震 1 | – | 辰 | 40 |
| words/出入口 | 出入り 1 | – | – | 24 |
| words/増大 | 増減 1 | – | – | 47 |
| words/岬 | 半島 1 | – | kanji/岬, kanji/崎 | 28 |
| words/気の毒 | お気の毒に 1 | – | – | 21 |

A cohort mention stays plain text wherever the target leaves it plain: 保 line 44, 刺 lines 49 and 51, 副 line 40,
島 line 20, 換 line 47, 派 lines 41–42 and 46, 結 line 52 and 気の毒 line 18. The wrapper counts equal the target's on
every card.

### Restored readings and ruled status text

The restored field lines, base → candidate: 保 line 12 `quizKunyomi: []` → `[たも.つ]`; 結 line 12
`quizKunyomi: [むす.ぶ]` → `[むす.ぶ, ゆ.う, ゆ.わえる]` (the target's order); 耐 line 11 `quizOnyomi: []` → `[タイ]`.
Each restored reading's example now links a present cohort word: たも.つ 保つ, ゆ.う 結う, ゆ.わえる 結わえる and タイ 耐震.

The coordinator's ruling in [#175](https://github.com/stop-cran/learning-japanese-ru/issues/175) extends
[7449564507](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7449564507),
[7450790285](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7450790285) and the W16 class
ruling [7474455727](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7474455727). It allows
one change on kanji/保 line 45 (target line 44, "Practice selects ホ and たも.つ; …"), recorded in the
[status register](w17-status-edits.json):

- Before: «- Упражнения выбирают ホ; исторический пример с ホウ сохранён, но не превращает ホウ в другое произношение
  обычных 保存, 保健 или 保証.»
- After: «- Упражнения выбирают ホ и たも.つ; исторический пример с ホウ сохранён, но не превращает ホウ в другое
  произношение обычных 保存, 保健 или 保証.»

Class scan. The body lines of 保, 結 and 耐 at the first learner revision were searched case-insensitively for
«упражн», «квиз», «вопрос», «выбира», «узнава», «тренир», «отключ», «пока нет», «отсутств» and «в этом наборе», and
every line naming a restored reading was read against the candidate's quiz fields. Only 保 line 45 had become false.
保 line 32 (ホウ in 保安, «здесь только для узнавания»), 結 line 32 (ケチ in 結縁, «здесь только для узнавания») and 結
line 52 (the conjugation of 結ぶ, 結う and 結わえる) stay true. 耐 has no status wording.

## Quiz and navigation decisions

| Lesson | Restored | Still deferred |
|---|---|---|
| 保 | kun たも.つ | optional link 保健 |
| 結 | kun ゆ.う and ゆ.わえる, after むす.ぶ | optional links 結晶 and 緑 |
| 耐 | on タイ | exclusions 忍, 抗 and 抵; optional links 忍耐, 寸, 忍, 抗 and 抵 |

倣 keeps its narrowed `quizOnyomi` (ホウ) until 模倣 exists.

Absence prose. All 5,672 `.md` and `.json` files under `words/`, `kanji/`, `grammar/`, `articles/`, `counters/`,
`reading/` and `curriculum/` at the base were searched for the 17 W15 absence markers plus «отсутству», «нет карточ»
and «пока не»: 405 marker lines, none naming a cohort word (a word, or the stem of a path, containing a cohort word).
The 79 learner files of the candidate contain one marker line, ストッキング line 25 «Сложного слова из кандзи здесь
нет.», which translates "There is no kanji compound" and is not an absence claim. No new learner prose says a card
or question is absent or disabled.

## Proposed accounting, not yet acceptance

The ledger is unchanged at this stage. On acceptance it would grow from 6,562 to 6,622 records: 60 new records and
19 updated ones. 15 of the updated records change an omission field; 乱, 副, 出入口 and 増大 change only their hashes
and evidence.

- **Omitted optional links: 623 on 428 records → 603 on 423 (20 removed, none added).** Removed: kanji 保 → 保つ;
  刺 → 刺身 and 名刺; 島 → 列島 and 半島; 換 → 乗り換え; 暴 → 乱暴; 毒 → お気の毒に; 派 → 派; 減 → 増減; 結 → 結う and
  結わえる; 耐 → 耐震; 詞 → 代名詞, 副詞 and 名詞; 造 → 人造; 震 → 耐震; words 岬 → 半島 and 気の毒 → お気の毒に.
  刺, 島, 毒, 詞 and 気の毒 leave the list.
- **Omitted quiz readings: 5 values on 4 records → 1 on 1** (倣 ホウ).
- **Omitted exclusions: unchanged at 19 pairs on 12 records**: 司 (監, 督), 奨 (督), 循 (応), 盆 (器, 盤), 系 (隊),
  堪 (抵), 徳 (義, 功, 援), 恩 (謝, 義), 激 (摩), 索 (偵), 耐 (忍, 抗, 抵) and 製 (創).

Four links were already linked at both 6af98cb and the target but missing from the base records' omissions: 乱 →
乱暴, 副 → 副詞, 出入口 → 出入り and 増大 → 増減. W17 closes them, as W12 and W15 closed theirs; the counts above
compare the ledger fields, so they do not count these four.

Acceptance and progress require separate evidence. The acceptance revision
`8ce19763d6d6019fa3e8465cdbaa92b496684346` records these counts. It also adds a W17 adaptation note to all 19 updated
records, and on 乱, 副, 出入口 and 増大 it moves `sourceCommit` from `6af98cb7` to the target `d63eadfa`, as the
checker's `--ledger` mode requires; their source hashes are unchanged, because those four English blobs are identical
at both commits. [Validation 002](w17-author-validation-002.json) records the audit.

## Byte proof and its limits

The [status register](w17-status-edits.json) binds the ruled line to the base and target. The
[checker](w17-closure-check.py) reads the pinned English and Russian commits from Git. For each cohort lesson it
requires the target metadata apart from title and `quiz_exclusions`, `quiz_exclusions` equal to the target list
followed by only the listed Russian-only guards, the target's outbound destinations, the target's example/reading
fragments in text, separator and order, and every Japanese run of the target body. A cohort lesson already present
at the base is an error. For each wrap and restore card it compares wrapper counts with the target; after unwrapping
cohort links, the bytes must equal the base with only the registered line and the restored field lines applied,
newlines included. Restored fields are derived from the target order and the base, so an unhandled cohort
restoration is an error. Any other changed runtime path is an error.

```text
python -X utf8 -B docs/translation-batches/w17-closure-check.py --revision bd72827b8c7fb4ac7f2a8cd4c21650d1bcfe3d03
python -X utf8 -B -m unittest discover -s tools -p test_w17_closure.py
```

Default mode verifies the candidate bytes, **not** the ledger. `--ledger` additionally compares each touched
record's omission fields and hashes with the source and the present destinations, including empty fields, requires
an accepted complete record with W17 evidence and a W17 adaptation note, requires that a wrap or restore record's
source was unchanged at the base, and rejects a change to any other record. The candidate output has no errors
(exit 0): 60 author, 16 wrap and 3 restore, with 40 added links and 124 fragments. Counts and byte equality do not
establish that a gloss is correct.

The 17 fixture tests pass with the unmodified checker. The first campaign of 91 single-site mutants left two
survivors: a cohort lesson already present at the base audited as an existing card, and the ledger sweep's empty
base default removed. Each now has its own test. The final campaign of 91 mutants replaced each `expect` condition
with `True` (25), dropped each `errors.append` (10) or removed a named semantic guard (56), including the exit
status and the pinned register hash. None survived. Six were killed only by a test error, so those paths fail
closed: a missing cohort lesson, front matter parsed for every group, a missing inbound card, the ledger sweep's
empty base default, the unreported fragment count and the unwritten report file. The campaign is not exhaustive.
The CLI tests call `main` with an injected loader and with patched Git object reads; only the invocation above
exercises real Git.

The W8–W16 checkers are historical receipts, not forward-compatible W17 gates. Each returned exit 0 with zero
errors on its own accepted tree, and W12–W16 also with `--ledger`: W8 `c9042d017c509e9e34b09b75ab365998936f913a`,
W9 `0d2a21d268687a5ecb7dc62acc0657e8adb1a287`, W10 `d9381479af052f59cfc39da44b4c87484baa3412`, W11
`8364ea0a24af1194fdae97db2fff7f0d808480eb`, W12 `1ea9a086ddee149ac23b7a4b034e702bd39d637f`, W13
`84f30c232864b979f6dd3ed8c51e6ff829963c9b`, W14 `88b00032bb52a06d598b63d04fef60570de1d2b6`, W15
`56344ff8bd78a56812118c99906233dbaec83056` and W16 `4e3af28c5b26a4c335597fda45fb1bd300f8d798` (the signed head
whose tree the W16 merge `c53399a1` keeps). For W8–W10 the replay materialized the historical checker's own bytes
and raw `kanji`, `words` and `strokes` blobs from Git; W11–W16 accept `--revision`, and their checkers are unchanged
at the candidate. On the first learner revision the live results are informational, because W17 changed cards they
covered:

| Checker | Errors | Kinds |
|---|---:|---|
| W8 | 4 | wrapper or target-count mismatch (糸, 仮名, 四角, 改造) |
| W9 | 16 | 14 wrapper or target-count mismatches (仮, 仲, 凍, 刺, 各, 布, 房, 算, 線, 角, 遣, 氏名, 薬缶, 述語); dropped cohort word authored (わざわざ); card linking it edited (わざと) |
| W10 | 700 | 696 changes outside the W10 scope; 3 wrapper mismatches (普及, 課税, 諸島); 挙 restoration metadata differs |
| W11 | 1 | 催 bytes differ after unwrapping |
| W12 | 530 | 523 unexpected runtime changes; 7 unlisted byte changes (勧, 執, 揚, 混, 稚, 筋, 恩恵) |
| W13 | 490 | 487 unexpected runtime changes; 3 unlisted byte changes (司, 系, 級) |
| W14 | 339 | 330 unexpected runtime changes; 9 unlisted byte changes (循, 握, 糸, 系, 統, 維, 採る, 採掘, 製造) |
| W15 | 282 | 279 unexpected runtime changes; 3 unlisted byte changes (張, 激, 耐) |
| W16 | 68 | 67 unexpected runtime changes; 1 unlisted byte change (気の毒) |

All ten closure test modules (W8–W17, 107 tests) pass on this branch. No historical checker or signed receipt was
modified. None of these measurements demonstrates device behavior or release readiness.

## Deviations and English observations

- An earlier working count of 31 Russian-only exclusions double-counted; the cards carry 28.
- The first absence scan compared whole paths instead of their stems; it was rerun with stems, with the result above.
- Four base gaps (乱 → 乱暴, 副 → 副詞, 出入口 → 出入り, 増大 → 増減) are closed without a ledger omission to remove.
- めいめい/各々 is in the ticket's list of collisions by English title; in Russian it is not a full-title collision.
- Seven guards (ウーマン → お姉さん, 奥さん, 子; スクール → 門; 保つ → 賛成, 援助; 派 → スクール) rest on direct
  evidence with no scan row, and seven unguarded pairs were considered without one (listed above).
- No English observation: the two exact English title pairs at the target (ウーマン/女の人, スクール/学校) are covered
  by the documented exact-title deduplication, and no target inconsistency was found in this wave's scope.

No ordinary Russian entry, release, media, device or checkpoint authority is claimed.
