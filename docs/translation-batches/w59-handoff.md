# W59 takeover record

## Current boundary

W59 is the **last grammar wave of this run**. Finish it under its existing gates; the following-unit list in the scope is backlog context, not permission to start another wave.

**PARKED by the owner on 2026-12-13 before authoring.** The owner requested cancellation of mostly-undone W59 to conserve the monthly token budget. No author or reviewer was launched; no W59 runtime bytes were authored; nothing is accepted. All preparation is preserved as unreviewed WIP. No worker or background process remains running from this controller.

**Resume only with new owner go-ahead, rebinding on the then-current main after W57 merges.** The park supersedes the earlier gate (b) signal; do not launch from that old signal or from the mechanical checker's historical phase fields. Learner review and publication remain separately gated.

Before the park, the parent had released the single author after W57's retained learner sealed runtime `6efb51a802d9a6ba7df2e496e0b6e7f4d906de9d`, tree `db320d4d72e0b4c759ee6b6d76f8a12d433c173b`. The [gate record](w59-authoring-gate-001.json) retains that historical signal and actual-main rebind; it is not current permission.

The parent filed **#254** as stop-cran from the LF body (5,443 bytes; SHA-256 `4ee29f9f7b19099b9cbb25695a8dc00d3935a14cd24460ed44bb9cf283516751`). Program authority is #7, including speed-up ruling `7651748470`; occurrence-specific hint categories follow #195.

The durable contract is [w59-grammar-scope.json](w59-grammar-scope.json), the checker is [w59-closure-check.py](w59-closure-check.py), and the empty exception registry is [w59-span-changes.json](w59-span-changes.json). Tests are in `tools/test_w59_closure.py`. These records contain the scope needed for another PC; private intake files are not execution prerequisites. Private English-source concern notes remain private and are not accepted exception decisions.

The tooling was signed in `c03e945debe11ca8c3c48d46c403f1f16c82af6c`, with its tree raw-equal to the tested `af4485141404d31a900891845bfb0eb3a7598433`. The [tooling verification record](w59-tooling-verification.json) preserves exact commands, exit codes, byte domains, local signature verification, the 27-case W59 run and the 49-case hermetic W53/W59 run. Tree and commit preflights passed the contract only; they explicitly leave authoring, learner and adoption gates blocked. This receipt is not an independent technical review or learner acceptance.

The parent subsequently created the takeover backup `origin/romanko-microsoft-w59-grammar-lane-intake` at `637388dbbdb2709a86f24ff608e06e1233c07283`, without a PR. A read-only `git ls-remote --heads origin refs/heads/romanko-microsoft-w59-grammar-lane-intake` confirmed that exact head (exit 0); `gh api` reads of both checkpoint commits confirmed `verified: true, reason: valid` (exit 0). The verification receipt above predates this backup and retains its historical no-push/local-signature state. This controller did not push.

Continue with signed, additive checkpoints. Tell the parent the new head so it can fast-forward the backup; never force, amend or otherwise rewrite already-pushed commits. The backup does not open either W57 gate.

Tooling was originally based on RU `1e036f0c95f55d5ebec6dffeece0ee0459e23f30`. Authoring is now rebound to freshly fetched actual main `186a3107c105c34022cd07d892c3c9f58d1af056` (W52/W54/W55 published), merged additively as `e12be354b3ec2fa996dc0945f3b1210478e2a4ed`. All six owner/read-only-card bindings remain raw-identical to intake; all four new files and seven omitted article targets remain absent. Historical intake projections are not current accounting. W57's unmerged runtime has not been imported. W57 technical clearance and merge remain separate gates.

## Resume safely

Before restarting an actor, inspect fresh main, the wave work item and committed W59 receipts. Preserve existing work. A completed result can be reused only for its recorded exact snapshot and scope; do not restart an accepted review merely because its original local session is unavailable. Do not infer that a process is stopped from an old pause message.

On another PC, resume the backup branch in an isolated worktree, not a shared main checkout or an `origin/main` tree that lacks these unmerged records. Inspect the actual remote head rather than assuming the initial backup is still the latest. Fetching source objects does not repin the source:

```powershell
git fetch --no-tags --no-write-fetch-head origin main
git fetch --no-tags --no-write-fetch-head https://github.com/stop-cran/learning-japanese.git d63eadfadc0f2615c8266870c5c8a3d61ddf273f
python -X utf8 -B -m unittest discover -s tools -p test_w59_closure.py
python -X utf8 -B docs\translation-batches\w59-closure-check.py --preflight --revision HEAD
```

The checker reads immutable Git objects, not an English working directory. Preflight uses the **recorded** baseline and does not silently adopt fresh main. `--tree <tree>` is available before a signed commit, but never establishes candidate commit ancestry or ledger acceptance. `--ledger --tree` is rejected.

The original signing block was lifted by the parent, who authorized a signed tooling commit with equality to the tested `git write-tree` snapshot. This does not authorize this controller to push. A different PC must verify its own signing setup; credentials and passphrase caches are not part of this handoff. The parent serializes publication.

## Exact authoring boundary

| Runtime path | Authorized change |
|---|---|
| `grammar/degree-and-polarity.json` | Whole new set: 24 exercises / 217 source spans |
| `grammar/means-and-scope.json` | Whole new set: 24 / 324 |
| `grammar/quantity-zutsu.json` | Whole new set: 16 / 80 |
| `articles/quantity-ranges-and-frequency.md` | Whole 778-line source article |
| `articles/japanese-listing-and-examples.md` | Wrapper only at baseline L418 |
| `articles/numbers-and-counters.md` | Wrappers only at baseline L295, L299, L367, L822 |

The scope records all source blobs, separate raw/LF hashes, source CRLF status, four read-only RU card bindings, source cue memberships, 100 W52 and 100 W54 reserved paths, the three-path W55/W57 boundaries, and the nineteen-path formal-noun reservation. W59 is disjoint from all of them. No card or predecessor-owned restoration is needed.

The whole-set invariant is 64 exercises, 621 source spans, eighteen constructions, nine relationships, nine groups and 128 ordinary options. Accepted answers have 136 occurrences, 37 when separate per-set distinct counts are summed, and 29 globally distinct strings. Cue membership has 22 per-set partitions, 21 global strings and sixteen singleton partitions. The common degree/means interpretation cue stays globally shared. Effective prerequisites and all next-entry partitions are empty.

Do not change Japanese prompts, keys, option labels, accepted strings, readings or source order. Numeric answers are exact Arabic-digit strings, not kana-normalized values. Keep zutsu claims to judge without announcing their outcomes. Do not invent gender for invited-subset participants or first-person examples.

No span exception is approved yet. Under #195, answer-bearing removal or missing lexical addition still needs an independent occurrence finding, a complete original span identity, a registry entry and reject/retain controls. Anything else, including gloss-as-guard, reclassification or pair reordering, needs the parent's exact-value approval. Mechanical cue regexes are guards, not semantic adjudication; report a legitimate equivalent wording that they reject rather than distorting the lesson to fit a regex.

## Article and owners

Preserve all 48 external URLs in source order and all seven present local occurrences, including four card links. Flatten exactly ten absent occurrences into prose; the seven unique optional values are frozen in the scope. Do not add untranslated-status prose.

Neutralize source current-availability/discovery claims at L6–13, 48–51, 98–105, 139–145, 198–205, 255–258, 335, 413, 480–485, 513–515, 551–553, 632–677 and 679–681. Keep topic boundaries and Japanese contrasts. L683–720 may describe the trio's actual operations/counts. The separate 52-exercise `quantity-scope` set is not part of W59.

The five exact wrapper phrases, their source/baseline lines and original link identities are in `incomingWrappers`. Reversing each wrapper must restore the raw baseline bytes. Numbers L303–316 and L821–827 already qualify their discussion as «В полном исходном наборе»; no prose change is authorized. Remove exactly one companion omission from each owner.

Rebind six fragment occurrences: three incoming section links (7, 9, 13), two article-internal links (8, 7), and the Numbers section link at source L513. The Numbers target is the existing Russian heading at baseline L318. Derive new article anchors from the actual translated headings using W29's Unicode-preserving `slug()`; every target must be uniquely Russian, not an English source slug or a heading inside a code fence.

This checks repository navigation integrity in GitHub rendering, **not app anchor navigation**. Android `2919dd402cf61c8c5639754a998b5493dfc6a4a2` strips document fragments and rejects bare fragments in `Links.resolve`; the generic RU validator checks file targets. That conclusion is code reading, not a device test. No Android change is authorized.

## Source evidence available on another PC

All rows below belong to **stop-cran/learning-japanese at `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`**, not to same-named RU files. Their full bodies can be read from the fetched Git objects:

| Source dossier | Git blob | Raw SHA-256 |
|---|---|---|
| `docs/grammar-degree-and-polarity-sources.json` | `f8c04ec76922ce3f0f35556769efa73a29a73b08` | `b5938b6cdffc96335caf395c07fa39b81386c6e8b5e0d072c092529fca4db88b` |
| `docs/grammar-means-and-scope-sources.json` | `da5e19840f73c61512f58b858f6b5431a7014ba8` | `8b60248a99ccb99a4ec002194587768929e02233e188bdc734fe530f69c70827` |
| `docs/grammar-quantity-zutsu-sources.json` | `b0ff2ff54d62fbd24ba3f3bba08c7a81fe4ffa4c` | `e3dc1a1a01e0db4a494367134937bfbd967883440b2580b96561c7df72907253` |
| `docs/grammar-quantity-scope-sources.json` (companion context, not another authorized set) | `9f8cc37eb3afe45f0506a7cc5f89caa7b42dd134` | `52de72f90ec46590153846d5fbe93614cad1503c248a57e549c6ead28ae16827` |

Use source evidence as a reliable starting point, not automatic Russian acceptance. Any additional Russian claim needs its own support. Review all learner-facing fields and full hint occurrences; source counts and matching offsets are not semantic evidence.

## Remaining gated sequence

1. **PARKED:** await new owner go-ahead and rebind on then-current main after W57 merges. The preserved [author brief](w59-author-brief.md) is unexecuted WIP, not permission to launch.
2. Wait for explicit **W57 technical clearance** before starting the one retained learner reviewer. Carry context across the eight packets below, then obtain whole-unit synthesis.
3. Resolve findings against exact claims and evidence. Preserve original reports and per-finding dispositions. Capture the actual author/reviewer returns from canonical `tool.execution_complete` events, with the tool-call identity, exact checked snapshot/scope and separate byte domains for returned payloads, redacted public copies and files. A normalized transcript hash is not a hash of the actual returned payload.
4. Adopt on actual main after W55 then W57 merge. Refresh current RU byte hashes and omissions. A formal-article arrival, or any newly present frozen-omitted target, triggers resealing rather than silently retaining stale omission assumptions.
5. Use the independent proposal with `tools/grammar_vocabulary.py apply --proposal <proposal> --require-complete`, then `check --require-complete`; never `init`. Require the exact independent cue registry and correct reviewer/revision/tree attribution. Preserve prior tracking history; append only the four new source units.
6. Run current-tree structural/generator checks, then measure archive budget **after** generating the final manifest. Perform the single technical review. Reuse already accepted unchanged content; additional review is for regenerated/unverified bytes and changed context.
7. Send the parent the accepted exact tree/commit, receipts, technical result and an LF PR body containing `Closes #254` with no assessment block. Do not push from this controller. Update this record and work items so no necessary WIP survives only in a local session.

| Packet | Assigned scope |
|---|---|
| A1 | Article source L1–336 and relevant baseline owner context |
| A2 | L337–631, four preserved cards, retained fragments |
| A3 | L632–778, presence qualification, all five owner wrappers |
| G1 | Degree exercises 1–12, 106 source spans |
| G2 | Degree exercises 13–24, 111 spans |
| G3 | Means exercises 1–12, 139 spans |
| G4 | Means exercises 13–24, 185 spans |
| G5 | All sixteen zutsu exercises, eighty spans; keep shared clusters together |

The reviewer replays source order with hidden options, shown options and prior feedback, keeping context across packets. This is an editorial replay, not an actual-reader/device test. Whole-unit synthesis must cover all 64 contexts, all assigned spans and cue partitions; no source subset or earlier packet receipt automatically seals later regenerated bytes.

W59's own source-accounting delta is +4 adopted/current units, −4 pending, no source-changed/blocked delta; grammar +3 sets/+64 exercises and articles +1. Optional omissions change by +5 values/+1 owner after the two owner restorations. Quiz exclusions and individual selected readings do not change. Recompute totals from the actual adoption baseline; do not reuse a conditional multi-wave total as current main.
