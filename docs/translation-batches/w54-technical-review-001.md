# W54 independent technical review 001

2026-12-13. Reviewer: `94d44104-cbb5-47bb-a75c-fed6f2276cd7`.

## Verdict

**Technical correctness: CLEAN. Scoped technical coverage: CLEAN within the limits below.** No material defect demonstrated. Technically ready for coordinator consideration, **not publication, merge, release, checkpoint, device/media or ordinary-RU activation approval**. One nonblocking documentation clarification follows.

## Immutable snapshot and scope

- Actual-main base: `fad4d1efc5d69afa273d812aef3333a795110a91`.
- Reviewed head: `439af0dbbc4d5ed3c66173ba061453e1a00b5d86`; tree `b22ff8a50872c57e450bac5da59fc5716de0e213`.
- Signed adoption: `b18796144566a45b2fef73ee3e4b6a6c7fd2f63b`; tree `cf900ad0b3eeba474f05a49c01a997c88be25d99`.
- Accepted runtime/decisions: `5015b05ae531c6f006b368cf307ab88ab89253f4`.
- Fixed EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Freeze SHA256: `42971a5de628b11fcdc6e249e3a2792a42e4e7de5a18958868396c8ffe06d82c`.

Reviewed the **net base-to-head delta: 113 files**, comprising 87 runtime edits and 26 tooling/documentation/generated files. The 100-object cohort comprises 42 new lessons, 21 raw strokes and exactly 37 existing owners; 13 owners are byte-preserving rebinds. Confirmed 63 new tracking records, 37 existing updates, +93 current gains and the contract's 60 conservative substantive-object accounting.

Inspected intake/checker/tests, contract/freeze, decisions/reconciliation, receipt/acceptance, original/recheck evidence/coverage, three provenance records, guard-fix/adoption verification and handoff, plus reused W50/W40/W38/W36/W34/W13/W10 and generation/validation/budget helpers. Abbreviated artifact paths are under `docs/translation-batches/`. Large ledgers received structural/scoped comparison, not learner-prose rereview.

## Verified results

1. **Bindings and preservation.** All 100 final objects and decisions equal accepted bytes. Raw/LF domains remain distinct for EN 人/聞/語/聞く; all 79 RU lessons are LF and all 21 strokes equal raw source blobs. The freeze's 86 ordered source hunks and exact decision ranges are enforced. 周囲 is byte-identical; its exception is restricted by path and three hashes. The stale 周り qualification accepts only the specified old pair. Final 周り is bound to `ef6520dd88fa4d84018c7ccf7ba045eee1730d7523f29457d44c862d3f47dd48`, not its earlier base.
2. **Closure and guards.** Confirmed 24 link additions on 23 owners, zero removals; six RU-only link occurrences and 19 scoped RU-only guards retained. Seven exact inbound 訳 wrappers and ordered 釈→訳 restoration match frozen replay. All 20 approved single-value amendments on 15 owners are append-only after 47 inherited values. Targets exist; no self/duplicate or owner/reverse declared-distractor conflict. No title or other lesson byte changed during correction. All off-cohort runtime bytes, including W50/W52 guards and W55/W57/formal-19 reservations, are unchanged.
3. **Titles and accounting.** All 6,445 titles (1,376 kanji/5,069 words) equal the independently reviewed pool; digest `b5d1ffc50cb1fe6990eeb85818ee87a4d9f5752eca1a3fec3a6e8a981410703b`. Exact new-kanji duplicates are rejected even with a guard; word duplicates remain pointers. Accounting reproduced: **7904 adopted / 7503 current / 401 source-changed / 3145 pending / 2 blocked**, denominator 11051. Unrelated records, prior adaptations/evidence and record order are preserved.
4. **Omissions.** Reproduced optional **1159/696**, exclusions **277/153**, readings **27/21** (values/owners). Actual optional removals are 人→休/入 (stale rows, not new restorations), 釈→訳 and 翻訳→訳; 24 new values. One removed exclusion, 釈→訳; nine new omissions. No selected-reading change. W55's extra five optional values/one owner explain the intake-projection difference.
5. **Portable handback.** Receipt/acceptance hashes, word/kanji/stroke raw/LF identities, seven inbound identities and both exact formal-article omission rows match. Source lines 47 in `kanji/訳.md` and 52 in `words/訳.md` name the article. No article changes. Word guards 場合/焼く/都合/説明 remain. Null merge SHA is intentional: actual coordinator binding in issue 7 must precede ownership return; the future formal wave must also reacquire `kanji/訳.md`. No successor is started.
6. **Historical domains.** Local `git verify-commit` succeeded for adoption and `f08759589f95bff3c6087f954e16da32fa6cacf7`. The latter is the **controller's signed capture**, not a commit signed by learner `39d05f12-a0b8-4e72-ad89-53707b9ada2d`. Head adds only adoption evidence and the contract's observed-state section over adoption. The guard-fix proof's earlier tree and three code hashes were checked in their own domain; its runtime matches final acceptance without claiming whole-tree equality. Thirty introduced W54 artifact/test blobs had no targeted local-path-pattern hits.

## Executed checks and adversarial coverage

All following commands exited **0**:

- `python -X utf8 -B tools\validate.py`: **0 errors**, actual working tree.
- `python -X utf8 -B -m unittest discover -s tools -p test_w54_closure.py`: **15 tests passed**.
- `python -X utf8 -B -m unittest discover -s tools`: **895 passed**, no skips reported.
- `python -X utf8 -B docs\translation-batches\w54-closure-check.py --base fad4d1efc5d69afa273d812aef3333a795110a91 --revision 439af0dbbc4d5ed3c66173ba061453e1a00b5d86 --decisions-revision 5015b05ae531c6f006b368cf307ab88ab89253f4 --ledger`: **100 objects, no errors, verifiedLedger true**.
- `python -X utf8 -B tools\check_content_budget.py`: **7913 files / 7922 entries / 29266663 retained / 29284827 inflated / 12551685 local-ZIP bytes / 0 task-media bytes**.

Inline Python checked cohort/ledger/handback identities, provenance and **151 rejected in-memory actual-blob mutations**, with positive controls: every guard's removal/registry/presence; duplicate/reordered guards; all 20 mechanical/rebind owners; inbound losses; 周囲 links/hash domains; stale-pair path/hash/non-link changes; acceptance/receipt/ledger tampering; source ranges; exact-kanji-title rejection. No checkout mutations.

W54 tests are primarily fixtures plus actual evidence/snapshot checks. Real-tree validation, immutable closure and actual-blob mutations provide separate coverage. Russian `Чтения` tests require each row's linked example. Reverse-distractor compatibility was checked on final metadata, not claimed as a dedicated W54 regression guarantee.

`build_manifest` and `current_report` ran in memory, not through writing CLIs. Both serialized outputs are raw-equal; manifest version **d62d35e717ff7e16**. Evidence records the early failed exploratory path/ref probes separately; they were not successful checks.

## Existing public candidate archive

Independently verified the supplied ZIP, without extraction or redownload: **13,502,313 bytes**, SHA256 `2d2d62419f7fd00a5df886b78e304763376f487bcb95697560198194e1043f84`. Controller receipt SHA256: `84f66a035cca39edabdcb421a0b8e1746a2cfd3f9dce1cf9fbb0bf6eaf703a8d`.

All **7,913 exports**, including **7,904 manifest runtime paths**, equal head blobs. All 21 new strokes equal raw d63 source; LICENSE/NOTICE.md/UNICODE-LICENSE.txt are exact. CRCs pass; no duplicate names, unsafe paths or symlinks. Images/scenes are included despite W13's narrower helper. Local-budget and downloaded-ZIP sizes are separate domains.

HTTP 200 and backup-ref state are controller observations; final response URL is unavailable. This is candidate evidence, **not main-merge, app-download or device evidence**.

## Coverage limits and inherited qualifications

Portable provenance is internally consistent with 42 new source lessons, 44 owner hunks/88 source-context sides in each original record, learner package range union 1–2674, and 15 direct rechecks. Original author/learner completion events are distinct. Resumed-turn proof correctly has **no second completion event**: it binds recorded native idle and the preceding `assistant.turn_end`.

**UNVERIFIED here:** original private event payloads/read packs were not reaccessed. Their recorded-content hashes, requested/returned-range statements and controller attestations are not new independent proof of actual return or comprehension. Git identities, ranges and portable record consistency were checked; this limit does not silently enlarge learner coverage.

Carry-forward depth remains **42 complete initial RU/EN lessons; 17 changed-prose deltas/context; seven inbound contexts; 13 mechanical/dependency-only rebinds; 21 raw-identity-only assets**. The 15 rechecks are within those 42, not additional lessons. No fresh Japanese/Russian or full-pool semantic acceptance is offered. The acceptance's nine qualifications remain binding, verbatim in evidence:

1. All 20 actionable findings resolved, not an unqualified CLEAN of every fallback pair.
2. Weak/unapproved pairs remain 併/団/講/諸, 摘/収/集/穫, 摘む/集める, 爽快/新鮮, 廃止/停止; no new guards authorized.
3. 爽快/涼む and 返却/戻る or 帰る remain not established.
4. Initial label screen and source/read limits carry forward through byte/title equality, not a new semantic corpus audit.
5. Guards protect Russian displayed labels, not Japanese synonymy; 竜/蛇 concerns Russian «змей» meaning dragon.
6. 委嘱/頼む retains JP→RU verbal-use and 分岐/相違 RU→JP broad «расхождение» qualifications. Direct exclusions are symmetric, not transitive.
7. Inherited guard order, titles, prose, Japanese facts, links, other metadata, strokes, reservations and omission treatment remain unchanged.
8. Learner acceptance grants no tooling, native/device/media, ordinary activation, publication or full-parity acceptance.
9. Controller owns signed capture and actual-main adoption; later differing runtime/decision/pool bytes require reconciliation.

Native/device, rendered-media, learning-effectiveness and exhaustive fallback review are outside scope. No dependency installation, delegation, other-checkout access, publication or repository edits occurred.

## Optional clarification, not a material blocker

**O1 — low severity; provenance wording; high confidence.** `docs/translation-batches/w54-learner-result-001.json:96` labels 人's delta “New 侍/侮/俗 relations”; actual `kanji/人.md:28,38,41,46–47` adds 囚人, 虞美人草 and their evidence. Consequence: the historical assessment sentence is misleading. Its raw identity, recorded RU range 18–47 and four source-hunk records correctly bind the actual additions; no uncovered hunk or runtime defect is demonstrated. Optional remedy: append a clarification referencing this row; **do not rewrite signed historical evidence or imply a new semantic review**.

Repository/index stayed clean at the same head. Only the two requested reports were created. Review stops here; bindings remain available for a scoped recheck.
