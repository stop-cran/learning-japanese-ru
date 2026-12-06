# W14 independent learner review, 2026-12-06

Public summary of the single read-only nested reviewer's initial review. Snapshot: RU `995c82a0c56ee645f292ce0b1d18a3954ef49f8c`, which contains the [initial learner candidate](w14-kanji-reconciliation.md) `fd8611fe92379ccd8ac9922a3e3e0022ebc7d7e2`. Predecessor: `56c24c84b3c0563b7d5369d88f2f16d6123c8da2`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes every correction. The author's dispositions are in the [resolution record](w14-kanji-review-resolution-001.md).

The same reviewer session returned **two reports on this snapshot**: a partial draft (D) and a completed report (C). C states that it supersedes D. Both say the app's Auto model selection chose the model and that the reviewer could not determine which one, so this record does not attribute either to a model or family. Both read only immutable Git objects (`git show 995c82a0:<path>`), reviewed no uncommitted change, changed no tracked file and published nothing. The author began fixing D's findings before C arrived; the resolution record covers both.

## Scope actually read (report C)

- **Records and rules:** the reconciliation in full; the repository instructions, the content-structure instructions and the format reference. The status register, candidate output 001 and author validation 001 were reviewed. The checker was read, its test coverage inspected, and the complete candidate inventory reproduced from its immutable inputs; the candidate records and the receipt's hashes of the checker, tests and manifest match.
- **35 new lessons:** every learner-facing line side by side with EN: title, distractors, exclusions, narrowed readings, reading tables, explanations, common words and visual notes.
- **25 whole word cards:** all 25 read in full against EN, including the eleven D had checked only by diff and link parity (作製 刺激 引っ張る 急激 欲張り 比較的 激増 目的 索引 製品 鉛筆). The 60 paired texts were verified against the named Git blobs, normalizing line endings only.
- **14 restore cards:** complete base→snapshot diffs of 及 司 奨 循 恵 握 盆 系 級 統 維 至 薦 設: 30 exclusion declarations, three distractor restorations (及 投→扱, 級 約→扱, 設 段→般) and 34 wrappers.
- **51 wrap cards:** checked mechanically against the base bytes (53 wrappers), with manual diff spot checks of 執, 糸, 括弧 and お皿. Their unchanged bodies were not re-reviewed. In total 64 cards carry 87 inbound wrappers; 設 is the further restore card, without a wrapper.
- **Titles:** the new titles against all 848 snapshot kanji titles and all 4,707 word titles, by exact string and semicolon segment, followed by semantic comparison of relevant pairs; the 16 replaced distractors, the two Russian-only exclusions, the 20 deferred pairs and the 12 narrowed readings.
- **Kanji facts:** readings and stroke counts of 31 lessons against the literal KANJIDIC2 records captured in the EN repository (`docs/n1-sources/`, `docs/n3-n2-supplement-kanjidic2.xml`); the exact Jisho kanji entries for 封, 畳, 谷 and 賢. Raw equality of all 35 stroke files is covered by the closure check.
- **Dictionary entries read in full:** 姓 (JMdict 1375190), 倣う (1599680), 則る (1404080); the Notes sections confirming the rare spellings in 極める (1591970) and 激しい (1600720); the entries cited under F1, F3 and F4.
- **Commands, all exit 0, rerun at the clean snapshot:** `tools/validate.py` («0 error(s)»); the W14 checker on `fd8611fe` (errors `[]`; 35 author, 14 restore, 51 wrap, 35 copy-strokes, 25 whole; `verifiedLedger: false`); the 12 W14 tests («Ran 12 tests in 0.598s», OK).

D's scope was narrower: 14 of the 25 word cards read in full, no dictionary entry fetched, and title comparisons limited to exact strings and segments.

## Verdicts

| Facet | Draft D | Report C (final) |
|---|---|---|
| Correctness | NEEDS FIX, minor (F1) | NEEDS FIX (F1, F3, F4) |
| Coverage | CLEAN | CLEAN (the assigned scope is complete; not an acceptance or release verdict) |
| Russian comprehensibility | NEEDS FIX, minor (F2) | CLEAN, with optional F2 |
| Records | CLEAN, with an F1 note | CLEAN within the reproduced boundary |

## Findings

| ID | Severity (C) | Location | Finding | Proposed fix |
|---|---|---|---|---|
| F1 | medium; high confidence in the label ambiguity, frequency in the app unmeasured | `kanji/筆.md:3,11`; `kanji/房.md:3,14` | 筆 «кисть для письма; написание текстов» and 房 «комната; кисть; гроздь» exclude neither each other. The unqualified Russian «кисть» means a writing or painting brush as well as a tassel, so 房's label is not unequivocally wrong for 筆; 房's body qualification «кисть из нитей» does not qualify the bare quiz label. The EN titles do not overlap. Evidence: [筆, JMdict 1487770, sense 1](https://jisho.org/word/%E7%AD%86); [Digital Daijisen 房, ふさ sense 1](https://www.weblio.jp/content/%E6%88%BF); [«кисть», Большой толковый словарь, senses 3 and 4](https://gramota.ru/poisk?query=%D0%BA%D0%B8%D1%81%D1%82%D1%8C&mode=slovari). This is Russian polysemy, not a claim that 房 means a writing brush. | A direct 筆–房 exclusion on either side, or a scoped retitle of 房; update the checker and candidate. |
| F2 | optional (D: minor comprehension defect; C withdrew that classification) | `kanji/堪.md:33,35,42,43` | Removing the deferred word links left «たえる たえる —» and «こらえる こらえる —». The EN layout is a link label plus plain kana. No other RU card has this pattern. | Keep one kana headword; no reading-list change. |
| F3 | medium; high confidence | `kanji/筆.md:3,49`; `kanji/書.md:3,11` | 筆 «написание текстов» and 書 «писать» overlap in writing or composing text. 筆:49 itself says 書's writing meaning is not a reliable wrong answer, yet neither card excludes the other. The omission is also in the EN target. Evidence: [筆, sense 3](https://jisho.org/word/%E7%AD%86), "writing (composing text)", ふで only; [書く, JMdict 1343950, sense 1](https://jisho.org/word/%E6%9B%B8%E3%81%8F), "to write; to compose; to pen". | A direct 筆–書 guard, without transitive inference. |
| F4 | medium; high confidence in the overlap | `kanji/弧.md:3,14,23`; `kanji/線.md:3,12,31` | 弧 «дуга; кривая линия» and 線 «линия; путь» exclude neither each other. The broad answer «линия» correctly describes the curved line taught for 弧 (弧:23), and 線:31 itself includes 曲線 «кривая линия». Evidence: [線, JMdict 1391780, sense 1](https://jisho.org/word/%E7%B7%9A), "line; stripe; stria". | A direct 弧–線 guard, keeping the geometric distinction in the explanation. |

For F1, F3 and F4 the reviewer locates the defect in the missing content-level guard under the documented common, custom and fallback pool contract, not in an observed Android grading failure. The current curated distractors do not contain these pairs.

## Optional points

1. (D) `kanji/堪.md:23` renders 鑑賞に堪える as «заслуживать внимания зрителя или слушателя», narrower than EN "be worthy of appreciation", which also covers reading.
2. (D) `kanji/凝.md:53` and `kanji/階.md:46` say «Варианты [次] и [写] …», which a learner may read as quiz answer options; «Знаки …» avoids that. 写 is a weak visual neighbour of 凝; acceptable.
3. (D) 消極的's half-width parentheses predate W14 and are out of scope.
4. (D) 19 of 72 common-word glosses in the W14 lessons differ from the word title, against 562 of 761 elsewhere; exact matching is not the convention, so 賞/鑑賞 is not a defect.

## Checked without a defect

- The 16 replaced distractors are plausible visual foils and none is a valid answer for its lesson's title.
- The Russian-only exclusions 氏→姓 and 倣→則 are justified for the actual Russian labels.
- The clusters 堪/耐, 凹/凸, 積極的/消極的, 恩/恵, 挟/握/扱, 括/絡/結, 張/拡張/緊張, 製/造, 管/監 and 賞/奨 are explained faithfully, with no inversion of voice, transitivity or comparison.
- The reconciliation's exact and segment overlap paragraph is accurate as narrowly written; it already disclaims exhaustive semantic clearance.
- Author validation 001 is labelled as mechanical validation, not semantic acceptance, is not exhaustive and does not update the ledger.

## Limits stated by the reviewer

- Comparison with the pinned, previously reviewed EN material plus targeted dictionary checks; not a fresh dictionary audit of every word and example, nor proof of native naturalness, learning effectiveness or exhaustive exclusion coverage.
- The author's 182-test run, 76-mutant campaign, archive budget and W8–W13 replays were inspected as author records, not rerun. Only the three commands above, the inventory reconstruction and the stated hash comparisons were reproduced.
- No reader, app or device check, quiz co-occurrence measurement, public ZIP verification, release approval or ledger acceptance. `docs/translation-tracking.json` was not updated in the snapshot.
- The direct Jisho `/word/弧` request returned navigation instead of an entry and is not cited.
