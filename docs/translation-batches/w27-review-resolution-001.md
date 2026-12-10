# W27 review 001 findings: author dispositions

2026-12-10 · The reviewed snapshot is `45afe79e566b1149d3a807a8b49cd79297399669`; its learner bytes are those of `17dc8e68`. The revised candidate is the commit that adds this record. It changes:

- `grammar/comparison-role-relations.json`:
  - the `translation` cues of 30 exercises, those of the five relationships with a variant note (F3); the particle-plus-no cue of the other eight has no variant note and is unchanged;
  - the explanations of six exercises: snow-kurabete and snow-onaji (F4), team-talk-toshite (optional point), and letter-karano, gift-heno and promise-tono (F6);
  - the option rationales of eleven exercises: snow-kurabete and snow-onaji (F4), father-greeting-kawatte (F6), and the eight particle-plus-no exercises (F5);
  - construction labels 9 and 10 and facets 2 and 3 of the particle-no group (F5), and the labels of groups 0 and 1 (F9).
  It changes no `vocabulary` block.
- `articles/comparison-and-role-relations.md`: l152 (F7), l157 and l162-163 (F5), and l180-181 (F5).
- the [W27 checker](w27-closure-check.py), which changes only its registers (F5, F9, F10):
  - two `ADDITIONS` entries for the former group labels are removed;
  - the `ARTICLE_ADDITIONS` key for に代わって moves from l19 to l151;
  - an `ARTICLE_ADDITIONS` entry for での at l157, the run the F5 note adds.
- the [scope record](w27-grammar-scope.json):
  - `deviations` [7]-[15];
  - `cueDecision` (facts, basis, group labels, limit);
  - glossary entries [9]-[10] and `glossaryNotes` [4]-[8];
  - `plannedAdaptations` for the article ([3]-[9]) and the set ([1], [5]-[9], [11], [13]-[19]);
  - `japaneseAdaptations`;
  - the W19 and W21 glossary-reuse notes and `nextShapeNote`.
- `manifest.json`.
- this record and the [review record](w27-independent-review-001.md).

No card, ledger or tracking record changes, and neither inbound article (`articles/japanese-nouns-and-basic-particles.md`, `articles/about-targets-and-perspectives.md`) changes. No Japanese prompt, key, accepted form, ID, option label, evidence, span offset, reading, headword or `word` changes. The [tests](../../tools/test_w27_closure.py) are unchanged.

[Mutation record 001](w27-mutation-sites-001.json) binds the checker bytes it hashes (625 lines). The revised checker removes two register lines, so every later code site moves up two lines; no check code changes. Mutation record 002 will rerun the campaign on the final checker and tests. [Author validation 001](w27-author-validation-001.json) and [candidate output 001](w27-closure-candidate-001.json) describe earlier bytes and are left unchanged. Where they conflict with this record, this record, the final closure output and author validation 002 apply.

The revised cues and explanations change the vocabulary context of all 38 exercises, so none of the context hashes in proposal 001 still matches. A successor proposal for all 38 exercises at the revised candidate is needed. It should carry the six exercise-level changes of proposal 001 and no others unless the reviewer finds them:

- station-users-kurabete: no ずっと span;
- reading-progress-kurabete: ずいぶん «весьма; в значительной степени»;
- dog-size-onaji: a new うち span, «свой дом; своя семья», without `word`;
- bag-weight-onaji: no 同じ span;
- sports-kurabete: no ほう span;
- letter-karano: 送ってくれた «отправлять; здесь — прошедшее время».

That makes 333 spans and zero `word` links.

| Finding | Status | Change in the revised candidate | Evidence |
|---|---|---|---|
| F1: four tappable hints perform part of the tested judgment; ずいぶん is a comparative | unresolved: accepted, applied at acceptance | No `vocabulary` change yet. The successor proposal removes the ずっと, 同じ and ほう spans, neutralizes the 送る gloss and narrows ずいぶん, as proposal 001 does. The Japanese prompts stay intact. | scope `plannedAdaptations` grammar [11] |
| F2: うち in うちの犬 is excluded as a function word | unresolved: accepted, applied at acceptance | The successor proposal adds a local うち gloss without `word`. | scope `plannedAdaptations` grammar [11] |
| F3: «Принимаются также…» promises acceptance for the individual blank | resolved | The 30 cues with a variant note keep their candidate lists. Each note now ties a variant to its own frame and says it counts only if that frame fits. The wording is «Варианты засчитываются, только если подходит сама конструкция…» in four relationships, and «…засчитываются, только если подходит она» in role-or-substitute. Inside each relationship the cue stays byte-identical. | scope `cueDecision` facts [4]; `plannedAdaptations` grammar [1] |
| F4: equal counts of snowfalls do not establish equal amounts of snow | resolved | The snow pair's explanations and rationales speak of frequency: «снег выпадал чаще», «примерно так же часто». The article's snow examples (l31-33, l52-54) state no counts and keep the broader translation, as the reviewer allowed. | scope `deviations` [9]; `plannedAdaptations` grammar [14] |
| F5: での is restricted to place and との to joint action | resolved | での is «место или обстановка». との is «участник совместного действия или другая сторона отношений». The change covers construction labels 9 and 10, facets 2 and 3, the eight particle-no rationales and the article table (l162-163) and summary (l180-181). l157 says the table gives the uses in this section's examples, and that in section 6's «оплата смартфоном» での marks the means. Glossary [9]-[10] and its note scope the terms to these exercises. | scope `deviations` [10]; `plannedAdaptations` article [5], grammar [16]; `glossaryNotes` [5] |
| F6: «отца нет» and a *noun* that «исходит от человека» | resolved | father-greeting-kawatte's rationale says the speaker greets the guests instead of his father, who is in hospital. The explanations of letter-karano, gift-heno and promise-tono name what the noun denotes: the letter, the gift and the arrangement (договорённость). | scope `plannedAdaptations` grammar [15] |
| F7: «Его отрабатывают в отдельном наборе» is not true of this tree | resolved | The note ends at «…родственно に代わって, но работает иначе» (l151-152). No notice of absence replaces it. | scope `deviations` [11]; `plannedAdaptations` article [4] |
| F8: the article-first limitation counts only the 20 completed last sentences | resolved | A new article-first record covers the further worked items the reviewer listed: exact phrases (#11, #12, #13, #32-#34) and semantic demonstrations (#27-#28 and the ‘less known’ vs ‘more watched’ pair). It does not equate priming with disclosure of an identical next sentence, and no source example is removed. | scope `plannedAdaptations` article [8]-[9] |
| F9: group 1's title lists three frames for four; the record miscounts `next` and names として as an *other* frame | resolved | Group 0 is «Названное различие, равная степень и соответствие»; group 1 is «Сходство и несходство, место в одном ряду и названное различие». Neither names a Japanese frame, as in the target. The record counts four in-set and three external `next` edges in Russian, with one external edge deferred, and no longer gives として as an *other* frame. | scope `deviations` [7]; `nextShapeNote`; `cueDecision` group labels; `plannedAdaptations` grammar [13] |
| F10: 16 set strings, the article line, «равная степень» and the て-форма claim | resolved | The record now says 13 set strings and 4 article lines (l157 is the F5 note), with a dated correction of the authoring count (16; 15 authored, as the reviewer counted). The article's added に代わって is at RU l151. «равная степень» is cited as the table (l13) and heading (l46) wording. The W25 note says no new W25-specific concept occurs and names the one shared «て-форма» occurrence. | scope `deviations` [8], [14], [15]; `glossaryNotes` [8]; checker `ARTICLE_ADDITIONS` |
| Optional: team-talk-toshite «роль, которую … занимает» | adopted | The explanation says «роль, в которой Танака выступает». | set exercise team-talk-toshite |
| Optional: A:43-44 and G:1204 as diagnostics | not adopted; UNVERIFIED | Both keep the target's general wording. No corpus counterexample was verified, as the reviewer noted, so the narrower reading is not proven necessary. | none |
| Limits: static order, no device, native-speaker, learner or external-page checks | already recorded | No change. | scope `plannedAdaptations` article [8]-[9], grammar [5]-[10] |

The statuses above are the author's. The reviewer's statuses for the same findings will be in recheck 002.
