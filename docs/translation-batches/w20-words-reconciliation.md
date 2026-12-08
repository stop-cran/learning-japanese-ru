# W20: 60 word lessons and inbound link closure on 周, 省 and 辺

2026-12-08 · [Wave #181](https://github.com/stop-cran/learning-japanese-ru/issues/181) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

**Author candidate, not source acceptance.** English `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`;
Russian base `c1844a2abd06ccefca9653764c2e0986a51a87d6`; first learner revision
`ac228a637334c081d26efc2ba976aa049a3050ab`. All 60 planned words were retained; none was dropped. The
[intake](w20-words-intake.json) covers the 63 learner files. For each it records the decision and review scope,
the Russian and English titles, an adaptation note, the Git blob and raw and LF SHA-256 of the reviewed and
source bytes, the internal links of both sides, the added links, the quiz exclusions (the Russian-only ones also
listed separately) and the three omission fields. It also lists both sides of the 3 proposed omission changes.
The [candidate output](w20-closure-candidate-001.json) is the checker's per-file inventory on the first learner
revision: decision, raw hashes, added links and the omissions that remain. The English material was read from Git
objects, not from a working English directory.

The revised learner revision `d3344817680a89ad2650dcdcee0164f82ae8a813` answers the
[initial review](w20-words-independent-review-001.md) as its [resolution](w20-words-review-resolution-001.md)
records: it removes one Russian-only exclusion from line 9 of the ベテラン lesson and the matching entry from the
checker, and changes nothing else. [Candidate output 002](w20-closure-candidate-002.json) is the inventory for those
bytes, and this record describes them; the intake, candidate output 001 and the
[author validation](w20-author-validation-001.json) keep the hashes of the first revision. The
[recheck 002](w20-words-independent-recheck-002.md) found the revised bytes and the review records clean.

| Decision | Files | What changed |
|---|---:|---|
| Author the whole word lesson | 60 | Russian titles, prose, glosses and labels. Japanese metadata, examples, source URLs and links retained; 32 Russian-only exclusions on 18 cards (below). |
| Restore links only | 3 | Kanji 周, 省 and 辺: 6 wrappers; removing them reproduces the base bytes. |

Together the wrap cards make **3 reviewed-current cards with 6 inbound links**, all of them wrappers around text
that was already on the card. No whole existing card is reconciled, and no `source-changed` card was edited; the
kanji 反, which 反省 and 反映 link, is `source-changed` and unchanged.

## New lessons and Russian answer labels

All 60 are new whole lessons, and all carry `jlpt: 2` in both trees. The lessons keep the target's 121 ordered
Japanese example/reading fragments, its 47 distinct source URLs and all 197 target `quiz_exclusions` occurrences.
Every target exclusion and outbound link destination of the cohort exists in the candidate: 217 outbound link
occurrences to 202 distinct destinations, none broken. No new card declares curated distractors, image metadata or
media, and none carries an omission. Every kanji named in the cohort metadata has a Russian kanji card, so no link
is deferred.

The cohort follows the ticket's dependency rule. 反省 and 周辺 are linked from the existing kanji cards; 反映 comes
with 反省, which links it at the target (`words/反省.md` line 50). The other 57 are ranked N2 fill words with no
further dependency.

The intake names each word's evidence file in the English repository at the target: 26 of its N2 vocabulary
batches (`docs/n2-vocabulary-batch-sources/batch-NN.json`, batches 04, 22, 24, 34, 37, 53, 65–67, 69, 70, 72, 73,
75, 77–85 and 89–91), none of them copied here, and no JMdict extract. Each of the 60 citations' raw SHA-256 equals
the target blob, and each named `entryFamilies` field occurs in it. These files are evidence for forms, readings
and senses, not of frequency or of every editorial comparison. The JMdict project page is cited on all 60 cards.
The other source links were preserved; this receipt does not claim a new visit to each external page.

### Title collisions

The ticket found no cohort word whose **English** target title equals an existing word's. That check did not
predict two Russian collisions, each adjudicated:

| Russian title | Words | Resolution |
|---|---|---|
| «квартира; многоквартирный дом» | マンション, アパート | Equal titles for one meaning; kept equal, as W17 kept ウーマン/女の人. The target exclusion マンション → アパート guards the pair. マンション line 23 says it often suggests a more solid mid- or high-rise building, without guaranteeing construction, height, price or ownership; line 27 explains the false friend *mansion*. |
| «мотор; двигатель» and «двигатель; мотор» | モーター, エンジン | The same two segments in another order. The target exclusion モーター → エンジン guards the pair. モーター line 27: エンジン is usually an internal-combustion engine, while モーター suggests an electric motor; Russian «мотор» does not make that distinction. |

The pinned English format reference (`docs/content-format.md` lines 190–192 at `d63eadf`) says the word-quiz
candidate builder deduplicates exact titles, so an identical title should not appear as a choice beside the answer.
Exact deduplication would not catch the reordered pair, and neither pair relies on that client behavior, which was
not run here: both are guarded by target exclusions.

### Russian-title overlap scan

The rule restates W17's unchanged. It follows the W15 criterion (resolution 001, line 24) and classes (resolution
002, lines 94–96), the W16 class S and the coordinator's ruling that class O is out of wave scope. The pool is every
Russian word title in the candidate (4,822 existing and 60 new, 4,882); word meaning quizzes draw only on word
titles, so kanji titles are out of scope. A title is split into segments at «;» outside parentheses; each segment
is trimmed and lower-cased, with ё folded to е. Words are runs of Cyrillic or Latin letters. Each new title is
compared with every other word title:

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
rests only on a shared English gloss. A segment whose qualifier is compatible with the sense does not require a
guard but permits a documented conservative one, as on フリー/ノー. A pair passes when `quiz_exclusions` guards it
on either side; a pair that is a curated distractor on either side is a conflict. New guards go on the new card
only, as documented Russian-only exclusions. The scan is a search aid for shared Russian wording, not proof that
every semantic overlap was found.

On the revised learner revision the scan found 351 pairs, 117 guarded and 234 unguarded, and no conflict. Every
guard sits on the new card: 89 rows rest on target exclusions and 28 on Russian-only ones. On the first revision
the R pair ベテラン/プロ was also guarded (118 and 233); that is the only row that changed.

| Class | Guarded (target + Russian-only) | Unguarded |
|---|---:|---:|
| S | 25 (24 + 1) | 0 |
| S and A | 6 (6 + 0) | 0 |
| S and E | 2 (2 + 0) | 0 |
| A | 1 (1 + 0) | 2 |
| B | 34 (21 + 13) | 63 |
| R | 26 (19 + 7) | 43 |
| O (not adjudicated) | 23 (16 + 7) | 126 |

All class S pairs are guarded. 24 are target exclusions: ハンドル/柄; フリー/暇 and 無料; プラットホーム/ホーム and
台; マイナス/欠点 and 短所; マスク/面 and 顔; マンション/部屋; メニュー/献立; モダン/おしゃれ; モーター/機関; ランチ/お昼
and 昼食; レベル/位 and 基準; 下る/下りる and 降りる; and 周辺/周り, 辺, 辺り, 近く and 近所. The 25th, ボーナス/賞
(shared «премия»), is a new Russian-only guard. The six S-and-A pairs (パンツ/ズボン, ビルディング/ビル, ランチ/昼御飯,
リボン/テープ, レベル/水準 and 両側/両方), the two S-and-E pairs (マンション/アパート and モーター/エンジン) and the
guarded A pair ビルディング/建物 are target exclusions.

W20 adds 32 **Russian-only exclusions** on 18 new cards. On 中世, ペンチ and マラソン, whose target cards declare no
`quiz_exclusions`, they form a new line after `tags:`; on the other 15 they are appended after the target list.
The client treats an exclusion as symmetric for the pair; it is not transitive
([format reference](../content-format-reference.md)). Line numbers below are those of the learner revisions, which
number the lines of every new card alike, for new cards and of the base for existing ones.

| Card | Exclusion | Evidence |
|---|---|---|
| バランス | 平均 (B) | 平均 line 24 teaches a separate sense, «равновесие, баланс», used again on lines 25–26 (平均台); line 46 cites JMdict 1583870, senses 1–2. |
| バンド | 団体, 集団, 組 (O) | Each title begins «группа». バンド line 29 says the target-excluded グループ is a group in general, not necessarily a musical one, and the base card グループ already excludes all three. Doubtful; conservative. |
| パンツ | ジーンズ (B) | ジーンズ line 34 calls ズボン the broader category «брюки», the second segment of the パンツ title, and ジーンズ excludes ズボン. |
| フリー | ぶかぶか, 緩い (B); ノー, 無し (R) | «свободный» describes loose clothing in the title of ぶかぶか and on 緩い lines 16 and 41, and 緩い excludes ぶかぶか. フリー line 33 (target lines 45–46, citing Digital Daijisen at line 54) teaches the suffix sense «без» some substance, as in カフェインフリー «без кофеина». 無し has «без» unqualified; ノー's segment «без (в составе слов)» is bound to compounds as that sense is (ノー lines 16 and 19, ノーネクタイ), so its qualifier does not exclude it. Doubtful; conservative. |
| ペンチ | 道具 (no scan row) | ペンチ line 27 calls 道具 the broader word for a tool; the base cards ピアノ and ラケット exclude 道具 for the same reason. |
| ボーナス | 賞 (S), 賞金 (no scan row) | Shared «премия» with 賞 «премия; награда». ボーナス line 25 names 賞金 «денежный приз», and 賞金 excludes 賞. The second is conservative. |
| マイナス | 穴, 過失 (B) | 穴 line 32 says the sense «недостаток» of 欠点 overlaps with figurative 穴 (doubtful); 過失 line 18 gives the broader sense «изъян, недостаток», and 過失 excludes 欠点 (conservative). |
| マラソン | 競争 (no scan row) | マラソン line 25 calls 競争 competition in general; the base cards コンクール and 競技 exclude 競争. Conservative. |
| メーター | 時計 (R), 器具 (O) | メーター line 29 names 時計 «часы»; the base card 計 excludes 時計 and 器具 «инструмент; прибор», which overlaps «измерительный прибор». Doubtful (時計) and conservative (器具). |
| モダン | 洒落 (B) | 洒落 lines 47 and 51 teach the sense «стильный, изысканный», and 洒落 excludes おしゃれ. Conservative. |
| モーター | 装置 (R), 機械 (no scan row) | モーター line 31 names 装置; line 19's example uses 機械. The base cards 機械 and 器具 exclude 装置, and 器具 excludes 機械. Conservative (装置) and doubtful (機械). |
| レベル | ステージ, 地位 (B) | ステージ lines 17 and 24 teach a level in a video game. 地位 line 26 glosses 位 as «ранг»; UNVERIFIED, conservative. |
| 一定 | 明確 (R), 永久 (B) | 明確 «чёткий; определённый» against 一定 line 21 «определённый эффект»; 永久 lines 15 and 17 «вечный; постоянный». Both doubtful; conservative. |
| 上り | 起床 (B), 方向 (O) | 起床 line 20 uses «подъём» for getting up, and line 38 says the Russian word is broader (doubtful). The base card 下り excludes 方向, and 上り mirrors it. |
| 中世 | 時代, 年代 (R) | 中世 line 29 contrasts 近代 and 現代. The base cards 近代, 現代 and 世紀 exclude 時代, 世紀 also 年代, and 年代 excludes 時代. |
| 中年 | 年齢, 年 (O) | 中年 line 29 calls 年齢 age in general, and 年齢 excludes 年. UNVERIFIED; conservative. |
| 反映 | 影 (B) | 影 lines 16, 19 and 21 teach «отражение; образ». 反映 line 29 names 影響, not 影. Conservative. |
| 周辺 | 回り (B) | 回り line 37 teaches the sense «окрестности». |

The test is **pairwise**; it neither generates transitive exclusions nor clears every semantic overlap in uncurated
pools. Other comparisons did not need a new exclusion:

- **Already excluded at the target.** Besides the S, S-and-A, S-and-E and A pairs above: the B pairs フリー/ただ and
  自由, プリント/刷る and 印刷, マイナス/引き算 and 弱点, モダン/スマート, モデル/型, モーター/機関車, レベル/一段, 標準,
  段階, 水平, 程度 and 級, ワンピース/ドレス, 下る/下がる, 下り and 下降, and 周辺/円周 and 環境; and the R pairs バランス/
  釣り合う, マイナス/悪い, 損 and 損害, マンション/建物, メーター/メートル and 計る, モダン/新しい, リズム/調子, レインコート/
  オーバー, オーバーコート and コート, ローマ字/字, 万歳/おめでとう, 三日月/月, 上り/上がる and 登る, 不運/運 and 反映/影響.
  16 guarded class O pairs are also among the target exclusions, such as バンド/グループ, マフラー/スカーフ, ミシン/機械,
  メニュー/スケジュール and 中年/おじさん.
- **Kept apart by a qualifier or part of speech.** Both unguarded A pairs. The noun リズム «ритм» shares its word
  with 刻む only in the verb segment «отбивать ритм». 市 «город» is a whole city, while 下町 «нижний город; низинные
  кварталы города» names part of one and has no bare segment «город».
- **Kept apart by meaning.** The 63 unguarded B pairs find a new label inside a narrower phrase, a contrast or a
  kanji gloss on an existing card, which does not teach the new card's sense. They group by card: レベル 15
  («уровень» 9, «ранг» 5, «стандарт» 1), マイナス 7, フリー 5, 一定 4, 下る 4, 中年 4, 上り 3, and 21 pairs on 16 other
  cards. For example, 交通機関 line 28 says not to translate 機関 as «двигатель» there; 中心 line 34 and
  一方 line 40 use «окрестности» and «обе стороны» as contrasts; 下降 line 33 and 景気 line 35 quote «подъём» for 上昇
  and 好景気; 中古 line 26 denies a fixed «средний возраст», and 祖母 line 33 glosses おばさん as a woman «средних
  лет»; すまない line 24 describes a speaker «испытывающий раскаяние»; 吐く line 43 names the homophone はく «надевать
  (обувь, брюки)».
- The 43 unguarded R rows quote a contrasting or explanatory label on the new card. Ten concern wearing the item:
  «надевать» (着る, 被せる) on ネックレス, レインコート and ワンピース, «снимать» (下ろす, 外す) and «дождь» on
  レインコート, and «кольцо» (輪) on ネックレス. Ten gloss kanji parts: 中世 and 中年 «середина» (中, 中央, 半ば), 万歳
  «десять тысяч», 三日月 «три» and «день», and 下水 «вода». The other 23 set another word apart, for example ベテラン
  line 27 (プロ «профессионал» names professional status; a professional may still be new to a particular job), 反省
  line 33 (謝る «извиняться»; one can reflect without apologizing), 反映 line 29 (the gloss «влияние» does not make
  反映 a substitute for 影響; 左右 has «влияние» as its second sense), 下町 line 25 («центр города», 都心), ミリ line 24
  (センチ «сантиметр»), 不運
  line 25 (運 as «перевозить» does not explain the compound), ラッシュアワー line 28 (not a verb meaning «спешить»)
  and 一定 line 29 (変化 «изменение»).
- ハンドル/扱う and 触る share only the English gloss "handle" and have no scan row; by the coordinator's ruling
  they stay unguarded.
- **Worded to avoid an overlap.** 不運 drops «неудача», which equals the title of 失敗. 一定 adds «заданный». 下町
  avoids «район», which would contain 町, 地区, 辺 and 近所; its line 25 renders the English "downtown" note as
  «центр города» with a hedge. ラッシュアワー line 28 renders "not an instruction to hurry" as «не глагол со
  значением «спешить»», and its second example says «так, чтобы не попасть в час пик». ランニング says «майка (без
  рукавов)» and ベテラン «ветеран своего дела». 上り mirrors the existing 下り, and 中性 adds a note on Russian
  grammatical gender. ヘリコプター, ベテラン and ペンチ use the heading «Как сочетаются кандзи».
- **Observed, not adjudicated.** 126 unguarded class O pairs only share a word.

The cards these new lessons link to keep their earlier Russian-only declarations: the kanji 辺 excludes 周, 際 and
岸, which the target lacks, and 万, 三, 両, 世, 側, 性, 映, 歳, 反 and 運 keep extra links or source URLs, such as 側 →
`words/側`, 性 → 女性 and 男性, 映 → 映画館 and 歳 → 二十歳. Eleven linked kanji (一, 下, 不, 世, 中, 反, 定, 年, 日, 歳
and 水) lack some target links; none names a cohort word, and W20 leaves them. Of their destinations only 世話, 勘定
and `articles/numbers-and-counters` exist; the others are absent.

The front matter of every `kanji/` and `words/` card present at both the base and the target (5,767 cards, 539 of
them CRLF at the target) was parsed for a field naming a cohort word; none does. At the target 14 cards absent at
the base name one in `quiz_exclusions`: the cohort pair 反映 → 反省 above, and 13 non-cohort cards that stay absent
(のびのび, 不吉, 中間, 付近, 伯仲, 均衡, 壇, 平衡, 懲りる, 溝, 船舶, 褒美 and 遭難).

Still deferred, outside the cohort because they are not dependency-closed: 模倣 (needs the N1 kanji 模) and
リットル, which only the `source-changed` article `articles/numbers-and-counters.md` links, for the counters and
articles wave.

These are scoped comparisons, not an exhaustive clearance of every possible distractor or a device test.

## Existing cards

Each of the 3 cards gains only wrappers around existing text. The line numbers are those of the first learner
revision; they equal the base's and, except on 辺 (target lines 30 and 39), the target's.

| Card | Added links | Restored | Omissions left | Changed lines |
|---|---|---|---|---|
| 周 | 周辺 2 | – | – | 30, 38 |
| 省 | 反省 2 | – | – | 28, 39 |
| 辺 | 周辺 2 | – | – | 31, 40 |

Every cohort mention on the three cards is wrapped, as at the target; 帰省 on 省 lines 28, 37 and 45 is not a cohort
word and stays plain. The wrapper counts equal the target's on every card. These six are the only target links to a
cohort word from a file present at the base (5,796 scanned).

## Quiz and navigation decisions

倣 keeps its narrowed `quizOnyomi` (ホウ) until 模倣 exists. No quiz reading or exclusion is restored.

Absence prose. All 5,796 `.md` and `.json` files under `words/`, `kanji/`, `grammar/`, `articles/`, `counters/`,
`reading/` and `curriculum/` at the base were searched case-insensitively for the ticket's 13 absence markers
(«пока нет», «ещё нет», «еще нет», «пока отсутств», «не включ», «нет отдельн», «отключ», «здесь нет», «не добавлен»,
«появится», «отсутству», «нет карточ» and «пока не»): 396 marker lines, none naming a cohort word (a word, or the
stem of a path, containing a cohort word). The 63 learner files of the candidate contain one marker line,
プラットホーム line 19 «…пока не подойдёт поезд», a temporal clause and not an absence claim. No new learner prose says
a card or question is absent or disabled.

## Proposed accounting, not yet acceptance

The ledger is unchanged at this stage. On acceptance it would grow from 6,746 to 6,806 records: 60 new records and
3 updated ones, each changing an omission field.

- **Omitted optional links: 588 on 406 records → 585 on 403 (3 removed, none added).** Removed: kanji 周 → 周辺,
  省 → 反省 and 辺 → 周辺. All three cards leave the list.
- **Omitted quiz readings: unchanged at 1 value on 1 record** (倣 ホウ).
- **Omitted exclusions: unchanged at 19 pairs on 12 records**: 司 (監, 督), 奨 (督), 循 (応), 盆 (器, 盤), 系 (隊),
  堪 (抵), 徳 (義, 功, 援), 恩 (謝, 義), 激 (摩), 索 (偵), 耐 (忍, 抗, 抵) and 製 (創).

No base gap was found: no target link to a cohort word was missing from the base records' omissions.

Acceptance and progress require separate evidence. The acceptance revision
`5be94d681c86733a543052d292cac6e1b2c3d832` records these counts. The three wrap records already have `sourceCommit`
`d63eadfa`, so acceptance moves none; it adds a W20 adaptation note and W20 evidence, updates the Russian hashes and
removes the closed omission. The checker's `--ledger` run on that revision reports no errors, and its output
([closure final](w20-closure-final.json)) equals candidate 002 apart from `revision` and `verifiedLedger`.
[Validation 002](w20-author-validation-002.json) records the audit and the negative control: the same `--ledger` run on
`d3344817`, before acceptance, fails with 75 errors.

## Byte proof and its limits

The [status register](w20-status-edits.json) is empty: W20 rules no line edit, and the checker pins its raw hash.
The [checker](w20-closure-check.py) reads the pinned English and Russian commits from Git. For each cohort lesson it
requires the target metadata apart from title and `quiz_exclusions`, `quiz_exclusions` equal to the target list
followed by only the listed Russian-only guards, the target's outbound destinations, the target's example/reading
fragments in text, separator and order, and every Japanese run of the target body. A cohort lesson already present
at the base is an error. For each wrap card it compares wrapper counts with the target; after unwrapping cohort
links, the bytes must equal the base, newlines included. A target exclusion or distractor naming a cohort word that
the base card lacks is an unhandled restoration and an error; a quiz reading whose target examples link a cohort word
would be restored in target order. W20 has neither. Any other changed runtime path is an error.

```text
python -X utf8 -B docs/translation-batches/w20-closure-check.py --revision ac228a637334c081d26efc2ba976aa049a3050ab
python -X utf8 -B docs/translation-batches/w20-closure-check.py --revision d3344817680a89ad2650dcdcee0164f82ae8a813
python -X utf8 -B -m unittest discover -s tools -p test_w20_closure.py
```

Default mode verifies the candidate bytes, **not** the ledger. `--ledger` additionally compares each touched
record's omission fields and hashes with the source and the present destinations, including empty fields, requires
an accepted complete record with W20 evidence and a W20 adaptation note, requires that a wrap record's source was
unchanged at the base, and rejects a change to any other record. Each candidate output has no errors (exit 0): 60
author and 3 wrap, with 6 added links and 121 fragments. Between them only the ベテラン entry differs, in two
fields: `ruOnlyExclusions`, `[プロ]` in output 001 and absent in output 002, and the `ruRaw` hash. Counts and byte
equality do not establish that a gloss is correct.

The 17 fixture tests pass with the unmodified checker. One campaign of 91 single-site mutants replaced each
`expect` condition with `True` (25), dropped each `errors.append` (10) or removed a named semantic guard (56),
including the exit status and the pinned register hash. None survived. The campaign was rerun on the revised
checker (blob `da088ef537c6aa9c4cc1a64cd4a4a1542bb39cb1`), whose only change is the removed ベテラン entry, with the
same 91 mutants and the same result. In both runs six were killed only by a test error, so
those paths fail closed: a missing cohort lesson, front matter parsed for every group, a missing inbound card, the
ledger sweep's empty base default, the unreported fragment count and the unwritten report file. The campaign is not
exhaustive. The CLI tests call `main` with an injected loader and with patched Git object reads; only the invocation
above exercises real Git.

Dated note, 2026-12-08 (operator self-review; the records above and the signed validation 002 and reviewed-source
records are not rewritten):

- Mutant sites. [`w20-mutation-sites-003.json`](w20-mutation-sites-003.json) (SHA-256 `90082e964491759595c300a3648fcdd929e798c8697e7250651f93c1bb07ceb7`)
  lists each of the 91 mutants with its checker line, the mutation and the test methods it fails. Campaign 003 ran
  them at `f1178df816e731730daa2bb697183680607f0c09` and matched the second campaign's names, return codes and failure
  and error counts. Sixteen of the 17 test methods kill at least one mutant. The footer test kills none because no
  mutant touches line 224, `raise SystemExit(main())`; two supplementary footer mutants are each killed by it and by the
  audit-status entry-point test.
- Error counts. Validation 002's `withTestErrors` of 9 counts every mutant with a test error. Three of them (source guard
  removed, restored fields not reported, base raw always reported) also fail assertions, which leaves the six listed
  above as killed only by test errors.
- Unchanged bytes. The checker (SHA-256 `a60f3cf7c691025216c030c00b1b574a49d8eae4a1f3734ad084e3b41042bfeb`) and
  `tools/test_w20_closure.py` (`2ad767461102c2aebcfc7853b4a608fe741863c4d4b54f3b95a2d36aeeb46d82`) are byte-identical
  at `d3344817`, `bfea17af`, `35048cb2`, `5be94d68` and `f1178df8`, so the second campaign measured the accepted bytes.
- Review coverage. The independent reviewer rechecked the records-only commit `bfea17af` in recheck 002. It did not
  recheck `35048cb2`, the acceptance commits `5be94d68` and `f1178df8`, or the commit adding this note; these were
  checked by script and by the operator's self-review specialists, not by the independent reviewer. Validation 002
  and the reviewed-source record name only `35048cb2` in that sentence; this note extends it.

The W8–W19 checkers are historical receipts, not forward-compatible W20 gates. Each returned exit 0 with zero
errors on its own accepted tree, and W12–W19 also with `--ledger`: W8 `c9042d017c509e9e34b09b75ab365998936f913a`,
W9 `0d2a21d268687a5ecb7dc62acc0657e8adb1a287`, W10 `d9381479af052f59cfc39da44b4c87484baa3412`, W11
`8364ea0a24af1194fdae97db2fff7f0d808480eb`, W12 `1ea9a086ddee149ac23b7a4b034e702bd39d637f`, W13
`84f30c232864b979f6dd3ed8c51e6ff829963c9b`, W14 `88b00032bb52a06d598b63d04fef60570de1d2b6`, W15
`56344ff8bd78a56812118c99906233dbaec83056`, W16 `4e3af28c5b26a4c335597fda45fb1bd300f8d798`, W17
`8ce19763d6d6019fa3e8465cdbaa92b496684346`, W18 `0816548a1fdd8c7cda256a8afe8b308f16cd02ce` and W19
`1bf9f9fe66a887528f7d8c135581624527e5f535` (the signed head whose tree the W19 merge `c1844a2a` keeps). For W8–W10
the replay materialized the historical checker's own bytes and raw `kanji`, `words` and `strokes` blobs from Git;
W11–W19 accept `--revision`, and their checkers are unchanged at the candidate. Their live results are
informational, because W20 changed cards they covered or added files outside their scope. The table gives them on
the first learner revision. On the revised learner revision every count is the same except W19's, which is 70: it
also reports the four W20 records committed after the first revision (the intake, candidate output 001, this record
and the author validation) as changes outside its scope.

| Checker | Errors | Kinds |
|---|---:|---|
| W8 | 8 | wrapper or target-count mismatch (糸, 仮名, 四角, 改造, 消防署, 温泉, 農村, 鉄橋) |
| W9 | 18 | 16 wrapper or target-count mismatches (仮, 仲, 凍, 刺, 各, 周, 布, 房, 算, 線, 角, 遣, 氏名, 薬缶, 複数, 述語); dropped cohort word authored (わざわざ); card linking it edited (わざと) |
| W10 | 1026 | 1,019 changes outside the W10 scope; 6 wrapper mismatches (普及, 硬貨, 総額, 課税, 諸島, 銅貨); 挙 restoration metadata differs |
| W11 | 1 | 催 bytes differ after unwrapping |
| W12 | 869 | 859 unexpected runtime changes; 10 unlisted byte changes (勧, 執, 揚, 混, 湿, 稚, 筋, 納, 恩恵, 訓練) |
| W13 | 836 | 833 unexpected runtime changes; 3 unlisted byte changes (司, 系, 級) |
| W14 | 693 | 676 unexpected runtime changes; 12 unlisted byte changes (循, 握, 糸, 系, 統, 維, 封筒, 採る, 採掘, 灰皿, 瓶詰, 製造); distractors differ and replaced distractor available, 2 each (極, 製); outgoing destinations differ (極) |
| W15 | 634 | 629 unexpected runtime changes; 5 unlisted byte changes (凝, 張, 極, 激, 耐) |
| W16 | 448 | 419 unexpected runtime changes; 11 unlisted byte changes (序, 混, 筋, 管, 統, 製, 贈, 農, 庁, 気の毒, 浴衣); distractors differ, replaced distractor available and outgoing destinations differ, 6 each (憎, 派, 浴, 皮, 築, 領) |
| W17 | 371 | 370 unexpected runtime changes; 1 unlisted byte change (派) |
| W18 | 66 | unexpected runtime changes: the 60 new lessons, kanji 周 and 5 W19 runtime files |
| W19 | 66 | changes outside the W19 scope: the 60 new lessons, the 3 wrap cards and the W20 checker, register and test |

All 13 closure test modules (W8–W20, 160 tests) pass on this branch. No historical checker or signed receipt was
modified. None of these measurements demonstrates device behavior or release readiness.

## Deviations and English observations

- The intake counts 131 closed words, not the ticket's 138. This affects sizing only; the cohort is identical.
- リットル is computed as linked, but only through the `source-changed` article `articles/numbers-and-counters.md`, so
  it stays deferred.
- The overlap rule above was written down only in this record, after the scan had run, not declared before it as the
  ticket asks. It restates W17's rule unchanged.
- The ticket's English-title check did not predict the two Russian collisions マンション/アパート and モーター/エンジン;
  both are guarded by target exclusions.
- The absence scan used the ticket's 13 markers; W17 used 20.
- Four guards (ペンチ → 道具, ボーナス → 賞金, マラソン → 競争, モーター → 機械) rest on direct evidence with no scan row,
  and ハンドル/扱う and 触る were considered without one.
- Working notes contained slips, corrected before this record: an early count of 37 Russian-only exclusions (the
  first learner revision carries 33; the review resolution reduced them to 32), a scan tally that skipped the first
  row and another that counted the S-and-A pairs twice, a note of "4 mentions, 2 linked" on the wrap cards, and
  new-card line numbers off by one in the guard evidence. The figures above are recounted from the bytes.
- No English observation: no target inconsistency was found in this wave's scope.

No ordinary Russian entry, release, media, device or checkpoint authority is claimed.
