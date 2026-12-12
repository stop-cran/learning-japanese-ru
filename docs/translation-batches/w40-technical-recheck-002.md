# W40 independent technical recheck 002

**Disposition: TECHNICALLY CLEAR within the assigned W40 scope at `3a5d8e345ef93a8240e2b595ff3eb4af6a6d4417`. T1 resolved; T2 resolved.** No actionable or optional finding remains in this bounded recheck. This is not publication, device, media, activation or release approval.

Fix: `ff2a79323155acc0646186ea5cd999d0424d0737`. Published W38 base: `f0b0ac6c2ce383a15ce4b10a4890f20074c094c6`. Accepted candidate: `f52d6b1669cf482861b5f385698842cef6bc54ac`. Decisions: `c00f127e1ceccb5583479b9aacddcdfdcb0ce4ff`. Same reviewer session: `b85f7428-e304-4c51-b3b0-e866718c4e7f`.

## Dispositions and direct evidence

**T1 — resolved, high confidence.** The revised `w40-closure-check.py` pins independent review commit `b48d48a1aa7d6db62fe2ccd2b277e3766654c1ef`, compares the complete final acceptance, validates decision/disposition/facet/finding bindings and requires unchanged, cited 004 acceptance/report/coverage/evidence blobs. The four originally demonstrated mutations now each produce nonempty errors and `verifiedLedger: false`: wrong acceptance decisions revision, erased qualifications/upgraded acceptance, withdrawn-002 report substitution and wrong receipt report commit. Separate altered report, coverage and structured-evidence bytes, and a missing report citation, are also rejected.

**T2 — resolved, high confidence.** The receipt must contain exactly the three non-authorizing fields with strict `false`/`null` values. The original release/activation-approval elevation is rejected. Separate checkpoint-ready, checkpoint-authority and integer-for-boolean substitutions are rejected too. Genuine authorization remains `checkpointReady: false`, `checkpointAuthority: null`, `deviceMediaReleaseOrOrdinaryActivationApproval: false`.

The genuine exact-head ledger control completes with exit 0, **100 objects**, `errors: []`, `verifiedLedger: true`. All **11 focused tests pass** (`Ran 11 tests in 1.495s`, `OK`). The full immutable-input audit accepts its unchanged control and rejects **all 29 altered candidates**: the original 22 mutations plus seven related boundary cases. These are real-object, in-memory function checks, not fabricated commits or claimed negative CLI process exits. The recheck harness completes with exit 0 and 23 corroboration checks passed.

## Identity and evidence preservation

All 100 runtime blobs remain identical to both the original technical snapshot and the independently accepted candidate. Original decisions, learner acceptance and receipt, tracking, progress and manifest bytes are unchanged. The original technical report/evidence are preserved byte-for-byte at `31a49eb79110ab2b5f2d81d77c2577802c33adc9` and the reviewed head.

Fresh closure matches both committed closure records except their explicitly different checked revision. The 002 publication-delta record matches 001 except its candidate revision. The head after the fix adds only four 002 evidence JSON files; chronology preserves the original 30 events and appends five technical-review observations. Local Git signature verification reports `G` for all three new commits.

Accounting therefore remains **7402 adopted / 6780 reviewed-current / 622 source-changed / 3647 pending / 2 draft-reviewed-runtime-blocked**. The exact runtime, ledger and generated-output checks from review 001 carry by byte identity. The controller's recorded validator, 611-test full suite, manifest/progress reproduction and post-manifest budget are consistent with the inspected inputs; the full suite was not independently rerun in this bounded recheck. The independent rerun here is the 11-test W40 suite plus the exact-head ledger audit and mutation checks.

## Limits

No repository file was written or checked out. The exact new checker/test Git blobs were executed with their normal file context and unchanged imports/fixtures from the clean original worktree; the checker received the full new revision and published base. Fresh report/evidence reside separately; 001 was not rewritten.

No linguistic re-audit occurred. Learner 002 remains withdrawn, 003 remains rejected for its snapshot, and 004 remains qualified for supporting clients; no old-client or device claim is added. Historical return/chronology limits from 001 remain. There is no new media, activation or release authority.

This clearance applies to the exact head above. A later report-only commit requires only bounded exact-head delta confirmation in this same session, not renewed review of unchanged learner content.
