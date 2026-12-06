# W13: 58 word lessons, 19 inbound links, and two quiz-reading restorations

2026-12-06 · [Wave #167](https://github.com/stop-cran/learning-japanese-ru/issues/167) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

This is the **author's initial candidate**, `48b2ee2cf0e8f5cab6ca1deaeb2ee01ce4d37018`, not an independent verdict. Its predecessor is RU `1ea9a086ddee149ac23b7a4b034e702bd39d637f`; the fixed EN target is `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The [intake](w13-words-intake.json) records the decision, source and candidate blob IDs, raw and LF-normalized hashes, titles, outgoing links and actual quiz exclusions for each of the 64 learner files. Source reads were from immutable Git objects.

## New lessons and Russian answer labels

All 58 words are **change** (author the whole Russian lesson); none was dropped. All 58 are N2 (`jlpt: 2`). They preserve 116 ordered Japanese example/reading blocks, the original source URLs and all 240 target `quiz_exclusions` occurrences. Every target kanji, word exclusion and outbound lesson link used by this cohort exists in the candidate. No new card declares curated distractors or image metadata. 激励, 励む, 励ます, 凌ぐ, 凌駕 and 勧告 are not in the cohort: their kanji dependencies are absent. リットル stays deferred to the counters/articles wave.

For each new word the intake points to its pinned JMdict entry family in an EN N2 batch source (`docs/n2-vocabulary-batch-sources/batch-NN.json`, `entryFamilies.<id>`, with the source file's raw hash). These are evidence for forms, readings and senses, not evidence of frequency or of every editorial comparison. The source's secondary dictionary links were preserved; this receipt does not claim a new visit to each external page.

Three exact full-title collisions involve the new Russian labels; each is adjudicated:

| Russian title | Words | Resolution |
|---|---|---|
| «фамилия» | 名字 / 姓 | Target exclusion 名字→姓 |
| «ложка» | さじ / スプーン | Russian-only exclusion さじ→スプーン |
| «знать; думать (скромно)» | 存じる / 存ずる | Russian-only exclusion 存じる→存ずる |

W13 adds five **Russian-only exclusions**, each on the new card only. The client treats an exclusion as symmetric for the pair; it is not transitive ([format reference](../content-format-reference.md)).

| Exclusion | Evidence |
|---|---|
| 存じる→存ずる | JMdict 1406140 and 1983710 carry the same humble "know; think" senses; the Russian titles are identical. |
| 信ずる→信じる | JMdict 1359070 and 1359040 are the same verb in two conjugation classes; both titles contain «верить». |
| 出迎え→迎え | JMdict 1338710 and 1253180 both cover meeting someone who arrives; the titles share «встреча прибывающ…». |
| さじ→スプーン | JMdict 1585630 and 1072590 are both "spoon"; both titles are «ложка». |
| 司会→アナウンサー | JMdict 1306640 sense 2 is the person who chairs or hosts; アナウンサー's title includes «ведущий». |

Other comparisons did not need a new exclusion. Already excluded at the target: 名字/姓, それなのに/それでも, 割と and 割合に vs 比較的 and 割合, こうして vs こう and そうして, そういえば/ところで, ため息 vs はあ and ほっと, 外科/手術, 売れ行き/需要, 存じる and 存ずる vs 知る and ご存じ, 加速/加速度. Judged not confusable as bare labels: 務める/務め, たんす vs 戸棚 and 押し入れ, さきおととい/三日, いってまいります/お先に, 上級/初級. Two titles were worded to avoid an overlap rather than excluded: かえって («наоборот; с обратным результатом», not 案外's «вопреки ожиданиям») and しつこい («надоедливо настойчивый…», not 強引's «навязчивый»). The touched existing cards keep their pre-existing Russian-only declarations: クラス→授業 and 教室; 学科→学問.

A scan of the target front matter of the 5,462 words and kanji already in RU found no `quiz_exclusions` naming a cohort word. No existing RU learner prose was found saying that a cohort word's card is absent (searched for «пока нет», «ещё нет», «пока отсутств», «не включ», «нет отдельной»). These are scoped comparisons, not an exhaustive clearance of every possible distractor or a device test.

## Existing cards

All six are reviewed-current at the base. W13 changes them only by link wrappers, two restored quiz lines and one registered sentence.

| Card | Operation | Wrappers added |
|---|---|---|
| kanji/司 | Wrap 司会; restore `quizOnyomi: [シ]`; restore the practice-selection sentence (below) | 3 → 司会 |
| kanji/苗 | Wrap 名字 (the target displays 苗字 and links 名字); restore `quizOnyomi: [ビョウ, ミョウ]` | 2 → 名字 |
| kanji/系 | Wrap only | 3 → 体系 |
| kanji/級 | Wrap only | 3 → 上級, 3 → 初級, 3 → 学級 |
| words/クラス | Wrap only | 1 → 学級 |
| words/学科 | Wrap only | 1 → 学級 |

That is **19 wrappers on 6 cards**. The coordinator ruled one prose change: target `kanji/司.md` line 46 says that practice selects シ, the reading of the linked 司会. W12 omitted that clause while シ was narrowed. The [status register](w13-status-edits.json) binds the exact text:

- Before: «Чтение つかさどる в неё не входит, но сохранено в KANJIDIC2 и представлено словарным словом.»
- After: «Чтение つかさどる в неё не входит. Для вопросов выбрано シ — чтение слова 司会, у которого есть статья; つかさど.る сохранено из KANJIDIC2 и показано на словарном слове. То, что чтение не выбрано для вопросов, не доказывает, что оно неверно.»

kanji/苗 has no such target prose. 勧 (カン), 凌 and 励 keep their narrowed quiz readings: their words are outside W13. kanji/勧's status sentence is unchanged. No whole reconciliation of a source-changed card was needed: none links a cohort word.

## Reproduce the mechanical proof

```text
python -X utf8 -B docs/translation-batches/w13-closure-check.py --revision 48b2ee2cf0e8f5cab6ca1deaeb2ee01ce4d37018
python -X utf8 -B -m unittest discover -s tools -p test_w13_closure.py
```

The [checker](w13-closure-check.py) reads the pinned English and Russian commits from Git. For each of the 58 cohort lessons it requires the target example/reading pairs, every target exclusion plus only the registered Russian-only ones, the same outbound link set and present destinations. For each existing card it compares wrapper counts per destination with the target. After unwrapping the cohort links, the bytes must equal the base with only the registered sentence and the permitted `quizOnyomi` line applied, newlines included. Any other changed runtime path is an error. The register's SHA-256 is pinned. `--ledger` additionally compares each touched record's omission fields and hashes with the source and the present destinations. The [candidate output](w13-closure-candidate-001.json) has no errors (exit 0): 58 author, 4 wrap, 2 restore. Counts and byte equality do not establish that a gloss is correct.

The eight fixture tests pass with the unmodified checker. In 31 single-line mutants, each removing one guard (including the exit status, the pinned register hash, the base-ledger comparison and the ledger `coverage`/`reviewStatus` checks), every mutant produced one or more assertion failures and no test errors; none survived. The CLI test calls `main` with an injected snapshot; the real invocation above separately covers Git I/O.

The W8–W12 checkers are historical receipts, not forward-compatible W13 gates. Each returned exit 0 with zero errors on its own accepted tree: W8 `c9042d017c509e9e34b09b75ab365998936f913a`, W9 `0d2a21d268687a5ecb7dc62acc0657e8adb1a287`, W10 `d9381479af052f59cfc39da44b4c87484baa3412`, W11 `8364ea0a24af1194fdae97db2fff7f0d808480eb`, W12 `1ea9a086ddee149ac23b7a4b034e702bd39d637f`. For W8–W10 the replay materialized the historical checker's own bytes and raw `kanji`, `words` and `strokes` blobs from Git; W11 and W12 accept `--revision`. On this candidate the live results are informational: W8 2 errors (仮名, 四角), W9 11, W11 1 (催), the same error lines as on W12's first learner candidate. W10 reports 243: its 183 lines on that candidate plus 60 W13 paths (the 58 cohort cards, クラス and 学科). W12 reports 60, the same 60 paths, as "unexpected runtime change". No historical checker or signed receipt was modified.

## Proposed accounting, not yet acceptance

Six optional-link entries close on four ledger records: 司→司会, 系→体系, 級→上級, 級→初級, 級→学級 and 苗→名字 (627 → 621). None is added. No omitted quiz exclusion is added or removed (42). Remove the two restored quiz readings, 司 シ and 苗 ミョウ (5 records with 8 values → 3 records with 6 values). Of the touched records, 司 still omits links to 御曹司, 句, 曹, 監, 督 and 管 and exclusions 管, 監 and 督; 系 omits six links and six exclusions; 級 omits 扱 and 階 and exclusion 階; 苗 omits 畜. The intake records both sides of every proposed omission change. Acceptance and progress require separate evidence.

No ordinary Russian entry, release, media, device or checkpoint authority is claimed.
