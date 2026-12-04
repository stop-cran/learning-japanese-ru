# B257 (words batch 96) — W2 recovery and reconciliation to d63eadf

Date: 2026-12-04. Wave W2 of program [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7), ticket [#145](https://github.com/stop-cran/learning-japanese-ru/issues/145).
It does not alter the preserved originals; three public copies carry the documented W2 local-path redaction (see Deviations). It adds a new, dated W2 execution on top of the preserved B257 records.

## What was recovered

- Preserved branch `romanko-microsoft-russian-batch-257` at `a1de18054b228dd8c6438aed1ee24548597a342b`, whose sole parent is signed learner fix 4 `fc7d195e010a02dc0bc163fb7da877bfdbade803` (tree `4691d166cddf3d033b850c2f7264203a7e4b65c4`, signature status `G`, key `9D94B9D311BD26A7`). `a1de1805` only adds the four recheck records.
- The four recheck records match the handoff byte counts and SHA-256: recheck-001 23566 B `c76f8027…`, recheck-002 10453 B `90c6e810…`, recheck-003 45011 B `fdebd700…`, recheck-004 38266 B `6022f024…`.
- 49 paths were taken from `a1de1805` through Git objects: 30 new word cards, the 汗 correction, five navigation-only edits and 13 B257 records. None of them changed on `main` since merge-base `f6b5413d`. The B256 publication-verification file on that branch belongs to B256 and was not taken. The branch itself was not moved, rebased or merged.
- `manifest.json` was regenerated: content version `5481a3ac3cb1e345` → `edfb911307b5669f` at recovery (identical to the manifest at fix 4), then `128552be0a916cc1` after the review fixes; runtime files 5799 → 5829.

## Deviations from the preserved record

- **Execution 003 is unavailable.** All four rechecks link to `257-words-batch-96-review-execution-003.json`. That file exists neither on the preserved branch nor at the session-artifact paths named in the [handoff](ru-handoff-20261125.md). It was not reconstructed. Its execution facts are unverified; the W2 independent review recorded with this batch supersedes it as the acceptance evidence.
- **Local paths redacted.** `257-words-batch-96-review-consistency-001.md`, `-recheck-003.md` and `-recheck-004.md` quoted a reviewer workstation prefix. The public copies replace only that prefix with `<local-repos>\` and carry a first-line notice with the original Git blob and SHA-256. Quoted report-body hashes identify the original bodies, preserved on the branch.
- **Bytecode in branch history.** The W2 recovery commit `ec8403d7` accidentally added two `tools/__pycache__/*.pyc` files whose embedded source paths name a local worktree; `00c198ef` removed them, and no runtime tree contains them. A merge commit keeps them in history, as with the batch-172 precedent (`b266fb9e`); rewriting would invalidate the review snapshots `ec8403d7`/`a41c5e30` cited below.

## Reconciliation to the fixed English target

The B257 records reviewed the cohort against frozen EN `6af98cb717755690a9ca793e5454a96ebd7a8f9f`. The program target is `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. EN was read only from immutable Git objects. Six of the 36 cohort paths differ between the two EN revisions. The reconciliation itself changed no Russian learner byte; the W2 independent review then changed four lines (日の出, 写る, 映す, 下旬; see [review 001](257-words-batch-96-w2-independent-review-001.md)). RU hashes below are SHA-256 prefixes of the final bytes.

| Path | Kind | EN 6af98cb→d63eadf | Decision | RU SHA-256 |
|---|---|---|---|---|
| `kanji/方.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `5e24dbb05c49e7ea` |
| `kanji/明.md` | navigation-only | changed | defer d63eadf delta (明瞭 pair + JMdict metadata line; `words/明瞭.md` absent in RU); record keeps 6af98cb binding, stays source-changed vs d63eadf | `4c32f6fc31a5587c` |
| `words/カーブ.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `6d47cda518d5b7fd` |
| `words/下旬.md` | new | changed | keep: d63eadf only links 旬; `kanji/旬.md` absent in RU, left plain | `9b9edeea5970260a` |
| `words/光線.md` | new | identical | keep: EN unchanged; bind to d63eadf | `87d49de14386b8d5` |
| `words/写す.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `ea32470542ff53d2` |
| `words/写る.md` | new | identical | keep: EN unchanged; bind to d63eadf | `c2dfaf6e1d14739d` |
| `words/工夫.md` | new | identical | keep: EN unchanged; bind to d63eadf | `90457d2afa0cc899` |
| `words/捩る.md` | new | identical | keep: EN unchanged; bind to d63eadf | `34a453d180cbb76c` |
| `words/捻る.md` | new | identical | keep: EN unchanged; bind to d63eadf | `51538ce23b686071` |
| `words/日の出.md` | new | identical | keep: EN unchanged; bind to d63eadf | `e6a0ca4aa8ed8b0c` |
| `words/日差し.md` | new | identical | keep: EN unchanged; bind to d63eadf | `b85b0b48a8a1b829` |
| `words/日帰り.md` | new | identical | keep: EN unchanged; bind to d63eadf | `592207337ef028ba` |
| `words/日当たり.md` | new | identical | keep: EN unchanged; bind to d63eadf | `fb099ece069e261d` |
| `words/日時.md` | new | identical | keep: EN unchanged; bind to d63eadf | `37ae37b2bcde5bab` |
| `words/日用品.md` | new | identical | keep: EN unchanged; bind to d63eadf | `89a09f6a28cb8072` |
| `words/日程.md` | new | identical | keep: EN unchanged; bind to d63eadf | `5b2ab929c6d5f3d4` |
| `words/日課.md` | new | identical | keep: EN unchanged; bind to d63eadf | `9907f3a89ed9db60` |
| `words/日陰.md` | new | changed | keep: d63eadf only links 陰; `kanji/陰.md` absent in RU, left plain | `425e328e88810b1b` |
| `words/早口.md` | new | identical | keep: EN unchanged; bind to d63eadf | `9a836bbce113e4f2` |
| `words/明け方.md` | new | identical | keep: EN unchanged; bind to d63eadf | `1001011f642c8621` |
| `words/映す.md` | new | identical | keep: EN unchanged; bind to d63eadf | `24ee651ec69d0472` |
| `words/映る.md` | new | identical | keep: EN unchanged; bind to d63eadf | `3ce01bad99b21ba3` |
| `words/昼寝.md` | new | identical | keep: EN unchanged; bind to d63eadf | `efec8c334fff22f2` |
| `words/普及.md` | new | changed | keep: d63eadf only links 及; `kanji/及.md` absent in RU, left plain | `d3ac51c0eb48e7b0` |
| `words/曖昧.md` | new | identical | keep: EN unchanged; bind to d63eadf | `ee483cfd044d37b3` |
| `words/曲げる.md` | new | identical | keep: EN unchanged; bind to d63eadf | `f31ce60b3bffc4d6` |
| `words/曲線.md` | new | identical | keep: EN unchanged; bind to d63eadf | `5d2053c0c9766ac8` |
| `words/更ける.md` | new | identical | keep: EN unchanged; bind to d63eadf | `63310c0312bc3076` |
| `words/書籍.md` | new | identical | keep: EN unchanged; bind to d63eadf | `0d16e5aa90b7f713` |
| `words/書道.md` | new | changed | keep: d63eadf adds only a pointer paragraph to `articles/ways-arts-and-teachings.md`, absent in RU; pointer omitted until that article is translated | `0b38c17a3a08e7f5` |
| `words/月末.md` | new | identical | keep: EN unchanged; bind to d63eadf | `387704d1f1d5be98` |
| `words/月給.md` | new | identical | keep: EN unchanged; bind to d63eadf | `d0b61b164a06a256` |
| `words/有料.md` | new | identical | keep: EN unchanged; bind to d63eadf | `78f590546e1ce30b` |
| `words/汗.md` | correction | changed | keep: the B257 sweat correction already renders the d63eadf distinctive-meaning text; rebind to d63eadf | `b4a1e585c9b67e13` |
| `words/直線.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `bbc7976eb8ff5067` |

Binding: the 30 new cards and 汗 bind to `d63eadf` source hashes. The four navigation-only files whose EN is identical, and 明, keep their earlier `6af98cb` binding with updated Russian hashes and appended B257 evidence. Existing evidence links (for example 汗's six B203 links) are retained.

Deferred (not counted as adopted): the 明瞭 word pair and metadata line in 明, which wait for a Russian `words/明瞭.md`, and the 書道 pointer to «Ways, arts, and teachings», which waits for that article. These deferrals follow the existing convention of leaving absent targets plain.

## Progress frame

`docs/translation-progress.json` is regenerated from the committed W1 receipts `w1-en-6af98cb-inventory.json` (before) and `w1-en-d63eadf-inventory.json` (after). The 6af98cb-frame report remains in Git history; the ledger's `targetCommit` keeps its historical value.

## Authority

This record grants no runtime, device, media, voice, release or ordinary-activation approval. Acceptance of the learner content rests on the W2 [independent review 001](257-words-batch-96-w2-independent-review-001.md) of `ec8403d7` and its [recheck 001](257-words-batch-96-w2-independent-recheck-001.md) of `a41c5e30` (all three facets CLEAN), as summarised in [the reviewed-source record](257-words-batch-96-reviewed-source.json).