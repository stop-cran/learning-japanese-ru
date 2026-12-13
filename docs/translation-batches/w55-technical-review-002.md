# W55 technical review 002 — bounded correction (#248)

Snapshot: immutable Git TREE `d3dd15d8b123fb4284c831bdbdc6da3b9ef59bf0`, NOT a commit. Actual main/base `1e036f0c95f55d5ebec6dffeece0ee0459e23f30`, tree `9217b70a2a130424fb65f900906725353b571c4b`. Intended signed-merge parents, in order: `c52ab875906d0e58f23895cc8eb685a495ee54f5`, `1e036f0c95f55d5ebec6dffeece0ee0459e23f30`. Accepted learner commit/tree: `ffc8a04eb027f6f712aaa34214aa3f0387dbffad` / `23f8a636340c85d9f1a596a3e2f62f89856b2bf0`. Fixed EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. Preserved adoption tree: `832e408f3bfce18a6682a454f1c701d7d328e040`.

Reviewer session `a79929c9-336c-49ce-a983-19127f556f14`; project `17d3ae18-3033-46a6-bcda-dff5c69b8237`. Unchanged001:10007B / SHA256 `5dcc34b6ab8686c8a39f650729d3e9bab972dca7b32cf22cf768410086abc9cc`. Supersedes compliance/ancestry claims only; no new linguistic review or full-suite rerun.

Verdicts: technical content — no confirmed fixable candidate defect found in the reviewed boundary; historical execution compliance — NOT COMPLIANT; actual signed-commit closure — UNVERIFIED/deferred. Russian comprehensibility remains the carried learner verdict, not a new technical-review claim.

## Scope and evidence retained

Prior scope:37-path main-to-tree diff (three runtime,29 W55 support, test, vocabulary/tracking/progress/manifest); full checker/tests; reused w39/w33 and vocabulary helpers; source/scope/span/cue/acceptance, both proposals/registries, provenance001/002, resolution002, application001, reconciliation002, validation001/002. Correction-delta002 was summary-only and tooling-addendum header-only.

Fresh reads:001, full brief, saved gates/stderr, relevant own events, full checker/tests, helper/generator/budget code, and permitted author/learner histories. Git objects reconfirmed37 paths and three runtime hashes. This is a bounded correction, not a second independent review.

## Findings and disposition

**P1 — high; execution boundary; report001:1,10,32.** The prior run created a private Git repository, configured it, wrote its index with `read-tree`/`update-index`, and invoked `write-tree`. The task prohibited repository/index/ref mutations without a private-repository exception. Pre-hook `8990b87d-96b8-496b-b5a8-4cbdda705fa7`, call `toolu_013cYLctzkqWYDM8VxCiRCDR`, and successful post-hook `b1fd66a4-72ef-4fb2-ad22-4da66356ae9a` record those commands; private `t\.git` and its index still exist. Consequence: the review cannot be represented as wholly read-only. Remedy: preserve the history, withdraw that claim, and perform no further repository/index mutations. Historical violation remains documented, not retroactively cured. Confidence: high.

No evidence establishes mutation of the real checkout/index. Fresh read-only status showed clean HEAD c52; that cannot prove earlier index activity. Private artifacts remain preserved.

**P2 — high; evidentiary boundary; report001:15; private harness.py:11-20.** The previous harness substituted commit resolution and ancestry derived from intended parents, obtaining `verifiedLedger true`. This is NOT actual adoption/CLI closure. Remedy: withdraw simulated acceptance; retain separately observed content results. No simulation was rerun. Actual commit/parent checks remain deferred. Confidence: high.

**P3 — provenance limitation; report001 stdout.** The earlier emission has no canonical `tool.execution_start`/`tool.execution_complete` in the available own history. Its pre-hook is `aefe66c7-134d-410c-b960-b610b7c84b90`; post-hook is `df5f9c6b-ce15-4c1d-bb58-8b8a76b1a516`. The latter says success but its 10047-byte return is explicitly ELIDED. It is not the returned content. No wrapper was reconstructed or hashed. Report001's file hash remains valid as a file hash only. The new emission's actual available evidence is returned separately.

## Carried technical results

- All three runtime files are raw-equal to the independently accepted learner snapshot; this equality was freshly reconfirmed:
  - `grammar/tendency-noun-suffixes.json`: 186286 bytes, SHA256 `eaff150aabe1eb0a8bfe510df07c58c0c8060b0313eb09f36971afd5d0c24740`.
  - `articles/tendency-and-noun-suffixes.md`: 25950 bytes, SHA256 `131c1f1033329b00ebcacaea5fd9a0b9461f35198002bdc8f767eb56748cd3ef`.
  - `articles/ease-methods-and-descriptive-forms.md`: 35704 bytes, SHA256 `a8392f8f7bddfa85a553650b7c607dbff73e5e306dd92dad9d0dcaef5557fa4b`.
- Prior actual-data checks found source265 -> accepted251 hints: exactly15 full-source F1 removals and one F3 lexical `いた` addition. F2 retains auxiliary `もらった` [8,12) with the service-qualified past gloss; lexical painkiller `もらった` [14,18) stays «получить». Initial250 proposal001 was not applied. Zero word buttons. Accepted strings/options preserve161/138/0, cue partitions57/56 singletons, eight internal next edges and empty requires.
- Genuine final proposal002 has62 contexts and SHA256 `9bf5612e222d2c6f39386603581315e2fea63e193617e96ef39f1663b335f7a7`; registry002 has SHA256 `d17d43c1192765d6f5182ffd6342fa7afe2d81b7e036250b7fb8976a3b2d2580`. Registry itself and wrapper bind reviewer `dcaab69a-82ec-4bf6-9d2d-eaf9d809163a`, ffc8a04/23f8a636. Prior checks covered ordered full segmentation, context hashes, exclusions and notes; proposal records reproduced the adopted vocabulary bytes. Baseline registry bytes were unchanged in W50, so adoption did not reapply the proposal. Private experimental reapplication in the earlier review is not an adoption action.
- Prior owner checks counted both source fragment links, including the multiline label; removing exactly the two RU wrappers restored raw baseline. Full companion article:256 lines, ordered retained links and seven omitted occurrences checked.
- Tracking retains its envelope/order and unrelated rows; only ARTICLE then SET are appended. Owner history is extended, not replaced; original source binding survives and only the restored target is removed from omissions. W50's78 new/22 refreshed rows remain unchanged. Historical helpers are unchanged in the37-file diff.
- Accounting from prior actual baseline/final checks:7774 adopted,7310 current,464 source-changed,3275 pending,2 non-runtime drafts;32 sets/1085 exercises/24 articles. Optional omissions1113/655, quiz257/138, selected readings18/14 (reading strings, not dictionary fields). `checkpointReady=false` and source-drift qualifications remain.
- Prior actual-data controls:18/18 rejected (spans/glosses/buttons/cues/answers/options/next/requires/readings/owner/tracking/history); unmodified controls accepted. Not ancestry evidence.
- Prior37-file hygiene checks: LF/no BOM, no introduced filesystem-path flags; runtime lane disjointness preserved. `[local temporary path]` is an approved placeholder.

## Commands and exit evidence

**Earlier reviewer runs, NOT rerun:**001 records `python -B -X utf8 -m unittest discover -s tools -p test_w55_closure.py -v` with empty PATH: exit0/19 tests; `test_*.py -q`: exit0/861. Saved stderr: `Ran 861 tests in 129.812s`, `OK`. Private-index use does not negate the observed test results, but was unauthorized.

Saved `gates.json` records exits0: `tools\validate.py` (0 errors), `tools\grammar_vocabulary.py check --require-complete` (1085/1085), `tools\build_manifest.py`, `tools\check_content_budget.py` after manifest, `tools\translation_progress.py report`. Manifest/progress regenerated identically; saved hashes freshly match candidate blobs:697586B / `566ccb497f0783490090f01db94f43180d35a9bdd2f746c0159db82e2cb7288f`;11779660B / `e0a456122bcec4eb9a7f2c67f084ba69e3ede13de74ad0049cff55b426589063`. Manifest version `c226e465b4041e43`.

Prior post-manifest budget:7783 files,7792 entries,28878728 retained,28896892 inflated,12362435 local ZIP,0 task-media bytes. This measures a local package, not a public/device download. Controller `w55-validation-002.json` is separate prior evidence;001 remains historical b632 evidence.

Report001 records real `w55-closure-check.py --revision <tree> --ledger`: exit1, underlying `rev-parse <tree>^{commit}` exit128 (expected rejection); plain CLI on actual c52: exit0. The substituted-tree harness exit0 is explicitly excluded from acceptance evidence.

**Fresh index-free runs:** `git --no-optional-locks status --porcelain=v1`, `git rev-parse HEAD`, `git cat-file -t <tree>`, `git diff --name-status <base> <tree>`: shell64/exit0, clean/c52/tree/37 paths. Own-history/object-hash checks: exit0. `python -B -X utf8 ...\prov.py`: shell71/exit0,43 matching returns. No suite, proposal application, index operation or simulated ancestry rerun.

One Git-archive attempt (shell69): `git archive --format=zip` on candidate and docs/tools subtrees returned0; wrapper exited1 at raw-blob verification. Partial private `a2` has no `.git`, was NOT used for checks/acceptance and is unverified. No retry. This is not a candidate defect.

## Canonical provenance domains

Fresh permitted-history comparison verified43 start/completion pairs, IDs, timestamps, success, returned-content byte lengths/hashes/CRLF, and committed artifact hashes. Author002: start `66aeabc2-7a6f-4091-8104-043eb8d2a948`, completion `9ad3f218-d434-447a-9d45-c83c2bb993a3`, call `call_wFvwwSg29SQ9fesfQNkO30u3`; content7438B / `a95088b1e95e286e9e663330a09d7a7200acbad0dd256b61fc7bff35b4125bd4`.

Learner002: start `c04d4161-0fc0-4169-8924-2b633f98ddaa`, completion `433190ad-3360-4d45-9b67-67866614cb61`, call `call_fbbe5b4583e549078672ed6940c5f4e2`; report10034B / `278575bc0cfe119cc5832cfe141422c0101638d877069a4099cae9952fc84135`; actual content10074B / `7c2b6d0091f67972d56d08c26aef4656427a83e6fce0d47bb33b204388aa0d6f`. File bytes, returned content and saved subprocess streams are distinct domains; no transport/network hash is claimed. Requested read ranges alone do not prove complete returns.

## Optional and limits

O1-O3 remain optional, not new gates: add reviewer-side delivery event references to later receipts; enrich empty-PATH receipt with stream/timing metadata; clarify W50's captured path list includes byte-unchanged `words/およそ.md`. No candidate edit is requested for these.

Required deferred closure: on actual signed merge M, verify full tree equals d3dd15d8, actual parents exactly c52 then1e036, real ancestry from base and accepted learner commit, and actual `w55-closure-check.py --revision M --ledger` exits0 with no errors/verified ledger. Inspect signing and later GitHub verification under the owner's existing publishing policy; no new signature gate is created here. Any changed tree requires only bounded delta review.

Private EN qualification note/unrelated sessions not read. No actual-reader/device/native-speaker/proficiency/learning-effectiveness/release claim or ordinary RU activation. Historical compliance cannot be restored. Context retained for final delta.
