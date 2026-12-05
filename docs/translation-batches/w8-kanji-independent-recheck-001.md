# W8 — independent fix recheck

Delivered on 2026-12-05 by the same native nested reviewer as the [initial review](w8-kanji-independent-review-001.md), for `cf7c156257085c5a476f53cf896b204dbab1b466`. The report below is a transcription of the delivered message, not a claim about raw transport bytes. It covers only the five-path fix delta. The later [provenance adjudication](w8-kanji-recheck-adjudication-001.md) withdraws N1 and classifies N2 as historical; this original report is preserved.

W8 #157 - same-scope fix recheck (read-only)

Snapshot: candidate cf7c156257085c5a476f53cf896b204dbab1b466 (signed, %G?=G), parent 42681641aca705b9e2226480ce682b083126b54f. RU base 0d4b31de3650f333e4995b60ef0d3c1f22cdff7b; immutable EN target d63eadfadc0f2615c8266870c5c8a3d61ddf273f read only through Git objects. Tooling commit 52ed8777 (tools/ differs between the two candidates in 0 files). cf7c1562 was read from the object store; the review worktree stayed at 42681641 with 0 status entries; no tracked file, commit, push, issue or PR was touched. The model that produced this report is not stated.

Scope actually read (five changed paths only; no second whole-wave review):
- git diff --stat 42681641 cf7c1562: exactly 5 files, +202/-3: kanji/献.md (1 line), manifest.json (2 lines), and new docs/translation-batches/w8-kanji-independent-review-001.md, w8-kanji-review-resolution-001.md, w8-author-validation-001.json. All three new docs read in full.
- kanji/献.md: full hunk, whole last «Примечания» bullet, front matter, and EN 献 sentence via git show d63eadfa.
- Not re-read: the other 29 lessons, 19 reconciled words, 106 wrapper cards, 30 strokes, tooling. The diff touches none of them, so the first-review verdict on them stands unchanged.

Commands and results:
1. kanji/献.md diff: only the last note changed. Before: «...建, 検, 今, 金 и 近; такое чтение нельзя считать неверным лишь потому, что оно принадлежит другому знаку.» After: «...建, 検, 今, 金 и 近. Совпадение чтения не означает общего значения с 献.» The preceding 供, 与, 給, 仕, 杯 sentence and the 独/猫/状/犬 line are unchanged. Front matter unchanged: distractors [猫, 状, 犬]; quiz_exclusions [供, 与, 給, 仕, 杯]. None of 建 検 今 金 近 is a distractor or exclusion. No links added or removed.
2. Manifest: I ran build_manifest(root) from the unchanged tools/ on a clean extraction of cf7c1562. The result equals the committed manifest.json as JSON. Manifest delta 42681641 to cf7c1562 is only contentVersion (b53229146a7c4ae8 to 6bf2ce7673907128) and files/kanji/献.md (9021c360...40c8 to c7edf7d8...81d3). The sha256 of the committed 献.md blob equals the new manifest hash.
3. validate.py on the extracted cf7c1562 tree with tools materialised from the commit's own objects: "0 error(s)", exit 0, 22 s. The archive honours export-ignore, so docs/ were not in that extraction.
4. Transcription check: character diff of the doc body against my saved first report. Exactly two differences (see N1). All verdicts, findings, counts (46 of 107 glosses), Optional and Limits text are identical.
5. Test history: test_word_quiz_exclusion_rule_does_not_change_legacy_kanji_behavior exists at base 0d4b31de and is absent from 42681641 and cf7c1562. The sibling test_word_jlpt_raw_declaration_rule_does_not_change_legacy_kanji_behavior remains. Three test_kanji_exclusions_* tests were added.
6. Replacements: EN 献 distractors [猫, 独, 状]; RU [猫, 状, 犬]. EN 挙 [巻, 探, 掃]; RU [巻, 探, 手]. 独 and 掃 are absent from base and candidate; 犬 and 手 are existing base cards not used by EN for these lessons. 献.md and 挙.md:60 name 犬 and 手 as the distractors.
7. w8-kanji-intake.json (unchanged) still holds the 42681641 hash for 献.md; w8-kanji-reconciliation.md (unchanged) has no 献 "never offered" entry.

Verdicts (bounded to the five changed paths; inherited first-review verdicts stand for everything else):
- Correctness: CLEAN. The corrected sentence states no quiz behaviour and contradicts nothing in 献.md, its front matter or EN; the manifest equals a rebuild; validate.py reports 0 errors.
- Coverage: CLEAN. The EN deviation is now recorded in the resolution doc; the diff adds no unreconciled source claim.
- Russian comprehensibility: CLEAN. «Совпадение чтения не означает общего значения с 献.» is natural, short and unambiguous.

Finding dispositions:
- Finding 1 (Low; correctness/traceability; kanji/献.md:61): RESOLVED. The ambiguous sentence is gone and no answer-option claim remains. Resolution doc facts verified: EN says 建 検 今 金 近 "are never offered as wrong answers"; RU has none of them as distractors/exclusions; the doc records that the generator behaviour was not tested. Confidence high.
- Finding 2 (Low/optional; Russian comprehensibility; 46 of 107 quoted neighbour glosses differ from base card titles): OPTIONAL, not adopted. The resolution doc is consistent with my report (readable subsets/paraphrases, not used for exclusions). Not blocking. Confidence medium-high.
- Optional notes from the first review: narrower RU tests and removed legacy-kanji test: optional, accurately acknowledged. 犬/手 radical-as-distractor: optional, claim verified as in item 6. 改善 «кайдзэн»: optional, pre-existing at base. 幹 CRLF in EN vs LF in RU: optional, normalization only.

New findings (both Low, documentation/traceability; neither is a content defect):
- N1 (traceability) docs/translation-batches/w8-kanji-independent-review-001.md header: it says the text below is the delivered message "unchanged". The body differs from my saved first report in two places: (a) the Snapshot phrase reads "no uncommitted files" where my text read "no unstaged/uncommitted files"; (b) a trailing line "I remain available for a same-scope fix recheck." is present in the doc but not in my saved copy. I cannot confirm whether the delivered message carried (b): UNVERIFIED either way. The doc elsewhere says it is a transcription, not a byte copy. Correction: say "transcribed, near-verbatim" or list those two differences. Evidence: character diff. Confidence high.
- N2 (traceability) docs/translation-batches/w8-author-validation-001.json: it is explicitly bound to 42681641 (toolingRevision 52ed8777, sourceRevision d63eadfa, kind author-mechanical-validation-not-semantic-acceptance), so it is honest. Its numbers match my first-review observations (127 tests, 0 validate errors, 26 negative-control failing subcases, 110/106/19/30 counts). At cf7c1562, though, its manifest contentVersion (b53229146a7c4ae8), CI run and both ZIP export hashes are stale, and the changed bytes (献.md, manifest.json) have no author mechanical record. My manifest rebuild and validate.py run cover only part of that. Correction: a later record, or the later metadata recheck, should bind the final acceptance snapshot. Likewise the intake's 42681641 hash for 献.md will differ from the manifest at cf7c1562; the resolution doc says so. Confidence high.

Optional: none new.

Limits:
- Only the five changed paths were re-read; the unchanged 29 lessons, 19 words, wrappers, strokes and tooling rest on the first review.
- The author's CI run URL and the two ZIP export hashes in the validation record were not independently verified.
- validate.py ran on an archive extraction plus the commit's tools/; I did not run the 127-test suite, the budget checker or the author's closure checker at cf7c1562 (tools/ is unchanged, learner-content change is one line).
- EN generator behaviour for "never offered" was not tested. No native-speaker, device, Android or app behaviour was checked.
- The intake and the validation record are author evidence, not acceptance. Structural passes are not semantic acceptance. Tracking, progress and the reviewed-source record were not assessed.
