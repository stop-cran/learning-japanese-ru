# W57 execution checkpoint and takeover

W57 is **merged and closed out**, with qualified learner acceptance, committed
actual-main adoption and technical clearance. Publication is
[#258](https://github.com/stop-cran/learning-japanese-ru/pull/258), merge
`f51e5bca6a000a18ab97510bb79fb077be406406`. The
[compact closeout](w57-closeout-001.md) records the merge binding, actual
accounting and retained limitations. Do not start another wave from this handover.
Work item: [#251](https://github.com/stop-cran/learning-japanese-ru/issues/251).
Publication remains parent-serialized under
[#7 ruling 7651748470](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7651748470).
The controller must not push, file or update GitHub work items, or publish.

## Immutable inputs and signed checkpoints

English source remains
`d63eadfadc0f2615c8266870c5c8a3d61ddf273f` in
`stop-cran/learning-japanese`; do not repin it. Draft RU baseline:
`b6329de4c0f024fee0f26ffdb5787c43ef8ae842`.
The complete contract, source blobs/raw hashes, omissions, cue partitions and
reserved paths are in [w57-grammar-scope.json](w57-grammar-scope.json).

| Checkpoint | Signed commit | Exact tree |
|---|---|---|
| Original preparation | `bcc47bacd625816cac85796579c08d5866bd6bd4` | `df14754d1a2b1a6a22cd321fbd601a4f95fdb701` |
| Corrected support | `28f080c779a7df10af391c729c3f6ecc6decb970` | `ba9798577640d7bd9bd3b176e9843dbbfb6b76fc` |
| Corrected runtime | `07f87a49a4bb6e231153921cba666445b6aa6274` | `26c5c1a9547ba1b5b0ad4460fd25f3691ef61529` |
| Combined review checkpoint | `93925d291b4967b1d2f4fa4fa11957efc1a5da0a` | `db59c252f17ed8c2c6bb4b8a7eb7058c51d5a804` |
| Author correction 002 | `43c18b21f5841e924719df26e28e676986a92aef` | `3895de8b9154744353db08b8810b6550e1e235ad` |
| Combined correction 002 | `192c1758c181febdd13da476354428eae9a45280` | `0313031033d0ad485aa93bc3541c0dcaf0d95dfa` |
| Typed predecessor-clearance support | `9a42af0a2fefadf37167a1f201c8771808645c00` | `5a8578cf1267871b6bd9404e7fd81a77ba7134d9` |
| Preserved targeted recheck | `a93005c9d7c27e39d26061e7e9173e9f236d3749` | `f2b0404ab132a478f8639cb86c107bd348a757ba` |
| Author correction 003 | `a0ee606071c10505a1091e817224ccf64988b724` | `05ff7b8092c6f7c6b7014a04cb6aab8ecd7b1400` |
| Author correction 004 | `8994116ebbb7d5ecac4ead84af2ab4403ffe526e` | `d352a52758a13d117de87ce6d05693707b042e8f` |
| Combined slice-three corrections | `6efb51a802d9a6ba7df2e496e0b6e7f4d906de9d` | `db320d4d72e0b4c759ee6b6d76f8a12d433c173b` |
| Whole learner seal and derived pin | `d7226cf4fc8e2e37c59136ed857b6b6f9ea14d23` | `1a1e463b83b0c92c8c3d1c86ae6cdf263de5fca9` |
| Actual-main adoption | `8cfd2c915a45b53e8313e39ce1e88e6fc87cd193` | `d57df0730c67d2ad1ff238ec28520835e0fcc3b7` |

All thirteen have recorded local verification with signature status `G` and key
`9D94B9D311BD26A7`; no remote verification is claimed. The first combined commit has
the support and runtime commits as its two parents. The second combines
the signed takeover checkpoint `749dd2334d67076d216ffd043f3df6db0fc2c413`
with author correction 002. These are exact-tree
mappings, not claims that a reviewer read a subsequently created commit.
See [w57-signed-checkpoints.json](w57-signed-checkpoints.json) and
[w57-tooling-contract.json](w57-tooling-contract.json) for observed commands,
exit codes, hash domains and historical qualifications. The earlier mapping is in
[w57-correction-002-checkpoint.json](w57-correction-002-checkpoint.json);
[the combined slice-three mapping](w57-slice-03-signed-checkpoint.json)
binds the controller's actual signing return, all three raw-identical author-004
runtime files and the committed closure. Its two parents are `a93005c9` and
`8994116e`. The root controller journal identifies its session through the
recorded `session.start`; no absent `ownerNativeSessionId` field is invented.

Only these three runtime files are authorized:

- `grammar/hearsay-naming-frames.json`: the whole set.
- `articles/hearsay-naming-and-topic-frames.md`: the whole companion.
- `articles/basis-field-and-viewpoint.md`: wrap only the L219 phrase
  «Сведения с чужих слов, называние и рамки темы» with the companion link.
  The rest of L219 and all L220 must remain byte-identical to the baseline.

The current set has 61 exercises, **363 current / 365 source spans**, 195
accepted-string occurrences, 22 constructions, 11 relationships, 8 groups,
26 cue partitions, 17 singletons and no card buttons. Keep all Japanese grading
data and source order. Keep 8 internal next entries and omit exactly the
9 registered unavailable occurrences, not optional/quiz-ledger values.
The companion keeps 12 Bunpro URLs and its present local link; four unavailable
wrappers stay flattened. The optional-ledger delta is +3 values / +1 owner.
These deltas are not substitutes for actual-main accounting.

## Learner review state

The retained learner is `80330654-fe3b-48e9-b952-fe39164bbd01`
(`w57-hearsay-learner`). The controller is
`13642bc8-696a-4c1c-9798-49d651021b7a`; the same author is
`a4edc3ca-53f4-4b54-80f5-38e3dceee0b9`. Coordinator:
`c940353e-ef4e-43a2-98f8-f6fa3890de0d`.
These are lifecycle identifiers, not a promise that another PC can resume an
in-memory worker. Do not silently substitute a fresh reviewer or infer that an
unavailable process is stopped.

The first slice was read on tree
`14edbcc6376c368773717f25b6d4b5f7b8834af0`: exercises 1–24, 116 original
spans and article L1–98. Its two findings were implemented by the same author
and **resolved by the retained reviewer's corrected-byte recheck**:

| Finding | Exact correction | Current status |
|---|---|---|
| W57-L1-F01 | Article L18: `если уж на то пошло` → `скорее; если выбирать` for `どちらかというと` only | Resolved within the L18 overview-cell scope |
| W57-L1-F02 | Remove only `じゃあ` [25,28) in `hearsay-naming-frames-three-hours` | Resolved; six remaining taps and controls retained |

The second is an occurrence-specific #195 answer-bearing removal, not a
general reclassification of function words. Its registry and rejecting/retained
controls are in [w57-span-changes.json](w57-span-changes.json) and
`tools/test_w57_closure.py`. The six other taps in that exercise, temporal and
negated evidence in control exercises, Japanese text and post-answer feedback
remain unchanged. The slice now has 115 current spans.

Slice 2 returned on the same initial tree: exercises 25–50 / 157 spans,
70 accepted-string occurrences, 58 options/rationales and article L99–146.
Its three confirmed Russian-text findings have been implemented by the same
author in exactly nine string fields across seven contexts:

| Finding | Exact correction | Current status |
|---|---|---|
| W57-L2-F01 | Qualify the usual final `から` pattern in the kotatsu rationale; preserve the later `のだ` counterexample | Resolved |
| W57-L2-F02 | Distinguish reporting Yamada's marriage from discussing Yamada; assign no gender | Resolved |
| W57-L2-F03 | All five shared cues identify the verbal construction, not the sentence ending; correct two hot-spring feedback fields | Resolved in all five current contexts |

No Japanese run, key, accepted string, span, article or cue partition changed
in correction 002. All eight hot-spring taps remain, including the later
uncertainty. The targeted recheck on signed
`192c1758c181febdd13da476354428eae9a45280` returned all five findings resolved,
with no new consequential regression. Its correctness, coverage and Russian
verdicts are CLEAN **only within that assigned recheck**, not across all 61
exercises. The report, coverage, segmentation and cues are committed as
raw-identical LF copies:
[report](w57-learner-recheck-001-report.json),
[coverage](w57-learner-recheck-001-coverage.json),
[eight segmentations](w57-learner-recheck-001-segmentation.json) and
[four cue memberships](w57-learner-recheck-001-cues.json).
[Controller provenance](w57-learner-recheck-001-provenance.json) verifies the
actual lossless report return, eleven complete current contexts/projections,
the seven changed slice-2 ordered replays and four article blocks. The late
complete three-hours reread is explicitly non-blind; no missing earlier
hidden-return identity is invented. The terminal blank source line's `20:`
marker lacks a trailing space, not content.

Slice 3 returned on `192c1758`: exercises 51–61 / 92 then-current spans,
46 accepted strings, 22 options/rationales, four constructions, two
relationships, two complete groups, article L147–224 and owner L219–220.
The [slice-three record](w57-learner-slice-03-record.json) preserves the
initial findings, all coverage/segmentation/cue records and actual returned
evidence. The controller recovered all eleven ordered RU/EN H→P sequences,
including the early 51–53 returns; that supplements the original report's
honest missing-ID limitation without inventing a blind replay.

| Finding | Exact correction or disposition | Current status |
|---|---|---|
| W57-L3-F01 | Article L161, film-boring explanation/correct rationale and kato group label: replace the misleading tentative-preference idiom | Resolved by retained-learner recheck 002 |
| W57-L3-F02 | Explain why `あなた` assigns early arrival to A, without asserting lateness or punctuality | Resolved by retained-learner recheck 002 |
| W57-L3-P01 | Remove only walked-home `しまって` [48,52); classify that exact segment as `function` | Resolved within the exact coordinator-approved boundary |
| W57-L3-O01 | Optional role-neutral apology-mine rationale | Deferred optional; no confirmed pre-answer gender leak |

Correction 003 changes exactly five Russian string fields; correction 004
removes exactly one 273-byte span block. All twelve remaining walked-home
taps, its context hash, both articles in 004, all previous corrections,
Japanese grading data and cue partitions are unchanged. The slice now has
91 current spans. The [exact ruling](w57-walked-home-ruling-001.json) is
auxiliary/function classification, **not a #195 answer-bearing removal**;
it creates no blanket auxiliary policy, analogy or gloss guard. In particular,
`きた`, `もう`, `出て` and the negative controls remain.
[Focused controls](w57-auxiliary-boundary-001.json) preserve the actual
two-test RED, 69-test related GREEN and 32-test hermetic run.

Recheck 002 returned on signed `6efb51a8`, tree `db320d4d`, with F01/F02
resolved and P01 resolved within its narrow classification boundary.
Its three CLEAN verdicts cover **only the assigned recheck**, not the whole
wave: eight current contexts (51–58), 59 taps, 35 accepted strings,
16 options/rationales, three complete segmentations and two complete cue
partitions covering seven members. The full affected metadata and article
sections were included; earlier findings remain resolved without claiming a
new review of every unchanged context.

The four original artifacts and controller provenance are preserved as
raw-identical LF files: [report](w57-learner-recheck-002-report.json),
[coverage](w57-learner-recheck-002-coverage.json),
[segmentations](w57-learner-recheck-002-segmentation.json),
[cue partitions](w57-learner-recheck-002-cues.json) and
[actual-return provenance](w57-learner-recheck-002-provenance.json).
The controller recovered the original H51 return in shell 384, P51/H52 in
388 and P52/H53 in 391. Together with the recorded continuation, these
establish all eight ordered H→P returns. This supplements the report's
honest pre-compaction provenance limitation; later complete rereads are not
called blind. The exact five-field/span delta and all twelve retained taps
were verified independently.

The same retained reviewer's turn-5 whole-scope seal is now accepted on
`6efb51a8`/`db320d4d`, not a silently substituted documentation-only tree.
Correctness, coverage and Russian comprehensibility are CLEAN **within the
recorded limits**. All confirmed findings are resolved; U01 remains bounded
coordinator adjudication and O01 remains optional.

The four original LF artifacts are preserved raw-identically:
[seal report](w57-learner-seal-001-report.json),
[complete coverage](w57-learner-seal-001-coverage.json),
[61-context vocabulary proposal](w57-vocabulary-proposal-001.json) and
[26-partition reviewer registry](w57-learner-cue-registry-001.json).
[Controller provenance](w57-learner-seal-001-provenance.json) binds the actual
report return in shell 461/event `f71980b3-9222-4e1f-99ab-07346dfb4707`.
It verifies all 61 exact context/segmentation mappings, 363 hints, 891 manual
segments, 41 metadata units, all 224 companion lines and the sole owner
wrapper reversal. Twenty-nine historical artifact hashes remain unchanged.
The [cue wrapper](w57-cue-review.json) preserves the original registry's
identical `sets`; the closure's final pin is derived from that actual delivery.
These are carried-forward judgments from three serial slices and two rechecks,
not a new blind full replay or a second linguistic review by the controller.

The original slice-2 report's U01 uncertainty is preserved. The coordinator
subsequently resolved it for the isolated definitional operation, with no
runtime edit, in event `b33da1ce-2189-4e64-9645-b9d2fab24318`. Carry this exact
bounded limitation, also retained in the seal:

> context-dependent elliptical naming reading of という (topicless
> 「花見」という、…ことです) is not graded; coordinator adjudication, not an
> external corpus certification

This is not a universal claim of ungrammaticality. The full RU finding,
qualified ruling, correction disposition and original review material are in
[w57-learner-slice-02-record.json](w57-learner-slice-02-record.json).
The controller recovered the first hidden return in shell 145/event
`0f1ad4ea-ccbe-4926-9fc3-d7f88117dbbf`, before shell 147, confirming all 26
ordered projections. This supplements the original report's honest missing-ID
limitation; the later bookkeeping repeat is not counted as blind replay.

The [correction record](w57-corrections-003-004-record.json) distinguishes
signed Git/raw-delta verification from author-reported execution history.
The accessible author journal has current hook events but no persisted tool
completions for original 003 stdout, its explicitly new reprint, or 004 stdout.
Those original stdout events and signing-attempt histories remain
**UNVERIFIED**. Actual handoff source-tool-call identities and new controller
canonical captures are preserved without calling them original author events.
The original 003 return also incorrectly denied an occurrence-specific
private P01 guard: its separate preserved repair erratum corrects that claim
and removes the private assertion without changing runtime or commit bytes.
Neither the erratum nor mechanical checks resolve learner findings.

This is source-order editorial replay (hidden options, shown options, earlier
feedback), **not** an actual-reader, Android, device, native-speaker or learner
study. Returned tool contents/order are mechanically observable; cognition and
independent assessment are not inferred from them. Preserve the first slice's
bounded report and original tree attribution rather than retroactively calling
that historical slice a whole-scope acceptance. The bounded report, coverage, cue/segmentation records,
disposition and observable-return provenance are preserved together in
[w57-learner-slice-01-record.json](w57-learner-slice-01-record.json). It is an
explicit LF public projection, with original raw hashes and one private
source-commentary exclusion recorded; it is not a raw-identical original
reviewer return. Slice 2 uses the same explicit public-projection boundary,
with two source-commentary suffix exclusions and original raw hashes.
Slice 3 excludes exactly one private source-commentary suffix while retaining
the full Russian defect/evidence, all limitations and original raw hashes.

## Gates and publication history

The coordinator released author and learner review separately. Its signing
release authorized the exact correction-tree mappings above. W55 then merged
as `2cf9fa7238659d13c594265ebc6eb0ca080ab954`
([#253](https://github.com/stop-cran/learning-japanese-ru/pull/253)); this releases
the lane-order prerequisite, **not W57 learner acceptance**. The coordinator
then reported W52 merged as `d63d88111ac12a029980c243d4ed2ace71508ee2`
([#255](https://github.com/stop-cran/learning-japanese-ru/pull/255)).
The coordinator also reported the docs-only takeover merge
`fad4d1efc5d69afa273d812aef3333a795110a91`
([#256](https://github.com/stop-cran/learning-japanese-ru/pull/256)).
The latest report is W54 main
`186a3107c105c34022cd07d892c3c9f58d1af056`
([#257](https://github.com/stop-cran/learning-japanese-ru/pull/257)).
Adoption must use that commit or a later actual main, not `fad4d1ef`.
The exact coordinator message and source-call binding are preserved in the
combined slice-three mapping; the report is not a substitute for fetching
and checking actual ancestry.
Actual main was fetched as `186a3107` after the learner seal. W55/W52/W54
ancestry and all 404 paths changed since intake were checked; none intersects
the three W57 runtime paths. The conflict-free local merge preserves both
lineages and all accepted runtime bytes. See
[actual-main reconciliation](w57-main-reconciliation-001.json).
The scope now records the already-released technical gate as
`w55TechnicalClearedTree` = `d3dd15d8b123fb4284c831bdbdc6da3b9ef59bf0`;
the commit/revision field remains null. The W57-only phase check accepts that
explicit tree identifier, rejects malformed explicit trees rather than falling
back to a revision, and keeps adoption commit-bound. The two focused
red/green controls and unchanged-runtime proof are preserved in
[w57-gate-typing-001.json](w57-gate-typing-001.json). This does not create a new
clearance or a W57 learner acceptance.

The coordinator also reported a takeover backup of
`origin/romanko-microsoft-w57-grammar-lane-intake` at
`4329e08ce96e198528d3afc25aa2e8e1487f1ed8`, also observed in the local remote ref.
That is a branch backup, not a PR or runtime publication. Continue with signed
checkpoints and ask the coordinator to fast-forward that backup; never rewrite
or force-push the published history.
The later recheck checkpoint
`ad18c029a6c23210ade9bfa0ddcffaa45e2ef16f` (tree
`93b898ea9645ffecf0347896c9665936afd668b0`) has been sent for fast-forward
backup; this record does not yet have a confirmation of that newer remote head.

The actual-main tracking envelope, row order and unrelated records are
preserved. The owner history is extended rather than replaced, and only the
new ARTICLE then SET rows are appended. The current manifest and progress
were generated from that candidate; no projected totals are used.

[Required working-tree checks](w57-adoption-verification-001.json) record
validator success, manifest/progress generation, 927 passing tests and the
archive budget after generation. Accounting is 7906 adopted entries:
7505 `reviewed-current`, 401 `source-changed`, 3143 `pending`, and two
`draft-reviewed-runtime-blocked`. `checkpointReady` remains false.
The corpus has 33 grammar sets / 1146 exercises / 25 articles.
Optional omissions are 1162 values / 697 owners; quiz omissions 277 / 153;
selected readings 27 / 21, counting individual readings, not category keys.
The manifest's `files` mapping has 7901 entries; its three images and two scene
catalogs bring total content entries to 7906.
The signed working-tree receipt's `manifestFilesArrayEntries` field is a
historical label error, not a different count; the explicit erratum is in
[the committed adoption proof](w57-adoption-committed-001.json).

Vocabulary `init` was not used. The retained reviewer's complete 61-context
proposal was applied with `--require-complete`: all 1085 baseline records and
the inventory envelope are unchanged, 61 records are added, and the grammar
is raw-identical to the accepted seal. See
[vocabulary application](w57-vocabulary-application-001.json).
The first-slice segmentation records its old tap and is not an applicable final proposal.
The context hash excludes vocabulary, so the removed tap still requires an
explicit segmentation update even though its context hash is unchanged.

The immutable committed closure `--ledger` passed on signed adoption
`8cfd2c91` / tree `d57df073`, with `verifiedContract=true`,
`verifiedLedger=true` and no errors or phase blocks. Its parents are the seal
checkpoint `d7226cf4` and actual main `186a3107`. The
[committed adoption proof](w57-adoption-committed-001.json) records the one
signing attempt, exact tree and parents, local signature and clean state.
The earlier working-tree receipt remains unchanged and does not claim this
later result.

The single retained technical reviewer,
`cc971fe0-c116-4208-8013-a07525edf9e1`, inspected that adoption commit against
`186a3107`. Its [complete report](w57-technical-review-001.json) is CLEAN within
the assigned technical scope, with no confirmed finding or optional item.
The [actual-return attribution](w57-technical-review-001-provenance.json)
binds the full report returned in shell499/event
`f9aa16be-e6fd-4526-a60d-7f774ac1f7b5`. The reviewer ran 32 hermetic focused
tests, supplemental negative controls and immutable integration checks; it
did not repeat the 927-test suite or the accepted linguistic review.
All six stated declined-to-judge boundaries are retained, not promoted to
new assurances. No correction pass or replacement reviewer was needed.

The following documentation-only checkpoint preserves that result and this
handover; it is not silently substituted as the review subject. Runtime,
checker/tests, inventory, tracking and generated bytes remain unchanged.
The coordinator published cleared head
`af5ded743a42d55959317279d10c00add37e5630` in #258 and confirmed #251
CLOSED/COMPLETED. Its merge `f51e5bca` has parents `186a3107` and `af5ded74`;
the controller fetched it and independently confirmed tree equality and the
accounting above. GitHub signature validity, main CI run `49130080184` success
and raw-equal PR-body readback are the publication coordinator's observations,
not claims that the controller repeated those remote checks. The controller's
separate API metadata attempt timed out; its successful Git-object and
accounting checks are not substitutes for that failed request.
The final closeout document is a follow-on record, not a new review subject.
W59 is parked and does not depend on these gates. The owner requested no new
waves and minimal overhead: do not restart completed reviews or optional
verification passes.

## Reproduction and evidence limits

From an isolated checkout of the exact combined commit above, with the pinned
source objects available (do not use a future checker for this old contract):

```powershell
python -X utf8 -B -m unittest tools.test_w39_closure tools.test_w53_closure tools.test_w57_closure -q
python -X utf8 -B docs\translation-batches\w57-closure-check.py --revision 192c1758c181febdd13da476354428eae9a45280
python -X utf8 -B tools\validate.py
```

For correction 002, the materialized validator and tree closure passed in
shell 242 before signing; committed closure and 65 related tests passed in
shell 248. These checks do not constitute learner acceptance. The original generic
`git diff --cached --check` returned 2 only for 36 source-identical two-space
Markdown hard breaks on Japanese blockquote lines. Every reported line and
the complete source/RU trailing-whitespace multisets were checked before a
command-local `core.whitespace=-blank-at-eol` check passed. No runtime bytes
or persistent Git configuration changed.

Tree-mode closure is pre-adoption only; it does not claim ancestry or ledger
acceptance. Original red tests, recovered tooling failures and old receipts
are preserved with their actual stages. An English-source concern is not
published as an upstream finding in this record.
