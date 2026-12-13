# W48 technical review 001

**Snapshot:** review head `3398ed2b50fa47944e18333c7ef35fb6d6f783fd`; published-main base `e7f354f4b0458f535427ba46d25d01d0c92ed4f7`; fixed EN source `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; accepted runtime and decisions `381aa829c9339c4d310d22842ca890fda1bc2acc`.

**Scope:** W48 intake and closure tooling, mutation tests, tooling contract, W48 author/learner/provenance/adoption records, and W48-only runtime and generated tracking/progress/manifest deltas. Closure checked 100 runtime paths: 34 new kanji lessons, 34 raw stroke assets, and 32 existing word owners with 34 exact wrappers. No learner corpus was rereviewed.

**Verdicts:** Runtime/closure **CLEAN**; accounting and generated artifacts **CLEAN**; learner-acceptance byte and same-reviewer bindings **CLEAN**; path scope and introduced-blob hygiene **CLEAN**. Same-author correction continuity is **UNVERIFIED** from the committed provenance.

## Finding

- **T1 — Low, process traceability; confidence high; unresolved.** `w48-controller-read-provenance-001.json` binds the original author read to session `728a199a-468c-422b-838a-a7dbef022c3c` and candidate `279f3f7837bd1376ee96b3b878a8dd16ed9cc296`. `w48-controller-delta-read-provenance-002.json` binds the corrected lines and notes to revision `381aa829c9339c4d310d22842ca890fda1bc2acc`, but its correction record has no author-session identity or equivalent link to the original author. Thus the exact correction bytes are corroborated, but the required same-author continuity cannot be independently established. This is not evidence that a different author made the correction. Before calling that process requirement verified, bind the correction to the original author session or provide equivalent immutable provenance.

## Independent checks

- W48 mutation suite: 18 tests passed; the tests reject unregistered guard edits, stale/false `躍` example parsing, wrapper drift, raw-byte changes, unbound acceptance, and unlisted W48 artifacts.
- W48 closure against the actual `e7f354f4` base: exit 0; 100 objects, no errors; exact W46/W47/W49/formal-noun disjointness; omissions 53/24 optional links, 46/24 exclusions, and 0 selected readings.
- RU validator: exit 0, zero errors. Full suite: 775 tests passed.
- Generated progress matched the checked-in bytes (SHA-256 `99878ad30652d5344e33e33607d4d81e352c3fd32f27e6c8afaff57c1fd413df`). Read-only manifest regeneration matched exactly, content version `2623d474da6e8142`, 7,687 files. Final-manifest budget: 7,696 files / 7,705 entries; 27,821,942 retained and 27,840,106 inflated bytes; exit 0.
- Direct ledger comparison verified 68 appended and 32 updated W48 records; all 7,587 unrelated records remain byte-value and order identical. Final statuses: 7,687 adopted, 7,201 reviewed-current, 486 source-changed, 3,362 pending, 2 runtime-blocked; inventory 11,051.
- The pinned source has CRLF only in `strokes/莉.json`; all 34 stroke blobs match source, accepted runtime, and review head. The narrow `words/隣.md` raw/LF versus historical-CRLF qualification matches its exact hashes.
- Independent learner report commit `c6f261f9200cd0455d4eeb00bd7eeda38bed566a` pins the accepted recheck. Initial review remains explicitly non-acceptance; the same reviewer identity is carried through recheck and adoption. All 14 listed review-evidence paths exist; the recheck report, coverage, and result are byte-identical to the pinned commit and match their declared hashes. No checkpoint, device, media, activation, or release authority is granted.
- Scanned 147 unique blobs reachable after the published base through this review head: zero local absolute-path flags. This extends the adoption receipt's 146-blob scan at `47eab7f586eec2add75abad84b2687a2dd189ae0`; the only later commit adds that adoption-verification JSON. `git diff --check` against the published base exited 0.

## Limits

This is a technical review, not a new linguistic review. Learner findings and acceptance are carried only within their recorded scope; 64 unchanged text objects and 34 assets were carried by identity. No reader/UI, native-speaker, device, visual-stroke, media, activation, or release checks were performed. The complete machine-readable evidence and command results are in `w48-technical-evidence-001.json`.
