# W9 — initial independent review of the word candidate

A native nested reviewer session (app session `20651f91-ab9d-430a-9ff3-ae56d2033efb`, "W9 independent content review", read-only, started by the W9 author for this wave only) returned this report on 2026-12-05 for the signed candidate `614c6514`. It covers the 52 new word lessons, the 6 whole-source reconciliations, the 63 wrapper-only closure cards (through its own mechanical proof), the unchanged わざと card, the W9 checker, intake and reconciliation record, and the proposed ledger omission delta, as they stand in that commit. It does not cover later commits: the optional wording edits, the checker test fix, the validation records, or the acceptance metadata (reviewed-source record, tracking and progress) added later. The report says it was produced in GitHub Copilot Auto mode and cannot attest which model or model family produced it; do not count it as any specific family. Its text below is the delivered message, unchanged; the dispositions are in the [review resolution](w9-words-review-resolution-001.md).

Snapshot: 614c65142be3ee281098704ff66107a63f45c355 (detached in my own worktree). No uncommitted changes: git status was clean before and after the checks. Base c9042d017c509e9e34b09b75ab365998936f913a. EN target d63eadfadc0f2615c8266870c5c8a3d61ddf273f, read only via git cat-file/diff; EN 6af98cb was used for the source deltas.

Scope:
A. All 52 new lessons, read in full, every line, against the EN d63eadf blob of the same path: front matter, headings, all prose, all 107 examples and their readings. Scripted cross-checks:
 - every front-matter field except title and quiz_exclusions is identical to EN;
 - all 149 EN exclusion occurrences are kept, plus exactly 4 RU-only (あてはまる-適する, 下線-強調, 割り算-区分, 刺さる-挟まる);
 - md-link and URL multisets are identical to EN in all 52 (0 omitted links).
 Specific checks: transitivity/voice in 刺さる, 冷ます, 含める, ぶつかる (all correct); English-only comparisons replaced (お願いします, なんとなく, ブラシ, 乾杯, 単数, 四捨五入, 分布, 国立, 包帯, 姓, 名所: adaptations accurate). No Japanese example, reading or metadata was changed.
B. Whole-word and 5-letter-stem overlap scans of the 52 titles against all 4,595 RU word titles, with every hit judged by hand against the actual current titles (direct pairs only). Also: the 4 RU-only guards against the real titles of 強調, 区分, 適する, 挟まる; 会館 vs センター; the declined pairs at reconciliation record lines 94-103.
C. The six reconciled cards (kanji/姓; words/いじめる, お菓子, 宜しく, 直径, 菓子): full base->candidate diff compared with the EN 6af98cb->d63eadf diff. わざと: byte-identical to base.
D. My own script, independent of the author's checker:
 - closure set = the 69 modified words/kanji files minus the 6 reconciled = 63 cards (38 words, 25 kanji), 92 wrappers;
 - for each card: no cohort link at base; removing the added wrappers gives exactly the base bytes; per-destination and per-##-section cohort link counts equal EN; no link in front matter or a heading; link text = base text (3 cards use the text ええと for えっと.md, exactly as in EN);
 - the 6 reconciled cards: +7 cohort link occurrences, counts equal EN;
 - whole-EN-tree inbound scan (words, kanji, articles, grammar, counters, curriculum): every RU-present card that links to the cohort in EN now matches. The only exception is わざと->わざわざ, deferred as ruled; 18 EN source cards are absent in RU. There are 0 JSON vocabulary `word` references to the cohort in EN.
E. Commands and exit codes:
 - `python -X utf8 -B tools\validate.py`: 0 errors, exit 0;
 - `python -X utf8 -B -m unittest discover -s tools -p "test_*.py"` (CI form): 137 tests OK, exit 0. tools.test_w9_closure alone: 6 OK, exit 0;
 - `tools\check_content_budget.py`: exit 0, files 6130, retainedBytes 17865769, listening-task media 0;
 - `tools\build_manifest.py`: exit 0, prints "6121 files ... version 36ec849c78ee05f5", then `git diff --exit-code manifest.json` exit 0 (unchanged).
F. Reconciliation record read in full, and its intake checked.
 - The author's checker writes to a TEMP output: exit 0, and the regenerated JSON is byte-identical to the committed w9-words-intake.json. Its summary matches every claim: 52 / 149 / 4 / 107 / 63 / 92 / 69 = 63 reviewed-current + 6 source-changed / 7 / 1 deferred / 0 errors.
 - Ledger accounting recomputed independently from the base docs/translation-tracking.json (omittedOptionalLinks vs EN-target links minus candidate links on the 69 touched records): exactly +19 / -23 on 20 cards, matching the listed card/destination pairs, including the stale さあ->あの. Unlisted base omissions: 73 on 49 cards = 50 cohort + 4 restored-other (姓->女/母/安, お菓子->菓子) + 19 still omitted.
 - All 63 closure cards are reviewed-current: EN blob at the ledger sourceCommit equals d63eadf, ruSha256 equals the base bytes (checked on all 69 touched records), accepted/complete. All 6 reconciled cards are source-changed.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN

Findings: none. No confirmed fixable defect within the scope above.

Optional:
1. words/おかげさまで.md:18 «Это может быть и условный ответ» (EN "conventional response"). «условный» here means "by convention", as in «условный знак», and is defensible. A learner could still briefly read it as "conditional". Suggestion: «этикетный/привычный вежливый ответ». Confidence that it causes real confusion: low-medium.
2. words/おやつ.md:4,12: title «перекус между едой». The body (line 16) uses the more natural «между приёмами пищи». The short title is acceptable; consider «перекус между приёмами пищи».
3. words/かじる.md:33: «не описывает, как кусают язык» can momentarily mean tongue rather than language. «かじった какой-то предмет» right next to the physical sense can read as "a physical object". Suggestion: «не значит буквально "кусать иностранный язык"» and «かじった какую-то область/дисциплину».
4. words/凍える.md:17 and 含める.md:18 bold «**…глагол итидан**», which EN does not bold. Harmless; drop the bold for parity if you like.
5. Hypothesis, not a finding: 円 «иена; круг (геометрический)» vs 円周 «окружность; длина окружности». Mathematically 円 can denote the curve = «окружность», but the RU cards keep a consistent круг/окружность split, and «иена» comes first in 円's title. I judge a guard unnecessary.
6. For the follow-up ledger update: on 9 of the 69 touched base records (kanji/捨; words/お菓子, ください, どうぞ, コート, テープ, ラジオカセット, ラジカセ, 食べる), ruRawSha256 differs from the base raw bytes, while ruSha256 (and ruGitRawSha256 where present) match. This is pre-existing. translation_progress.py uses ruRawSha256 only for raw-identity paths, so status is unaffected. Refresh it consistently when you rewrite these records.

Limits:
- Model: produced by GitHub Copilot in Auto mode. Auto mode selects the concrete model dynamically, and I cannot attest which model or family produced this report, so do not count it as any specific model family.
- The judgments on the guards and declined pairs rest on the actual RU titles and the dictionary evidence/senses cited in the record. I did not re-fetch every cited external dictionary page.
- The Japanese examples are unchanged EN material. I checked their fidelity and readings, but did not re-verify upstream naturalness claims beyond spot checks.
- Russian naturalness is this reviewer's judgment, not a native-speaker study.
- No reader, device or quiz-draw test was run. Structural checks and hashes do not establish meaning.
- The ledger/progress update is not in this candidate (by design). Only its proposed delta was checked.
