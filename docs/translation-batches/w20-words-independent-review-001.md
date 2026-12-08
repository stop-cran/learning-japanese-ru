# W20 independent learner review, 2026-12-08

Public summary of the single read-only native nested reviewer's initial review. Snapshot: RU
`4d2a77f70ff27fd23ae1c124de178518b9dce445`, which contains the first learner revision
`ac228a637334c081d26efc2ba976aa049a3050ab` (the 60 new word lessons, the wrapper-only links on 周, 省 and 辺, the W20
checker, its tests and the status register). The later commits `2b7a63b92307fa3f2d23bf23821adbb5c1ffcc40` and
`4d2a77f70ff27fd23ae1c124de178518b9dce445` add only the [intake](w20-words-intake.json),
[candidate output 001](w20-closure-candidate-001.json), the [reconciliation](w20-words-reconciliation.md), the
manifest and the [author validation](w20-author-validation-001.json). Base:
`c1844a2abd06ccefca9653764c2e0986a51a87d6`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes
every correction. The author's response is in the [resolution](w20-words-review-resolution-001.md).

The reviewer, a native nested app session named “W20 independent review”, created at 2026-12-08T03:49:51Z, read the
snapshot and compared it only with immutable English Git objects at the target. It returned its report to the author
session at about 04:03Z. The app's Auto mode selected the model, so this record does not attribute the report to a
model or family; the report says the same. Its own worktree stayed on the base commit with no tracked, untracked or
ignored change. It made no ledger acceptance or public review. Line numbers below are at the snapshot.

## Scope actually read

- **Lessons:** all 60 new word lessons, each against its pinned English target card.
- **Existing cards:** the wrapper-only changes on `kanji/周.md`, `kanji/省.md` and `kanji/辺.md`.
- **Records:** the reconciliation, the intake, candidate output 001, the status register, the author validation, the
  W20 checker and its tests.
- **Evidence:** all 60 dictionary-evidence pointers and hashes, and the 63 source and candidate blob and raw-hash pairs
  of the intake; the cited `entryFamilies` for forms, readings, senses and restrictions.
- **Reproduced:** the checker (`errors: []`, author 60, wrap 3), the 17 focused W20 tests and the full validator
  (0 errors).

## Verdicts

| Facet | Verdict |
|---|---|
| Japanese correctness | CLEAN |
| Declared coverage | CLEAN |
| Russian comprehensibility | CLEAN |
| Records | NEEDS FIX |

CLEAN is not a native-speaker or learning-effectiveness certification.

## Findings

- **F1 (low; quiz-guard correctness):** the Russian-only guard of フリー against ノー rests on «без», but ノー's title and
  lesson bind that sense to a prefix in compounds, while フリー is used as a standalone adjective or noun. The
  reviewer read the reconciliation's own rule (its lines 80–84) as excluding an overlap whose qualifier or marked
  function rules the sense out, and asked to remove ノー from the guard unless a direct standalone-sense overlap is
  evidenced. Cited: `words/フリー.md` lines 9 and 16, `words/ノー.md` lines 4, 16, 19 and 21, reconciliation line 118.
  Confidence high.
- **F2 (low; quiz-guard evidence):** the guard of ベテラン against プロ rests on a tendency (an experienced specialist is
  “often” a professional), not on a direct translation: the cards distinguish experience from professional status,
  and the ベテラン lesson notes that a プロ can be new to a particular job. The reviewer asked to remove the guard or
  document a direct lexical overlap. Cited: `words/ベテラン.md` lines 9, 16 and 27, `words/プロ.md` lines 4 and 16,
  reconciliation line 119. Confidence medium-high.

No optional points.

## Limits

- The 351-pair overlap scan and its class totals were reviewed from the record, not regenerated; class O is
  expressly unadjudicated.
- No device or reader test, and no native-speaker naturalness.

## Verbatim report

The report as returned, with line endings normalized to LF (2,415 bytes, SHA-256
`3f4bd7e650afb51697c064ea43c5bfb1f6816393d91626a013a16c735c3e44b1`). It contains no local path, so no redaction was needed.

```text
Snapshot: `4d2a77f70ff27fd23ae1c124de178518b9dce445`; no uncommitted changes included. Learner revision `ac228a637334c081d26efc2ba976aa049a3050ab`; English source `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
Scope: Read all 60 new word lessons against their pinned English target cards; checked the three kanji-card wrapper-only changes; read the W20 reconciliation, intake, candidate, status register, author validation, checker and tests. Verified all 60 dictionary-evidence pointers/hashes and 63 intake source/candidate blob and raw-hash pairs; reviewed the cited `entryFamilies` for forms, readings, senses and restrictions. Reproduced the checker (`errors: []`, author 60, wrap 3), 17 focused tests and full validator (0 errors). No device/reader test. The overlap-class scan was reviewed from the record, not independently regenerated; class O is expressly unadjudicated.
Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN; records NEEDS FIX.
Findings:
- F1; low; quiz-guard correctness; `words/フリー.md:9,16`, `words/ノー.md:4,16,19,21`, reconciliation:118; the Russian-only guard pairs フリー with ノー based on «без», but ノー’s title and lesson qualify that sense as a prefix in compounds, whereas フリー is used as a standalone adjective/noun and its unrestricted/free-of-charge senses are distinguished. The reconciliation’s own rule excludes overlaps whose qualifier or marked function rules out the sense (lines 80–84). Remove ノー from this guard unless a direct standalone-sense overlap is evidenced; confidence high.
- F2; low; quiz-guard evidence; `words/ベテラン.md:9,16,27`, `words/プロ.md:4,16`, reconciliation:119; the guard excludes プロ because an experienced specialist is “often” a professional. That is a tendency, not evidence that «профессионал» directly translates ベテラン: the cards distinguish experience from professional status, and the ベテラン explanation notes that a プロ can be new to a particular job. Remove the guard or document a direct lexical overlap; confidence medium-high.
Optional: none.
Limits: I did not independently regenerate the 351-pair scan or its class totals; the record scopes that scan as a search aid, not exhaustive clearance. No native-speaker certification or runtime/device verification. Underlying model cannot be identified because Auto mode selected it.
```
