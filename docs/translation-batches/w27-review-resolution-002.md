# W27: dispositions after rechecks 002 and 003

[Recheck 002](w27-independent-recheck-002.md) evaluated `ceed3f82`, not an accepted set. `c09b91a8` changed only the `tourists-karano` feedback, the remaining stale count in the scope record, the generated manifest, and the transcript of recheck 002. [Recheck 003](w27-independent-recheck-003.md) verified that only one of the 38 exercise contexts changed, reread that exercise, and applied proposal 003 on an isolated copy.

| Finding | Disposition on the applied bytes |
|---|---|
| F1: answer-bearing vocabulary | **Resolved.** No pre-answer hint on `ずっと` (#3), `同じ` (#8) or `ほう` (#22). `ずいぶん` (#5) indicates degree without adding a comparative; `送ってくれた` (#31) does not identify the recipient. Protecting `ほう` is conservative; its necessity is **UNVERIFIED**. |
| F2: missing lexical `うち` | **Resolved.** #6 has `うち` at `[0,2)` with reading/headword `うち`, «свой дом; своя семья», and no word-card link. |
| F3–F9 | **Resolved** in recheck 002; recheck 003 found no regression in its changed scope. The shared cues still name the same candidates. Worked examples and adjacent related scenarios still prime later exercises; they are not independent assessment contexts. |
| F10: article/run counts | **Resolved.** The stale count was removed. The register identifies all four article additions individually. |
| F11: scope of `との` feedback | **Resolved.** `外国____観光客` states the tourists’ origin. The new feedback makes no claim about personal relationships. |
| Optional wording | The `team-talk-toshite` wording was adopted. The two broader diagnostic cautions remain optional, not counterexamples demonstrated by this review. |

The author verified proposal 003 by its raw blob, length and SHA-256, then ran `tools/grammar_vocabulary.py apply --proposal` and `check --require-complete` on the complete tree: **265/265 reviewed prompts**, including all 38 in W27, inventory stage `pilot`. The resulting set (183,552 bytes, SHA-256 `69787c8decfa7fbcd40bf17b11bed6c32c217cc1994ef8d4d5dde3550ebfd4e9`) and canonical vocabulary rows (48,325 bytes, `ea8f06bbd6a8dfb75a8196c333629d284c8ac2d368ae227b94ff2340403d2742`) match the reviewer's applied copy. Compared with `c09b91a8`, only the six named exercises changed, and only inside `vocabulary`. Proposal 003 was not rewritten by the author. A match proves byte identity, not a second independent reading or a device, release or effectiveness verdict.
