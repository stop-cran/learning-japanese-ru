# W13 independent learner review, 2026-12-06

Public summary of the single read-only nested reviewer's initial review. Snapshot: RU `5b9fec40be2f73461380ffeae73c35b059120985`, which contains the [initial learner candidate](w13-words-reconciliation.md) `48b2ee2cf0e8f5cab6ca1deaeb2ee01ce4d37018`. Predecessor: `1ea9a086ddee149ac23b7a4b034e702bd39d637f`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes every correction. The author's dispositions are in the [resolution record](w13-words-review-resolution-001.md).

The same reviewer session returned **two reports on this snapshot** (A and B below). Both say they used the app's Auto model selection. Neither identifies the underlying model or family, so this record does not attribute either report to one. Both read only immutable Git objects and changed no files. Neither published anything.

## Scope actually read

Both reports read every learner-facing line of all 58 new RU lessons and their 58 EN counterparts. Both read each lesson's primary captured JMdict family. Both read the six edited existing cards (kanji/司 系 級 苗, words/クラス 学科) in full, with their complete diffs from the predecessor. Both read the two format instructions, the reconciliation, the status register, the validation receipt, the checker and its eight tests. Both scanned all 4,707 Russian word titles: A for exact collisions and semantic candidates, B by token and prefix with targeted pair lookups.

A additionally:

- verified every intake payload's blob ID, raw and normalized hashes and title, and every dictionary file hash and source-URL set;
- fully read the comparison cards 強引, 案外, 勤める, 信じる, 迎え, スプーン and アナウンサー;
- read the named Digital Daijisen entry for しつこい on Weblio.

B fetched no dictionary web page; its JMdict facts come from the EN batch captures.

Both reran `tools/validate.py` («0 error(s)», exit 0), the W13 checker on the snapshot (exit 0, no errors) and the eight W13 tests (OK).

## Verdicts

| Facet | Report A | Report B |
|---|---|---|
| Correctness | NEEDS FIX (A-F1) | CLEAN |
| Coverage | NEEDS FIX (A-F2) | NEEDS FIX, low (B-F3) |
| Russian comprehensibility | CLEAN | CLEAN, optional polish |
| Records | NEEDS FIX (A-F1, A-F3, A-F4) | NEEDS FIX, low (B-F2) |

B places its medium-severity B-F1 under quiz titles yet gives correctness CLEAN. B-F1 is a quiz-answer ambiguity of the same kind as A-F1, so this record treats correctness as NEEDS FIX.

## Findings

| ID | Severity | Location | Finding | Proposed fix |
|---|---|---|---|---|
| A-F1 = B-F2 | medium (A, high confidence); low (B, medium confidence) | `words/しつこい.md:4,9`; `words/強引.md:4,9`; reconciliation line 31 | The title «надоедливо настойчивый…» still admits 強引's independent meaning «навязчивый». Neither card excludes the other. The reconciliation's claim that the title was "worded to avoid an overlap" overstates the result. Evidence: JMdict 1005550 sense 1; RU しつこい:16; Digital Daijisen しつこい sense 2. | Add the direct Russian-only exclusion しつこい→強引 and update the guard, the counts and the earlier adjudication. |
| B-F1 | medium, high confidence | `words/しつこい.md:4,9`; `words/うるさい.md:4,9` | うるさい's title «шумный; назойливый» shares the importunate meaning with «надоедливо настойчивый». Neither card excludes the other. Evidence: JMdict 1005550 sense 1; うるさい JMdict 1481920. Retitling cannot remove the overlap, because both words have that sense. | Add the pair しつこい–うるさい and update the fixtures that pin the Russian-only exclusions. |
| A-F2 = B-F3 | low | `words/そういえば.md:21`; `words/そのため.md:33` | In each card the source has the example sentence and its kana reading on separate lines (EN そういえば:24–25, そのため:44–45). The RU candidate joined them with a space. All characters and the order remain, but this contradicts the exact-fragment rule (content-structure instructions, lines 170–175). | Restore the source line breaks and keep the Russian explanations. |
| A-F3 | low, high confidence | checker lines 127–132; reconciliation lines 9 and 62; intake example counts | The reconciliation reports 116 blocks. That is the inherited W10 extractor's count; the source has 118 sentence/parenthesized-reading fragments. The W10 helper misses the two newline-separated readings, tolerates changed spacing and checks pairs independently instead of in order. Proof, on in-memory copies only: the snapshot had no errors; swapping the two そういえば example lines still gave no errors; replacing a reading with （ちがう。） and keeping the original reading elsewhere still gave no errors. The real candidate has 116 exact fragments and 2 newline-joined fragments; none is missing or reordered. | Count the full inventory and state what the proof checks. Preferably add a W13-local exact, ordered fragment comparison with focused fixtures, without rewriting the historical W10 receipt. |
| A-F4 = B-O2 | low | reconciliation line 62; checker lines 18, 34–36, 181–183 | "Any other changed runtime path is an error" overstates the check. The comparison covers only eight named folders. Images, scenes, listening and media namespaces, and root runtime metadata are never compared. Nothing in the candidate's Git diff touches those paths. | Limit the claim to the actual folder scope; no new gate is required. |
| A-optional = B-F4 | optional (A); low, medium confidence (B) | `words/それなのに.md:19` | 十分寝ました ("I slept enough") is rendered «Я хорошо выспался». That states the result more strongly and weakens the contrast between expectation and outcome. | «Я достаточно поспал.» |

Optional notes that need no change:

- B-O1: 割と «относительно; довольно-таки» and 結構 «хороший; достаточно» share no bare meaning.
- B-O3: wording taste on こちらこそ («возвращает собеседнику его же чувство») and on the context gloss «Ну, я пошёл» for いってまいります.

## Confirmed by the reviewer

Both reports found that the edits to existing cards are exactly the allowed ones: 19 wrappers, the two quiz-reading restorations and the registered sentence on 司, whose text matches the status register.

Report A found no additional confirmed Japanese-prose factual defect within its evidence boundary. Report B checked these Japanese facts against EN and JMdict and found no defect:

- the time direction of さきおととい and しあさって;
- the pairs 上級/初級, 体系/体制, 努める/務める/勤める, 割と/割合に, 売り上げ/売れ行き and 加速/加速度;
- 出迎え and 出迎える;
- humble 存じる and 存ずる;
- 信ずる;
- the connectives and the register of the set phrases.

Report B found each of the five registered Russian-only exclusions supported by the cited senses. Report A confirmed that the three exact title collisions are covered and that 240 target exclusion occurrences and all source-URL sets are retained.

Report A confirmed the proposed omissions: 627→621 optional links, 42 exclusions unchanged, and quiz readings reduced from 5 records with 8 values to 3 records with 6. A also confirmed the candidate manifest totals: 6,363 entries, 571,037 bytes and the recorded SHA-256. B did not recount these numbers.

## Limits

These limits come from the reports themselves:

- External secondary dictionary pages were not revisited, except Digital Daijisen しつこい in A.
- Existing reviewed-current kanji facts were not re-audited from their original sources.
- The title scans are not an exhaustive audit of every word's secondary meanings.
- Neither report reran the author's full test suite, mutation campaign, historical replays, repeated manifest generation or archive budget.

No device, native-speaker, frequency, learning-effectiveness or release conclusion follows. CLEAN means no confirmed fixable defect within the stated facet and scope; it does not mean absolute correctness.
