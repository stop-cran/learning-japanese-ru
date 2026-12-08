# W23 review 001 findings: author dispositions

2026-12-08 · The reviewed snapshot is `436c224e8ce0ba001b76957adab8e8db5e6e5d3c`; its learner bytes are those of `a932a6e1834dae551f7caf9176ccfab52014ec14`. The revised candidate is the commit that adds this record. It changes:

- `grammar/compound-relations.json`: fields of 27 exercises (translations, explanations, evidence, option rationales and two `vocabulary` blocks); no set-level string;
- `grammar/n5-foundation-particles.json`: fields of 10 exercises (translations, explanations, evidence and one `vocabulary` block);
- `articles/about-targets-and-perspectives.md`: the closing source note (two lines);
- the [scope record](w23-grammar-scope.json): `plannedAdaptations`, `wordOmissions`, the new `spanCorrections` and the related notes;
- the [W23 checker](w23-closure-check.py): its `word`-omission register and the new span-correction register, audit and projection step;
- `tools/test_w23_closure.py`: the new `test_span_corrections` (18 tests);
- the new [mutation record 002](w23-mutation-sites-002.json);
- `manifest.json`.

No card, ledger or tracking record changes. [Mutation record 001](w23-mutation-sites-001.json), [author validation 001](w23-author-validation-001.json) and [candidate output 001](w23-closure-candidate-001.json) describe earlier bytes and are left unchanged. Where they conflict with this record, this record, the final closure output and author validation 002 apply. The reviewer's report is reproduced in the [review record](w23-independent-review-001.md). No Japanese prompt, key, accepted form, ID, label or offset changes. F1, F3 and F8 are inherited from the English set at the target. They will go to the coordinator as English observations; no English content was changed.

| Finding | Status | Change in the revised candidate | Evidence |
|---|---|---|---|
| F1: the cue of the two shared-topic tasks lists について, に関して and のことを, each of which alone fills the blank | resolved | compound-teacher-shared-topic and compound-plan-shared-topic: the cue keeps the meeting, the topic-versus-addressee contrast and «одной из трёх изученных конструкций, без は/も». The forms are listed in the explanation after the answer. | `plannedAdaptations` (compound-relations [21], [14]) |
| F2: the predicate meaning selects the route or departure label before the answer | resolved | The four movement tasks give only the Japanese verb and its reading before the answer. The meaning and the full Russian sentence are in the explanation as «Перевод: … (глагол — «…»)». | `plannedAdaptations` (n5-foundation-particles [1]) |
| F3: the の warning eliminates the only foil; «な-прилагательное» supplies な | resolved; residual UNVERIFIED | compound-late-case and compound-rest-case drop «не добавляйте номинализатор или の» from the cue; the explanation says it after the answer. compound-necessary-case and compound-dangerous-case say «как прилагательное-определение». The one-kana connector request stays: it is the drill's format, and whether it still works as worked attachment is UNVERIFIED. | `plannedAdaptations` [19], [22] |
| F4: the glosses 調べる «исследовать» and 答える/質問 echo the label definitions | resolved for the label echo; residual UNVERIFIED | Every interpretation cue defines 話題 as «тема, о которой идёт речь» and 対象 as «то, на что направлены действие или отношение». `word` is omitted on 質問 in compound-question-response (its card calls 答え the «соответствующий отклик»). The 歴史 and 調べる links and every gloss stay. Whether the verb meanings, now without a matching label wording, still decide the reading is UNVERIFIED. | `plannedAdaptations` [1], [23]; `wordOmissions` |
| F5: the 計画 card models 計画を立てる for the one direct-object particle | resolved | `word` omitted on 計画 in compound-plan-koto-object; gloss, reading and headword kept. | `wordOmissions`: 19 omissions (9 direct, 8 analogous, 2 UNVERIFIED), 105 of 124 kept |
| F5 note: the two 親切 examples do not establish that omission is necessary | kept as precaution, UNVERIFIED | Both 親切 omissions stay off as a precaution; the record classifies them as UNVERIFIED, not as reveals. | `wordOmissions` |
| F6: 勉強します is glossed as a verb under the noun headword 勉強 | resolved | Headword 勉強する; reading べんきょうします and the absent `word` unchanged. Recorded as a span correction, a deviation from the target projection, and enforced by the checker. | `spanCorrections`; checker; `test_span_corrections` |
| F7: «сказуемое-связка» calls the whole nominal predicate the copula | resolved | «именное сказуемое со связкой» in the two matters tasks. The being tasks say that こと nominalizes the noun predicate 学生である/先生である, whose copula is である. | `plannedAdaptations` [24] |
| F8: earlier quoted prompts and correct feedback print later keys | limitation recorded | Correct feedback is not stripped. The trip-topic → trip-form, workplaces-nominalizer → reading-choices, work-japan → read-books and travel-book → history-book sequences are recorded as worked sequences, not independent attempts. The record does not claim they are leak-free. | `plannedAdaptations` [26]; the checker requires every cross-item pair to be named |
| F9: scope wording | resolved | The scope record now records the W19 «формы на ます» reuse, the four buttons (two correct) that an eligible appearance of the two shared-topic tasks can show, and that only n5-particles-wait-school says «частицы места действия» (restored «действия» there); the other three tasks keep «…частицы места». | `plannedAdaptations` [11]; n5 [2] |
| F10: the book cues and the article's closing note | resolved | «Составьте выражение «книга о школе/об истории», используя семейство 関する». The article's closing note says «Эти уроки подробнее разбирают основы и конструкции, которые здесь лишь упомянуты». | `plannedAdaptations` [25] |
| Optional: existence cues | adopted | «сохраните указанную форму: утвердительную или отрицательную, в вежливом стиле». | n5 [3] |
| Optional: «является студентом/учителем» | not changed | The reviewer advised against the alternative it considered; the wording stays. | — |

[Mutation record 002](w23-mutation-sites-002.json) covers the checker and test bytes of this candidate. It lists 121 mutants: 120 are killed and M108 (article source not LF-normalized) is the known equivalent, as M101 was in record 001. Every test method kills at least one mutant.

The statuses above are the author's. The reviewer's statuses for the same findings will be in recheck 002.
