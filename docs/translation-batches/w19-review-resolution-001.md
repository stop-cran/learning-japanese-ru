# W19 review 001 findings: author dispositions

2026-12-08 · The reviewed snapshot is `3a3f43901664e3049443606e000881483525933c`; its learner bytes are those of
`b6144b3c19d8cba7d2e151785da55ae975457462`. The revised learner candidate is
`32525ae35cc76ce2c088f27b9aa63640ed10fa96`. It changes one line in each of three files: one translation in
`grammar/n5-adjective-foundations.json`, one sentence in `articles/japanese-adjective-foundations.md` and the first
glossary note of the [scope record](w19-grammar-scope.json). No other learner file, the
[listing edit register](w19-listing-reconciliation-edits.json) or the ledger changes. [Candidate output
001](w19-closure-candidate-001.json) and [author validation 001](w19-author-validation-001.json) describe the bytes of
`3a3f4390` and are left unchanged; where they conflict with this record, this record, the [final closure
output](w19-closure-final.json) and [author validation 002](w19-author-validation-002.json) apply. The reviewer's report
is summarised in the [review record](w19-independent-review-001.md). Line numbers are at the snapshot and are unchanged
at `32525ae3`.

Review 001 found nothing requiring a fix; every row below answers an optional point or an observation.

| Finding | Status | Change in the revised candidate | Evidence |
|---|---|---|---|
| O1: 安い rendered «недорогой» as a predicate | resolved | `grammar/n5-adjective-foundations.json` l493 (n5-adjective-cheap-polite): `Этот хлеб недорогой.` → `Этот хлеб дешёвый.`; `articles/japanese-adjective-foundations.md` l101: `тихим или недорогим` → `тихим или дешёвым`. The first glossary note now records «недорогой» for the modifier and the citation gloss and «дешёвый/дёшево» for the predicate. The formation hint keeps the citation gloss `от 安い（やすい）, «недорогой»`. | The scope glossary and the other predicate uses (l275 `была дешёвой`, l383 `было не дешёвым`). The answer, options, rationales, explanation and spans are unchanged; the exercise's `contextSha256` changes, so its vocabulary review was redone ([recheck 002](w19-independent-recheck-002.md), CLEAN). |
| O2: «пешком» in the verb article l104 but not in listing l504 | declined | None. | The reviewer judged both renderings correct (歩いて states or implies walking). Listing l504 is an accepted 006 line outside the three reconciliation edits, and the coordinator limited changes to existing files. |
| O3: あの gloss «тот (вдали)» narrow for remembered referents | declined | None. | It matches the English gloss “that over there”, the reviewer judged it harmless at N5, and changing it would change four reviewed vocabulary contexts (adjective exercises 7, 12, 17 and 19). Leaving `words/あの.md` unlinked, as the reviewer confirmed, is kept. |
| O4: tense visible in the translations of verb meaning exercises 37–40 | observation | None. | English does the same, and the visible time word (毎晩, 明日, 来週) already decides the interpretation; the reviewer called it an observation, not a leak. |
| O5: style of adjective l927 and l1035 | declined | None. | The reviewer judged both accurate for よくない and よくなかった and asked for no change. |
| Recheck 002: the 安い glossary note did not state its scope | resolved | The note now ends: `Scope: new W19 text in the two foundation articles and their exercise sets; accepted listing-article lines kept byte-for-byte from 006 keep their «недорого/недорогой» predicates.` | Listing lines 188, 270, 290, 311–312, 334 and 406 are verbatim in base blob `71ebde70`, as the reviewer found. Docs-only; no learner byte changes, so it was not rechecked. |

## Vocabulary review

The reviewer's proposal 002 (63 entries, one changed from proposal 001) was applied with
`tools/grammar_vocabulary.py apply`. `docs/grammar-vocabulary-review.json` now has 67 records: the 4 accepted earlier
for n5-foundation-connections, unchanged, and 63 new W19 records naming the reviewer session. After applying it:

- `tools/grammar_vocabulary.py check --require-complete`: `Vocabulary coverage: 67/67 reviewed prompts; stage=pilot`, exit 0.
- `tools/validate_grammar_vocabulary.py` and `tools/validate_grammar.py`: exit 0.

`tools/build_manifest.py` moves the content version from `b68a301d0afe9f52`, committed with `32525ae3` before the
manifest was rebuilt, to `e5fec873dfecc6ed`; the two O1 content files are the only manifest entries that change.
Full commands, results and hashes are in [author validation 002](w19-author-validation-002.json).
