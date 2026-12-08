# W19 independent recheck 002, 2026-12-08

**Snapshot:** learner and records commit `32525ae35cc76ce2c088f27b9aa63640ed10fa96`, compared with the previously reviewed `3a3f43901664e3049443606e000881483525933c`. Base `0816548a1fdd8c7cda256a8afe8b308f16cd02ce`; English target `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

The same read-only native reviewer session that wrote the [initial review](w19-independent-review-001.md) did this recheck in Auto mode; no model or model family is attributed. It read both commits as Git objects in the shared object store before `32525ae3` was pushed. Its scope is the three-line delta that answers optional point O1 of review 001 (`grammar/n5-adjective-foundations.json:493`, `articles/japanese-adjective-foundations.md:101` and the first glossary note of the [scope record](w19-grammar-scope.json)), checked in context against every use of 安い in both W19 exercise sets and both W19 articles, and the regeneration of the one affected vocabulary-proposal entry. It gave all three changed spots CLEAN and made one observation: the glossary note did not state its scope, and the accepted listing-article lines kept from 006 still use «недорого/недорогой» predicatively (listing lines 188, 270, 290, 311–312, 334 and 406), all identical to the earlier accepted Russian blob `71ebde70`.

Its proposal 002 is a new untracked file with 63 entries (48,652 bytes, SHA-256 `c31b4272f50c4da258fabd0a87f51cd18eceee6e0ec9d003070a5c711964e0de`); proposal 001 (56,168 bytes, SHA-256 `7626bcc46672a26ccd4351ac7e9f63b2155884d07b72cc66c7181ee242568678`) was left unchanged. Only the entry for n5-adjective-cheap-polite differs: its `contextSha256` changed from `a03c4eeecaeff5a92a01c5c27bea67cd2b5fd044f0409ea2cbbc06e609202f92` to `7f4d97fb4db4bdbffd83b582bf79a207e0489589332c8a35fae543d782e05224`, its segments are unchanged and its note records the recheck. The reviewer validated it read-only with repository code and did not run `apply`.

## Author disposition

- **Glossary-note scope: accepted and fixed, docs-only.** The first glossary note of the scope record now ends: “Scope: new W19 text in the two foundation articles and their exercise sets; accepted listing-article lines kept byte-for-byte from 006 keep their «недорого/недорогой» predicates.” The author verified that the listed listing lines are verbatim in base blob `71ebde70`. No learner byte changes, so this sentence was not rechecked.
- **Proposal 002: applied** with `tools/grammar_vocabulary.py apply`; `check --require-complete` and `tools/validate_grammar_vocabulary.py` then passed (see the [resolution](w19-review-resolution-001.md)).

The recheck request the author sent was 2,284 UTF-8 bytes (SHA-256 `2dbb70c343b36ffb9055c1d0ba11898c6a323052558c7c1aa778dafaccc52561`); it contains no local path.

The report below is the text the reviewer sent, as received. It sits in a fenced text block, so GitHub shows it as sent instead of rendering it as Markdown; the fence lines are not part of the text. It contains no local path and nothing is replaced. It is 3,152 UTF-8 bytes with LF line ends and no final newline (SHA-256 `838ca8231258fda7048773d6d52bb55d3a69df95071f0a8f546fb8e6b44b2948`).

````text
W19 recheck report

Snapshot:
- Commit 32525ae35cc76ce2c088f27b9aa63640ed10fa96, whose parent is 3a3f43901664e3049443606e000881483525933c. Both were read as Git objects; there was no checkout and no fetch.
- My worktree HEAD is still at 3a3f4390.
- `git diff 3a3f4390 32525ae3` contains exactly three changed lines, one each in three files, matching your description.

Verdicts for the three changed spots, all CLEAN:
1. grammar/n5-adjective-foundations.json:493, n5-adjective-cheap-polite: «Этот хлеб дешёвый.»
   - Re-read the whole exercise. The predicate rendering is natural and matches adj :275 «была дешёвой» and :383 «было не дешёвым».
   - The formation hint «от 安い（やすい）, «недорогой»» is the citation gloss, which agrees with the new note.
   - The answer stays 安いです/やすいです, and the options, rationales, explanation and spans are unchanged. There is no answer disclosure.
2. articles/japanese-adjective-foundations.md:101: «стать тихим или дешёвым» is grammatical (instrumental after «стать») and fits the paragraph.
   - The other uses in the article are consistent: predicates :3 «это дёшево» and :29–32 «дёшево»; modifiers :13 and :16 «недорогой магазин»; table :9 «дешёвый, недорогой» as the lexical gloss.
3. The glossaryNotes[0] note accurately describes every 安い use in both W19 grammar files and both W19 articles. The verb file and the verb article have no 安い.
   - One observation, no fix needed: the note does not state its scope. The accepted 006 listing lines, which you kept byte-for-byte, still use «недорого/недорогой» predicatively (listing :188, :270, :290, :311–312, :334, :406). I confirmed that all of them are identical to the prior accepted RU blob 71ebde70.
   - If you want the note unambiguous, add something like "applies to new W19 text; accepted 006 listing lines kept".

Proposal: w19-review-proposal-002.json, a new untracked file at the worktree root. The 001 proposal was not touched.
- Only one entry changed, n5-adjective-cheap-polite:
  - old contextSha256: a03c4eeecaeff5a92a01c5c27bea67cd2b5fd044f0409ea2cbbc06e609202f92
  - new contextSha256: 7f4d97fb4db4bdbffd83b582bf79a207e0489589332c8a35fae543d782e05224
- I re-read its spans against the new translation: この «этот; перед существительным» and パン «хлеб» still fit «Этот хлеб». The segments are unchanged, and the note was updated to record the recheck.
- No other entry changed, and that exercise is the only one that differs between the two commits.

Validation, read-only against the exercises at 32525ae (apply was not run):
- 63 entries, 139 spans, no duplicates.
- All 63 contextSha256 values match context_hash.
- annotations() output is identical to the current vocabulary for all 63.
- vocabulary_problems() found 0 problems.
- Segments are contiguous over every prompt, and every ____ is grammar-target.

git status shows only the two untracked proposal files.

Waiting for coordination.
````
