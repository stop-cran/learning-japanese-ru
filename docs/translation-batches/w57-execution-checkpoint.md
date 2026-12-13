# W57 execution checkpoint and takeover

This is an **unfinished review checkpoint**, not an accepted content package or
publication request. Finish W57; do not start another wave from this handover.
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

All four were locally verified with signature status `G` and key
`9D94B9D311BD26A7`; no remote verification is claimed. The combined commit has
the support and runtime commits as its two parents. These are exact-tree
mappings, not claims that a reviewer read a subsequently created commit.
See [w57-signed-checkpoints.json](w57-signed-checkpoints.json) and
[w57-tooling-contract.json](w57-tooling-contract.json) for observed commands,
exit codes, hash domains and historical qualifications.

Only these three runtime files are authorized:

- `grammar/hearsay-naming-frames.json`: the whole set.
- `articles/hearsay-naming-and-topic-frames.md`: the whole companion.
- `articles/basis-field-and-viewpoint.md`: wrap only the L219 phrase
  «Сведения с чужих слов, называние и рамки темы» with the companion link.
  The rest of L219 and all L220 must remain byte-identical to the baseline.

The current set has 61 exercises, **364 current / 365 source spans**, 195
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
but **have not yet received the retained reviewer's corrected-byte recheck**:

| Finding | Exact correction | Current status |
|---|---|---|
| W57-L1-F01 | Article L18: `если уж на то пошло` → `скорее; если выбирать` for `どちらかというと` only | Mechanically verified; recheck pending |
| W57-L1-F02 | Remove only `じゃあ` [25,28) in `hearsay-naming-frames-three-hours` | Mechanically verified; recheck pending |

The second is an occurrence-specific #195 answer-bearing removal, not a
general reclassification of function words. Its registry and rejecting/retained
controls are in [w57-span-changes.json](w57-span-changes.json) and
`tools/test_w57_closure.py`. The six other taps in that exercise, temporal and
negated evidence in control exercises, Japanese text and post-answer feedback
remain unchanged. The slice now has 115 current spans.

The active assignment is **slice 2 only**, on the same initial review tree:
exercises 25–50 / 157 spans and article L99–146. No slice-2 return has been
accepted at this checkpoint. The coordinator's required continuation order is:

1. Receive and verify slice 2; adjudicate actual findings.
2. Have the same reviewer recheck only corrected/unverified bytes, bound to an
   exact current tree or signed equal-tree commit.
3. Slice 3: exercises 51–61 / 92 spans, article L147–224 and owner L219–220.
4. Obtain the same reviewer's whole-scope seal, complete vocabulary proposal,
   cue registry and exact revision/tree/hash attribution.

Article L161 still has the earlier idiom: its full context belongs to slice 3,
not to the already inspected L18 correction. The retained `walked-home`
`しまって` [48,52) gloss is not an approved exception. Non-#195 changes,
auxiliary/function reclassification, a gloss used as a guard or a RU-only
exception require the coordinator's exact-value approval before application.
Do not assign a participant's gender where Japanese leaves it unspecified.

This is source-order editorial replay (hidden options, shown options, earlier
feedback), **not** an actual-reader, Android, device, native-speaker or learner
study. Returned tool contents/order are mechanically observable; cognition and
independent assessment are not inferred from them. Preserve the first slice's
bounded report and original tree attribution rather than claiming all 61
contexts accepted. The bounded report, coverage, cue/segmentation records,
disposition and observable-return provenance are preserved together in
[w57-learner-slice-01-record.json](w57-learner-slice-01-record.json). It is an
explicit LF public projection, with original raw hashes and one private
source-commentary exclusion recorded; it is not a raw-identical original
reviewer return.

## Gates and remaining work

The coordinator released author and learner review separately. Its signing
release authorized the exact correction-tree mappings above. W55 then merged
as `2cf9fa7238659d13c594265ebc6eb0ca080ab954`
([#253](https://github.com/stop-cran/learning-japanese-ru/pull/253)); this releases
the lane-order prerequisite, **not W57 learner acceptance**. W52 may advance
main again. Actual fetch/ancestry verification and adoption have not happened.
The frozen scope's older phase fields remain historical; the separate gate
records preserve the later authorizations without calling a tree a commit.

After learner acceptance, reconcile against actual `origin/main`, preserving
all other lanes. Verify W55 ancestry and exact three-path disjointness again.
Recompute real tracking, progress, nested reading counts and manifest from
that tree; do not add projected totals. The manifest at this checkpoint is
still the draft baseline's manifest, not a generated W57 publication package.

Do not run vocabulary `init`. Require the retained reviewer's complete
61-context segmentation, current context hashes and individual notes, then
apply its accepted proposal with `--require-complete`. The first-slice
segmentation records its old tap and is not an applicable final proposal.
The context hash excludes vocabulary, so the removed tap still requires an
explicit segmentation update even though its context hash is unchanged.

Run the current closure `--ledger`, required validator/generator/progress
checks and relevant tests; measure archive budget **after** the final manifest.
Then use exactly one technical reviewer, with no nested workers. Resolve
verified findings with that same reviewer. Send the coordinator a publication
request with exact commit/tree, actual counts, evidence and an LF PR body
containing `Closes #251`, without an assessment block. Close out only after the
parent confirms publication and the final handover is committed.

## Reproduction and evidence limits

From an isolated checkout of the exact combined commit above, with the pinned
source objects available (do not use a future checker for this old contract):

```powershell
python -X utf8 -B -m unittest tools.test_w39_closure tools.test_w53_closure tools.test_w57_closure -q
python -X utf8 -B docs\translation-batches\w57-closure-check.py --revision 93925d291b4967b1d2f4fa4fa11957efc1a5da0a
python -X utf8 -B tools\validate.py
```

The related 65-test run, immutable corrected-tree closure and materialized
validator passed before the combined signature. The original generic
`git diff --cached --check` returned 2 only for 36 source-identical two-space
Markdown hard breaks on Japanese blockquote lines. Every reported line and
the complete source/RU trailing-whitespace multisets were checked before a
command-local `core.whitespace=-blank-at-eol` check passed. No runtime bytes
or persistent Git configuration changed.

Tree-mode closure is pre-adoption only; it does not claim ancestry or ledger
acceptance. Original red tests, recovered tooling failures and old receipts
are preserved with their actual stages. An English-source concern is not
published as an upstream finding in this record.
