# W14 independent recheck of the self-review fixes — 2026-12-06 UTC

**Snapshot:** records, checker and test commit `711afde209bec8c38ac92532a004a0042edfb126`, learner commit `a2060ad18c3395737a32ad30b366f8c1d7eb1a69`. The comparison head was `96bf309d2f26c90311a00038dfb5ddf1e02048cf`, the PR head that the [self-review](w14-pr-self-review-resolution-001.md) read. RU base `56c24c84b3c0563b7d5369d88f2f16d6123c8da2`; EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

This is a narrow recheck of the self-review fixes, not a new W14 audit. The same read-only native reviewer session that returned the [initial review](w14-kanji-independent-review-001.md) and [recheck 002](w14-kanji-independent-recheck-002.md) did it. It fetched the branch, verified `FETCH_HEAD` and read a detached temporary checkout. It does not identify its underlying model (Auto mode). It included no uncommitted change, edited no tracked file and published nothing.

## What the reviewer read

- **Lessons:** the two changed lessons, `kanji/凝.md` and `kanji/激.md`.
- **Checker and tests:** the delta `a2060ad1..711afde2`, the restoration algorithm and the affected test fixtures in context.
- **Generated files:** candidate output 004 and the manifest.
- **Record:** all 58 lines of the self-review resolution record.
- **Japanese sources:**
  - the KANJIDIC2 records of 凝, 凍, 固 and 硬 that the resolution record cites;
  - 激 in `docs/n1-reviews/batch-103-rendered-792/applicable-kanjidic2.xml` and 摩 in `docs/n1-sources/batch-130-reconciliation/kanjidic2-records.xml`, both in EN;
  - Digital Daijisen [激](https://www.weblio.jp/content/激) and [摩](https://www.weblio.jp/content/摩).

It audited no unrelated pair.

## Reruns

The reviewer ran these one after another in the detached checkout:

- Checker `--revision a2060ad1` (writing a scratch candidate): exit 0, errors `[]`. Decisions: 35 author, 14 restore, 51 wrap, 35 copy-strokes, 25 whole. `verifiedLedger: false`.
- `tools/validate.py`: «0 error(s)», exit 0.
- `unittest` on `test_w14_closure.py`: 12 tests, OK.
- Negative control: the new checker on `96bf309d` exits 1 with exactly `kanji/凝.md: quiz_exclusions differ from available source list plus Russian-only guards`.
- Five fixture probes, comparing the old and new checker: a baseline LF line, a missing line, a duplicated line, an empty list and a CRLF line.
  - The old checker passed the missing and duplicated cases.
  - The new checker reports exactly `kanji/古.md: restored quiz_exclusions needs exactly one base line` in each.
  - The LF, CRLF and empty-list cases stay clean.

## Statuses of the self-review fixes

| Item | Recheck status |
|---|---|
| 凝 → 凍, 固 | **Resolved; accepted.** `kanji/凝.md:14` appends the two direct guards and displaces no EN exclusion. The RU titles are «застывать; увлекаться», «замерзать; замороженный» and «твёрдый; твердеть». KANJIDIC2 gives 凝 "congeal, freeze, stiff, be absorbed in", 凍 "frozen, congeal, refrigerate" and 固 "harden, set, clot, curdle". `凝:23, 31` also teach 凝固 as solidification or coagulation. The cited line numbers point to the starts of the character records. 硬 has no lesson in this RU tree, so deferring it is accurate. Neither pair is a transitive inference, and neither claims the kanji are equal in every sense. |
| POL-1: «chafe» in 激 | **Partially resolved; new finding F9 below.** The English word is gone and the Russian is understandable. |
| Checker and tests | **Resolved.** `RU_ONLY_EXCLUSIONS` holds 16 values on 8 cards, matching the record and the lesson fields. CT-C2 keeps all four distractor predicates, each with its own message, and each single-fault subtest asserts only its own message. The CT-C1 comment matches the expression: kept and restored values follow the target order, then base-only guards follow the base order. DR-C1 makes a missing or duplicated base line an explicit failure: `expect()` records the error before the substitution runs, so the report cannot pass silently. This guard fails closed for the existing single-line format; it is not a general YAML restoration. No false positive appeared in the probes or the pinned corpus. |
| Candidate 004, manifest and record | **Resolved within the stated boundary.** Candidate 004 reproduces byte for byte and differs from 003 only in its revision, the `ruRaw` of 凝 and 激, and 凝's `ruOnlyExclusions`. The manifest changes only `contentVersion` (`00889d7d941ac307`) and the 凝 and 激 entries, which equal the committed lessons. All six sizes and hashes in the resolution record match, as do its checker and test line citations. The +30 learner bytes match the retained-byte increase. Earlier records, candidates and the ledger are unchanged. The record's localization disposition is qualified by F9. |

## New finding and author correction

**F9 (medium; substantiation of a Japanese claim; high confidence that the inspected evidence is insufficient).** `kanji/激.md:56` at `a2060ad1` says that 摩 («тереть; натирать») and 激 «в KANJIDIC2 есть общее значение «натирать»». The two KANJIDIC2 records do share the English word "chafe". For 激 it sits among "violent, get excited, enraged, chafe, incite", and the record's French meanings include «s'énerver». For 摩 it sits among "chafe, rub, polish, grind, scrape". Digital Daijisen gives 激 intensity, stirring the emotions and pricking (刺激), and 摩 こする・さする. Neither establishes «натирать» for 激. So the shared English word does not show that the two kanji share a Japanese rubbing sense. The earlier wording, «общая с 激 глосса KANJIDIC2 «chafe» — «натирать»», carried the same ambiguity, so this is not a newly shown false fact. The reviewer does not claim that no such sense exists anywhere.

**Correction (author, 2026-12-06).** Learner commit `77397ff9d4a9314baee5b2ca8b96ed9b835e17a9` replaces the clause with «у 摩 («тереть; натирать») и 激 в KANJIDIC2 совпадает одно английское слово в списке значений; само по себе это не доказывает общего японского значения». It keeps the observation the records prove and no longer asserts a shared meaning. 激's title, readings, exclusions and other lines are unchanged. The EN target's exclusion 激 → 摩 stays deferred in `omittedQuizExclusions`, because 摩 has no RU lesson.

**Record correction.** The self-review resolution record's POL-1 row quotes the `a2060ad1` sentence and says "No Japanese fact changed". Read that row as: the English word was removed, but the new sentence asserted a shared Japanese meaning that only an English gloss supported; `77397ff9` withdraws that assertion. The signed record is not rewritten.

## Author verification of `77397ff9`

The generated manifest, candidate output 005 and this record are in one signed commit that follows `77397ff9`.

- Checker `--revision 77397ff9 --output w14-closure-candidate-005.json`: exit 0, errors `[]`. Decisions: 35 author, 14 restore, 51 wrap, 35 copy-strokes, 25 whole. `verifiedLedger: false`.
- Candidate 005 differs from 004 only in its revision and the `ruRaw` of 激.
- The checker and the test file are byte-identical to `711afde2`, so mutation campaign 007 (80 mutants, none survived) still applies to them. The checker does not test explanatory prose, so it passes at both `a2060ad1` and `77397ff9`; no negative control can single out this fix. The candidate records the new bytes instead.
- `tools/build_manifest.py`, run twice: identical bytes. Only `contentVersion` (`00889d7d941ac307` → `7429304f3515b6b2`) and the 激 entry changed; that entry equals the committed blob.
- `tools/validate.py`: «0 error(s)», exit 0.
- Tests: `test_w14_closure.py` 12 OK; `test_w*_closure.py` 55 OK; `test_*.py` 182 OK.
- `tools/check_content_budget.py`: exit 0, with 6,442 files, 6,451 entries, 18,991,380 retained bytes, 19,009,544 inflated bytes and a 9,460,868-byte local ZIP. That is 141 retained bytes more than at `a2060ad1`, the growth of 激 from 8,521 to 8,662 bytes.

| Artifact | Bytes | SHA-256 |
|---|---|---|
| `w14-closure-check.py` | 14,874 | `a194af6f87385c734fd1c3677be83fd05b6382ed7d0726cd0c722f7e0f547dc9` |
| `tools/test_w14_closure.py` | 24,325 | `6283056e021e2bac7f2793714fbb130c766668bc579a0770ea0123adb7f5b743` |
| `w14-closure-candidate-005.json` | 57,287 | `d0328ce7994f3a6a665f7e5898520efbee668e5850bc5028a8ef18b38fd07f3f` |
| `manifest.json` | 577,197 | `3b0ebbbf1b5ad2f0ba3f8bd9faa1e58c856ddba5e736d75bd0b336c32da7be0f` |
| `kanji/激.md` at `77397ff9` | 8,662 | `a5f369e165830de76c3f8289dca2758ac1d31a5c831c189a96aa15b2614f1121` |

## Combined verdicts

At `711afde2` the reviewer's verdicts were:

- mechanical correctness: CLEAN;
- Japanese correctness: UNVERIFIED, for F9;
- coverage: CLEAN within this assignment;
- Russian comprehensibility: CLEAN;
- records: CLEAN for the reproduced technical claims, with the POL-1 disposition needing the F9 qualification.

The correction above answers F9 and the record qualification. The same reviewer is asked to recheck them at the commit that adds this record; its answer will be appended here in a later commit.

## Limits

- The recheck covered only the self-review delta: the 凝 guards, the 激 wording, the checker and test hardening, candidate 004, the manifest and the resolution record. It is not a fresh semantic clearance of the corpus.
- The app's co-selection of any pair, how often a meaning occurs, and device or reader behaviour were not measured.
- The reviewer did not rerun these author checks: the full suite, the closure suites, mutation campaign 007, the double manifest regeneration and the archive budget. It did not inspect the self-review orchestration or the PR-description edits for CS-1 and CS-2.
- No ledger was accepted by this recheck.

## Recheck of the corrections — 2026-12-06 UTC

**Snapshot:** `a6344e00d09368eea1a9ef8697877170c04a896c`, the commit that added this record; learner `77397ff9d4a9314baee5b2ca8b96ed9b835e17a9`; comparison `711afde2`. The same reviewer session verified `FETCH_HEAD`, ran its checks in a clean detached temporary checkout whose relevant files it checked against the Git blobs, then removed that checkout. It does not identify its model (Auto mode). It included no uncommitted change, edited no tracked file and published nothing.

**Scope:** the F9 learner delta; all 87 lines of this record, read against the reviewer's saved `711afde2` report; the candidate 004 → 005 and manifest diffs; the stated sizes and hashes; and the unchanged checker, test file, historical resolution record and tracking file. It reread the KANJIDIC2 entries of 激 and 摩 from the immutable EN objects. It did not audit other meanings or pairs.

**Reruns,** in order:

- Checker `--revision 77397ff9` with scratch `--output`: exit 0, errors `[]`. Decisions: 35 author, 14 restore, 51 wrap, 35 copy-strokes, 25 whole. `verifiedLedger: false`. The scratch output equals the committed candidate 005 byte for byte.
- `tools/validate.py`: «0 error(s)», exit 0.
- `unittest` on `test_w14_closure.py`: 12 tests, OK.

| Item | Status |
|---|---|
| F9 | **Resolved.** `kanji/激.md:56` no longer says that 激 has the rubbing sense «натирать»; it separates a shared English word from a shared Japanese meaning, and the learner does not need English to follow it. That clause is the only learner change; the title, readings, exclusions and nearby text are unchanged, and no regression was found. The English meanings of 激 (violent, get excited, enraged, chafe, incite) and 摩 (chafe, rub, polish, grind, scrape) intersect in exactly "chafe". The fix withdraws an unsupported equivalence; it neither proves that equivalence nor proves the rubbing sense absent everywhere. |
| POL-1 record qualification | **Resolved.** The correction above qualifies the earlier "No Japanese fact changed", and the historical resolution record is byte-identical. The EN target excludes 激 → 摩; candidate 005 keeps `[暴, 摩, 鋭]` deferred, and this tree has no `kanji/摩.md`. These are bounded record facts, not a clearance of a future 摩 pair. |
| Transcription | **Resolved.** This record faithfully keeps the earlier dispositions, the F9 gap, its evidence and the limits. The earlier UNVERIFIED verdict is marked as historical, the later answer was not attributed to the reviewer before it existed, and the author verification is kept apart from the reviewer's own runs. |
| Artifacts | **Resolved.** Candidate 005 differs from 004 only in its revision and the `ruRaw` of 激. The manifest changes only `contentVersion` (`7429304f3515b6b2`) and the 激 entry; its counts (6,428 files, three images, two scenes) are unchanged. All five sizes and hashes in the author-verification table match. The +141 bytes of 激 match the reported retained-byte growth; that is a consistency check, not an independent budget run. The checker, the test file and `docs/translation-tracking.json` are byte-identical to `711afde2`. |

**Verdicts:** Japanese correctness CLEAN for the revised, qualified claim; coverage CLEAN within this assignment; Russian comprehensibility CLEAN; records CLEAN within the boundary the reviewer checked. No new finding and no optional item.

**Limits:**

- The checker does not judge the meaning of Russian prose, so it has no F9-specific negative control; the structural pass is not what resolves F9.
- The recheck does not establish or rule out a rubbing sense of 激, reopen other pairs, clear the corpus, or accept the ledger or a release.
- These author checks were not rerun: the 182-test suite, the 55-test closure suites, mutation campaign 007, the double manifest regeneration and the archive budget.
- The app, the reader, devices, pair co-selection and meaning frequency were not tested.
