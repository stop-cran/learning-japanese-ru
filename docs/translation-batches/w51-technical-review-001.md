# W51 bounded technical review

## Snapshot and actual scope

- Candidate: `ab67d6a2f06010542f695222b8963854fcbb5a1f`; tree `4d34a67b5ec496c717d84ba91d51794400c60a1e`.
- Published baseline: `fe6e9ec910d869ca59e5bd0bcbac36abac343004`.
- Fixed EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Accepted learner revision: `45bdea08ed83cfe7a4a29add59c93e15759f9cf3`; tree `951d17a54c083fef0fed1a0f3fc89ee6ec416d52`.
- Read-only technical reviewer: `1b82436b-3ef4-47c3-8dcf-3a379fe9d694`. No model-comparison claim.
- Exactly 38 net paths inspected mechanically, including seven runtime paths. No uncommitted candidate changes at the final check. No source-checkout edits, commits, configuration changes, public actions or delegation.

Read all 603 checker lines, all 618 test lines and the complete 116-line tooling contract in bounded, returned ranges. Inspected the scope, acceptance, provenance and operational envelopes; decoded and checked their structured bindings. Examined inherited projection and vocabulary helpers. Shared inventories and runtime content were compared programmatically using immutable Git objects, not semantically rereviewed. Tests/validators used a separate private export of the exact Git blobs, not another worktree.

## Verified strengths and results

1. **Exact accepted runtime retained.** All seven runtime files are raw-equal to the accepted learner revision. Closure at candidate HEAD succeeds with `errors=[]`, `verifiedLedger=true`. Recomputing closure at adoption commit `6131602300f5342919258a727cb7944f3f7bacda` reproduces the committed closure receipt exactly. Its tree and receipt hash match the commit proof; local signature reports `G 9D94B9D311BD26A7`. Only three reporting receipts differ after adoption.

2. **Projection and bounded navigation.** The checker preserves nontranslated JSON fields, Japanese prompts, answer spellings, accepted-answer arrays, option order, relationships and prerequisites. It checks exact indexed removal of ten absent `next` entries, keeps thirteen, rejects removal when a target exists, and checks retained targets. Article checks preserve ordered links/Japanese text and the registered eight URL omissions across ten occurrences. Seven article word links remain. Removing only four added wrappers from the three owners restores their exact published baseline bytes. Prior-wave checkers and card/media paths are unchanged.

3. **Independent binding, not author self-acceptance.** `REVIEW_PIN`, acceptance receipt and derived cue registry bind the accepted commit/tree, retained learner reviewer and exact independent proposal/registry hashes. All 64 proposal contexts were reconstructed against the final exercises; segment annotations reproduce all 166 spans. Counts are 37+27 exercises, 28 constructions, 11 relationships/groups, 134 options, 238 accepted occurrences / 192 distinct answers, 58 cue groups / 52 singleton groups. No span exceptions, extra-correct branches or exercise word buttons. Exactly 63 proposal records and 57 cue groups carry forward unchanged.

4. **Canonical coverage corroborated.** Independently matched every recorded field of 89 referenced completed tool returns to persisted canonical events, including event-line, returned UTF-8/LF, command and stdout hashes where recorded. Reconstructed author coverage of 64 complete source exercises, complete non-exercise metadata, and 284+313 article lines. Reconstructed learner coverage from 49 complete packets: both EN/RU exercise sets and metadata, both articles, and three bounded wrapper-context packets. The oversized initial packet is not counted as complete; its replacement packets cover the missing range. The final return contains the one complete changed weather exercise, matching its immutable object; final report bytes also match. Eight learner artifact bindings were verified. These are return/coverage proofs, not evidence of mental comprehension or new linguistic approval.

5. **Published baseline and regenerated state.** All fourteen W49 predecessor runtime paths match accepted W49 both at its merge and at the actual W48/W49 baseline. The closure preserves 7,687 old tracking rows in order, appends only four objects, and limits changes to the three owners' permitted fields/history extensions. All 895 old vocabulary records remain value- and relative-order-identical; 64 are added, giving 959/959 reviewed, still `stage=pilot`. Production manifest construction in memory reproduces the manifest value; production progress recomputation reproduces the entire committed progress byte stream and the retained private generated file.

   Verified totals: 7,691 adopted; 7,205 reviewed-current; 486 source-changed; 3,358 pending; two reviewed blocked drafts. `checkpointReady=false`, `checkpointAuthority=null`; content version `2870a1e8f16dcb5a`. Optional omissions 1,094/646; quiz exclusions 248/132; selected readings 14/12. The historical 13-field aggregate is explicitly corrected by the hash-bound adjudication; all twelve underlying selected-reading objects are unchanged.

6. **Recovery is supported, not assumed.** The canonical initial apply wrapper returns its successful 959/959 coverage line, then fails its raw-equality assertion. The wrapper's exit branch and preserved post-apply files corroborate nested apply success; nested stderr was not separately persisted and correctly remains null. Independently checked both preserved post-apply hashes, complete JSON values/key order, non-whitespace token streams and exact output of the existing serializer. Final runtime bytes are the accepted formatting; the updated inventory remains. Canonical commands show the initial apply and a later explicit resume; the resume branch does not invoke apply. No vocabulary reinitialization or second apply is evidenced in this adoption sequence.

   The first progress invocation's existing-output failure and stderr hash match the private log. The successful fresh-output run and byte-for-byte installation are corroborated. Generator code is unchanged.

7. **Hygiene and budget.** All 38 changed paths are LF and have zero absolute-filesystem-path flags under the bounded scan of decoded JSON string values / non-JSON lines, excluding HTTP(S) spans. Relative command paths and literal URL syntax were not treated as workstation paths. Both articles retain all 52 source hard-break positions. Qualified whitespace check passes. The post-manifest budget independently reproduces 7,700 files, 7,709 entries, 28,116,959 retained bytes, 28,135,123 inflated bytes, 12,171,921 local ZIP bytes and zero task media.

## Commands, exits and evidence

Private reproducibility harness: `[local temporary path]/w51-technical-check.py`; detailed argv, raw-output hashes, assertions and canonical references are in `w51-technical-evidence-001.json`. Exact reviewer tool arguments/returns are preserved separately in `w51-technical-raw-returns-001.json`.

- Immutable reads: `git show <revision>:<path>`, `git ls-tree -rz <candidate>`, `git cat-file --batch`, `git diff --no-renames --name-only -z <baseline> <candidate>`: exit 0 in recorded successful checks.
- Private harness modes `export`, `checks`, `provenance`, `final`: completed with exit 0 after the reviewer-harness corrections below.
- In the private RU-only export, with `PATH=""`: `python -B -X utf8 -m unittest tools.test_w51_closure -q`: exit 0, **24 tests**. `git cat-file -e <source-or-accepted>^{commit}` there: exit 128 for both; no repository/object store is present.
- `python -B -X utf8 tools\validate.py`: exit 0, **0 errors**.
- `python -B -X utf8 tools\grammar_vocabulary.py check --require-complete`: exit 0, **959/959**, pilot.
- Exported checker `snapshot(candidate, True)` and `snapshot(adoption, True)`, using original-repository immutable Git reads: no errors; adopted receipt reproduced.
- `build_manifest(export)`, `current_report(before, after, tracking, export)` and budget `check(export, immutable_archive_names)`: assertions passed; no checkout outputs generated.
- `git -c core.whitespace=-blank-at-eol diff --check <baseline> <candidate>`: exit 0.
- `git log -1 --format="%H %G? %GK" <adoption>`: exit 0, expected signed commit.
- `git --no-optional-locks status --short`: exit 0, empty.
- Controller's `python -B -X utf8 -m unittest discover -s tools -p test_*.py -q`: **799 tests, exit 0**, corroborated against the private receipt and actual `read_powershell` completion, not merely its initially still-running launch return. This full suite was **not rerun** by this reviewer.

Reviewer-only harness incidents are recorded, not candidate defects: unquoted PowerShell revision syntax (128), initial console encoding (1), two private-export setup failures (1 each), and an initial operational-log assertion (1) that looked for asynchronous suite completion in its launch return. All were corrected and the bounded checks completed. Three oversized inspection returns were previews; required code and receipt fields were reread in bounded ranges rather than credited as complete reads.

## Findings

**Consequential defects: none confirmed.** No minimum correction requested.

The already disclosed serializer recovery and accounting correction are verified resolutions, not new findings. Optional polish: none requested.

## Behaviors considered but not judged

- Japanese correctness, Russian naturalness, cue pedagogy and source concerns: accepted semantic scope explicitly stands; this review checks exact bindings/projections only.
- Reader scheduling, rendered hidden/shown behavior, device/native operation and unseen transfer: no such execution was performed. Editorial ordered-data replay does not establish these behaviors.
- W50 cards, W53+, formal-noun authoring, media, activation, checkpoint authority and releases: outside the seven-path assignment; no approval inferred.
- Universal linguistic protection by regexes: tests/checker are bounded mechanical guards, not semantic completeness. Exact independent pins provide the relevant adoption boundary.
- Full source-dossier/external-link audit, network-byte identity, GitHub signature verification and future arbitrary checker inputs: not tested. Local signature verification, persisted-event identities and the concrete candidate are the supported claims.
- Nested apply stderr: unavailable as a separately persisted stream; intentionally no empty-stderr claim. Full project suite: canonical historical evidence, not an independent rerun.

## Verdict

**Technical CLEAN** for this exact snapshot and bounded assignment. No consequential unresolved technical defect was found. This does not reopen learner acceptance or authorize publication, activation, media, devices or release. The same reviewer remains available for a bounded corrective/final-delta check.
