# W15 recheck 002 findings: author dispositions

2026-12-07 · The [coordinator ruling](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7467321932) closes the open items of [recheck 002](w15-words-independent-recheck-002.md). That recheck read records commit `ccdfea7ed49e4cab1880e86d9f0ee630bd7767a0` with learner bytes `2d1dd56e3fbe664d1a621aadb0f75a3667b3eef2`. Learner commit `1dfd6d6df1f14982a434d210c0d08bece5210f8d` changes only line 9 (`quiz_exclusions`) of five new word cards. Commit `1b5da32b5f0c99eb6123932ce4ee60129a9e4e28` extends the checker, adds one test and adds [candidate output 004](w15-closure-candidate-004.json) and the regenerated manifest.

[Resolution 001](w15-words-review-resolution-001.md) and the other earlier records are left unchanged. Where they conflict with this record, the corrections below apply. The [status register](w15-status-edits.json) still describes the current bytes, and the checker still pins its SHA-256, `245f97501fa532c4fa60cd1d2c201a3997797591c6c48673f7ba38a15f886ac6`.

## Corrections to resolution 001

| Line | Decision now | Evidence |
|---|---|---|
| 40: ひとまず against まだ | Withdrawn; recheck finding F7 is adopted. `words/ひとまず.md:9` adds まだ. The decline against バイバイ stands. | The decline checked only まだ's negative «пока не». In reverse, bare «пока что» also means «до настоящего момента и сейчас» ([ru.wiktionary «пока что»](https://ru.wiktionary.org/wiki/пока_что), sense 2). That fits affirmative まだ: `words/まだ.md:16` and `:18`, and `:22` says that まだ itself does not mean «не». Digital Daijisen まだ, adverb 3: 「前からの状態がその時まで続いているさま」 ([weblio](https://www.weblio.jp/content/まだ)). No equivalence of the Japanese aspectual meanings is claimed. |
| 46: どっと against ばったり | Withdrawn; recheck finding F6 is adopted. `words/どっと.md:9` adds ばったり. | The decline checked only ばったり's qualified segments. In reverse, どっと's bare «внезапно» fits ばったり's abrupt cessation: `words/ばったり.md:16–17`, the example at `:23`, 連絡がばったり途絶えた, and pinned JMdict 1632430 senses 1–3, cited at `:37`. Digital Daijisen ばったり 3: 「続いていた物事が急に途絶えるさま」 ([weblio](https://www.weblio.jp/content/ばったり)); [ja.wiktionary](https://ja.wiktionary.org/wiki/ばったり), sense 3: 「急に途絶えるさま」. ばったり's existing guards against 突然 and 急に corroborate the pair but do not prove it. EN `d63eadf` has no such pair. |
| 47: 儲ける against もらう, 受け取る, 受ける and いただく | Adopted under the ruling. `words/儲ける.md:9` adds all four after the target's list. The "English get" reason is withdrawn. | Each of the four labels begins with bare «получать», which 儲ける's segment «получать прибыль» contains. The target's list already guards 得る «получать; приобретать». |
| 50: ばね against 力 | Adopted under the ruling. `words/ばね.md:9` adds 力. The "English force" reason is withdrawn. | 力's label begins with bare «сила», the head noun of ばね's «движущая сила». |
| 54: まもなく against まさに and 今にも | Adopted under the ruling. `words/まもなく.md:9` adds both. | The open question was the reverse use of まもなく's bare «скоро», "in the near future" ([ru.wiktionary «скоро»](https://ru.wiktionary.org/wiki/скоро)), against their imminent senses. Digital Daijisen まさに 3㋑: 「ある事が実現しそうだという気持ちを表す語。今にも。」 ([weblio](https://www.weblio.jp/content/まさに)); 今にも: 「目前に何かが起こりそうなさま。」 ([weblio](https://www.weblio.jp/content/今にも)). Both cards already guard もうすぐ, and the batch 58 and 62 citations in line 54 stay accurate. |

Line 53 (まもなく against 近い and 今度) stands. These are conservative label protections under the ruling, not claims of Japanese synonymy, not transitive inferences and not a study of quiz necessity.

## The 35 hits in existing card bodies

This table replaces line 55's blanket claim. Under ruling item 2 it adds no new judgment: each disposition is the one the author recorded before the ruling, and each context was re-read at `1dfd6d6d…`. A row names a segment of the new card's label that occurs on that line of the existing card. Rows 9 and 10 are now guarded under the ruling and row 11 since resolution 001; the other 32 stay unguarded. The 35 are the scan's 41 body-only hits minus six settled at title level: どっと against ふと and 全般 against 大体 are guarded, and lines 51–52 of resolution 001 decline 凌ぐ and 凌駕 against 優秀 and 的 against 目的 and 目印.

| Row | New card | Existing card and line | Segment | Disposition |
|---|---|---|---|---|
| 1 | どっと | `words/すっと.md:36` | «внезапно» | glosses 急に |
| 2 | どっと | `words/だんだん.md:27` | «внезапно» | glosses 急に, in a contrast |
| 3 | どっと | `words/偶然.md:35` | «внезапно» | glosses 突然, in a contrast |
| 4 | どっと | `words/徐々に.md:29` | «внезапно» | glosses 急に |
| 5 | どっと | `words/急速.md:34` | «внезапно» | glosses 急に; lines 34–35 contrast it |
| 6 | ひとりでに | `words/独立.md:24` | «сам по себе» | glosses the kanji 独 |
| 7 | ほどく | `words/溶く.md:37` | «развязывать» | glosses 解く |
| 8 | ほどく | `words/結ぶ.md:33` | «развязывать» | glosses ほどく itself, named as the antonym |
| 9 | まもなく | `words/まさに.md:29` | «скоро» | glosses もうすぐ; now guarded under the ruling |
| 10 | まもなく | `words/今にも.md:29` | «скоро» | glosses もうすぐ; now guarded under the ruling |
| 11 | まもなく | `words/近く.md:45` | «вскоре» | a sense of 近く; guarded since resolution 001 |
| 12 | まれ | `words/希望.md:35` | «редкий» | the component 希; the line says the word does not mean it |
| 13 | 儲ける | `words/損得.md:18` | «получать прибыль» | lines 16–18: 損得 is a noun, not this verb |
| 14 | 全般 | `words/半分.md:24` | «целое» | glosses 全体, in a contrast |
| 15 | 全般 | `words/部分.md:34` | «целое» | glosses 全体 in 〜の部分 |
| 16 | 励む | `words/務める.md:33` | «стараться» | glosses 努める |
| 17 | 勧告 | `words/指導.md:36` | «совет» | glosses 助言, a part of 指導 |
| 18 | 勧告 | `words/紹介.md:39` | «рекомендация» | glosses 推薦 |
| 19 | 取り入れる | `words/作物.md:16` | «собирать урожай» | glosses 収穫する |
| 20 | 取り出す | `words/入れる.md:27` | «вынимать» | glosses 出す |
| 21 | 取り出す | `words/思い出す.md:29` | «вынимать» | glosses the component 出 |
| 22 | 取り出す | `words/戻す.md:36` | «вынимать» | glosses 出す |
| 23 | 吊る | `words/おかけください.md:32` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 24 | 吊る | `words/掛け算.md:32` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 25 | 吊る | `words/浴びせる.md:36` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 26 | 吊る | `words/腰掛ける.md:40` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 27 | 吊る | `words/追い掛ける.md:30` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 28 | 吊る | `words/通り掛かる.md:32` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 29 | 吊るす | `words/おかけください.md:32` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 30 | 吊るす | `words/掛け算.md:32` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 31 | 吊るす | `words/浴びせる.md:36` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 32 | 吊るす | `words/腰掛ける.md:40` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 33 | 吊るす | `words/追い掛ける.md:30` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 34 | 吊るす | `words/通り掛かる.md:32` | «вешать» | glosses 掛ける or the kanji 掛, not this card's own word |
| 35 | 塞がる | `words/開く.md:37` | «закрываться» | glosses 閉まる |

## Guards added under the ruling

Learner commit `1dfd6d6df1f14982a434d210c0d08bece5210f8d` adds nine values to line 9 of five new cards, after each card's existing list:

| Card | Added | Basis |
|---|---|---|
| どっと | ばったり | F6; line 46 above |
| ひとまず | まだ | F7; line 40 above |
| まもなく | まさに, 今にも | line 54 above |
| ばね | 力 | line 50 above |
| 儲ける | もらう, 受け取る, 受ける, いただく | line 47 above |

儲ける had no Russian-only guard before, so W15 now declares 36 Russian-only pairs on 17 cards: the five in the reconciliation, the four from F1–F4, the 18 from the author's scan and these nine. Commit `1b5da32b5f0c99eb6123932ce4ee60129a9e4e28` adds them to `RU_ONLY_EXCLUSIONS` at `w15-closure-check.py:28–36`; the comment at `:25–27` cites both resolutions. No card outside the cohort is edited, and no learner prose changes.

## Other corrections

- **Line 61:** "27 pairs on 16 cards" is now 36 pairs on 17 cards, listed at `w15-closure-check.py:28–36` rather than `:27–33`.
- **Lines 19 and 89:** the entry point is now at `w15-closure-check.py:225–226`. `tools/test_w15_closure.py:406–413` adds `test_script_entry_point_exit_status_matches_main_result`. It runs the checker's footer with `main` returning 0 and then 1 and asserts the exit status, so the clean exit-0 path now has a unit test. Red-green run: a footer of plain `main()` fails three tests (the old entry test and both subtests of the new one), and `main(); raise SystemExit(1)` fails one (the new test, result 0). The restored checker's SHA-256 is `094afd2451da381a4c63b6f7b604a25509a1e88726c157235a610c12af0485ac`.
- **Line 91:** recheck 002 is done and recorded with this file. Recheck 003, limited by ruling item 4, is pending.

## Author verification

On `1b5da32b…` with Python 3.13.14:

- The W15 checker on learner revision `1dfd6d6d…` exits 0 with no errors over 78 records: 55 authored, 10 restored, 8 wrapper-only and 5 whole reconciliations. Its output is [candidate output 004](w15-closure-candidate-004.json). Against [candidate output 003](w15-closure-candidate-003.json), only the revision and the `ruOnlyExclusions` and `ruRaw` fields of the five changed records differ.
- Negative control: the same checker on `ccdfea7e…` exits 1 with exactly five errors, one for each of どっと, ばね, ひとまず, まもなく and 儲ける.
- All 198 unit tests pass, including the 16 W15 tests. `tools/validate.py` reports 0 errors.
- The manifest, generated twice, is byte-identical (SHA-256 `377e5d0bfa177abd9a50666f370308c841177f429c49f656c3986f1654ef034a`). Its contentVersion moves from `d444517a6c7d07b4` to `34d6e4b7846e1b0a`, and only the five cards' entries change.
- The archive budget after generation passes: 6,497 files, 6,506 entries and 19,176,987 retained bytes, 99 more than in [author validation 002](w15-author-validation-002.json).
- The mutation campaign was not rerun. The checker's logic is unchanged: only its `RU_ONLY_EXCLUSIONS` data and one test changed, and the test's red-green run is above.

## Residuals for the program audit

The author re-implemented line 24's rule as a search aid; the original script was not kept. Labels are split into segments at «;» outside parentheses and into lower-cased Cyrillic and Latin words. A pair is in class E when the two token sets are equal, A when one is a proper subset of the other, and B when a bare segment of the new label is quoted on a body line of the other card. Class O is the rest: the title token sets share a word outside the stop list and neither contains the other. At `1dfd6d6d…` the scan finds 43 E, 70 A and 107 B rows, including all 85 hits of the original scan. It did not flag どっと against ばったり, which recheck 002 found by meaning, so it is not exhaustive.

Under ruling item 3 the O class is outside W15's scope, and W15's coverage stays the E, A and B classes. These residuals go to the program-level quiz-overlap audit without a W15 disposition:

- **O:** 126 unguarded rows, 123 ordered pairs (121 unordered) on 23 new cards. At `ccdfea7e…` there were 127 rows and 124 ordered pairs; the ruling's 124 counts ordered pairs. The rows stay in the private run directory and are not committed.
- **E:** none unguarded.
- **A:** 30 unguarded rows, 29 pairs on 16 cards. Resolution 001 names four of them, at lines 40, 45, 48 and 49. The other 25 have no recorded disposition:

- こらえる against 感情: «сдерживать (чувства)» and «чувства».
- ひとまず against 何: «пока что» and «что».
- ひとまず against 時: «на первое время» and «время».
- ひとまず against 時間: «на первое время» and «время».
- まあまあ against ああ: «так себе» and «так».
- まあまあ against そう: «так себе» and «так».
- まごまご against いらっしゃる: «быть в растерянности» and «быть».
- またぐ against そして: «пролегать над (о мосте и т. п.)» and «и».
- またぐ against 上: «пролегать над (о мосте и т. п.)» and «над».
- むく against 歯: «обнажать (зубы)» and «зубы».
- 且つ against はあ: «а также» and «а?».
- 儲かる against いらっしゃる: «быть прибыльным» and «быть».
- 全般 against まとまる: «целое» and «складываться в целое».
- 全般 against 一体: «целое» and «единое целое». Queued for a re-check that was not completed before the ruling.
- 全般 against 体系: «целое» and «упорядоченное целое».
- 全般 against 国家: «целое» and «государство (как политическое целое)».
- 全般 against 整数: «целое» and «целое число».
- 全般 against 統一: «целое» and «объединение в одно целое».
- 凝らす against 苦心: «вкладывать старания» and «старания». Queued for a re-check that was not completed before the ruling.
- 凹む against 倒れる: «падать духом» and «падать».
- 凹む against 落ちる: «падать духом» and «падать».
- 呼び出す against 資料: «вызывать (данные, функцию)» and «данные».
- 塞がる against いらっしゃる: «быть перекрытым» and «быть»; «быть занятым» and «быть».
- 的 against 中央: «центр внимания» and «центр».
- 的 against 真ん中: «центр внимания» and «центр».

- **B:** 47 unguarded rows, 44 pairs on 17 cards: the 32 unguarded hits in the table above, four pairs resolution 001 declined at title level, and eight rows the re-implemented scan adds. The author's dispositions of the eight, recorded before the ruling:

- 励む against 励ます, `words/励ます.md:26`: a contrast between the two verbs.
- 取り入れる against 取り出す, `words/取り出す.md:29`: names the opposite.
- 取り出す against 推薦, `words/推薦.md:33`: glosses 選ぶ.
- 取り出す against 比べる, `words/比べる.md:37`: glosses 選ぶ.
- 吊る against 呼び掛ける, `words/呼び掛ける.md:25`: glosses 掛ける.
- 吊るす against 呼び掛ける, `words/呼び掛ける.md:25`: glosses 掛ける.
- 呼び出す against 与える, `words/与える.md:44–47`: qualified.
- 呼び出す against 及ぼす, `words/及ぼす.md:41–44`: qualified; the body line warns against the substitution.

## Observations, not acted on

- 一応 «пока что; …» has no guard against まだ. That pair is outside the cohort and goes to the program audit.
- EN `d63eadf` has no direct pair for 凹む and 塞ぐ or for どっと and ばったり.
- A Japanese example of involuntary motion would strengthen ひとりでに against 思わず; the guard stands without it.

## Limits

- The scan is a search aid for shared Russian wording, not proof that every semantic overlap was found.
- The guards are conservative label protections. They rest on taught and dictionary senses, not on a frequency or quiz-necessity study.
- The web dictionary pages were read on 2026-12-06 and 2026-12-07.
- There was no device or native-reader run.
- The ledger figures stay proposed until acceptance. Recheck 003 is pending.
