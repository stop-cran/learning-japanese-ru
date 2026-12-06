# W14 independent recheck — 2026-12-06 UTC

**Snapshot:** records and checker commit `6b88bb4d44cf99f7cb0b4c9a62e552ed2407f9f0`, learner commit `fac1c342f907991699fd4b1cc6080678561d82a0`. The [initial review](w14-kanji-independent-review-001.md) read snapshot `995c82a0c56ee645f292ce0b1d18a3954ef49f8c`, learner `fd8611fe92379ccd8ac9922a3e3e0022ebc7d7e2`. RU base `56c24c84b3c0563b7d5369d88f2f16d6123c8da2`; EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

This is a focused recheck, not a second complete W14 audit. The same read-only native reviewer session that returned reports D and C did it, holding report C in context. It does not identify its underlying model (Auto mode) and edited no repository file.

## What the reviewer read

- **Lessons:** the complete delta of the six edited lessons (堪 弧 扱 挟 祭 筆) and the explanations around it.
- **Guards:** the seven new direct guards, and the target-order prefix of each of the seven cards with Russian-only exclusions.
- **Declined pairs:** the current RU labels and relevant meanings of every pair the [resolution record](w14-kanji-review-resolution-001.md) names as declined.
- **Records:** the resolution record, the initial review record, and the checker and manifest deltas. It compared the preserved historical records with their earlier bytes.
- **EN captures:**
  - JMdict 1505090 文, sense 2, in `docs/n1-sources/batch-019-comparisons-jmdict.xml`;
  - JMdict 1487770 筆 in `docs/n1-sources/batch-117/reconciliation-002/jmdict-families.xml`;
  - the KANJIDIC2 records of 処, 挟 and 持 at the three paths the resolution record cites.
- **Live entries:** Jisho 記す 1223140, 筋 1241750, 祭る 1295250, 扱う 1153440, 挟む 1600740, 礼 1557450, 追う 1432410, 司る 1306630 and 営む 1173420. On Weblio it read the Digital Daijisen sections for 筆, 礼, 扱う and 追う, and kept them apart from other dictionaries and generated examples.

## Reruns

The reviewer ran these one after another on a separate temporary tree built from the exact Git blobs of `6b88bb4d`:

- Checker `--revision fac1c342`: exit 0, errors `[]`. Decisions: 35 author, 14 restore, 51 wrap, 35 copy-strokes, 25 whole. `verifiedLedger: false`.
- `tools/validate.py`: «0 error(s)», exit 0.
- `unittest` on `test_w14_closure.py`: 12 tests, OK.
- Negative controls:
  - `fd8611fe` exits 1 with five exclusion mismatches;
  - `7fbac1dd` exits 1 with two (扱 and 挟).
- Candidate output 002 matches a fresh audit. The raw hashes of the checker, candidate 002 and manifest match the resolution record.
- The manifest's `contentVersion` is `ed5dca1f5ee22bc3`, and only the six edited lessons' entries changed.
- These are byte-identical to their earlier commits: the initial reconciliation, the status register, candidate 001, validation 001 and the focused tests.

## Statuses of earlier findings

| Finding | Recheck status |
|---|---|
| F1: 筆 vs 房 | **Resolved.** `kanji/筆.md:12` directly excludes 房. The broad Russian «кисть» is guarded without changing either lesson's Japanese meaning. |
| F2 (optional): duplicated kana in 堪 | **Resolved.** `kanji/堪.md:33, 35, 42, 43` remove only duplicated kana. The order, the remaining forms, the reading metadata and the meanings are sound. The optional change at `:23`, «заслуживать внимания ценителя», no longer limits appreciation to watching or listening. |
| F3: 筆 vs 書 | **Resolved.** `kanji/筆.md:12` directly excludes 書, and `:50` keeps the explanation of the writing overlap. Report C's `:49` was correct at `fd8611fe`; the new metadata line moved it to `:50`. |
| F4: 弧 vs 線 | **Resolved.** `kanji/弧.md:14` excludes 線 after the target's 曲 and 円. The geometric explanation is intact. |
| Seven author-scan guards | **Accepted within their direct-pair boundary.** 筆→文 rests on written text (文 1505090 sense 2; 筆 1487770 sense 3); 筆→記 on writing down; 弧→筋 on 筋's line sense; 祭→拝 on worship; 扱→処 on dealing with a matter; 挟→間 on "between"; 挟→持 on the broader "hold". None is a transitive inference, and none equates every sense of the two cards. The EN prefix is `[曲, 円]` for 弧 and empty for the other six cards. Every prefix and appended value matches the checker. |
| Declined «Варианты» → «Знаки» | **Optional, not adopted.** The reviewer agrees that it is corpus-consistency polish, not a correctness finding. |

## New findings and author corrections

Each correction below is a dated entry. It corrects the signed records without rewriting them.

**F5 (minor; records; high confidence).** The resolution record's first "Other corrections" bullet says "13 values on 7 cards". The values it lists, and the checker, contain 12: 氏 1, 倣 1, 筆 4, 弧 2, 祭 1, 扱 1, 挟 2. The reviewer counted them from the checker's syntax tree and from the lessons' actual fields.

**Correction (author, 2026-12-06).** For `fac1c342`, read that bullet as "12 values on 7 cards".

After F6 and F7, learner commit `2ae0226be9b611b657595c501a5713f378379d83` has **14 values on 7 cards**: 氏→姓; 倣→則; 筆→房, 書, 文, 記, 画; 弧→線, 筋; 祭→拝, 礼; 扱→処; 挟→間, 持. The checker's `RU_ONLY_EXCLUSIONS` (lines 27–29) registers exactly these. Reconciliation line 82 ("Two") is not rewritten.

The reviewer also noted an ambiguity in the resolution record's opening sentence. Its "two further guards" in `fac1c342` are three pair values on two cards: 扱→処 and 挟→間, 持.

**F6 (medium; quiz correctness; high confidence in the label overlap).** The resolution record declined 筆/画, but missed a documented meaning of 筆. JMdict 1487770 sense 2 reads "writing with a brush; drawing with a brush; penmanship; something drawn with a brush", with no rare or archaic tag. So the segment «изображение» in 画's bare title «изображение; черта» can describe 筆 in that sense. Neither card declared the pair. The finding is a direct overlap; it does not claim that every image is a brush. The app's actual co-selection of the two was not measured.

**Correction (author, 2026-12-06).** `kanji/筆.md:12` in `2ae0226b` appends 画: `quiz_exclusions: [房, 書, 文, 記, 画]`. 画 is unchanged. Treat the resolution record's 筆/画 decline as withdrawn. The 筆/字 and 筆/史 declines stand, and the reviewer raised no finding on them. The author read sense 2 in the EN capture `docs/n1-sources/batch-117/reconciliation-002/jmdict-families.xml`.

**F7 (medium; quiz correctness; high confidence in the label overlap).** The resolution record declined 祭/礼 by comparing 礼 «поклон» with 祭 «поклонение» only. That misses the reverse direction. 礼 also means a ceremony or ritual, so the segment «обряд» in 祭's title can be a correct answer for a bare 礼 question. 礼's short title «поклон; благодарность» does not limit what the displayed kanji means. Evidence: JMdict 1557450 sense 5 "ceremony; ritual"; Digital Daijisen れい【礼】 sense 4, 儀式, with the example 即位の礼. The existing 祭→拝 guard does not protect this pair transitively. The app's actual co-selection was not measured.

**Correction (author, 2026-12-06).** `kanji/祭.md:12` in `2ae0226b` reads `quiz_exclusions: [拝, 礼]`. 礼 is unchanged. The decline's comparison of «поклон» with «поклонение» still holds, but only in that direction; the direct pair now guards both. It does not claim that bowing equals worship. The author read sense 5 in the EN capture `docs/n1-sources/batch-068-comparison-jmdict.xml`; it did not refetch Digital Daijisen.

**F8 (minor; records and provenance; high confidence).** Two descriptions overstate their boundary:

1. The resolution record's "Runtime-change guard" bullet says that none of `manifest.json`, the test and the W14 records "is runtime content". But `manifest.json` is generated runtime metadata, and it lies outside the checker's eight-folder scan. The reviewer checked its six-entry change separately.
2. The initial review record says that both reports "read only immutable Git objects (`git show 995c82a0:<path>`)". The reviewer also read files in a clean worktree at that snapshot, and scratch texts it had verified against the named blobs. The pinned snapshot itself is not in doubt.

**Correction (author, 2026-12-06).**

1. Read the bullet as follows. Outside the eight folders, the diff changes three kinds of file:
   - `manifest.json`, generated runtime metadata that ships with the lessons;
   - `tools/test_w14_closure.py`;
   - the W14 records under `docs/translation-batches/`.

   `.gitattributes` marks `docs/` and `tools/` as `export-ignore`, so the last two do not ship. The checker does not scan the manifest; it is checked by regenerating it twice and comparing its entries. At `fac1c342` only the six edited lessons' entries and `contentVersion` changed. At `2ae0226b` only the entries of 筆 and 祭 and `contentVersion` change.
2. Read the initial review record's sentence as: both reports read snapshot `995c82a0` through its Git objects, through a clean worktree at that commit, and through scratch texts verified against the named blobs.

## Author verification of `2ae0226b`

The checker, generated manifest, candidate output 003 and this record are in one signed commit that follows `2ae0226b`.

- Checker `--revision 2ae0226b`: exit 0, errors `[]`. Decisions: 35 author, 14 restore, 51 wrap, 35 copy-strokes, 25 whole. `verifiedLedger: false`. [Candidate output 003](w14-closure-candidate-003.json): 57,235 bytes, SHA-256 `218c96e623d5a78e372b79261abe713f998c4f5e96070f5a2038e6074fc30575`.
- Negative controls:
  - the revised checker against `fac1c342` exits 1 with exactly two errors, for 祭 and 筆;
  - the previous checker (`6b88bb4d`) against `2ae0226b` exits 1 with the same two errors.

  So each new value is required, and the learner commit changes nothing else that the checker checks.
- The checker changed only in its `RU_ONLY` data and comment; its SHA-256 is `6266463348344ca8a14dacf428de8907276d03ed2b5362cf2872da30135320bf`. Each of the 76 mutants of this checker made `test_w14_closure.py` fail. None survived, none failed only with errors, and the checker was restored byte for byte.
- `tools/build_manifest.py`, run twice, produced identical bytes:
  - `contentVersion` changed from `ed5dca1f5ee22bc3` to `50c578ca270a6587`;
  - the manifest is 577,197 bytes, raw SHA-256 `60f01eff8c97732e78598303feb906a669611ab399b00b34bba1044c22755e74`, with 6,428 file entries, 3 images and 2 scenes;
  - against `6b88bb4d`, its diff is exactly three lines: `contentVersion` and the entries of 筆 and 祭, which equal the raw SHA-256 of the committed lessons (`4248b569…` and `c839666e…`).
- `tools/validate.py`: «0 error(s)», exit 0.
- Tests: the full suite ran 182 tests, OK; the closure suites (`test_w*_closure.py`) ran 55 tests, OK; `test_w14_closure.py` alone ran 12 tests, OK.
- `tools/check_content_budget.py`: exit 0, with 6,442 files, 6,451 entries, 18,991,209 retained bytes, 19,009,373 inflated bytes and a 9,460,809-byte local ZIP. That is 10 retained bytes more than at `fac1c342`: the two added values `, 画` and `, 礼` take 5 UTF-8 bytes each.

## Combined verdicts

At `6b88bb4d` the reviewer's verdicts were:

- correctness: NEEDS FIX (F6, F7); these are new findings, not regressions in the repaired passages;
- coverage: CLEAN within this focused assignment;
- Russian comprehensibility: CLEAN;
- records: NEEDS FIX (F5, F8, and the rationales for the declined pairs in F6 and F7).

The corrections above answer each one. The same reviewer is asked to recheck them at the commit that adds this record; its answer will be appended here in a later commit.

## Recheck of the corrections

The same reviewer rechecked the corrections at `2b3019a06a0c0c766f286a89f4aac3368eebe93b`, the commit that adds this record. Its learner revision is `2ae0226be9b611b657595c501a5713f378379d83`. The reviewer compared the records and the checker with `6b88bb4d` and the lesson fields with `fac1c342`. It made no tracked changes and published nothing. Its model is unknown: Auto mode selects the model.

**Scope.** Only the answers to F5–F8. That covers both lesson-field changes, the checker's data and comment, candidate output 003, the manifest delta, and every line of this record above, including the corrections and the author's verification claims. It was not a fresh semantic audit of other pairs. The reviewer confirmed that the EN batch-068 capture holds JMdict 礼 1557450 sense 5, “ceremony; ritual”.

**Reproduced.** It counted 14 Russian-only values on seven cards and reproduced candidate output 003 byte for byte. The sizes and SHA-256 values of the checker, the candidate and the manifest match this record. The manifest has 6,428 file entries, 3 images and 2 scenes, with `contentVersion` `50c578ca270a6587`. Against `6b88bb4d`, only `contentVersion` and the entries of 筆 and 祭 differ, and both entries equal the committed lesson bytes. The earlier review and resolution records, the focused tests and the ledger are unchanged.

**Commands.** The reviewer ran these one after another on a temporary tree of 6,472 Git blobs from the snapshot, not on its own older checkout:

- the new checker with `--revision 2ae0226b`: exit 0, errors `[]`; 35 author, 14 restore, 51 wrap, 35 copy-strokes and 25 whole decisions; `verifiedLedger: false`;
- `python -X utf8 -B tools\validate.py`: exit 0, «0 error(s)»;
- `python -X utf8 -B -m unittest discover -s tools -p test_w14_closure.py`: exit 0, «Ran 12 tests in 0.601s», OK;
- the new checker on `fac1c342`: exit 1, with exactly two exclusion mismatches, for 祭 and 筆;
- the unmodified `6b88bb4d` checker on `2ae0226b`: exit 1, with the same two mismatches.

The last two are the expected negative controls, not failures of the new snapshot.

| Finding | Disposition | Reviewer's reason |
|---|---|---|
| F5 | resolved | The correction gives 12 values at `fac1c342` and 14 after F6 and F7. The checker and the lesson fields agree, and the old receipts were not rewritten. |
| F6 | resolved | 筆 line 12 is `[房, 書, 文, 記, 画]`. 画 is appended after the earlier guards, the checker requires it, and the generated files include it. The record keeps the direct overlap with a secondary meaning and withdraws only that decline. |
| F7 | resolved | 祭 line 12 is `[拝, 礼]`. The pair is declared directly, not inferred through another pair. The record still distinguishes bowing from worship and still notes that how often the app selects both is unmeasured. |
| F8 | resolved | The record now names the manifest as generated runtime metadata outside the checker's eight folders. It separates exported content from the export-ignored `docs` and `tools`, and gives the initial review's actual sources: Git objects, clean snapshot worktree files and blob-verified scratch copies. |

The reviewer found no new confirmed defect and no regression where the files changed.

**Verdicts for this correction delta:**

- correctness: CLEAN;
- coverage: CLEAN for the narrow scope;
- Russian comprehensibility: CLEAN for the changed lines;
- records: CLEAN within the boundary between what the reviewer checked itself and what the author reports.

**Reviewer's limits.** The recheck closes F5–F8 only; it is not a new approval of the whole corpus. The full suite, the closure suites, the 76-mutant campaign, the double manifest regeneration and the archive budget remain author-reported: the record attributes them correctly, but the reviewer did not certify them by rerunning them. The reviewer accepted no ledger and ran no device or reader test. It made no release acceptance, frequency claim or claim of exhaustive quiz safety. The earlier review's other scope limits still apply.

## Limits

- The seven added guards and the edited 堪 passages introduced no confirmed regression.
- The declined list is not cleared wholesale. F6 and F7 corrected two entries; the named comparisons turned up no other confirmed missing direct pair.
- Nothing here establishes exhaustive quiz safety or how often a secondary meaning occurs. There is no native-speaker approval, learning-effectiveness measure, reader or device test, or release acceptance.
- The reviewer did not rerun these author checks: the full suite, the closure suites, the mutant campaign, the double manifest regeneration and the archive budget.
- No ledger was accepted by this recheck. The unchanged parts of the wave keep report C's reading scope and limits; the new findings add to that report rather than claim that the initial audit found them.
