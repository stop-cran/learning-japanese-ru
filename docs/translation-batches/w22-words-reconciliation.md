# W22: 60 N2 word lessons

2026-12-08 · [Wave #185](https://github.com/stop-cran/learning-japanese-ru/issues/185) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

**Author candidate, not source acceptance.** English `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`;
Russian base `79aa4e57e4b8949d90ecd7089d60c59a847964b1`; first learner revision
`bb48159982d4123ac92ed8462e20c8f10823f5b2`, revised after [review 001](w22-words-independent-review-001.md) as
`aa770e14b8f6ce1a977a97bbc38f4bbc7aded0e5` and `9ef73d707c165afa0074d697f224714c1a683bd7`
([resolution](w22-words-review-resolution-001.md)). This record
describes the revised bytes. All 60 planned words were retained; none was dropped. The
[intake](w22-words-intake.json) covers the 60 learner files. For each it records the decision and review scope,
the Russian and English titles, an adaptation note, the Git blob and raw and LF SHA-256 of the reviewed and
source bytes, the internal links of both sides, the quiz exclusions (the Russian-only ones also listed
separately) and the three omission fields, as of the first learner revision. The candidate outputs
[001](w22-closure-candidate-001.json) and [002](w22-closure-candidate-002.json) are the checker's per-file
inventories on the first and revised learner revisions: decision, raw hashes and the omissions that remain.
The English material was read from Git objects, not from a working English directory.

| Decision | Files | What changed |
|---|---:|---|
| Author the whole word lesson | 60 | Russian titles, prose, glosses and labels. Japanese metadata, examples, source URLs and links retained; 14 Russian-only exclusions on 10 cards (below). |

No existing card is changed. No existing Russian file links a cohort word at the target, so W22 has no inbound
closure and no wrap card; no `source-changed` card was edited.

## New lessons and Russian answer labels

All 60 are new whole lessons, and all carry `jlpt: 2` in both trees. They are the ticket's 60 ranked N2 fill
words, in its order: 中途 乗車 亡くす 人差し指 人文科学 人通り 付近 伝記 何々 例える 例外 便所 便箋 俄 偶数 元々 先程
入社 全身 全集 公害 公正 公表 内科 写生 分かれる 分数 分解 分類 判事 判子 利害 剃る 助かる 匂う 南北 南米 原始 友好
受験 口実 可決 合理 同格 名物 吹雪 命ずる 和服 和英 咥える 商社 問い合わせ 回り道 国王 在学 地下水 地名 地質
増やす 夕日. No existing Russian file links any of them, so none has a further dependency.

The lessons keep the target's 121 ordered Japanese example/reading fragments, its 39 distinct source URLs and all
225 target `quiz_exclusions` occurrences. Every target exclusion and outbound link destination of the cohort
exists in the candidate: 311 outbound link occurrences to 281 distinct destinations, none broken. No new card
declares curated distractors, image metadata or media, and none carries an omission. The kanji 箋, 俄, 剃, 匂, 可
and 咥 are named in cohort metadata and have no Russian card; no cohort lesson links them at the target, so no
link is deferred.

The intake names each word's evidence file in the English repository at the target: 38 of its N2 vocabulary
batches (`docs/n2-vocabulary-batch-sources/batch-NN.json`, batches 14, 21, 23, 25–27, 30, 31, 36, 37, 39, 41, 46,
48, 51–53, 58, 59, 62–65, 69, 71, 73–77, 81, 83, 85–87 and 89–91), none of them copied here, and no JMdict extract.
Each of the 60 citations' raw SHA-256 equals the target blob, and each named `entryFamilies` field occurs in it.
These files are evidence for forms, readings and senses, not of frequency or of every editorial comparison. The
JMdict project page is cited on all 60 cards. The other source links were preserved; this receipt does not claim a
new visit to each external page.

The adapted explanations were checked against the ticket's clusters: voice and transitivity (増やす, 助かる,
亡くす, 分かれる), order and direction (南北, 和英, 偶数, 可決, 内科), register and near pairs (便所, 先程, 命ずる, 公正,
公表, 判事, 判子, 匂う, 友好, 和服), two-sense words (何々, 俄, 全身, 同格, 和英, 利害, 分解) and false friends (商社,
写生, 名物, 原始). Review 001 found two comparisons that rested only on English polysemy, in 命ずる (order as
sequence, and a view) and 偶数 (even as flat, equal or calm); both were removed. No other such comparison is carried
into Russian; by the coordinator's ruling 分かれる is not guarded against 枝 on the English "branch".

### Title collisions

No cohort title equals another Russian word title. Two pairs share both segments in another order, and the
target guards each: 付近 «окрестности; поблизости»/近く (target exclusion 付近 → 近く) and 先程 «недавно; только
что»/さっき (先程 → さっき). The target's exact English collision 便所/トイレ is not an exact Russian collision: 便所
«туалет; уборная» and トイレ «туалет (помещение или унитаз)» share the word «туалет», but トイレ's segment carries a
qualifier, so the scan classes the pair O. The target exclusion 便所 → トイレ guards it. The scan below found no
unguarded shared segment.

### Russian-title overlap scan

The rule restates W20's unchanged. It follows the W15 criterion and classes, the W16 class S and the coordinator's
ruling that class O is out of wave scope. The pool is every Russian word title in the candidate (4,882 existing
and 60 new, 4,942); word meaning quizzes draw only on word titles, so kanji titles are out of scope. A title is
split into segments at «;» outside parentheses; each segment is trimmed and lower-cased, with ё folded to е. Words
are runs of Cyrillic or Latin letters. Each new title is compared with every other word title:

- **S**: the two titles share an exact segment.
- **E**: the two whole-title word sets are equal.
- **A**: one whole-title word set is a proper subset of the other.
- **B**: a bare segment of the new title (its parenthetical removed) occurs at word boundaries inside a «…» span on
  a body line of an existing word card, and the pair is not already S, E or A.
- **R** (reverse B): a whole «…» span on a body line of a new card equals a bare segment of an existing title,
  and the pair is not already S, E, A or B.
- **O**: the titles share a word outside the stop list W20 gives. Not adjudicated.

The adjudication criterion is W20's: a flagged pair needs a direct guard when an unqualified segment of one label
correctly translates a sense the other card teaches or its pinned dictionary entry lists; a qualifier that
excludes the sense, a marked function or a shared English gloss alone does not count. A pair passes when
`quiz_exclusions` guards it on either side; a pair that is a curated distractor on either side is a conflict. New
guards go on the new card only, as documented Russian-only exclusions. The scan is a search aid for shared Russian
wording, not proof that every semantic overlap was found.

On the revised learner revision the scan finds 464 pairs, 104 guarded and 360 unguarded, and no conflict. Every
guard sits on the new card: 90 rows rest on target exclusions and 14 on Russian-only ones. (On the first learner
revision it found 468 pairs, 103 guarded and 365 unguarded; the resolution lists the changes.)

| Class | Guarded (target + Russian-only) | Unguarded |
|---|---:|---:|
| S | 18 (14 + 4) | 0 |
| S and A | 6 (6 + 0) | 0 |
| S and E | 2 (2 + 0) | 0 |
| A | 11 (10 + 1) | 8 |
| B | 17 (14 + 3) | 45 |
| R | 32 (28 + 4) | 71 |
| O (not adjudicated) | 18 (16 + 2) | 236 |

All class S pairs are guarded. 14 are target exclusions: 付近/周り, 周辺, 辺 and 辺り; 俄/急 and 突然; 元々/本来;
先程/最近; 分類/区分 and 整理; 可決/承認 and 賛成; 咥える/含む; and 増やす/足す. The other four are new Russian-only
guards: 先程/このあいだ, 分解/検査, 問い合わせ/請求 and 増やす/寄せる. The six S-and-A pairs (付近/近所, 便所/お手洗い,
分解/分析, 友好/友情, 命ずる/命じる and 国王/王) and the two S-and-E pairs (付近/近く and 先程/さっき) are target
exclusions. Ten guarded A pairs are target exclusions (何々/何, 例える/比べる, 便箋/紙, 全身/体, 公害/害, 和服/服, 和英/
字引, 辞典 and 辞書, and 夕日/太陽); the eleventh, 受験/参加, is Russian-only.

W22 adds 14 **Russian-only exclusions** on 10 new cards. All ten target cards already declare
`quiz_exclusions`, and each guard is appended after the target list. The client treats an exclusion as symmetric
for the pair; it is not transitive ([format reference](../content-format-reference.md)). Line numbers are those
of the revised learner revision for new cards and of the base for existing ones.

| Card | Exclusion | Status | Evidence |
|---|---|---|---|
| 先程 | このあいだ (S) | required | このあいだ's title «на днях; недавно» shares «недавно» with 先程's title. |
| 先程 | ばかり (R) | required | ばかり's title includes the segment «только что (сделал)», the sense of 先程's «только что»; ばかり's own `quiz_exclusions` already list さっき. |
| 先程 | 近頃 (B) | conservative, UNVERIFIED | 近頃 line 16 glosses it «в последнее время; недавно; в наши дни», and its card excludes 最近 and このごろ. 近頃 names a recent period rather than a moment, so the guard is not proven necessary. |
| 分解 | 検査 (S) | required | Both titles contain the bare segment «анализ». |
| 問い合わせ | 請求 (S) | required | Both titles contain the bare segment «запрос». |
| 増やす | 寄せる (S) | required | Both titles contain the bare segment «прибавлять»; 寄せる's is a correct gloss of one of its senses. |
| 増やす | 広める (B) | required | 広める lines 16–18 teach «расширять, увеличивать охват», and the target's evidence (`docs/n2-vocabulary-batch-sources/batch-72.json`, `entryFamilies.1278460`, sense 2) lists broaden, extend, widen and enlarge; 増やす's bare segment «увеличивать» translates that sense. Added after review 001. |
| 命ずる | 言い付ける (B) | required | 言い付ける line 16 teaches «велеть или приказать», and 命ずる line 16 glosses it «приказать, велеть кому-то что-то сделать»; 命ずる's title segment «приказывать» therefore translates a sense 言い付ける teaches. |
| 受験 | 参加 (A) | conservative, UNVERIFIED | 参加 «участие» is contained in 受験's «участие в экзамене» (受験 line 16); taking an exam is a kind of participation, but a learner may not read the bare label that way. |
| 原始 | 開始 (R) | conservative | 原始 line 16 glosses the whole word's first sense as the beginning or origin of things (JMdict 1261500 sense 1), and line 25 explains its component 始 as «начало»; 開始 «начало; запуск» names the start of an activity, not an original state. |
| 利害 | 興味, 関心 (R) | conservative, UNVERIFIED | 利害 line 31 explains its «интересы» as gains and losses; 興味 and 関心 both have «интерес» as their titles. Russian «интерес» covers both senses. |
| 在学 | 教育 (O) | conservative, UNVERIFIED | 在学 «обучение в учебном заведении» and 教育 «образование; обучение» share «обучение»; 在学 names a student's status, not the teaching. |
| 助かる | 安心 (O) | conservative, UNVERIFIED | 助かる line 35 glosses the relief of being helped; 安心 «спокойствие; облегчение» shares «облегчение». |

The test is **pairwise**; it neither generates transitive exclusions nor clears every semantic overlap in uncurated
pools. Other comparisons did not need a new exclusion:

- **Already excluded at the target.** Besides the S, S-and-A, S-and-E and A pairs above, 14 B, 28 R and 16 O
  pairs are among the target exclusions, including the O pair 便所/トイレ.
- **Spurious A pairs.** The eight unguarded A pairs share a word only inside a fuller label: 先程/何, 全身/みんな and
  皆, 分数/数学, 南北/北 and 南, 原始/状態, and 同格/文法. None teaches the other's sense.
- **Kept apart by meaning.** The 45 unguarded B pairs find a new label inside a narrower phrase, a contrast or a
  kanji gloss on an existing card. By card: 先程 7, 付近 6, 増やす 6, 可決 4, 分かれる 3; 2 each for 中途, 便所, 公正,
  口実, 命ずる and 国王; and 1 each for 人文科学, 元々, 分解, 判事, 南北, 同格 and 和英. For example, 回り line 37 is
  about 周り, and 付近's other B pairs (中心, 円周, 近い, 遠く, 隣) use «поблизости» or «окрестности» as contrasts; the
  先程 rows このごろ, 昔, 昨日 and 近代 mention 最近, 先月 has «на днях» only in an example and 途端 denies «только что»;
  the 増やす rows プラス, 合計, 差し引き and 引き算 mention 足す, 加速 is a kanji gloss and 減らす an antonym; the 可決 rows
  反対, 応援 and 投票 mention 賛成, and 需要 names the homophone 受容. 判事 is qualified apart from 審判, 南北 from 東西,
  和英 from 英和 and 国王 from 王女 and 王子 by direction or role.
- **Contrasts on the new card.** The 71 unguarded R rows quote a contrasting or explanatory label on the new card:
  kanji or component glosses, antonyms, homophones (伝記/電気), and generic verbs or place words. By card: 入社 6,
  例外 5, 剃る 5, 分解 4; 3 each for 人差し指, 便所, 内科, 南米, 名物, 命ずる and 咥える; 2 each for 乗車, 人通り, 付近,
  伝記, 全集, 可決, 吹雪, 商社 and 夕日; and 1 each for twelve other cards.
- **Considered without a guard.** 便所/御手洗 (B): 御手洗 «место омовения (в святилище)» names a shrine basin, and
  the target already guards 便所 against トイレ, お手洗い and 手洗い. 咥える/加える are homophones. 全集 «полное собрание
  сочинений; собрание в серии» shares «собрание» with 会合, 集会 and 議会 only through Russian polysemy. 判子 «личная печать; штамп» is qualified apart from プリント and 印刷. 言付ける
  is not guarded for 命ずる because its title is about passing on a message. 分かれる/枝 stays unguarded by the
  coordinator's ruling.
- **Observed, not adjudicated.** 236 unguarded class O pairs only share a word.

The front matter of every `kanji/` and `words/` card present at both the base and the target was parsed for a
field naming a cohort word; none does. Of the 5,858 base files scanned (all present at the target; 544 of them CRLF
at the target), none links a cohort word. At the target 25 cards absent at the base name a cohort word in their quiz
lists: 中間, 伯仲, 個所, 優劣, 允可, 免れる, 分岐, 勅令, 名称, 呉服, 天皇, 弊害, 披露, 搭乗, 暴露, 朱印, 皇帝, 芳しい, 芳香,
親睦, 解剖, 託す, 諮問, 逝去 and 香る. They stay absent.

These are scoped comparisons, not an exhaustive clearance of every possible distractor or a device test.

## Quiz and navigation decisions

倣 keeps its narrowed `quizOnyomi` (ホウ) until 模倣 exists. No quiz reading or exclusion is restored, and no link
is deferred.

Absence prose. All 5,858 `.md` and `.json` files under `words/`, `kanji/`, `grammar/`, `articles/`, `counters/`,
`reading/` and `curriculum/` at the base were searched case-insensitively for the ticket's 13 absence markers
(«пока нет», «ещё нет», «еще нет», «пока отсутств», «не включ», «нет отдельн», «отключ», «здесь нет», «не добавлен»,
«появится», «отсутству», «нет карточ» and «пока не»): 397 marker lines, none naming a cohort word (a word, or the
stem of a path, containing a cohort word). The 60 learner files contain two marker lines, and neither is an absence
claim: 吹雪 line 19 «…пока не утихнет вьюга» is a temporal clause, and 人文科学 line 33 is not about a missing card.
No new learner prose says a card or question is absent or disabled.

## Proposed accounting, not yet acceptance

The ledger is unchanged at this stage. On acceptance it would grow from 6,808 to 6,868 records: 60 new records and
no updated one.

- **Omitted optional links: unchanged at 587 on 404 records.**
- **Omitted quiz readings: unchanged at 1 value on 1 record** (倣 ホウ).
- **Omitted exclusions: unchanged at 19 pairs on 12 records**: 司 (監, 督), 奨 (督), 循 (応), 盆 (器, 盤), 系 (隊),
  堪 (抵), 徳 (義, 功, 援), 恩 (謝, 義), 激 (摩), 索 (偵), 耐 (忍, 抗, 抵) and 製 (創).

No base gap was found: no target link to a cohort word was missing from the base records' omissions.

Acceptance and progress require separate evidence. The acceptance revision
`df10e4b548d9b09a55f15833868fdc3219a86598` records these counts: 60 new records, each with `sourceCommit`
`d63eadfa`, W22 evidence and a W22 adaptation note, and no change to any existing record. The checker's `--ledger`
run on that revision reports no errors, and its output ([closure final](w22-closure-final.json)) equals candidate 002
apart from `revision` and `verifiedLedger`. [Validation 002](w22-author-validation-002.json) records the audit and the
negative control: the same `--ledger` run on `9ef73d70`, before acceptance, fails with 60 missing-record errors.

## Byte proof and its limits

The [status register](w22-status-edits.json) is empty: W22 rules no line edit, and the checker pins its raw hash.
The [checker](w22-closure-check.py) reads the pinned English and Russian commits from Git. For each cohort lesson it
requires the target metadata apart from title and `quiz_exclusions`, `quiz_exclusions` equal to the target list
followed by only the listed Russian-only guards, the target's outbound destinations, the target's example/reading
fragments in text, separator and order, and every Japanese run of the target body. A cohort lesson already present
at the base is an error, and so is any other changed runtime path.

```text
python -X utf8 -B docs/translation-batches/w22-closure-check.py --revision 9ef73d707c165afa0074d697f224714c1a683bd7
python -X utf8 -B -m unittest discover -s tools -p test_w22_closure.py
```

Default mode verifies the candidate bytes, **not** the ledger. `--ledger` additionally compares each new record's
omission fields and hashes with the source and the present destinations, including empty fields, requires an
accepted complete record with W22 evidence and a W22 adaptation note, and rejects a change to any other record. Both
candidate outputs have no errors (exit 0): 60 author; candidate 001 counted 120 fragments with the inherited
pattern, and candidate 002 counts 121 with the W22 pattern that also accepts closing quotation marks. Counts and byte equality do not establish that
a gloss is correct.

The 18 fixture tests pass with the unmodified checker (SHA-256
`3e3861fc72369aedcd4860aaaf2cd32ead023df0c56b3e0090dae66518de4211` at `aa770e14` and `9ef73d70`). On the first revision, with 17
tests and checker SHA-256 `03eaf0f8c2137f58fe5e9c39d2ae00e3323345abdc41f79f93ba6dd65c7c755c`, campaign 003 ran 91
single-site mutants at `bb48159`: each `expect` condition replaced with `True` (25), each `errors.append` dropped (10), and each named
semantic guard removed (56), including the exit status and the pinned register hash. None survived.
[`w22-mutation-sites-001.json`](w22-mutation-sites-001.json) lists each mutant with its checker line, the mutation
and the test methods it fails. Nine mutants raised a test error; six of them were killed only by test errors, so
those paths fail closed. Sixteen of the 17 test methods kill at least one mutant. The footer test kills none because
no mutant touches the last line, `raise SystemExit(main())`. Two supplementary footer mutants were each killed. The
campaign is not exhaustive. The CLI tests call `main` with an injected loader and with patched Git object reads;
only the invocation above exercises real Git.

After review 001, campaign 002 on `aa770e14`, whose checker and tests `9ef73d70` keeps byte-identical, reran the same 91 mutants with sites moved to the revised lines, plus
two semantic mutants for the new fragment lines: the inherited pattern without closing quotation marks, and the card
body without CRLF normalization. None of the 93 survived, and the two footer mutants were again killed, so each of
the 18 test methods kills at least one mutant.
[`w22-mutation-sites-002.json`](w22-mutation-sites-002.json) records it.

The W8–W21 checkers are historical receipts, not forward-compatible W22 gates. Each returned exit 0 with zero
errors on its own accepted tree, and W12–W21 also with `--ledger`: W8 `c9042d017c509e9e34b09b75ab365998936f913a`,
W9 `0d2a21d268687a5ecb7dc62acc0657e8adb1a287`, W10 `d9381479af052f59cfc39da44b4c87484baa3412`, W11
`8364ea0a24af1194fdae97db2fff7f0d808480eb`, W12 `1ea9a086ddee149ac23b7a4b034e702bd39d637f`, W13
`84f30c232864b979f6dd3ed8c51e6ff829963c9b`, W14 `88b00032bb52a06d598b63d04fef60570de1d2b6`, W15
`56344ff8bd78a56812118c99906233dbaec83056`, W16 `4e3af28c5b26a4c335597fda45fb1bd300f8d798`, W17
`8ce19763d6d6019fa3e8465cdbaa92b496684346`, W18 `0816548a1fdd8c7cda256a8afe8b308f16cd02ce`, W19
`1bf9f9fe66a887528f7d8c135581624527e5f535`, W20 `17c884907303383ae9514a2446ff9e82f369ceb1` and W21
`d0286c14b5afbff5b25ccc30ca93db899992a4b3`. For W8–W10 the replay checked out each accepted tree with
`core.autocrlf=false` and, for the live run, wrote the historical checker's own blob into a learner-revision
checkout. W11 accepts only `--revision` and prints its report to standard output. Their live results on the first
learner revision `bb48159` are informational and were not rerun on the revised revisions, because later waves changed cards they covered or added files outside their
scope.

| Checker | Errors | Kinds |
|---|---:|---|
| W8 | 8 | wrapper or target-count mismatch (糸, 仮名, 四角, 改造, 消防署, 温泉, 農村, 鉄橋) |
| W9 | 18 | 16 wrapper or target-count mismatches; dropped cohort word authored (わざわざ); card linking it edited (わざと) |
| W10 | 1086 | 1,079 changes outside the W10 scope; 6 wrapper mismatches (普及, 硬貨, 総額, 課税, 諸島, 銅貨); 挙 restoration metadata differs |
| W11 | 1 | 催 bytes differ after unwrapping |
| W12 | 929 | 919 unexpected runtime changes; 10 unlisted byte changes (勧, 執, 揚, 混, 湿, 稚, 筋, 納, 恩恵, 訓練) |
| W13 | 899 | 896 unexpected runtime changes; 3 unlisted byte changes (司, 系, 級) |
| W14 | 756 | 739 unexpected runtime changes; 12 unlisted byte changes; distractors differ and replaced distractor available, 2 each (極, 製); outgoing destinations differ (極) |
| W15 | 697 | 692 unexpected runtime changes; 5 unlisted byte changes (凝, 張, 極, 激, 耐) |
| W16 | 511 | 482 unexpected runtime changes; 11 unlisted byte changes; distractors differ, replaced distractor available and outgoing destinations differ, 6 each (憎, 派, 浴, 皮, 築, 領) |
| W17 | 434 | 433 unexpected runtime changes; 1 unlisted byte change (派) |
| W18 | 129 | unexpected runtime changes (121 cards, 8 articles and grammar files) |
| W19 | 161 | changes outside the W19 scope: 123 runtime files, 2 articles, `grammar/basic-particles.json`, and the W20–W22 records, checkers and tests |
| W20 | 65 | the 60 new lessons, 4 articles and `grammar/basic-particles.json` (W21 runtime) |
| W21 | 63 | the 60 new lessons and the W22 checker, register and test |

On the acceptance revision `df10e4b5` the live counts are the same except W19 (172) and W21 (74). Each gains exactly
11 errors and loses none: one per W22 record file added after `bb48159`, each reported as a change outside that
wave's scope. [Validation 002](w22-author-validation-002.json) lists the counts and the files.

All 15 closure test modules (W8–W22, 190 tests) pass on `9ef73d70` and on `df10e4b5`, each time within the full suite
of 317 tests. No
historical checker or signed receipt was modified. None of these measurements demonstrates device behavior or
release readiness.

## Deviations and English observations

- The learner commit was amended from `7d868df` to `bb48159` before any push. Mutation campaigns 001 and 002 ran on
  the superseded revision (checker SHA-256 `93e52a65…`); campaign 003 on `bb48159` is the one recorded here.
  Campaign 001 did not separate failures from errors.
- The working adjudication note listed 12 Russian-only values while the first commit carried 11; a recheck of the B
  and R rows added ばかり and 近頃 to 先程 and reached the 13 recorded here, recounted from the card bytes.
- The overlap rule above was written down only in this record, after the scan had run, not declared before it as
  the coordinator asked. It restates W20's rule unchanged.
- The target's exact English collision 便所/トイレ is not an exact Russian collision; it is a class O pair guarded
  by the target exclusion. (The first version of this record called it class S; review 001 corrected it.)
- The absence and inbound scans covered 5,858 base files, more than W20's 5,796, because W20 and W21 added files.
- W11's checker has no `--output` option, so its replay was read from standard output.
- The independent reviewer rechecked the records commit `22518035` in recheck 002. It did not recheck the records-only
  commit `929ae50b` (the recheck record), the acceptance commit `df10e4b5` or the commit adding validation 002 and
  this acceptance text; these are checked by script and, before merge, by the self-review, not by the independent
  reviewer.
- No English observation: no target inconsistency was found in this wave's scope.

No ordinary Russian entry, release, media, device or checkpoint authority is claimed.
