# W9: 52 word lessons and inbound navigation

2026-12-05 · [Wave #159](https://github.com/stop-cran/learning-japanese-ru/issues/159) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

RU baseline: `c9042d017c509e9e34b09b75ab365998936f913a`.
EN target: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
The author read immutable Git objects, not an English checkout. Later English
changes are outside this wave. This document currently describes an **unaccepted
author candidate**; independent review and source-acceptance records follow
separately. There were no earlier drafts for these words, so no prior review
covers any of these bytes.

## Cohort and decisions

All 52 decisions are **change**: author a new Russian lesson against the target,
retain its Japanese metadata, readings and source examples, and keep every
source `quiz_exclusions` entry (all 149 occurrences name an available RU word).
[The intake](w9-words-intake.json) binds each lesson to its raw source and Russian
hashes and lists its source title, Russian title and exclusions. No lesson has image,
scene, audio or curated-distractor metadata, and none omits an optional link: the
cohort was selected so that every outbound link exists in RU.

`お願いします えっと カセット 仮名遣い 子孫 かじる オーバーコート 三角 冷ます 刺さる
包帯 円周 姓 おやつ あてはまる うどん おかげさまで お手伝いさん ごちそうさま せめて
なんとなく ねじ ぶつかる クーラー ブラシ 下線 不規則 並木 並行 主語 乾杯 仲直り 会館
内線 凍える 分布 刷る 割り算 募集 単数 各々 名所 含める 四つ角 四捨五入 団地 国立
園芸 夕刊 夜間 女房 からかう`

The checker finds all 107 source example sentences in the Russian lessons, in either
the target's layout or an equivalent one (the reading on the same line or on the
next indented line, ASCII or full-width parentheses). お手伝いさん has a single source
example in the target.

### Dated adjudication: わざわざ dropped (2026-12-05)

The dispatch listed 53 words. During authoring, the author found that the target's
`words/わざわざ.md` line 9 declares `quiz_exclusions: [わざと, せっかく]`, while
`words/せっかく.md` is absent at the RU baseline. わざわざ was therefore not
dependency-closed under the ticket's definition. The coordinator confirmed this and
ruled that the coordinator's sizing script had skipped word-card exclusions, so the
dispatch claim was wrong. The ruling:

- drop わざわざ; it goes with せっかく to a later word wave;
- keep `words/わざと.md` byte-identical to the baseline, including its tracking
  record (`sourceCommit` `6af98cb`, where わざわざ is plain text);
- record its one target link to わざわざ as a deferred inbound link
  (`deferredInboundLinks` in the intake and the reviewed-source receipt);
- do not add リットル or any other replacement word, and do not extend
  `omittedQuizExclusions` to word cards.

The wave is therefore **52 new lessons and 6 whole reconciliations, 58 cards**.

## Russian adaptations

Most English-dependent passages compare an English word or gloss. They were
re-explained in Russian terms, not translated literally. Examples:

| Lesson | Target passage | Russian treatment |
|---|---|---|
| お願いします | "wherever English has 'please'" | «везде, где по-русски стоит «пожалуйста»»; title «пожалуйста (вежливая просьба)». |
| 包帯 | English "dressing" is medical, not salad dressing | «Повязка» is only medical; the note explains that sense, not a salad homonym. |
| 乾杯 | English "toast" also means browned bread | Russian «тост» has the same bread sense; the exclamation is glossed «За здоровье!», «Будем!». |
| 単数 | English cat/cats inflection | Russian also inflects for number (кошка — кошки); Japanese nouns usually do not. The first example keeps its English word because the Japanese sentence is about that word. |
| 四捨五入 | decimals in examples | A Russian-only note: Japanese writes 12.4, Russian 12,4; Russian prose uses −1,5 and −2. |
| 分布 | 分配/配布 contrast | A Russian-only note: «распределение» also covers 分配 and 配布. |
| 国立 | "national" | Title «государственный (учреждённый государством)»: «национальный» is not the usual Russian institutional term. |
| 園芸 | "horticulture; gardening" | Title «садоводство; огородничество», since the target covers flowers, vegetables and fruit. |
| オーバーコート | "overcoat" | Title «пальто»; 外套 is described as a written-style Japanese word. |
| 内線, 名所 | "modifier-plus-head compound" | «определение стоит перед определяемым словом». |

Kana-only titles (おやつ, クーラー) do not repeat their reading in the heading.
No lesson changes a Japanese example, reading or metadata value.

## Russian quiz guards

Exact label and five-letter-stem scans compared all 52 new titles against all RU
word titles. These are direct pairs declared on the new card only, symmetric in the
client, never closed transitively:

| New card and title | Existing card and title | Shared answer and evidence |
|---|---|---|
| 下線 «подчёркивание; линия под текстом» | 強調 «подчёркивание; акцент» | Both titles contain «подчёркивание»; Ожегов: подчеркнуть — 1. провести черту под; 2. особо выделить. |
| 割り算 «деление (в математике)» | 区分 «деление; классификация» | The bare «деление» of 区分 also answers arithmetic division. RU 等分 already excludes 区分. |
| あてはまる «быть применимым; подходить под условия» | 適する «подходить (для чего-л.); годиться» | Both answer «подходить»; Daijisen glosses 当てはまる as 「うまく合う。適合する」 and 適する as 「よく合う」. |
| 刺さる «вонзаться; застревать (об остром)» | 挟まる «застревать (между); оказываться зажатым» | Both contain «застревать»; Daijisen glosses 挟まる with 「間に入って動かなくなる」. |

会館 is titled «здание для собраний; зал собраний» instead of adding a guard: the
author's first draft ended in «общественный центр», which overlapped センター «центр
(спортивный, торговый и т. п.); …». The final title is closer to the target's
"meeting hall; assembly hall".

Declined pairs:

- 女房/妻 share the full title «жена»; the app deduplicates identical full titles,
  and the target has the same identical "wife" without a guard.
- あてはまる/いい and あてはまる/適用 differ in sense (an evaluation, not meeting a
  condition) or in part of speech (the noun of applying).
- 名所/観光/見物, 分布/配る and 団地/住宅 keep the same noun/verb or place/activity
  relation that the target leaves unguarded.
- 単数/唯一: 単数 is the grammatical number, not "only; sole".
- 夜間/今夜/今晩/昨夜, 夕刊/刊行/発行, 国立/国家/官庁: the shared stem names a
  different referent.

## Existing cards and the mechanical closure proof

At the baseline, the target links cohort words from **69 existing RU cards**:
63 `reviewed-current` (38 words, 25 kanji) and 6 `source-changed`. わざと also links
the dropped わざわざ (above). The [read-only checker](w9-closure-check.py) reads raw
blobs through `ls-tree` and `cat-file --batch`. For the 63 closure-only cards it
strips the added wrappers, compares the result with the **exact raw baseline bytes**,
and checks each cohort destination's link count against the target. Result:
**63 cards, 92 added wrappers, all reversible, all counts equal.** It also verifies
that those cards had no earlier links to the cohort, so unwrapping cannot remove an
older link. This is a byte/link proof, not a new semantic review of 63 whole lessons.
`tools/test_w9_closure.py` exercises the checker on temporary repositories. Each of
its 16 guards was mutated in turn, and every mutation made the suite fail.

### Six whole reconciliations

The author read the complete target and Russian bodies of the six source-changed
cards and adopted each card's whole source delta from `6af98cb` to `d63eadf`.
Together they add **7 cohort links**:

| Card | Source delta | Russian change |
|---|---|---|
| kanji/姓 | distractors 性/妹/姉 → 女/母/安, with a new 女/母/安 note | Adopted, linking 女, 母 and 安; 姓 now links the new word lesson twice. |
| words/いじめる | a note on the spelling 虐める | Adopted; 虐 stays plain (absent). The lesson now links からかう. |
| words/お菓子 | links 菓子; 菓 described as fruit/confectionery; 子 as a Chinese-derived nominal ending | Adopted; links 菓子 and おやつ. 菓 stays plain (absent). |
| words/宜しく | links 宜 only | 宜 stays plain (absent). The lesson now links お願いします, which the target already linked at `6af98cb`. |
| words/直径 | links 径 only | 径 stays plain (absent). The lesson now links 円周, which the target already linked at `6af98cb`. |
| words/菓子 | fruit/confectionery and nominal-ending wording; historical fruit sentence with its Kotobank source | Adopted; links おやつ. 菓 stays plain (absent). |

Coupled correction in 菓子: the baseline said おやつ is «не обязательно сладкий».
The target, at both `6af98cb` and `d63eadf`, says the snack need not be
confectionery. RU now says «не обязательно состоит из кондитерских изделий». This
corrects an earlier translation imprecision; it is not a source delta.

Every Japanese example and reading in these six cards is kept as in the target,
and existing RU quiz exclusions are kept.

### Omission accounting

The proposed tracking delta on touched existing records is **19 additions** and
**23 removals** of per-card destination entries (not link occurrences). The new
lessons add no entries.

- **22 removals** close entries whose cohort link is now restored, on 20
  `reviewed-current` cards: 乾 仮 団 布 帯 房 捨 算 線(2) 芸 角(2) 遣 and the words
  ください さあ どうぞ 仮名 四角 少なくとも 扇風機 箒.
- **1 removal** is stale bookkeeping: `words/さあ.md` already linked あの at the
  baseline. This is a separate operation from restoring えっと on the same card.
- **18 additions** describe absent destinations not previously listed: 仲→仲良し,
  凍→冷凍, 刺→刺身/名刺, 包→包丁, 各→各自, 周→周辺, おかげ→the article
  `koto-wake-and-formal-nouns`, 氏名→氏, 蕎麦→麦, 薬缶→缶, 複数→複, 述語→述, and
  the reconciled いじめる→虐, お菓子→菓, 宜しく→宜, 直径→径, 菓子→菓.
- **1 addition is not an absent target**: `words/あてはめる.md` → `申し込む.md`. The
  already-reviewed RU adaptation replaces the target's English-only "apply for a
  course" comparison; 申し込む stays in its quiz exclusions. W9 only wraps あてはまる
  in that card and leaves its prose unchanged.

The intake lists 73 previously unlisted source-link omissions on 49 touched cards.
50 are cohort links now restored, 4 are restored by the reconciliations
(姓→女/母/安, お菓子→菓子), and 19 become the additions above. Historical records are
not rewritten; the current ledger is updated only after review.

## Byte domains and limits

The manifest file map grows from **6,064 to 6,116** paths (52 lessons), and 69
existing runtime files change. The generator's printed “6,121 files” also counts
three images and two scene catalogs. The local budget check reports 6,130 files in
its archive, 17,865,769 retained bytes and 0 listening-task media bytes. These
surfaces must not be conflated.

No English issue was found that needed a coordinator note in this wave.

No runtime option draw, native-speaker study, device test, paid media generation,
pilot-ref movement, ordinary RU activation or release acceptance is claimed.
Structural checks and hashes do not establish language correctness. Source
acceptance, current progress and checkpoint/release authority remain separate.

The next word wave can take わざわざ with せっかく, and リットル, 制作 and 味わう,
each of which W9 deferred because it is linked only from a source-changed card.
