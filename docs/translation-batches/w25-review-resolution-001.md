# W25 review 001 findings: author dispositions

2026-12-09 · The reviewed snapshot is `ffc0e30cb9092f92fd3fb2040ad9157bb1340683`; its learner bytes are those of `bf8374ba`. The revised candidate is the commit that adds this record. It changes:

- `grammar/listing-and-examples.json`: the explanations of six exercises (listing-keys-example, listing-maps-materials, listing-dictionary-shelf, listing-te-good-view, listing-suggest-coffee, listing-suggest-walk) and one `vocabulary` gloss (すいた in listing-meaning-hunger-reason); no set-level string, cue, option or rationale;
- the [scope record](w25-grammar-scope.json): `inboundRestorationsNote`, the «оценки» note, the glossary note, the two お腹がすく quotations and `plannedAdaptations` (listing-and-examples [21]–[24]);
- `manifest.json`.

No card, ledger or tracking record changes, and neither `grammar/n5-foundation-connections.json` nor the article changes. The [W25 checker](w25-closure-check.py), its tests and [mutation record 001](w25-mutation-sites-001.json) are unchanged. [Author validation 001](w25-author-validation-001.json) and [candidate output 001](w25-closure-candidate-001.json) describe earlier bytes and are left unchanged. Where they conflict with this record, this record, the final closure output and author validation 002 apply. The reviewer's report is reproduced in the [review record](w25-independent-review-001.md). No Japanese prompt, key, accepted form, ID, label, span offset, reading, headword or `word` changes.

The changes alter the vocabulary context of seven exercises (listing-keys-example, listing-maps-materials, listing-dictionary-shelf, listing-te-good-view, listing-suggest-coffee, listing-suggest-walk, listing-meaning-hunger-reason), so proposal 001 no longer matches. A successor proposal for all 36 exercises at the revised candidate is needed.

| Finding | Status | Change in the revised candidate | Evidence |
|---|---|---|---|
| F1: `inboundRestorationsNote` says the article names the set in its own front matter | resolved | The note now says that no other present Russian file links to the set, and that the set's `article` field names the accepted article, not the reverse. At the snapshot only the set and `grammar/n5-foundation-connections.json` name the set or its group ids; three articles link to the article file, not to the set. | scope `inboundRestorationsNote` |
| F2: «оценка» is placed in a rationale | resolved | ««оценки» in one explanation is ordinary prose, not the W23 term.» | scope glossary note |
| O1: «いい здесь образуется от основы よい» | adopted | listing-te-good-view's explanation begins «Здесь て-форма いい строится от よい: よくて (также пишется 良くて), а не いくて.» «て-форма» is the article's term; the glossary note now lists it. | `plannedAdaptations` [22] |
| O2: «одно か» can read as «один か» | adopted | The five explanations say «само по себе か». | `plannedAdaptations` [21] |
| O3: «без вежливого или расширенного окончания со связкой» is opaque | not adopted; cue kept, UNVERIFIED | listing-shi-quiet-cafe, listing-shi-day-off and listing-shi-negative-plan keep the cue. Naming an excluded ending by example (for instance ですし) would model the accepted だし before the answer, and which fuller copular endings the target means is UNVERIFIED, as the reviewer also noted. | `plannedAdaptations` [24] |
| O4: the すいた gloss quotes お腹がすいた with が against the prompt's お腹もすいたし | adopted with a change | «пустеть; здесь — прошедшее время; お腹がすく: проголодаться». The set phrase is in its dictionary form, as the reviewer suggested. «здесь — прошедшее время» is kept because every other past form in the set carries it. The gloss explains vocabulary, not the し relation the item tests. The scope record's two お腹がすいた quotations now say お腹がすく. | `plannedAdaptations` [23] |
| Limits: inherited fixed-order and label limits | already recorded | No change. The scope record names each one; the reviewer did not count them as findings. | `plannedAdaptations` [12]–[16] |

The statuses above are the author's. The reviewer's statuses for the same findings will be in recheck 002.
