# W21 review 001 findings: author dispositions

2026-12-08 · The reviewed snapshot is `52b6a1e3737ddc3d8e5a5c39068d8451513c598b`; its learner bytes are those of `9107d80bea1f0324ba477527f12610dc59515d01`. The revised learner candidate is `fce1390d8fcd33b11757b24c8757b59ed5a919f0`. It changes five files:

- `grammar/basic-particles.json`: fields of 34 exercises and ten set-level strings (four construction labels, one `next` reason and five group or facet labels);
- the [scope record](w21-grammar-scope.json): `plannedAdaptations`, `wordOmissions`, `sourceChangedNote`, the glossary notes and one `next` reason;
- the [W21 checker](w21-closure-check.py): its registers of Japanese adaptations and `word` omissions;
- the new [mutation record 002](w21-mutation-sites-002.json);
- `manifest.json`.

The article, the three inbound restorations, every card and the ledger are unchanged. [Candidate output 001](w21-closure-candidate-001.json), [author validation 001](w21-author-validation-001.json) and [mutation record 001](w21-mutation-sites-001.json) describe earlier bytes and are left unchanged. Where they conflict with this record, this record, the final closure output and author validation 002 apply. The reviewer's report is summarised in the [review record](w21-independent-review-001.md). `G` line numbers are at the snapshot.

F1–F3 are inherited from the English set at the target. The author reported them to the coordinator as English observations; no English content was changed. Every Japanese run dropped from a Russian instruction or translation is registered in the checker and in `plannedAdaptations`. No Japanese prompt, key, accepted form, ID or offset changes.

| Finding | Status | Change in the revised candidate | Evidence |
|---|---|---|---|
| F1: formation instructions print the answer family or its assembly | resolved | Translations of ex0–5 (the six copula tasks), ex44–45 (the starting points) and ex56–57 (topic on a place). The instructions keep the requested style, time, polarity, exclusions and role. They no longer name ありません/ないです/ない after では/じゃ, から/まで, だ/です or は/も. The worked forms stay in the explanations. Ex1 and ex4 (past) were reworded for consistency with the nonpast items. | `plannedAdaptations` (basic-particles [5]); the checker's Japanese-adaptation register; the W21 checker reports 0 errors at `fce1390d`. |
| F2: translations answer interpretation tasks | resolved | Ex50–55: the solved Russian sentence moved from the pre-answer translation to the explanation («Перевод: …»). The two role tasks keep a neutral context («Контекст — разговор о книгах/об обеде»), and their 主語 rationale says «в этом контексте». Ex42–43 ask for the expression that specifies the head, not «everything before の». | `plannedAdaptations` [6]. |
| F3: feedback prints the following item's answer; adjacent prompts supply each other's piece | resolved (feedback); limitation recorded (prompts) | The explanations of ex20, ex21, ex24 and ex25 no longer print the following item's worked string. The immutable prompts of the siblings, walking-interval and work-interval pairs are recorded as a fixed-order limitation: in a fixed-order reader they work as worked comparisons, not independent retrieval. No claim is made about the actual device order. | `plannedAdaptations` [7] and [10]. |
| F4: eight retained card links model the tested grouping or role | resolved | `word` omitted on 私 and 学校 in the scope and head tasks (ex10, 11, 40, 41), 木 on ex42, 働く on ex53, and 本 and 読む on ex54. Glosses, readings and headwords are kept. ある on the school-class task stays linked. No card changed. | `wordOmissions` (eight added entries with card lines); 51 omitted and 99 kept of 150. |
| F5: audit evidence overstated | resolved | The 学校 count is corrected: four of nine occurrences are omitted, not “both of two”. Analogous frames are described as such (三時/九時, kanji and past tense, matching tail). 図書館, 日本語 and ノート are reclassified “analogous, precaution only”; 庭, 会議, 友達 and 兄 are “UNVERIFIED, precaution only”. All seven stay off as a precaution, as the report allowed, and each is recorded as a deviation from the target projection. | `wordOmissions` note: 44 reveal, 3 analogous and 4 UNVERIFIED precaution-only entries; `sourceChangedNote`. |
| F6: terminology for nouns joined by と | resolved | «существительные, соединённые в одну группу», «соедините два названных существительных частицей» and «покупают оба названных предмета; частица относится ко всей группе» in the labels, facets, feedback, `next` reason and evidence. «связка» stays reserved for the copula; «перечень» no longer names this relation. | Glossary note (review 001, F6); `plannedAdaptations` [8]. |
| F7: «прогулка» for 歩きます | resolved | Ex46: «до какого места идут пешком». | `plannedAdaptations` [9]. |
| O1: grader-like phrasing | resolved | «если это позволяет смысл предложения», «различайте цель, направление и предел пути» and «условие допускает и этот вариант» (ex22, 26 and 27 additional answers). | `plannedAdaptations` [9]. |

The statuses above are the author's. The reviewer's statuses for the same findings are in recheck 002.
