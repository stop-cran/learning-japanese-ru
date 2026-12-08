# W23 recheck 002 findings: author dispositions

2026-12-08 · The rechecked snapshot is `df46ea3828bfa51ba897078f0ab5879f9e2f0e76`. The revised candidate is the commit that adds this record. It changes:

- `grammar/compound-relations.json`: the evidence and option rationales of compound-necessary-case and compound-dangerous-case (six lines). No other exercise, set-level string, key, ID, label, prompt, accepted form or span changes;
- the [scope record](w23-grammar-scope.json): `reveals` of one `wordOmissions` entry and one `plannedAdaptations` note;
- `manifest.json`.

The reviewer's report is reproduced in the [recheck record](w23-independent-recheck-002.md). [Resolution 001](w23-review-resolution-001.md) is left unchanged; where its F10 row conflicts with this record, this record applies. No card, article, ledger, tracking, checker or test changes.

| Finding | Status | Change in the revised candidate | Evidence |
|---|---|---|---|
| R1: the post-answer rationale of the two case tasks says «как な-прилагательное», while their cue says «прилагательное-определение» and other lines say «определение-な-прилагательное» | resolved | In compound-necessary-case and compound-dangerous-case, the の rationale says «…используется как прилагательное-определение (な-прилагательное), а не как существительное», and the evidence and な rationale say «прилагательное-определение (な-прилагательное)» instead of «определение-な-прилагательное». The cue's term leads in every field; the bracketed «な-прилагательное» keeps the target's Japanese run after the answer, since the W23 checker flagged the first draft, which had dropped な from all six fields. All post-answer. The optional same change in compound-rain-noun-link and compound-family-noun-link was not made: those items never name the term in their cue, so there is no clash inside an item. | `plannedAdaptations` (the F3 note) |
| R2: resolution 001 misquotes the shipped book cue | corrected here | The cue shipped in compound-school-related-book and compound-history-related-book is «Составьте выражение «книга о …» с названным существительным, используя семейство 関する. Впишите полную форму составной частицы, которая определяет существительное, а не другое семейство со значением темы.» The resolution 001 F10 row quoted the reviewer's suggestion «…«книга о школе/об истории»…» instead. The scope record's F10 note already describes the shipped bytes. | `plannedAdaptations` (the F10 note) |
| R4: the 計画 `reveal` entry has `reveals: null` | resolved | `reveals` is «を» for compound-plan-koto-object span 0, like the other eight `reveal` entries. The three entries that still have `null` are not `reveal` entries. | `wordOmissions` |
| Optional: «вопрос/проблема из газеты» for the C15 note | not changed | The note is post-answer; changing it would change a third context for wording polish only. | — |
| Optional: the article's «ответная реакция» against the set's 対象 definition | not changed | The article explains the term in its own context; the set defines it for the cue. No learner item depends on the two being identical. | — |
| Optional: the 話題 definition and the N10/N11 departure cue | not changed | The reviewer marked the first as fine and the second as inherited from English; the second goes to the coordinator as an English observation. | — |

The checker and its tests do not read the changed fields' wording or the `reveals` value, so mutation record 002 still covers their bytes. The statuses above are the author's; the reviewer's statuses will be in recheck 003.
