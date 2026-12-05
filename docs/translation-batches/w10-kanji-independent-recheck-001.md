# W10 — independent fix recheck

Delivered on 2026-12-05 by the same native nested reviewer session (`4bea0c8b-b425-4e84-a242-04d503c46977`, read-only) as the [initial review](w10-kanji-independent-review-001.md), for `12020326885e8b9dbd6f5442c2864050e84271ef`. It covers the seven-file delta from `f09cf98f919858347fce0134b22b86ef3ca30276`: the three lesson edits (幣, 推, 揚), the regenerated intake and manifest, and the two records added in that commit, checked against the claims of [review resolution 001](w10-kanji-review-resolution-001.md). It is not a new full audit of the 34 lessons or the 23 reconciled words. It did not review the content of [author validation 001](w10-author-validation-001.json), and it does not cover the acceptance metadata added later. The report says GitHub Copilot Auto mode was active and that it cannot attest which model produced it; do not count it as any specific model family. The text below is the message as received in the author's session, unchanged (UTF-8 SHA-256 `60f7b833d147399a786a55d609e708ac98225c6af5bf3cafdf7b62c9bf9a3450`, without a final newline); it is not a claim about raw transport bytes. Its one finding, an erratum to resolution 001, and the dispositions are in [review resolution 002](w10-kanji-review-resolution-002.md).

W10 independent recheck 001 (read-only)

Snapshot: 12020326885e8b9dbd6f5442c2864050e84271ef, detached in my own worktree; git status clean; nothing edited, committed or pushed. Parent f09cf98f9 only adds docs/translation-batches/w10-author-validation-001.json (161 lines; I checked that it changes no content but did not review it). f09cf98f9..12020326 changes 7 files: review record, resolution record, intake, manifest, and kanji/幣.md, 推.md, 揚.md. Base for line comparisons: candidate b2305703 and RU base 0d2a21d. EN target d63eadf, read only from git objects.

Scope: everything in the 7-file delta, plus claim-by-claim checks of the resolution record against the trees:
- the transcribed review, byte for byte;
- the 揚–登 pair and its wording;
- the reasons for not adopting the other pairs;
- regressions in the three edited lessons;
- fresh runs of the tool suite.
I did not re-read the 34 lessons or the 23 words beyond the edited lines.

Transcription: w10-kanji-independent-review-001.md, from "W10 independent content review 001" to the end, is byte-identical to my delivered message: 7,891 bytes, SHA-256 19dda465faad0e21f0e2137b406d4f57b544983ea158c95a5c577247bf3e27e6, matching yours.
- <k> and <temp> are literal; there is no &lt;.
- The two-space indents under Finding 2 and on the "The dispatch also described…" line are correct.
- The file uses LF with a final LF.
- The intro (line 3) is fair. It names the snapshot, the read-only role and the scope; excludes f09cf98f9, the resolution edits and acceptance metadata; and states that Auto mode means the model cannot be attested.

Fresh checks at 12020326:
- validate.py: 0 errors, exit 0.
- unittest discover -s tools -p "test_*.py": 146 tests OK.
- check_content_budget: files 6198, entries 6207, retainedBytes 18169629 (+479 vs the candidate), inflatedBytes 18187793, localZipBytes 9071874, exit 0.
- build_manifest: 6189 files, version bed719b0a9b6855f; git diff --exit-code manifest.json exits 0.
- w10-closure-check.py --output <temp>: errorCount 0, unexpectedChanges 0, addedRuExclusionOccurrences 28. The output's SHA-256 07D913ED…CABCA32 equals the committed intake's.

Finding status
1. F1 (583 vs 593): resolved by the erratum. 538−32+16+71=593, and 27−27+31=31 for quiz exclusions; 登 is present, so 揚–登 adds no omission. I did not reproduce the acceptance dry run that gave 593.
2. F2 (undisclosed rationale rewrites): partially resolved. The disclosure exists, and its locations and descriptions are exact. My script stripped cohort wrappers from the candidate and compared it with the base. It found exactly the listed lines, each a real rewrite rather than punctuation only: 仮:58, 房:53, 挙:62,64, 整:55, 敷:52, 斉:60, 斜:53, 献:61, 脈:46, 遣:52,55,56,57. 布 and 線 differ only at line 11 (distractors). Residual problem:
   - Severity: low. Facet: record accuracy. Location: w10-kanji-review-resolution-001.md:8.
   - Defect: the record says "11 lines change beyond link wrappers", but its own list, and the trees, give 14: 8 single lines + 挙 2 + 遣 4.
   - Fix: write "14 lines".
   - Evidence: script diff 0d2a21d→b2305703.
   - Confidence: high.

Optional notes
1. 幣:54 and 推:56 quotes: resolved.
   - 幣:54 now quotes 貨 «товары; груз; валюта» (candidate: «товар; груз; денежные знаки»).
   - 推:56 now quotes 測 «измерять; замерять» (candidate: «измерять; оценивать»).
   - The rest of both lines is unchanged.
   - The overlap claims still hold. 幣:29 gives «денежные знаки, деньги: 貨幣 «деньги; валюта; монета»». 測:21 says it also occurs «в словах о предсказании или оценке», which supports 推測. EN 推 quotes 測 as "measure, gauge".
2. Mnemonic and note quotes not changed: optional, acceptable. 勧:25, 稚:55, 測:46 and 溶:22 are a mnemonic, a note, a note and a mnemonic. Each quote is the first segment of the current title (力 «сила; мощь», 地 «земля; местность», 則 «правило; следовать образцу», 容 «вмещать; облик»).
3. Older word prose not changed: optional, acceptable. Lines 一致:28, 実施:25, 提出:27, 教授:28, 納得:28 and 紙幣:27 are component glosses. For all six, the EN delta from the recorded sourceCommit 6af98cb7 to d63eadf reproduces the source once cohort wrappers are stripped, so the claim "the target adds only the link wrapper" holds.
4. 揚–登: resolved (applied); the pair is justified.
   - Front matter is [上, 起, 飛, 賛, 挙, 登]; the bullet is at 揚:53, after the 挙 bullet at :52.
   - The direct pair is supported by the lesson itself: kunyomi あ.がる; readings-table :36 gives 揚がる «…подниматься высоко (например, о флаге)»; the Daijisen first sense is «подниматься или поднимать высоко»; and :51 warns against treating «подниматься» as one character's meaning. The 登 title is «подниматься; взбираться».
   - The wording is accurate and natural.
   - The EN claims check out: EN 揚 excludes [上, 掲, 昇, 起, 飛, 賛], with no 登. EN titles are 登 "climb; ascend", 昇 "rise; ascend" and 起 "wake; rise".
   - Consistency scan: the only RU kanji titles containing «подним» are 挙 (already paired), 揚 and 登 (now paired), so no other present card needs the pair.
   - No regression: 揚.md changes only at :14 and :53.
5. 童–幼 not adopted: optional; the reason is accepted. The titles are as quoted, there is no EN pair, and RU 稚 excludes [幼, 若, 児, 童, 子], so it covers both.
6. 普–布 not adopted: optional; the reason is accepted. RU 敷 excludes [布, 普, 散, 床]. In 普 «распространение» appears only as the gloss of 普及. 布 describes its own spreading/distributing sense. Neither card shows the other's title as a meaning.
7. 授業 half-width readings: optional; outside W10.

Other resolution claims verified:
- the intake regenerated with three lesson hashes and 27→28;
- contentVersion 08bf19502b1a0372→bed719b0a9b6855f;
- "Author changes outside the review: None" matches the diff-stat;
- 仮 3 and 遣 9 counts, and 提–推 declared on 推;
- the EN 童/幼/普/布 titles, with no EN pair.

Additional optional point (record wording only):
- Location: resolution :13.
- "dashes around items that became links change to commas" holds for 24 of the 25 items newly linked in these lines. 仮:58 keeps «[装](装.md) — «наряд; снаряжение; притворяться» — пересекается…», while 借 and 許 on the same line use commas.
- The Russian is correct either way.
- Fix: qualify the sentence ("except 装 in 仮:58"), or restyle 仮:58 to commas in a later pass.
- Not learner-harmful.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN. Resolution-record accuracy NEEDS FIX: low severity, only the count "11" → "14" at :8.

Limits:
- I did not reproduce the acceptance-step ledger dry run (593).
- I did not content-review w10-author-validation-001.json.
- I did not re-fetch external dictionaries in this recheck; Daijisen and the jōyō table are taken as quoted in the lesson, which the initial review accepted.
- No reader, app or device checks.
- The recheck covers the delta and the claims listed above, not a fresh full read of the cohort.
- Auto mode was active: I cannot attest which model produced this report, so it should not be counted as any specific model family.

I remain available for a further recheck.
