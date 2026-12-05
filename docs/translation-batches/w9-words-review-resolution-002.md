# W9 — resolution of the independent fix recheck

Date: 2026-12-05. Rechecked revision: `27f14ae652dcb2f3cbd910eb4492d6279b4717ff`. Review: [independent fix recheck](w9-words-independent-recheck-001.md). The W9 author adds this record in the acceptance commit. That commit changes only metadata: this record, the recheck, [author validation 002](w9-author-validation-002.json), the reviewed-source record, tracking and progress. This record supplements [resolution 001](w9-words-review-resolution-001.md), the signed [reconciliation](w9-words-reconciliation.md) and the verbatim [initial review](w9-words-independent-review-001.md). None of them is rewritten.

## Finding

**Resolved by this record (erratum)** — LOW, evidence/coverage. In the initial review, `w9-words-independent-review-001.md:27` says "exactly +19 / -23 on 20 cards". That gives the wrong card scope. The reviewer found this error in its own report during the recheck; it is not a transcription error.

Correct scope:

- the 19 added omission entries are on 18 cards;
- the 23 removed entries are on 20 other cards;
- 38 cards in total, with no card in both groups.

The totals +19 / −23 are correct. So is the reconciliation's account of the removals: 22 cohort restorations and the stale `さあ` → `あの` entry, all on the same 20 cards.

The author checked this independently on 2026-12-05 at `27f14ae6`. A dry run of the acceptance step wrote the candidate ledger. Its per-card `omittedOptionalLinks` sets were then compared with the base ledger: 19 added entries on 18 cards, 23 removed entries on 20 cards, an empty intersection and a union of 38 cards. The dry-run outputs were then discarded.

The initial review stays as delivered. A search of the W9 records under `docs/translation-batches/` for the card counts found the wrong scope only at that line. The PR description does not state it.

## Optional notes

1. **Resolved** — `words/おかげさまで.md:18`. The recheck confirms the new wording.
2. **Not adopted** — the `おやつ` title stays. The recheck agrees that it is acceptable and needs no new pair decision.
3. **Resolved** — `words/かじる.md:33`. The recheck confirms the new wording.
4. **Resolved** — `words/凍える.md:17` and `words/含める.md:18`. Only the bold is removed.
5. **Not adopted** — 円 against 円周 remains a hypothesis, not a confirmed defect.
6. **Resolved in the acceptance commit** — the acceptance step rewrites `ruRawSha256` for all 121 W9 records from the accepted raw bytes. This includes the nine stale base values that the recheck verified again.

## Scope of the recheck

The recheck independently ran only the `unwrap-only-added` mutation: it survives on the parent's tests and fails on the current tests. The other 16 mutation results are author-reported in [author validation 002](w9-author-validation-002.json). The recheck reproduced the historical export hashes recorded in [author validation 001](w9-author-validation-001.json).

## English observations

None.
