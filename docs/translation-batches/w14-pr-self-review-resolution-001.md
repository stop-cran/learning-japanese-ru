# W14 PR self-review resolution — 2026-12-06 UTC

**Snapshot:** learner commit `a2060ad18c3395737a32ad30b366f8c1d7eb1a69`; the checker, test and record changes are in the commit that adds this file. The reviewed head was `96bf309d2f26c90311a00038dfb5ddf1e02048cf` of [PR #170](https://github.com/stop-cran/learning-japanese-ru/pull/170). RU base `56c24c84b3c0563b7d5369d88f2f16d6123c8da2`; EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

The authoring run reviewed its own PR in Full mode: six specialist agents (policy, test, code-taste, architecture, deep-read, change-summary) and a challenger. This is a **self-review**, not an independent review. It raised no blocking finding. The independent review and recheck remain [review 001](w14-kanji-independent-review-001.md) and [recheck 002](w14-kanji-independent-recheck-002.md).

## Dispositions

| Finding | Disposition |
|---|---|
| Challenger: 凝 has no guard against 凍 or 固 | **Fixed** in `a2060ad1`: `kanji/凝.md:14` adds `quiz_exclusions: [凍, 固]`. Evidence below. |
| POL-1 (low): English gloss «chafe» in `kanji/激.md:56` | **Fixed** in `a2060ad1`. The sentence now reads «у 摩 («тереть; натирать») и 激 в KANJIDIC2 есть общее значение «натирать»». No Japanese fact changed. |
| DR-C1 (low): the restored-line `re.sub` could silently do nothing | **Fixed.** Checker lines 185–187 require exactly one base line for each restored field before replacing it. A new case in `test_restoration_applies_only_where_target_names_a_cohort_kanji_missing_at_base` (test line 234) removes the line and expects that diagnostic only. |
| CT-C1 (low): the restore-order expression had no explanation | **Fixed.** Checker line 158 comments the order: base values and restored cohort kanji in target order, then Russian-only base guards in base order. |
| CT-C2 (low): four distractor predicates shared one diagnostic | **Fixed.** Checker lines 125–128 report each failure separately. The test at line 178 asserts each message as the only error. |
| CS-1, CS-2 (low): PR description wording | **Fixed in the PR description**, not in the repository. |

## 凝 against 凍 and 固

RU titles: 凝 «застывать; увлекаться»; 凍 «замерзать; замороженный»; 固 «твёрдый; твердеть».

KANJIDIC2 meanings, read in the EN captures at `d63eadf`:

- 凝: congeal, freeze, stiff, be absorbed in (`docs/n1-sources/batch-085-kanjidic2.xml`, record at line 8);
- 凍: frozen, congeal, refrigerate (`docs/n1-sources/batch-080-kanjidic2.xml`, line 198);
- 固: harden, set, clot, curdle (`docs/n1-sources/batch-096-comparison-kanjidic2.xml`, line 377).

凝 and 凍 share "congeal", and 凝's "freeze" fits 凍's «замерзать». 凝's «застывать» and its word 凝固 (coagulation; solidification) overlap 固's "harden; set; clot", so «твердеть» can describe 凝. `kanji/凝.md:52`, like the EN lesson, already says these meanings overlap with parts of 凝. The EN target declares no exclusion for either pair. These are direct pairs; nothing is inferred transitively.

硬 (KANJIDIC2 stiff, hard, same capture, line 313) is named, unlinked, in the same line with the gloss «твёрдый; жёсткий»; it has no RU lesson. It cannot be excluded now. A later wave that adds 硬 should decide a 凝–硬 guard on its own evidence.

The checker's `RU_ONLY_EXCLUSIONS` (lines 27–29) now holds **16 values on 8 cards**: 氏→姓; 倣→則; 筆→房, 書, 文, 記, 画; 弧→線, 筋; 祭→拝, 礼; 扱→処; 挟→間, 持; 凝→凍, 固.

## Checks

Run in this worktree after the change, one after another:

- `tools/validate.py`: «0 error(s)», exit 0.
- Checker `--revision a2060ad1 --output w14-closure-candidate-004.json`: exit 0, errors `[]`. Decisions: 35 author, 14 restore, 51 wrap, 35 copy-strokes, 25 whole. `verifiedLedger: false`.
- Candidate 004 differs from 003 only in its revision, the `ruRaw` of 凝 and 激, and 凝's new `ruOnlyExclusions: ["凍", "固"]`.
- Negative control: the new checker on `96bf309d` exits 1 with exactly one error, `kanji/凝.md: quiz_exclusions differ from available source list plus Russian-only guards`.
- Tests: `test_w14_closure.py` 12 tests OK; `test_w*_closure.py` 55 OK; `test_*.py` 182 OK.
- Mutation campaign 007 on the new checker: 80 mutants, none survived, none killed only by test errors.
- `tools/build_manifest.py` twice: identical bytes. Only `contentVersion` (`50c578ca270a6587` → `00889d7d941ac307`) and the 凝 and 激 entries changed; both entry hashes equal the committed blobs.
- `tools/check_content_budget.py`: 6,442 files; 6,451 entries; 18,991,239 retained bytes; 19,009,403 inflated; local ZIP 9,460,813 bytes.

| Artifact | Bytes | SHA-256 |
|---|---|---|
| `w14-closure-check.py` | 14,874 | `a194af6f87385c734fd1c3677be83fd05b6382ed7d0726cd0c722f7e0f547dc9` |
| `tools/test_w14_closure.py` | 24,325 | `6283056e021e2bac7f2793714fbb130c766668bc579a0770ea0123adb7f5b743` |
| `w14-closure-candidate-004.json` | 57,287 | `4005e3b7ab031a37fb4f4ce640b55302987cbc3ac1f0fbda42b68f3480e7cf16` |
| `manifest.json` | 577,197 | `7d65b4addb45b34b58dc05a182c802984c271fe1273d6154f8847a37e612aa85` |
| `kanji/凝.md` at `a2060ad1` | 6,039 | `a67a68e8eff214769eb029094837aa348b50d9b4d2617913d8975caadc917399` |
| `kanji/激.md` at `a2060ad1` | 8,521 | `ce7b75f0c639acf0c9b7f159a6eee2977ca2780a47e126b674f226e6c1fffddd` |

## Limits

The 凝 pairs rest on KANJIDIC2 meanings and the lessons' titles. App co-selection, frequency and device behaviour were not measured. The self-review is not exhaustive semantic clearance of the corpus. Earlier records, candidates 001–003, validations 001–002 and the closure-final record are preserved; the acceptance records that follow this change supersede them for the current head.
