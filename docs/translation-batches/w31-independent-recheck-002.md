# W31 independent learner recheck 002 — 2026-12-11

**Accepted as scoped:** the reviewer accepted the four Russian learner objects at `82715c08726547a36785b4cca782b29d762b215a` and the complete segmentations in proposal 002. Correctness **CLEAN**; scoped coverage **CLEAN**; Russian comprehensibility **CLEAN**. This is not a PR review, permission to merge, or release acceptance.

This is the coordinator’s digest of the same independent reviewer’s report. The app session was `08a81e3a-7eac-401c-ac18-57083db5d2c4` (project-session ID `ceccf72c-5192-4a79-ae2e-e8c7da84c068`); no workers. The runtime indicated an Auto model change between executions. No model family is verified or counted. The [recheck dispatch](https://github.com/stop-cran/learning-japanese-ru/pull/204#issuecomment-7619066105) named the signed local commit, not the earlier remote draft. EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`, RU baseline `beb3fceb5506cfcd2844ef089147e96b38657282`; no uncommitted changes included.

## What changed and what was checked

The reviewer compared the four files to [review 001](w31-independent-review-001.md) at `36a5e22e74a60dde8ef60d9529609ce20f3d4f82`. The article and basic ordering set are byte-identical; the other two sets match the output of the reviewer’s private proposal-001 fixture byte for byte. Only 34 vocabulary occurrences were removed. All prompts, cues, choices, rationales, keys, accepted strings, explanations, evidence, group metadata and recommendations stayed unchanged.

The reviewer re-read all 14 changed exercises in authored order (closing 1–12, intermediate 27–28, rendering lines 1–556), with choices hidden and shown, including all surviving glosses and gaps. The original verified reading carries forward for the other 50 exercises and unchanged article. The six paired passages were examined in both directions for cross-question disclosure. The reviewer compared every one of the 34 deviation entries and 18 distinct reasons with the exact English span objects, including their English glosses. All source-finding anchors resolve; the adjudication’s Russian glosses, offsets, file hashes, 43 superseded fields and six retained-hint rulings match the candidate. The reviewer read the initial review digest and confirmed that it represents report 001 accurately. The earlier receipts were neither replaced nor silently corrected.

| Initial finding | Recheck result |
|---|---|
| F1: stage (26 occurrences) | **Resolved.** Both members of all three pairs now withhold the completed/outstanding stage hints. Retained nouns, `今`, `明日`, `前`, the venue change `変わりました`, and neutral lexical writing, printing and cutting hints do not state whether preparation is finished. This holds with the two endings printed in the cue and with choices shown. |
| F2: beneficiary (2) | **Resolved.** `見つけてくれました` and `読んでくれました` can no longer be glossed to obtain the recipient. The remaining wallet-search and bedtime-story vocabulary does not assign `のおかげで` versus `は`; `見つかりました` is common to both role assignments. |
| F3: obligation (6) | **Resolved.** Neither copy of each protected `必要` or `いりません` occurrence is glossed. The remaining hints may identify the relevant group or exception, but do not translate the group’s obligation. |

No new answer-bearing combination was found in the changed exercises. No prompt or key was changed to obtain this result; all 919 remaining hint objects match the accepted segmentations.

## Exact binding

| File | Bytes | Raw SHA-256 |
|---|---:|---|
| `articles/sentence-composition-and-text-grammar.md` | 38,767 | `684a25e7969a63ccab3785f16b1398c97368192a9596df3d7aa29ce98fe3e0eb` |
| `grammar/sentence-composition.json` | 112,691 | `599bc20f50bb0ec73ccc46e2a686b1e7e7d238bc5f25fd98924abb09f0d9a4aa` |
| `grammar/connected-text-grammar.json` | 85,354 | `6662a07b3cbf04cf6beac2083f36b391e2287d32b40ebe92b6ef7d9252b43892` |
| `grammar/sentence-composition-intermediate.json` | 252,769 | `3ba6c94d4e5ddd64f81e5f98f407260cd9c54298cdc15169a9ae04f3d79f56c1` |

Private proposal 002: unattached Git blob `af2e205f2a87a09699ba9e689379a6b76cd3c547`; raw SHA-256 `456a6bc6e67d26b33b0416d1cdd85139557f5cf2b06d5bf0818f1899260a4fbb`; 249,513 bytes. It points back to unchanged proposal 001. All 64 context hashes and segmentations match 001; 14 recheck notes were updated and 50 notes carried forward. The reviewer reported SHA-256 `ed304a1ff31489b9e0e05af2a8d42da0f542515be1f5fee10a36c48bf90deed3`, 10,086 bytes, for its private full report, not this digest or transport. Neither private file is published.

**Reviewer fixtures:** in a private three-set pilot inventory, apply and `check --require-complete` passed at 64/64. A first attempt to materialize the full corpus using `git archive` omitted `tools` and `docs` (`export-ignore`); no tool ran on that attempt. In a separate fixture with all 12 sets, words, tools and the actual baseline inventory, before apply there were exactly 64 missing records (339 reviewed). After apply, `check --require-complete` passed at 403/403, `pilot`; no grammar file changed. These were reviewer-local results, not application to this branch or hosted CI.

**Coordinator application:** independently checked the returned blob, reviewer identity, revision and complete ordered segments for every prompt, then ran `tools/grammar_vocabulary.py apply --proposal <reviewed proposal>` on the real inventory and `check --require-complete`. Both returned `Vocabulary coverage: 403/403 reviewed prompts; stage=pilot` and exit 0. The complete result equals the 339 original records plus exactly 64 reviewed additions, including the reviewer’s notes, context hashes, hint hashes and 1,341 exclusion intervals. All four learner objects, the other nine sets and the manifest stayed unchanged. Tracking, final validation, PR review and merge are separate steps.

**Limits retained:** the six closing pairs still put required/arranged before optional/prepare; the second key can be inferred from position. Marathon/commute repeats `tame-b`. The article still primes some ordering tasks (lines 27, 37, 57, 72 and 77). Facet-label exposure was not device-checked. No external dictionary, native-speaker, learning-effectiveness, media, UI, CI or release claim. Recheck 002 did not rerun author unit/mutation/manifest/budget checks or examine a later tracking/progress commit.
