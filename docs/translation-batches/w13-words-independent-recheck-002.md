# W13 independent recheck — 2026-12-06 UTC

**Snapshot:** revised learner commit `2323af0790da8424b4eae0515cccb9467d50176f` and records/checker commit `47eb5ec58914b026028d6f6068275e61bc656e58`, compared with the [initial review](w13-words-independent-review-001.md) at `5b9fec40be2f73461380ffeae73c35b059120985` (learner `48b2ee2cf0e8f5cab6ca1deaeb2ee01ce4d37018`). RU base `1ea9a086ddee149ac23b7a4b034e702bd39d637f`; EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

The same read-only native reviewer session that returned reports A and B, holding report B in context, read the diffs `5b9fec40..2323af07` (four lessons) and `2323af07..47eb5ec5` (checker, tests, manifest, candidate output 002 and the two new records) in full. It also read both new records in full and grouped the diff `1ea9a086..2323af07` by top-level folder. Its reruns ran in a temporary detached worktree at `47eb5ec5`, which it removed afterwards. It edited no repository file. It does not identify its underlying model (Auto mode). Its statuses for report A's findings rely on the [initial review record](w13-words-independent-review-001.md)'s summary of A plus the current bytes.

**Reruns:**

- Checker `--revision 2323af07`: exit 0, errors `[]`; decisions 58 author, 4 wrap, 2 restore; `verifiedLedger: false`.
- Checker `--revision 48b2ee2c`: exit 1 with exactly three errors (しつこい `quiz_exclusions`; the fragments of そういえば; the fragments of そのため).
- `unittest tools.test_w13_closure`: 9 tests, OK.
- `tools/validate.py`: «0 error(s)», exit 0.

| Finding | Recheck status |
|---|---|
| B-F1: しつこい vs うるさい | **Resolved.** うるさい is appended to しつこい's `quiz_exclusions`. JMdict 1481920 sense 2 (EN `batch-22.json`) and RU うるさい:17 «докучливое, назойливое» support it. A one-sided declaration matches the convention; 強引 already lists うるさい one-sidedly. |
| A-F1 = B-F2: しつこい vs 強引 | **Resolved.** 強引 is appended. JMdict 1005550 sense 1 and RU しつこい:16 support it. The Digital Daijisen quotation is report A's evidence and was not refetched. The [resolution record](w13-words-review-resolution-001.md) corrects reconciliation line 31 without rewriting it. |
| A-F2 = B-F3: joined example lines | **Resolved.** そういえば:21–23 and そのため:34–36 follow the EN layout: sentence, then the parenthesized kana reading, then «значит …». The Japanese text, the readings and the Russian prose are unchanged. |
| A-optional = B-F4: それなのに:19 | **Resolved.** «Я достаточно поспал.» matches 十分寝ました and keeps polarity and tense. |
| A-F3: fragment count and W10 helper | **Resolved for the guard; record corrected below (R1).** The W13 guard is an exact, ordered, separator-sensitive, per-lesson list comparison after CRLF→LF. It covers Japanese sentences ending in 。？！?! followed by optional spaces or one line break and a parenthesized kana reading. It does not cover word-level glosses without sentence-final punctuation or Russian translations; the Japanese-token guard still catches deleted Japanese text. The new test's three subtests plus the moved-reading case match "four cases". The reviewer judged by inspection that the three described mutants would fail the fixtures; it did not rerun the mutant campaign. |
| A-F4 = B-O2: path scope | **Resolved by the record correction.** `1ea9a086..2323af07` changes `words` 60, `kanji` 4, `manifest.json` 1, `docs` 6 (all W13 records and the checker) and `tools` 1 (the test), as the resolution record states. |
| B-O1, B-O3 | **Optional, not adopted.** The reviewer agrees. |

**R1 (new; low; records; high confidence).** The resolution record's A-F3 row says the 118 source fragments are "116 separated by a space, 2 by a line break". That split is wrong. With the checker's own `FRAGMENT` pattern over the 58 EN lessons, the reviewer counted **83** separated by spaces and **35** by a line break; the total 118 equals the sum of `exampleFragments` in [candidate output 002](w13-closure-candidate-002.json). Line-break fragments: こちらこそ 3; ごくろうさま, しびれる, しぼむ, しみじみ, しゃがむ, しゃっくり, しゃぶる, じゃんけん, ためらう, ため息, たんす, ちり紙, 努める, 務める, 定員 2 each; そういえば, そのため 1 each. The initial candidate kept 33 of the 35; the two it joined are exactly the A-F2 pair. The initial review record's phrase "the W10 helper misses the two newline-separated readings" likewise implies that only two exist. This is a records error only: the guard compares whole lists regardless of the split.

**Correction (author, 2026-12-06).** This dated entry corrects the signed records without rewriting them. Read the resolution record's sentence as: the 58 source lessons contain **118** fragments, **83** separated by spaces and **35** by a line break; the W10 helper counted 116 of the 118. Read the initial review record's A-F3 phrase as: the W10 helper misses the two **unindented** line-break readings, in そういえば and そのため; the other 33 line-break readings are indented, which W10's pattern requires. The author reproduced both counts at EN `d63eadf`, using the W13 `fragments` function and the W10 `examples` function on the same 58 lessons. Space-separated: 83. Line-break: 35, with the same per-lesson distribution as above. W10 total: 116. The only two fragments W10 does not match are そういえば「そういえば、駅で山田さんに会いました。」 and そのため「医者になりたいです。そのために勉強しています。」. Those are also the readings the initial RU candidate joined. The reviewer specified this fix but has not reread this correction.

**Combined verdicts** for the original assigned learner scope plus these exact fixes:

- Japanese correctness: CLEAN.
- Declared coverage: CLEAN.
- Russian comprehensibility: CLEAN.
- Records: R1 corrected by this entry; no other open finding.

The reviewer found the initial review record accurate against report B, including its own disclosed relabelling of B's correctness verdict as NEEDS FIX for the quiz ambiguity. It found that the record does not overstate proof.

**Limits.**

- Weblio and Digital Daijisen were not refetched.
- The reviewer did not rerun the 34-mutant campaign, the 170-test discover, manifest reproducibility or the archive budget.
- The reviewer did not recompute the manifest hashes or the proposed ledger figures (627→621 optional links; 42 omitted exclusions; quiz readings from 5 records with 8 values to 3 records with 6).
- Report A's original text is not verifiable beyond the initial review record.
- No device or reader test was run, and no frequency, native-speaker, learning-effectiveness or release claim follows.
