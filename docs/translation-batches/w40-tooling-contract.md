# W40 card lane: 24 N1 kanji and inbound closure

Tracker: [W40](https://github.com/stop-cran/learning-japanese-ru/issues/221).

The [fixed intake](w40-intake.json) identifies 100 runtime objects. Its **projected**
RU base is completed W38 `189360b894a2237d611d6c6e5854603886f31ee1`, not evidence
that W38 is published. EN stays `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`;
all 52 existing words bind to `6af98cb717755690a9ca793e5454a96ebd7a8f9f` before W40.
The [intake generator](w40-intake.py) remeasures the footprint from immutable Git objects.
No historical checker is changed.

## Authoring surface

One author owns the 100 runtime paths, `w40-author-decisions.json` and
`w40-reconciliation.md` in this directory. The author may add a public
`w40-author-reading-provenance-001.json` giving the actual returned, readable
source ranges and identities. Private read packs, English-source observations,
local paths and authenticated URLs do not belong in the repository. Do not write
tracking, progress, manifest, reviewer verdicts or publication records.

| Class | Count | Operation |
|---|---:|---|
| New kanji | 24 | Read and translate the whole target, including notes, example readings, qualifications and sources; choose a Russian title and compare it with actual RU answer labels. Retain all other metadata exactly except W8-filtered exclusions. |
| Strokes | 24 | Copy the fixed-source blob bytes. Verify Git blob ID **and** raw SHA-256. No decode/re-encode or EOL conversion. |
| Wrapper-only words | 48 | Read the entire target, prior English and RU base; preserve the accepted Russian bytes except for the wrappers at `wrapperSites` (one-based base line, explanatory character). |
| Word presence edits | 4 | Same three complete reads and wrapper rule. Remove only the obsolete «Карточки кандзи … пока нет.» sentence in 崩す, 崩れる, 砕く, 砕ける. No positive “linked above” replacement. |

`word_replay(path, base_bytes, sites)` in [the checker](w40-closure-check.py)
defines the permitted word bytes, not a semantic review. There are 53 distinct
wrapper placements on 52 words: 展覧会 takes both 展 and 覧. Preserve the three
Russian-only surplus links and 32 RU-only exclusion values. Do not change
examples or qualifications in the accepted Russian words. In 展覧会 the
accepted reading starts in column one on the next line. The proof checks it
without reformatting the file; both hashes still describe the actual bytes.

On the new cards, keep 怠惰, 旺盛, 好き嫌い and 嫌がる as plain Japanese examples.
Flatten the 井/輩 compound-sound article navigation while teaching the substantive
sound change. Keep the 診/看 comparison in its source direction without claiming a
published reverse guard on absent 看; 瞳 is not in the runtime exclusions of 瞬.
Keep 砕→崩 and 砕→滅; do not invent 崩→砕. 覧 and 輩 must not claim all of the EN
comparison cards are active RU guards. Preserve genuine source qualifications
and reading-selection rationale, not English repository/batch/availability
language. Flag any evidenced new RU quiz ambiguity; do not silently change a guard.
Review is bounded to the source adjacency and actual Russian answer labels, not
a corpus-wide quiz audit.

New cards create 433 present internal link occurrences; 47 unavailable occurrences
deduplicate to 38 `omittedOptionalLinks` values on 20 owners. Keep spelling,
meaning and explanatory content when omitting navigation. W8 suppresses exactly
29 source `quiz_exclusions` values on 18 cards until their targets land; preserve
the order of the rest, all distractors, tags and quiz readings. On 怠 the only
source exclusion is absent, so the declared list becomes `[]`. There are no
historical guard restorations, no selected-reading omissions and no CRLF targets.

## Bound decisions and learner review

`w40-author-decisions.json` uses `batch: "W40"`, `base` (the projected base),
`source` and `cards` with exactly 76 paths. For **each** card:

- `disposition`: nonempty summary of the actual adaptation;
- `sourceHunks`: ordered `op`, `acceptedRange`, `targetRange` from the intake,
  each extended with a nonempty `reason`; ranges are zero-based, half-open.
  New cards have a whole-file insertion hunk.
- `presenceDisposition` on every new card and all four word presence edits.
  Optional `adaptations` are explanatory, never structural overrides.

After committing, run the validator and the immutable proof:

```powershell
python -X utf8 -B tools\validate.py
python -X utf8 -B docs\translation-batches\w40-closure-check.py --revision <full-head> --decisions-revision <full-decisions-head>
```

W38's technical reviewer occupies the card-lane review slot until W38 is merged.
After W38 publishes and the author is idle, one independent native learner reviewer
reads the whole new lessons and titles, all four content edits, and each placement
on the 48 other words in complete context. Strokes are mechanical checks. Do not
re-audit unaffected previously verified prose. Return findings to the same author;
the same reviewer rechecks changed or unverified material. Preserve the original
findings and qualifications. Bind the independent final acceptance to an immutable
`acceptedRevision`, `reviewerSessionId`, the exact 76 `reviewedPaths`, all 24
`verifiedAssets` (path → raw hash) and `verdict: accepted` or `accepted-qualified`.
Full read claims require returned range evidence, not just filenames or hashes.

[Recheck 003](w40-learner-recheck-003-report.md) withdrew the [002 disposition](w40-learner-recheck-002-acceptance.json)
on `461c6129ad50d4c35315c298819c7b0b11658d98`. That historical record cannot be
used as the final acceptance, even though its path and asset identities match.

The subsequent coordinator amendment permits exactly one added, active Russian
guard: `kanji/煮.md` appends `消` after `沸, 炊`, at zero-based position 2. This
prevents the existing `消` option «тушить; стирать» from competing with a `煮`
prompt. `消` itself is unchanged; there is no reverse or transitive addition.
`熟` remains an absent source exclusion, not an active one. The protected
order on every other owner, both omission ledgers and the 100-path freeze
remain unchanged. The checker’s `GUARD_AMENDMENTS` records the owner, value,
position, reason and exact digest of the 003 result; authorization to author
this delta is not independent learner acceptance of the changed card.

## Publication baseline and accounting

Before adoption, obtain the actual merged `main` and integrate it. Compare all
W38 runtime bytes with the projected head, confirm actual lane freezes, recompute
the optional-link and guard ledger, inbound owners and cross-lane intersections:

```powershell
python -X utf8 -B docs\translation-batches\w40-intake.py --base <full-merged-main>
```

If W39 has landed, keep its seven runtime objects and shared ledger history.
Regenerate against merged `main`; no W40 object overlaps W38 or W39. A changed
learner byte or changed assumption is not automatically accepted. Without W39
the projected optional ledger goes 814/516 → 852/536 and the exclusion ledger
69/34 → 98/52 (values/owners). W40 adds 48 pending entries and reconciles 52
source-changed words: 7402 adopted / 6780 current / 622 changed / 3647 pending /
2 blocked, or 7405 / 6783 / 622 / 3644 / 2 including W39. Measured on published
W39 (`c57f4cba08d9147d98b50a210c740602c3b70fa2`), the optional ledger goes
821/517 → 859/537; the exclusion ledger and all 100 W40 rows are unchanged.

The controller's `w40-reviewed-source.json` cites itself and independent evidence;
it includes `sourceCommit`, actual `publishedBaseline`, `acceptanceRevision`,
`reviewerSessionId`, and all 100 `records` with the four raw/normalized source/RU
hashes and nonempty `W40` adaptation notes. Recheck 004 is preserved at
`b48d48a1aa7d6db62fe2ccd2b277e3766654c1ef`: the receipt must bind that exact
report commit, the original decisions revision, and the independent disposition.
The acceptance, its report, coverage and structured evidence must keep their
original blobs. Checkpoint, device, media, release and activation authority
remain unset/false. Tracking preserves unrelated records,
prior history and order, updating 52 and appending 48. Run closure with
`--base <full-merged-main> --ledger`, validator, full tests, deterministic progress
and manifest generation, and the archive budget **after** final manifest generation.
Reconcile once more if the other lane publishes first. Technical review, final-delta
clearance and exact-head CI precede serialized publication by the coordinator.
The checker's Japanese-run and availability wording tests are bounded structural
alarms, not editorial, device or release acceptance.
