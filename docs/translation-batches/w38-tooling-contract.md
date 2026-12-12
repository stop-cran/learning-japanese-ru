# W38 bounded reconciliation contract

Tracker: [#219](https://github.com/stop-cran/learning-japanese-ru/issues/219).
W38 alternates with the preceding grammar wave. This contract implements the
coordinator-approved cohort; it does not authorize another wave or activation.

## Immutable inputs and scope

- EN target: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Earlier accepted EN: `6af98cb717755690a9ca793e5454a96ebd7a8f9f`.
- RU baseline: `badac2b66e87a56af0e934e75b61eedb5a7c759c`.
- Exact 53-card identities and A10/B7/C6/D7/E23 tiers are in `w38-intake.json`.
- Reconcile 52 adopted cards: 47 content deltas and five link-only deltas.
  Translate the new `kanji/騒.md` and copy `strokes/騒.json` raw-identically.
- No articles, 崩/砕 hub expansion, reverse quiz-guard work, devices, media
  generation, paid services, ordinary RU activation or release.

The intake reads immutable Git objects and records full blob IDs, raw and
LF-normalized hashes. Twenty EN target cards have CRLF. Normalize both source
sides for comparisons, but preserve raw identities and keep RU output LF.
The generated receipt is pinned by its raw SHA-256 in the W38 checker.
W34/W36 helpers remain unchanged.

## Approved adaptations

1. **D1:** For 24 absent article-link occurrences in A-C, retain all substantive
   content, comparison terms and incoming Japanese runs as plain text. Remove
   only unavailable navigation clauses. Do not translate a bare "see" pointer
   into a claim that the Russian article exists. Preserve the 21 already
   accepted two-line `См. японскую ономатопею…` pointers byte-identically.
   Their 44 omissions are regularized in tracking without rewriting the prose.
2. **D2:** Absent E comparison partners become plain Japanese text with
   `omittedOptionalLinks`; no claim about availability.
3. **D3:** Translate the entire new 騒 card, including qualifications and sources.
   Choose its Russian title under existing kanji conventions. Preserve every
   other source metadata field, including guard order. Restore six inbound 騒
   links. Remove `Карточки для 騒 пока нет.` from `words/物騒.md`, retaining
   `Эта ассоциация — не утверждение об историческом происхождении слова.`
4. **D4:** In ひんやり, describe ひやひや's relevant sense without the source's
   "its card focuses" presence claim; use plain ひやひや with its omission.
5. **D5/D6:** Defer all vocabulary articles and 崩/砕 hubs. The general W8
   `omittedQuizExclusions` rule remains in force for later pending-kanji waves;
   W34/W36's zero-omitted-guard condition was a cohort preference, not the
   absence of a program rule.
6. **D7:** Replace cohort omission lists from the target/presence calculation,
   thereby dropping 元気's stale `体力.md` and `../kanji/元.md` and 流's malformed
   `流れる.md`. Do not repair out-of-cohort records.

Protect all 71 incoming Japanese runs, existing metadata/titles, 74 RU-only
exclusion values on 27 cards, and 12 Russian-only excess-link occurrences.
There are 104 absent-link occurrences but only 103 distinct per-card omission
values. Whole-ledger omissions change from 714 values/471 records to 814/516.

## Author interface

The author owns only the 54 runtime paths, `w38-author-decisions.json` and
`w38-reconciliation.md`. The controller owns tooling, tracking, progress,
manifest and publication records. No historical checker or receipt is edited.

Read each full RU baseline card, its accepted EN and target EN, then reconcile
only the new/changed source material. Preserve unaffected accepted Russian
prose. Inherited provenance is not a new dictionary capture. Any unresolved
source claim remains qualified; private English concerns are not public records.

`w38-author-decisions.json` has `batch: "W38"`, `base`, `source`, and `cards`
containing exactly the 53 card paths. Each entry has:

- `disposition`: a nonempty summary of its source-delta treatment;
- `sourceHunks`: the intake's exact ordered `op`, `acceptedRange`, `targetRange`
  objects, each extended with a nonempty `reason`. Ranges are zero-based and
  half-open; do not silently skip a hunk, including wrapper-only changes;
- `presenceDisposition`: required for any intake `presenceHunks`, explaining
  the presence-neutral treatment;
- optional `adaptations`: explanatory notes, not structural overrides.

No metadata, link-count or Japanese-run override is authorized in W38.
Commit author bytes and decisions, then run:

```powershell
python -X utf8 -B tools\validate.py
python -X utf8 -B docs\translation-batches\w38-closure-check.py --revision <full-author-commit> --decisions-revision <full-author-commit> --output <private-proof-file>
```

Report the commit, commands, exit codes and limitations; become idle before
the learner reviewer starts. The author does not push or publish.

## Serialized review and adoption

One independent native learner reviewer assesses the delta disposition of all
53 cards, including the five wrapper-only edits, every D1/D2/D4 adaptation, and
the whole new 騒 card and title. Unchanged previously verified prose is not a
new semantic audit. The stroke is mechanically checked, not a handwriting or
device assessment. Findings return to the same author; that reviewer rechecks
the changed/unverified bytes at the exact corrected head.

The learner acceptance file records `acceptedRevision`, `reviewerSessionId`,
exact `reviewedPaths` (53 cards), `verifiedAssets` mapping `strokes/騒.json` to
its raw SHA-256, and `verdict` (`accepted` or `accepted-qualified`). Preserve
review findings, facet scope and qualifications separately; these names never
imply absolute correctness or device acceptance.

The controller's reviewed-source receipt records `sourceCommit`,
`publishedBaseline`, `acceptanceRevision`, `reviewerSessionId`, `reviewEvidence`
(including itself), and all 54 `records`. Each record carries the closure's four
source/RU raw/normalized hashes and at least one `W38` adaptation note.
All runtime and author-decision bytes must match the learner-accepted commit.

Tracking preserves previous record order, adaptations and review evidence,
updates only the cohort records and appends the two new records. Generate
progress and manifest from the actual adopted bytes. Expected accounting:
7354 adopted / 6680 reviewed-current / 674 source-changed / 3695 pending /
2 blocked drafts.

Run the complete unit suite, validator, deterministic generators, budget after
the manifest, and closure with `--ledger`. After the learner reviewer is idle,
one independent native technical reviewer checks the completed head. Obtain
final-delta clearance for the exact publication head and exact-head CI before
the coordinator's merge decision.

## Control boundary

The checker enforces source-hunk enumeration, links, metadata, Japanese runs,
examples, raw strokes, LF, ledger history, scope and review-byte bindings.
Its added-prose card/article scan is a bounded regression alarm, not semantic
proof; reviewer reading is still required. The full Git diff allowlist covers
media and other paths omitted by the legacy runtime-tree reader.

Public records contain repository-relative paths only. Public bodies use LF.
No Agent assessment block, English-source issue, archival action or W39 work
belongs to this cohort.
