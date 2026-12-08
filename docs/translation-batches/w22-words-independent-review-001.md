# W22 independent learner review, 2026-12-08

Public summary of the single read-only native nested reviewer's initial review. Snapshot: RU
`7333fc43a3285b852c81651fe3cda5b1f3b118ba`, which contains the first learner revision
`bb48159982d4123ac92ed8462e20c8f10823f5b2` (the 60 new word lessons, the W22 checker, its tests and the status
register). The later commits `b3012fa0ffcdf4c48de9d96c57b01014e8f6763a` and
`7333fc43a3285b852c81651fe3cda5b1f3b118ba` add only the [intake](w22-words-intake.json),
[candidate output 001](w22-closure-candidate-001.json), the [reconciliation](w22-words-reconciliation.md),
[mutation sites 001](w22-mutation-sites-001.json), the manifest and the [author validation](w22-author-validation-001.json). Base:
`79aa4e57e4b8949d90ecd7089d60c59a847964b1`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes
every correction. The author's response is in the [resolution](w22-words-review-resolution-001.md).

The reviewer, a native nested app session named “W22 independent review”, created at 2026-12-08T12:43:40Z, read the
snapshot and compared it only with immutable English Git objects at the target. It returned its report to the author
session, which saved it at 13:08Z. The app's Auto mode selected the model, so this record does not attribute the
report to a model or family; the report says the same. Its own checkout stayed on the base commit with no tracked,
untracked or ignored change. It made no ledger acceptance or public review. Line numbers below are at the snapshot.

## Scope actually read

- **Lessons:** all 60 complete Russian/English card pairs: every learner-facing section, metadata, translations and
  examples.
- **Evidence:** the 60 cited dictionary entries' forms, readings and senses in 38 pinned evidence files, plus the
  広める entry; all 60 Russian/English blob, raw and LF hashes, evidence-file hashes and entry pointers; source URL sets.
- **Guards:** all 13 Russian-only guards and 17 relevant baseline counterpart cards.
- **Records:** the reconciliation, the W22 checker and tests, the intake, candidate output 001, the manifest, the
  author validation and mutation sites 001, against immutable objects, and the relevant inherited helpers.
- **Reproduced:** the 17 W22 tests, the unmodified closure check and `tools/validate.py` (0 errors); the 4,942-title
  overlap scan (468 pairs, 103 guarded, 365 unguarded); the 5,858-file inbound and absence scans; all 69 changed paths
  (68 additions; only `manifest.json` modified among existing files); the ledger byte-identical to the base.

## Verdicts

| Facet | Verdict |
|---|---|
| Japanese correctness | NEEDS FIX |
| Declared coverage | NEEDS FIX |
| Russian comprehensibility | NEEDS FIX |
| Records | NEEDS FIX |

The correctness verdict rests on one uncovered quiz-label pair (F2); the reviewer established no other Japanese
factual defect. The coverage verdict concerns the mechanical example proof (F1), not a missing lesson. NEEDS FIX and
CLEAN are not native-speaker or learning-effectiveness judgments.

## Findings

- **F1 (medium; coverage, checker):** the inherited example-fragment pattern misses `words/何々.md` line 19, whose
  sentence ends with 。」 before its reading. Both examples were present and correctly preserved, but only one was
  checked: in a disposable checkout, swapping the two example lines, or replacing the second one's separator with a
  tab, still gave no error and one fragment. With closing quotation marks the wave has 121 source fragments, not 120,
  with no Russian/English mismatch. The reviewer asked for a W22-local fix, both negative cases as tests, updated
  counts and a new validation record that does not rewrite the old run. Cited: checker lines 99–105, test lines
  178–187, intake line 533, candidate 001 line 58. Confidence high.
- **F2 (medium; quiz correctness):** the unguarded B pair 増やす/広める was dismissed with the narrower-phrase group,
  but 広める's lines 16–18 teach «расширять, увеличивать охват», and the pinned English evidence
  (`docs/n2-vocabulary-batch-sources/batch-72.json`, `entryFamilies.1278460`, sense 2) lists broaden, extend, widen
  and enlarge. The bare segment «увеличивать» of 増やす fits that sense, and neither card excludes the other. The
  reviewer asked for a direct 増やす → 広める guard, with no transitive closure implied. Cited: `words/増やす.md`
  lines 4 and 9, reconciliation lines 77–79 and 131–136. Confidence high.
- **F3 (medium; Russian adaptation):** `words/命ずる.md` lines 42–45 and `words/偶数.md` line 31 kept distinctions
  whose only connection is English polysemy: order as sequence and command a view for 命ずる, and even as flat,
  equal or calm for 偶数. The reviewer asked to remove or adapt them, keeping the command/appointment and the
  mathematical の explanations, and noted that reconciliation line 48 wrongly claimed none had been carried over.
  Confidence high.
- **F4 (low; records):** reconciliation lines 259–260 called 便所/トイレ class S, against lines 55–57 and 128 and
  the algorithm: «туалет» is not equal to the qualified segment «туалет (помещение или унитаз)», so the pair is
  class O. The target exclusion is correct and stays. Confidence high.

## Optional

- **O1:** quote 判子's full current title «личная печать; штамп» at reconciliation line 145.
- **O2:** at reconciliation line 119, separate 原始's whole-word beginning/origin sense (lesson line 16; JMdict
  1261500 sense 1) from the explanation of its component 始 (line 25).

## Limits

- The seven guards the author marked conservative were examined as conservative protections, not proven necessary
  or declared synonyms; no removal was requested.
- Class O's 236 unguarded pairs stay outside adjudication. No exhaustive semantic clearance of unrelated title pairs.
- Not done: a live revisit of every dictionary page, the full 316-test suite, the historical replay, a rerun of the
  mutation campaign, a public archive, and any app or device check.

## Verbatim report

The report as returned, with line endings normalized to LF (6,776 bytes, SHA-256
`ece51ee4fc95aa5e246ba5a8c1e990a81065db95ec18407b7eae15f2cfc9c47f`). It contains no local path, so no redaction was needed.

```text
Snapshot: RU 7333fc43a3285b852c81651fe3cda5b1f3b118ba; base 79aa4e57e4b8949d90ecd7089d60c59a847964b1; EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f. No uncommitted changes included. Reviewer checkout remained at the base, with no tracked, untracked or ignored changes.

Scope: All 60 complete RU/EN card pairs, every learner-facing section, metadata, translations and examples; the 60 cited dictionary entries' forms/readings/senses in 38 pinned evidence files, plus the 広める entry; all 13 Russian-only guards and 17 relevant baseline counterpart cards. Read the reconciliation, W22 checker/tests and applicable instructions; checked intake/candidate/manifest/validation/mutation records against immutable objects and relevant inherited helpers. Reproduced the 4,942-title scan and the 5,858-file inbound/absence scans. All 69 changed paths accounted for: 68 additions and only manifest.json modified among existing files.

Verdicts: correctness NEEDS FIX (one uncovered quiz-label pair; no other Japanese factual defect established); coverage NEEDS FIX (mechanical example proof, not missing lessons); Russian comprehensibility NEEDS FIX (English-only comparisons retained); records NEEDS FIX.

Findings:
1. MEDIUM; coverage/checker; docs/translation-batches/w22-closure-check.py:99-105, tools/test_w22_closure.py:178-187. The inherited fragment regex misses words/何々.md:19 because the sentence ends with 。」 before its reading. Both displayed examples are present and correctly preserved in this snapshot, but only one is checked. In a disposable checkout, the actual W22 audit accepted both (a) swapping the two complete example lines and (b) changing the second example's sentence/reading separator to a tab: each returned errors=0 and exampleFragments=1. The first mutation also reverses the examples referenced by the following explanation. Including closing quotation marks yields 121 source pairs, with zero RU/EN mismatches, not the reported 120. Fix W22's extraction for this actual layout, add both negative cases, and update the intake/candidate count (何々: 2; wave: 121), with a new validation record distinguishing the rerun from historical output. Do not silently rewrite the old run as if it checked 121. Evidence: full audit reproduction plus W13 FRAGMENT:33-34; intake:533 and candidate:58 record the missed count. Confidence high.

2. MEDIUM; quiz correctness; words/増やす.md:4,9 and docs/translation-batches/w22-words-reconciliation.md:131-136. The unguarded B pair 増やす/広める is dismissed with the narrower-phrase group, although the match is an explicitly taught sense of the whole verb, not a component gloss or contrast. The bare answer segment «увеличивать» fits 広める's enlargement sense: base words/広める.md:16-18 teaches «расширять, увеличивать охват», and pinned EN docs/n2-vocabulary-batch-sources/batch-72.json, entryFamilies.1278460, sense 2 lists broaden/extend/widen/enlarge. Neither card excludes the other. Under the recorded criterion at reconciliation:77-79, a broader unqualified label still needs protection. Add the direct 増やす → 広める guard and reconcile the checker/intake/counts; no transitive closure is implied. This is a content/answer-pool finding, not a claimed device reproduction. Confidence high.

3. MEDIUM; Russian adaptation; words/命ずる.md:42-45 and words/偶数.md:31. These retain distinctions whose only connection is English polysemy: order/sequence and command/a view for 命ずる, and even/flat/equal/calm for 偶数. The first explicitly describes English gloss coincidences; the second merely translates the unrelated senses into Russian. The pinned EN paragraphs confirm that origin. They do not teach a Japanese or Russian ambiguity and violate this review's explicit requirement not to carry English-gloss-only comparisons into Russian; reconciliation:48 also incorrectly claims none were carried over. Adapt/remove these comparisons while retaining the useful command/appointment and mathematical の explanations. Any necessary departure from the mechanical source-link/Japanese-mention projection should be narrowly documented rather than weakening checks globally. Confidence high.

4. LOW; records; docs/translation-batches/w22-words-reconciliation.md:259-260. 便所/トイレ is called class S here, contradicting lines 55-57, 128 and the reproduced algorithm. «туалет» is not the exact qualified segment «туалет (помещение или унитаз)»; the pair is O. Change S to O. The existing target exclusion is correct and must remain. Confidence high.

Verified supporting results: 17 W22 tests passed; the unmodified snapshot closure and tools/validate.py both exited 0 (validator: 0 error(s)). The two in-memory negative controls above nevertheless passed the audit. Temporary worktree removed. All 60 RU/EN blob/raw/LF hashes, evidence-file hashes and entry pointers matched; source URL sets matched. Manifest adds exactly these 60 paths, with no prior file hash changed. Exclusions are 225 source values + 13 RU-only = 238; the record's 225 is explicitly source-only in the reconciliation, not a count defect. The ledger is byte-identical: 6,808 records; omittedOptionalLinks 587/404 records; omittedQuizExclusions 19/12; omittedQuizReadings 1/1. Title scan reproduced 468 pairs (103 guarded, 365 unguarded), with all S pairs guarded. Inbound scans found no cohort link or quiz reference on the scanned baseline paths; the 25 source-only inbound cards remain absent. Absence scan reproduced 397 baseline marker lines and two new non-absence lines. Mutation-record anchors, named tests, hashes and all 91 result counts were consistent; the mutation campaign itself was not rerun. No prohibited local path found; the sole pattern hit was an escaped LF-code snippet.

Optional: At reconciliation:145 quote the full current 判子 title «личная печать; штамп», not just its first segment. At line 119 distinguish 原始's whole-word beginning/origin sense (line 16; JMdict 1261500 sense 1) from the 始 component explanation (line 25).

Limits: The seven guards explicitly marked conservative in the author's table were examined as conservative protections, not proven necessary or as synonym declarations; no removal is requested. Class O's 236 unguarded pairs remain outside adjudication, as assigned. No exhaustive semantic clearance of all unrelated title pairs, live revisit of every dictionary page, full 316-test suite, historical replay, mutation-campaign execution, public archive or app/device check is claimed. No GitHub publication, approval, edits or delegation performed. The app's Auto mode selected the model; its family is not independently verified.
```
