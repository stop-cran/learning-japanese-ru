# W1: Russian inventory against the fixed English target

The [owner's decision](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7417096606)
fixes the completion target at EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`: **11,051 runtime objects**.
RU `38351f9e2eee9a40d70dfad32a8246efafc82d2b` still publishes B256's **5,799 objects**.
This is a comparison of the two English revisions against the existing RU ledger, not acceptance against
the new revision. Later English changes, including unreviewed B196, are outside it.

| Report status on the selected target | Objects | What the next owner can conclude |
|---|---:|---|
| `reviewed-current` | 4,788 | Source and local bytes match the existing review under the tool's hash rules; no new review was recorded. |
| `source-changed` | 1,011 | Published RU still matches its recorded RU hash, but the English binding changed. Audit candidates, not 1,011 translation errors. |
| `draft-reviewed-runtime-blocked` | 7 | Non-runtime draft bindings still match. No permission to publish follows. |
| `draft-review-stale` | 1 | The English source for `kanji/境.md` changed. Its separate stroke draft did not become stale. |
| `pending` | 5,244 | No accepted runtime or draft binding. This includes all 2,773 additions and all three reading packages. |

[The full report](w1-d63eadf-report.json) gives paths, hashes and review references. `adoptedEntries = 5799`
counts historical records, not newly accepted objects. `targetChangedDuringBatch = true`,
`checkpointReady = false`, `checkpointAuthority = null`. The [historical report](../translation-progress.json)
still has 5,799 reviewed-current, eight reviewed runtime-blocked and 2,471 pending out of 8,278 on
`6af98cb717755690a9ca793e5454a96ebd7a8f9f`. W1 changes neither report history nor the tracking ledger.

## What changed upstream

There are **2,773 additions, 1,238 modified normalized hashes, no removals and no raw-only changes**.
Of the 1,238 modified paths, 1,011 are published in RU (758 words, 250 kanji, two articles, one counter),
226 are pending, and one is the stale draft. Among the 1,011, the tool's invariant projection changed for
1,003 and stayed equal for eight; among the 226 it changed for 225. It also changed for the stale draft.
An equal projection does not prove semantic equivalence: an English explanation can change without altering a
Japanese example or metadata. Each path keeps its own disposition.

Guidance is separate from runtime: 95 selected documents became 118. The 23 additions and 14 modifications
are all still listed in `unreconciledGuidance`. This is the tool's scoped document selection, not a census of
every upstream document. The [pinned format, line 72](https://github.com/stop-cran/learning-japanese/blob/d63eadfadc0f2615c8266870c5c8a3d61ddf273f/docs/content-format.md#L72)
links [the reading authoring record](https://github.com/stop-cran/learning-japanese/blob/d63eadfadc0f2615c8266870c5c8a3d61ddf273f/docs/reading-n5.md).
The inventory includes that record as guidance and the three declared `reading/*.json` packages as text
objects in the separate `reading` map. It adds no Russian parser, image namespace or publisher.

## Recovery queue (not clearance)

| Cohort | Next bounded action and stopping point |
|---|---|
| B257, first recovery unit after W1 | Start from signed fix 4 and its four rechecks at `a1de18054b228dd8c6438aed1ee24548597a342b`. Verify the exact bodies and pinned source differences before finishing execution-003. The missing record, source acceptance, ledger/progress updates, review and publication are distinct steps. Do not merge the preserved branch as-is. |
| Guidance and published drift | Filter the report's `entries` by `source-changed`, and join `sourceChanges` by path. Begin with `articles/numbers-and-counters.md` and `counters/age.json` for the counter cohort; handle `articles/japanese-listing-and-examples.md` with its dependencies. Group the 758 words and 250 kanji in dependency-closed batches. Compare both exact EN blobs and the published RU text, including foils/links and the relevant guidance. Record keep/change/defer with evidence before rebinding anything. |
| Drafts | Recheck `kanji/境.md` against the new source separately from `strokes/境.json`. Keep the other seven blocked unless their own gates pass. Do not use the historical approvals to fill missing media or package permissions. |
| B258–B270 and scratch refs | Use the [dated handoff](ru-handoff-20261125.md#b257-words-batch-96) to identify and verify candidates after B257. The replay is not a signed seed, and scratch branches are backups, not merge candidates. Rebase the *evidence* for each cohort on the selected source and accepted RU predecessor before authoring. |
| Private reader and structured manuscripts | The handoff's 1,574-exercise reader (four pilots included), partial `ずつ`, quantity, Hoka, restriction, particle-neighbors and companion sets are not runtime inventory credits. Reconcile exact IDs and source changes, then follow each unit's [documented repair and review gates](ru-handoff-20261125.md#work-in-flight), including the missing `訳` dependency where applicable. No private artifact was inspected or published here. |
| Remaining current-source work | Use `pending` entries by family, not the historical word count. In particular, inventory `reading/community-garden-n5.json`, `reading/letter-for-grandmother-n5.json` and `reading/momotaro-n5.json` as three separate pending units; review their pinned guidance and prerequisites before any RU work. Track post-target EN separately. |

No learner-content authoring, content-quality verdict, pilot-ref movement, runtime activation, device or
media action is part of [W1](https://github.com/stop-cran/learning-japanese-ru/issues/143).

## Reproduce the receipts

Use the W1 version of `tools/translation_progress.py`, the RU inputs at `38351f9e` above, and a read-only
English object store containing both full SHAs. Run from the RU root. Set `EN` to the English repository
path and `OUT` to an existing empty directory (PowerShell example). The CLI refuses existing output names;
repeat in a **second** empty directory, not over these receipts.

```powershell
$old = Join-Path $env:OUT 'w1-en-6af98cb-inventory.json'
$new = Join-Path $env:OUT 'w1-en-d63eadf-inventory.json'
$report = Join-Path $env:OUT 'w1-d63eadf-report.json'
python tools/translation_progress.py inventory --upstream $env:EN --revision 6af98cb717755690a9ca793e5454a96ebd7a8f9f --output $old
python tools/translation_progress.py inventory --upstream $env:EN --revision d63eadfadc0f2615c8266870c5c8a3d61ddf273f --output $new
python tools/translation_progress.py report --before $old --after $new --ledger docs/translation-tracking.json --russian-root . --output $report
Get-FileHash -Algorithm SHA256 -Path $old,$new,$report
```

| Generated UTF-8/LF file | Bytes | SHA-256 (two byte-identical runs) |
|---|---:|---|
| [Historical EN inventory](w1-en-6af98cb-inventory.json) | 3,049,128 | `8ed1e5bdfb715a7772bcced3d1dc4b313e92844b00c32b18446d9a7563a4d8e7` |
| [Selected EN inventory](w1-en-d63eadf-inventory.json) | 4,070,627 | `4653579b111ba07221bc13d0e88958ff60e035783f7fbacdbfd2aa60b3ca8466` |
| [Selected-target RU audit](w1-d63eadf-report.json) | 9,142,673 | `9b4d9166283e4fe5a738366bd1e8f02e95e107ab1d328e104db101c89751a40d` |

The source inventories read Git blobs, not either English checkout. The report additionally reads RU working
bytes (including raw stroke/media hashes and non-runtime draft files); use the repository's checkout
attributes and unmodified RU inputs. The RU runtime content version is `5481a3ac3cb1e345`; the tracking
ledger's SHA-256 is `8de53efb697743409b4cf479659c495655fcb4f959e91b32b5a8447e1cb9fc6e`.
