# W20 independent recheck 002 — 2026-12-08 UTC

**Snapshot:** records commit `bfea17af62703ff5f02ff8bf8b3adf1a68622c53`, parent learner revision
`d3344817680a89ad2650dcdcee0164f82ae8a813`, whose parent is the reviewed snapshot
`4d2a77f70ff27fd23ae1c124de178518b9dce445`. Base `c1844a2abd06ccefca9653764c2e0986a51a87d6`; English target
`d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. Both commits were local and unpushed; the reviewer read them through the
object store it shares with the author's worktree.

The same read-only native reviewer session that did the [initial review](w20-words-independent-review-001.md)
(“W20 independent review”) did this recheck in Auto mode; no model or model family is attributed. The request was
sent at 2026-12-08T04:29:23Z and the report returned at about 04:37Z. Its scope is the learner delta from
`4d2a77f7` to `d3344817` (line 9 of the ベテラン lesson and the matching checker entry) and the records-only commit
`d3344817..bfea17af`: candidate output 002, the review record, the [resolution](w20-words-review-resolution-001.md),
the [reconciliation](w20-words-reconciliation.md) and the manifest. It read them from a temporary detached worktree,
since removed. All four verdicts are CLEAN; F2 is resolved, and the reviewer accepts F1 as resolved.

## Author disposition

**F2: resolved; no further action.**

**F1: resolved.** The resolution recorded F1 as partially resolved. The reviewer finds that the corrected evidence
supports the フリー → ノー guard under the reconciliation's rule: ノー's qualifier «(в составе слов)» is compatible with
フリー's compound-bound suffix sense «без», so the guard is permitted and conservative, not required by the rule. This
record supersedes the resolution's F1 status; the resolution is left unchanged. Whether a learner would answer «без»
for the standalone フリー remains UNVERIFIED, as the resolution says.

**Optional: the “raw hashes” wording: adopted.** Only the ベテラン entry's `ruRaw` hash changed between candidate
outputs 001 and 002, and its `ruOnlyExclusions` field is absent from 002 rather than empty. The reconciliation's
checker section now says so. Line 10 of the resolution says “raw hashes”; this record corrects it, and the
resolution is not rewritten.

**Optional: a compatible qualifier in the rule: adopted.** The reconciliation's overlap rule now adds one sentence: a
segment whose qualifier is compatible with the sense does not require a guard but permits a documented conservative
one, as on フリー/ノー. No guard, title, lesson or count changes.

These two wording edits and this record were made after the recheck. They were checked by the author's script and
the final self-review, not by a further recheck. The reviewer's line references are at `bfea17af`. Since then the
reconciliation's intro has gained one line, after line 21, and its rule paragraph two, so the rule (lines 87–92 at
`bfea17af`) is now at lines 88–95.

**Limits.** As the report says:

- The Digital Daijisen suffix sense of フリー could not be fetched independently; the Weblio page showed a different
  dictionary first, and the Kotobank URL tried returned 404. That sense rests on the target's citation.
- Not rerun by the reviewer: mutation campaign 002, the 287-test suite, the content budget and the W8–W19 replays.
  The 351-pair scan was not regenerated; only its tally arithmetic was checked.
- No device or reader test, and no native-speaker certification.

## Verbatim report

The report follows as received, in a fenced text block whose fence lines are not part of the text. It contains no
local filesystem path; the reviewer itself wrote its temporary worktree as `[local temporary path]`, so nothing is
replaced. The text is 4,780 UTF-8 bytes with LF line ends, including one final LF, SHA-256
`4838625ef0f431278c4fa30d01c2d5f87686a8abbafb7ce4d8edcffff4a898c7`.

````text
Snapshot: records head `bfea17af62703ff5f02ff8bf8b3adf1a68622c53` (parent: learner revision `d3344817680a89ad2650dcdcee0164f82ae8a813`, parent `4d2a77f7`); English source `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. No uncommitted changes were included. Read from a temporary detached worktree at `[local temporary path]`, since removed.
Scope:
- Learner diff: `ac228a63..d3344817` restricted to words/ and kanji/ changes only `words/ベテラン.md`, 1 line. `4d2a77f7..d3344817` adds only the checker line; the records commit `d3344817..bfea17af` touches five files: candidate 002, the review record, the resolution, the reconciliation and the manifest. I rechecked the records-only commit.
- Reproduced: the checker on `d3344817` with `--output` (exit 0, `errors: []`, author 60, wrap 3), and its output is byte-identical to the committed candidate 002 (SHA-256 `cd31d7d3…ca9d`). The 17 W20 tests pass. `tools/validate.py` on `d3344817`: 0 errors. I did not rerun the mutation campaigns, the 287-test suite, the build_manifest repeatability or the content budget.
- Recomputed: candidate 001 vs 002 differ only in `revision` and the ベテラン record (`ruRaw` and the dropped `ruOnlyExclusions: [プロ]`). Comparing the front matter of all 60 cards with the target gives 32 Russian-only exclusions on 18 cards and no lost target exclusion. The reconciliation's class table sums to 117 guarded (89 target + 28 Russian-only) and 234 unguarded; R is 26 (19 + 7) / 43. The manifest hash for ベテラン matches the bytes, contentVersion `ca68470d2b28d55b`. The removed `, プロ` is 8 bytes, consistent with the stated budget delta.
- Review record: the verbatim block, with its trailing LF, is 2,415 bytes, SHA-256 `3f4bd7e650afb51697c064ea43c5bfb1f6816393d91626a013a16c735c3e44b1`. It is identical to the report text I sent, normalized to LF; I compared it against my own session's sent message. The surrounding public summary represents both findings, the verdicts and the limits faithfully.
- F1 evidence read: RU フリー lines 16 and 33; EN フリー lines 45–46 and 54; RU ノー lines 4, 16, 19 and 21; reconciliation rule lines 87–92 and the フリー row.
Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN; records CLEAN.
Findings:
- F2; status resolved. ベテラン line 9 is now `[名人, 博士]`, equal to the EN target line 9. The checker entry is removed, the row is deleted from the guard table, and the 23 unguarded R explanations now cite ベテラン line 27. No regression in the changed bytes.
- F1; status resolved (the author recorded "partially resolved"; I accept the disposition, and no NEEDS FIX remains). The corrected evidence now supports the guard under the record's own rule. RU フリー line 33 faithfully renders target lines 45–46, the suffix «без» какого-либо вещества (カフェインフリー), which the target sources to Digital Daijisen (target line 54). ノー's qualifier «(в составе слов)» describes compound-bound use, which is also how フリー's suffix sense is used. So the qualifier does not exclude that sense, and the rule's exclusion clause (lines 89–90) does not apply. Strictly, the rule's trigger (line 87) requires an *unqualified* segment, so this guard is permitted and conservative rather than required. The row's "Doubtful; conservative" and the resolution's UNVERIFIED note on standalone-フリー answers state that correctly. Over-guarding only removes one distractor, so the learner harm is nil. The prefix/suffix position difference (ノーネクタイ vs カフェインフリー) does not matter, because the Russian qualifier covers both. Confidence medium-high.
Optional:
- The resolution and reconciliation say the ベテラン candidate entry differs in its "raw hashes". Only one field changed, `ruRaw`, and `ruOnlyExclusions` is absent rather than empty. Wording only.
- The rule text could state explicitly that a compatible qualified segment permits a conservative guard, so the フリー/ノー row is not read as a rule-required guard.
Limits:
- I could not independently fetch the Digital Daijisen suffix sense for フリー: the Weblio page's first block is a different dictionary, and the Kotobank URL I tried returned 404. That sense therefore rests on the target's citation, and the learner behaviour for standalone フリー stays UNVERIFIED, as the resolution says.
- Not rerun: mutation campaign 002, the 287-test suite, the content budget and the W8–W19 replays (the W19 count of 70 is unverified by me). The 351-pair scan was not regenerated; I checked the tally arithmetic only.
- No device or reader test, and no native-speaker certification.
- The model cannot be identified, because Auto mode selected it.
````
