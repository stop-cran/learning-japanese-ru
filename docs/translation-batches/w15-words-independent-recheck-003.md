# W15 independent recheck 003 — 2026-12-07 UTC

**Snapshot:** records commit `37e3761d170cdfce1555a442f664d5b5133b8127`, learner commit `1dfd6d6df1f14982a434d210c0d08bece5210f8d`, checker and tests commit `1b5da32b5f0c99eb6123932ce4ee60129a9e4e28`, compared with `ccdfea7ed49e4cab1880e86d9f0ee630bd7767a0`.

The same read-only native reviewer session that wrote the [initial review](w15-words-independent-review-001.md) and [recheck 002](w15-words-independent-recheck-002.md) did this recheck in Auto mode; no model or model family is attributed. Its scope is item 4 of the coordinator's [ruling on #7](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7467321932): the nine added guards, the five corrected decisions and the 35-row table in [resolution 002](w15-words-review-resolution-002.md), and the checker and test changes. It found no new guard-only pair and no blocking finding, so under that ruling there is no further review round.

## Author disposition of F8

F8 is Low and touches only the record. It is accepted: the four descriptions below replace those in the table of resolution 002, which is left unchanged as the reviewed text. Every disposition stays as recorded, and none of the four rows is guarded. Checked at `37e3761d`:

| Row | Line in resolution 002 | Corrected description |
|---|---|---|
| 15 | 39 | `words/部分.md:34` glosses 全体 as «целое» and calls it a fitting contrast to 部分. The construction 〜の部分 is explained separately at `:17`. |
| 21 | 45 | `words/思い出す.md:29` glosses 出す as «вынимать», not the bare character 出. |
| 28 | 52 | On `words/通り掛かる.md:32`, «вешать» is a rejected literal reading. Lines 30–32 say that 掛 gives かかる in this fixed compound and that the verb means «случайно проходить мимо», not «вешать» something. They do not gloss 掛ける. |
| 34 | 58 | The same passage as row 28. |

The note that the label of いただく is on `words/いただく.md:5` matches the card. No record under `docs/` cites line 4.

The report follows verbatim, with its headings demoted one level.

## Snapshot

Recheck 003: RU records `37e3761d170cdfce1555a442f664d5b5133b8127`; learner A3 `1dfd6d6df1f14982a434d210c0d08bece5210f8d`; checker/tests B1c `1b5da32b5f0c99eb6123932ce4ee60129a9e4e28`. Compared with `ccdfea7ed49e4cab1880e86d9f0ee630bd7767a0`. No uncommitted bytes included. Auto mode; concrete model/family cannot be established.

Scope follows [coordinator ruling, items 1–4](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7467321932). No blocking finding under item 4: all nine ruled guards are present and the clean-exit test works. One Low, record-only finding below belongs to program-audit follow-up, not another W15 review round.

## Scope

- Read the complete learner, checker, test and manifest diffs; all 151 lines of resolution-002; the recorded recheck-002 header; and all 35 table rows against their cited passages in 29 distinct existing cards. These were selected evidence passages, not whole-card re-reviews.
- Checked the nine guards against the ruling, exact current labels and supporting passages. Checked all five corrected resolution-001 decisions and the corresponding new dispositions.
- Compared the entire recorded recheck-002 body with my retained report, normalizing CRLF/LF and reversing the declared heading demotion. Compared complete candidate JSON and raw output bytes, manifest deltas, hashes and unchanged historical records.
- Executed the checker on A3, records head and the previous snapshot; all 16 W15 tests; two in-memory footer mutations; and the restored tests. Repository material was read only as immutable Git objects. No repository/GitHub writes or delegation.

## Verdicts

- Japanese correctness / quiz safety: **CLEAN within the changed scope**. The nine additions implement conservative label protection, not Japanese synonymy.
- Coverage: **NEEDS FIX for Low documentary attribution only (F8)**. The ruled additions, table inventory and changed tooling are complete; no blocking coverage defect under ruling item 4.
- Russian comprehensibility: **CLEAN within the changed scope**. No learner prose changed; this is not a renewed verdict on the unchanged corpus.

## Findings

**F6 and F7 — resolved.** `words/どっと.md:9` now includes ばったり; `words/ひとまず.md:9` includes まだ. Resolution-002:11–12 explicitly withdraws the old one-direction rejection rationales and preserves the direct evidence from recheck 002. The abrupt-cessation passage remains at `words/ばったり.md:16–23`; affirmative continuation and the distinction from negation remain at `words/まだ.md:16–22`.

**Other reviewer-named open pairs — resolved under the coordinator's ruling.** `words/まもなく.md:9` adds まさに and 今にも; `words/ばね.md:9` adds 力; `words/儲ける.md:9` adds もらう, 受け取る, 受ける and いただく. Current labels and cited senses match the ruling's basis: broad «скоро», «сила», and «получать». The last is at `words/いただく.md:5`, not line 4. Resolution-002:13–15 correctly replaces resolution-001:47,50,54; :11–12 replaces :40,46. No equivalence, transitive closure or frequency claim is needed.

Exactly nine values were appended to line 9 of five cards, without any other learner-line change. The checker has **36 Russian-only pairs on 17 cards**. F1–F5's earlier resolutions are not undone. No additional directly evidenced guard-only overlap was established in this bounded recheck.

**F8 — Low; coverage / evidence fidelity; unresolved, program-audit follow-up.** Four table descriptions in `docs/translation-batches/w15-words-review-resolution-002.md` are not exact descriptions of the cited text:

- **:39, row 15:** `words/部分.md:34` glosses 全体 as «целое» **in a contrast**, not “in 〜の部分”. The construction is separately explained at :17.
- **:45, row 21:** `words/思い出す.md:29` says `[出](../kanji/出.md)す означает «вынимать»`: the gloss belongs to **出す**, not the bare character 出. The link target alone does not change the visible expression.
- **:52 and :58, rows 28 and 34:** `words/通り掛かる.md:29–32` identifies 掛 with かかる and **rejects a literal “вешать” interpretation of the compound**; it does not gloss 掛ける there. Describe that negative contrast rather than treating it as a positive gloss.

Consequence: imprecise evidence attribution for future reviewers, not an incorrect learner-facing change. Fix only these descriptions; preserve the existing unguarded dispositions. All 35 quoted Russian segments occur on their cited lines, and none of these corrections establishes a new overlap. Confidence: high for the textual mismatches. Evidence is the immutable snapshot's exact passages; the snapshot was local/not pushed at review time.

The other 31 row descriptions match their cited contexts. Rows 9–10 are guarded by A3, row 11 was already guarded, and the other 32 remain unguarded as recorded. I did not replace their existing semantic judgments with new ones.

**Changed tooling and derived records — verified.**

- A3 and records head each exit **0**, with 78 records, no errors and `verifiedLedger: false`: 55 author, 10 restore, 8 wrap, 5 whole. On `ccdfea7e`, the new checker exits **1** with exactly the five expected exclusion-list errors.
- Candidate-004 is **raw-byte-identical** to my fresh A3 output. Versus candidate-003, only `revision` and the five changed records' `ruRaw` / `ruOnlyExclusions` fields differ.
- All **16 W15 tests pass**. Plain `main()` produces three failure entries: the old entry-point test and both subtests of the new one. `main(); raise SystemExit(1)` produces one failure, the new result-0 subtest. The restored suite passes again with zero failures/errors. Resolution-002:78 accurately describes this; technically the three failure entries involve two test methods.
- `tools/test_w15_closure.py:406–413` tests the extracted footer with stubbed `main` results 0 and 1. It is not a full clean-audit unit fixture; the separate real checker runs above verify the actual clean process path. Checker SHA-256 matches the record: `094afd2451da381a4c63b6f7b604a25509a1e88726c157235a610c12af0485ac`.
- Manifest changes are exactly the five card hashes plus `contentVersion`. All five LF-normalized hashes match their blobs; recomputing the generator's combined-payload formula gives `34d6e4b7846e1b0a`. Manifest raw SHA-256 is `377e5d0bfa177abd9a50666f370308c841177f429c49f656c3986f1654ef034a`. The five raw card changes add 99 bytes.
- Status register, resolution-001, validation-002 and both ledgers are byte-unchanged from `ccdfea7e`. The checker logic changes only by the declared guard data and comments.

**Recheck-002 reproduction — faithful.** After the explicitly declared heading demotion and line-ending normalization, the body exactly equals my retained full report (normalized SHA-256 `7c74df716c0e0906e157c16b86fdf1372a8619ff27cee8d1ccb26dce162890b3`). No material header misstatement found: it preserves the snapshot, Auto/unknown-family attribution, supersession and distinction between the earlier review and the later coordinator ruling.

## Optional

None beyond the record precision described in F8. No new review gate or additional round is requested.

## Limits

- The O class, 25 previously unnamed A pairs, additional residual B rows, unchanged learner prose and other acceptance criteria were not adjudicated. Reading their descriptions in resolution-002 is not review or clearance of them.
- The 35-row check establishes correspondence to card text, not independent proof that each disposition was privately recorded before the ruling. I did not reproduce the unretained original scan or certify corpus-wide absence of overlap.
- No fresh web-dictionary audit was needed for the now-ruled additions; this recheck used the prior evidence and the explicit ruling, not a new frequency/necessity judgment.
- The full 198-test suite, global validator, double manifest generation, archive-budget run and broad mutation campaign were not rerun. They remain author evidence; my manifest verification covered its exact delta, changed hashes and aggregate formula, not a fresh all-file build.
- No ledger acceptance, publication, native-reader or device check is established. No new EN-content observation within this scope.
