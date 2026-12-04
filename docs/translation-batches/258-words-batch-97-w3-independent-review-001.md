# B258 (words batch 97) — W3 independent review 001

Date: 2026-12-04. Wave W3 of [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7), ticket [#147](https://github.com/stop-cran/learning-japanese-ru/issues/147).
Reviewer: one native nested read-only app session ("B258 W3 independent review"); the underlying model was selected by Auto mode and is not identified.
This is a new execution. No earlier B258 review exists: the scratch lane draft `1646940d` was never reviewed, and this record does not relabel it.
The report below is reproduced as returned; dispositions follow it.

## Report

Snapshot: RU stop-cran/learning-japanese-ru 90e03b9f0965e576eeae70efad5a225d547c5f05 (PR #148 head, signature G) vs base 97c87fcfeb0ca44516dee35ab433cda5479721d2 (diff: 45 files, +2805/-26). EN stop-cran/learning-japanese d63eadfadc0f2615c8266870c5c8a3d61ddf273f (and 6af98cb717755690a9ca793e5454a96ebd7a8f9f for the delta), read only through Git objects. Scratch draft 1646940da43b8de37360a9746cc2dcce6698351f read via git show as an untrusted seed only. Uncommitted changes: none (detached RU worktree; 0 porcelain lines before and after every script). Reviewer model: unavailable (Auto mode).

Scope:
- All 30 new words/*.md read in full, RU against EN d63eadf: front matter, title/heading, meaning, every example and translation, kanji composition, synonyms, nuance and usage sections. Line counts are equal and all Japanese example lines are byte-identical to EN.
- 11 navigation diffs (git diff 97c87fcf 90e03b9f). All 14 inserted links resolve; placement matches where EN links: 党 +3, 放 +2, and one each in たちまち, 幹, 改める, 教える, 敷く, 日の出, 民間, 習う, 言葉遣い.
- Claim 3: EN 6af98cb..d63eadf diff for 敷く and 言葉遣い.
- Link parity over all 30 cards plus the 11 navigation files, against EN.
- Intake JSON:
  - sha256 of all 41 declared payloads (candidate, source, scratch draft, predecessor, raw);
  - authorControls.metadataDifferences checked against the actual front-matter diff (0 mismatches, 30 keys);
  - draftReconciliation title and link claims.
- Reconciliation md claims: binding, deferrals, manifest, progress frame.
- Title-collision sweep: every new title and quiz_exclusions target against 4393 RU word titles and 12173 exclusion pairs, exact and token overlap, judged by meaning.
- Validator: python -X utf8 -B tools/validate.py printed "0 error(s)", exit code 0.
- tools/translation_progress.py report was regenerated into a temp file (deleted afterwards) to compare with the committed progress file.
Not done: app or device quiz run; native-speaker judgment.

Verdicts: correctness CLEAN; coverage NEEDS FIX (low, records wording only); Russian comprehensibility NEEDS FIX (low, one title)

Findings:
1. Low. Facet: Russian accuracy / quiz label. Location: words/方程式.md:4 and :12.
   - Defect: the title «уравнение; формула успеха» glosses the collocation 成功の方程式 (body line 39), not 方程式 itself. EN has "equation; formula".
   - Consequence: in a meaning quiz, a learner may take bare 方程式 to mean "formula for success". The body (lines 38-42) correctly gives the broader figurative sense «испытанный способ решить задачу или добиться результата».
   - Fix: e.g. «уравнение; формула (перен.: путь к результату)», or «уравнение; формула». Narrowing is not needed for quiz safety, because 式 and 公式 are already in quiz_exclusions; 公式 «официальный; формула» is guarded both ways.
   - Evidence: EN d63eadf title; RU body lines 38-42.
   - Confidence: medium.
2. Low. Facet: coverage / records accuracy. Location: docs/translation-batches/258-words-batch-97-reconciliation-001.md:77.
   - Defect: line 77 says "docs/translation-progress.json is regenerated from the committed W1 receipts ...". In fact the file is unchanged in 97c87fcf..90e03b9f; its last change is 4b12cfda (B257).
     - Committed file: russianContentVersion 128552be...; statuses pending 5214, reviewed-current 4819, source-changed 1010.
     - Regenerated against the head tree: version 8505d983... (the head manifest), unreviewed-ru 30, ru-changed 11, pending 5184, reviewed-current 4810, source-changed 1008.
   - The md wording also contradicts the intake (line 768: "No source progress promoted at candidate stage"; line 764: progress "stale and ... not copied").
   - Consequence: a reader may trust a progress file that does not reflect B258.
   - Fix: reword as an acceptance-stage step (as B257 did in 4b12cfda), or regenerate and commit.
   - Confidence: medium. The line may be intended as a frame description, but its present tense is inaccurate at this snapshot.

Verified, no defect:
- Claim 3 holds. The EN delta for 敷く and 言葉遣い only links the kanji [敷] and [遣]; both are absent in RU and stay plain text. The RU cards are current against d63eadf and can be rebound.
- Link parity. The links RU omits are exactly the declared deferrals: kanji 斉 整 敷 遣 房 献 脈 斜 敬 改 札 芸 幹 線, and words 小数 and 日没 (日の入り's d63eadf 日没 line is kept as plain text). All 16 targets are absent in the RU snapshot. RU drops no EN link to an existing RU target and has no broken link.
- Japanese: no reading, form, example or rule errors found. Adapted or dropped English-dependent remarks in 御中, 公式, 文房具, 教わる, 放れる, 政党, 新幹線 and 文献 keep the Japanese point.
- Exact title overlaps all have a direct pair (symmetric by contract, content-format-reference.md:98):
  - 公式 with 式/正式
  - 出来上がり with 仕舞い
  - 出来上がる with できる/整う
  - 前後 with ほど/ほぼ/大体/約
  - 改めて with また
  - 放る with 投げる
  - 整う with できる/出来上がる/済む
  - 日にち with 日付
- RU-only exclusions are justified by real label overlap:
  - 教わる+知る: «узнавать» (知る «знать; узнавать»)
  - 新幹線+特急/急行: «экспресс» vs «скоростной поезд»; shinkansen services run in the 特急 class
  - 政党+党: «партия»; EN titles are identical and unpaired, so the RU pair is an improvement
  - 文芸+小説: «художественная проза»
  - 敷地+区域: «территория/зона»
- Flagged titles, acceptable:
  - 文体 «стиль изложения; манера письма»: the first label fixes the sense.
  - 御中: long but accurate; guarded with 氏.
  - 改めて «по всей форме» = EN "formally"; guarded with 正式.
  - 日にち «дата; количество дней» vs 日付 «дата»: directly paired.
  - 文献 «письменные источники; литература по теме» matches EN breadth. It shares «литература» with 文芸 «художественная литература», but the full labels differ, the body excludes literary works, and EN is likewise unpaired.
- Intake hashes 41/41 match. The metadataDifferences declaration equals the actual EN/RU front-matter diff. Manifest base 128552be... (5824 files) to head 8505d983... (5854) matches md line 10.
- Draft-reconciliation claims checked against 1646940d:
  - Draft-only links were removed: 外れる->当たる, 日にち->毎日, 日の入り->日の出.
  - The declared title changes are real.
  - The draft already had 政党+党 and 文芸+小説; 教わる+知る is new relative to the draft.
  - Nothing from the draft is relied on as review.

Optional:
- words/敬語.md:20: the RU translation shows kana «めしあがる» where EN has romaji. This is acceptable, since it is the Japanese word; 召し上がる（めしあがる） would read more cleanly.
- Masculine past tense where the Japanese subject is unspecified: 改札 «прошёл», 方程式 «нашёл», 文献 «изучил»; also examples in 斬る, 教わる, 文房具 and 新幹線. This is a default convention, not a defect: the gender rule targets exercise vocabulary hints. Vary if desired.
- words/敷く.md:25 (pre-existing text) glosses 敷地 as «участок под постройку»; the new title is «участок под здание; территория объекта». These are near-synonyms and not harmful to learners; align optionally.
- 文体: «манера письма» can also mean a painter's manner. Harmless after «стиль изложения».

Limits:
- The collision sweep is lexical plus judgment. Body meanings were weighed only for flagged and overlapping pairs.
- Naturalness is a non-native judgment.
- No app or device quiz run, so on-screen behavior of titles is unverified.
- The progress-file finding rests on one regeneration with the committed W1 receipts and docs/translation-tracking.json as the ledger.

## Author dispositions (commit `a8b14662`)

- Finding 1: fixed. The `words/方程式.md` title (lines 4 and 12) is now «уравнение; формула», as in EN "equation; formula". The figurative sense stays in the body. The quiz_exclusions are unchanged.
- Finding 2: reworded. The reconciliation's "Progress frame" now says that `docs/translation-progress.json` is unchanged at the candidate stage and is regenerated at the acceptance commit, as B257 did.
- Optional 敬語: accepted. `words/敬語.md:20` now shows 召し上がる（めしあがる）.
- Optional past-tense gender: declined. The masculine past is the default convention for an unspecified subject; the gender rule targets exercise vocabulary hints.
- Optional `words/敷く.md:25`: declined. «участок под постройку» is pre-existing text outside this cohort's navigation insertion.
- Optional 文体 «манера письма»: declined. The first label «стиль изложения» fixes the sense.

The recheck of these changes by the same reviewer is recorded in `258-words-batch-97-w3-independent-recheck-001.md`.
