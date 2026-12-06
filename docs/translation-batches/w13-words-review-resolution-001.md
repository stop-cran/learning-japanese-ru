# W13 initial findings: author dispositions

2026-12-06 · The initial learner candidate is `48b2ee2cf0e8f5cab6ca1deaeb2ee01ce4d37018`; the revised one is `2323af0790da8424b4eae0515cccb9467d50176f`. The [initial review](w13-words-independent-review-001.md), [reconciliation](w13-words-reconciliation.md), [intake](w13-words-intake.json), [candidate output 001](w13-closure-candidate-001.json) and [author validation 001](w13-author-validation-001.json) describe the earlier bytes. They are left unchanged. Where they conflict with this record, the corrections below apply.

| Finding | Change in the revised candidate | Evidence |
|---|---|---|
| A-F1 = B-F2: しつこい vs 強引 «навязчивый» | Added 強引 to `words/しつこい.md`'s `quiz_exclusions`, after the source list. The titles are unchanged. | Bare RU titles: しつこい «надоедливо настойчивый; слишком жирный (о вкусе)»; 強引 «навязчивый; действующий силой». JMdict 1005550 sense 1 for しつこい is "insistent, obstinate, persistent, tenacious". [Digital Daijisen しつこい](https://www.weblio.jp/content/しつこい), sense 2 (read by the author on that page, separately from the other dictionaries there): 物事にこだわって煩わしい感じである。また、つきまとってうるさい。 The lesson's own line 16 teaches «назойливое, цепкое поведение». The pushy meaning is therefore a valid answer for しつこい. This is a direct pair; it does not equate every use of the two words. |
| B-F1: しつこい vs うるさい «назойливый» | Added うるさい to the same list. `words/うるさい.md` is unchanged. | うるさい's RU title is «шумный; назойливый», and its line 17 teaches «докучливое, назойливое». JMdict 1481920 sense 2 for うるさい (EN `docs/n2-vocabulary-batch-sources/batch-22.json`) includes "persistent, importunate". The [format reference](../content-format-reference.md) treats an exclusion as a symmetric direct pair, so declaring it on the new card is enough; it is not transitive. 強引 already excludes うるさい at the target. |
| A-F2 = B-F3: two sentences joined to their readings | `words/そういえば.md:21–23` and `words/そのため.md:34–36` now match the source layout: the sentence, then its reading on the next line, then «значит …». The Russian explanations are unchanged. | EN そういえば:24–25 and そのため:44–45. The checker now compares each separator exactly. |
| A-F3: 116 vs 118 fragments; the helper does not prove attachment or order | The checker replaces W10's example helper with a W13-local exact, ordered comparison. Each fragment is a Japanese sentence, its separator (spaces, or one line break) and its parenthesized kana reading; after CRLF→LF, the list must equal the source's. The output field `examplePairs` is replaced by `exampleFragments`. A new fixture test covers four cases: swapped order, a line break changed to a space, an extra space, and a replaced reading with the original moved elsewhere. The fixtures also cover a CRLF source with a line-break reading. | The 58 source lessons contain **118** fragments: 116 separated by a space, 2 by a line break. The 116 in the reconciliation (line 9) and the intake counts was the W10 extractor's count. Real candidates: the checker on `48b2ee2c` exits 1 with exactly three errors (しつこい `quiz_exclusions`; the fragments of そういえば; the fragments of そのため). On `2323af07` it exits 0 with no errors and 118 fragments ([candidate output 002](w13-closure-candidate-002.json)). The historical W10 checker and its receipts are unchanged. |
| A-F4 = B-O2: path scope of the "unexpected runtime change" guard | No code change. Correction to reconciliation line 62: the checker compares only `words`, `kanji`, `strokes`, `articles`, `reading`, `grammar`, `curriculum` and `counters`. Any other changed path in those folders is an error. Images, scenes, listening and media namespaces, `content-language.json` and `manifest.json` are outside its comparison. | The manifest is checked separately: it was regenerated twice with identical bytes, and `tools/validate.py` and the content budget passed. Outside those folders, the complete Git diff `1ea9a086..2323af07` changes only `manifest.json` (generated), six W13 records under `docs/translation-batches/` and `tools/test_w13_closure.py`. Neither of the last two is runtime content. Inside them it changes 60 `words` files (58 new, クラス and 学科) and 4 `kanji` files. |
| A-optional = B-F4: それなのに example | `words/それなのに.md:19`: «Я хорошо выспался.» → «Я достаточно поспал.» | 十分 = "enough, sufficiently". The new wording keeps the contrast between expectation and outcome that line 21 explains. |

## Other corrections to the initial records

- **Russian-only exclusions:** line 21 says "five". After the fix there are **seven values on six new cards**: the five listed there, plus しつこい→強引 and しつこい→うるさい. The checker's `RU_ONLY_EXCLUSIONS` registers exactly these seven. All 240 source exclusions are retained. Exclusions on existing cards are unchanged.
- **Line 31:** しつこい is no longer "worded to avoid an overlap". Its title was not changed; it now excludes 強引 and うるさい. かえって's wording (vs 案外) stands; neither report disputed it.
- **Reproduce paragraph (line 64):** "eight fixture tests" and "31 single-line mutants" apply to the initial checker. The revised checker has **nine** tests. In **34** single-line mutants, every mutant caused at least one assertion failure, with no test errors, and none survived. The three new mutants each remove one fragment guard: CRLF normalization, the separator comparison, and the order comparison (replaced by a sorted comparison). The mutant that disables the fragment comparison replaces the one that disabled the W10 helper check. The しつこい exclusion is guarded by the existing exact `quiz_exclusions` comparison and its mutant.

## Author verification of the revised tree

The checker, tests, generated manifest and these records are in the same signed commit, which follows `2323af07`.

- `python -X utf8 -B -m unittest discover -s tools -p "test_*.py"`: 170 tests, OK.
- `tools/build_manifest.py`, run twice: identical bytes. `contentVersion` changed from `8bc3eda53f5b75dc` (the initial candidate's records commit) to `60ebd43604c087f5`. The manifest is 571,037 bytes, raw SHA-256 `7aee041fd48780106de9a9c7d4d0b2b5d4a632651688d44a426ea9fbe7708614`, with 6,358 files, 3 images and 2 scenes. Only the hashes of the four edited lessons changed.
- `tools/validate.py`: «0 error(s)», exit 0.
- `tools/check_content_budget.py`: exit 0. Counts: 6,372 files; 6,381 entries; 18,732,387 retained bytes; 18,750,551 inflated bytes; 9,345,208 local ZIP bytes.
- [Candidate output 002](w13-closure-candidate-002.json): 17,715 bytes, SHA-256 `0784a5dfef8a8772074c72f07812ffe83e8a85c7fa95f55bc193db831a6963d3`. Errors `[]`; decisions 58 author, 4 wrap, 2 restore; `verifiedLedger: false`.

Independent verification belongs to the focused recheck, not to this record.

**Not adopted:**

- B-O1: 割と and 結構 share no bare Russian meaning.
- B-O3: the wording of こちらこそ and the context gloss of いってまいります. The report called both a matter of taste, and the cards already explain the register.

**Limits retained:** this record establishes neither unrestricted quiz safety beyond the scanned titles nor the frequency of any meaning. It is not a device or reader test. The proposed ledger accounting is unchanged (627→621 optional links; 42 omitted exclusions; quiz readings from 5 records with 8 values to 3 records with 6), and the ledger is not yet accepted. No acceptance, release or device authority follows.
