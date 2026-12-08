# W21 recheck findings: author dispositions

2026-12-08 · This record covers the findings of [recheck 002](w21-independent-recheck-002.md), [recheck 003](w21-independent-recheck-003.md) and [recheck 004](w21-independent-recheck-004.md). It follows [resolution 001](w21-review-resolution-001.md), which answered review 001. All three rechecks were made by the same read-only reviewer session as review 001.

| Recheck | Snapshot | Verdicts | Answered by |
|---|---|---|---|
| 002 | `fce1390d8fcd33b11757b24c8757b59ed5a919f0` | correctness, coverage and Russian comprehensibility NEEDS FIX | fix round 003, `327699bff41ed50d96d5f6f47915bbb84547783a` |
| 003 | `327699bff41ed50d96d5f6f47915bbb84547783a` | correctness and coverage NEEDS FIX; Russian comprehensibility CLEAN | fix round 004, `43a1d11e11482f2dc34ea98f89285c8f8039f6cd` |
| 004 | `43a1d11e11482f2dc34ea98f89285c8f8039f6cd` | all three CLEAN; no optional point | no learner change needed |

Fix round 003 changed five files:

- `grammar/basic-particles.json`: 24 fields in 13 exercises and one `next` reason;
- the [scope record](w21-grammar-scope.json);
- the [W21 checker](w21-closure-check.py): ten new entries in its register of Japanese adaptations;
- the new [mutation record 003](w21-mutation-sites-003.json);
- `manifest.json`.

Fix round 004 changed three files: two translation fields in `grammar/basic-particles.json`, the scope record and `manifest.json`. Neither round changed the article, the three inbound restorations, any card, any Japanese prompt, answer key, accepted spelling or option label, or the ledger. Exercise numbers are zero-based, as in resolution 001.

Recheck 002 reported F1, F4, F7 and O1 of review 001 resolved, so they have no row here. The statuses below are the author's; the reviewer's own statuses are in the recheck records, and recheck 004 reported every finding below resolved.

| Finding | Status | Change | Evidence |
|---|---|---|---|
| F2a (recheck 002): the pre-answer Russian phrase of the four の-group tasks, with the glosses, names the head or the modifier | resolved in `327699bf` | The translations of ex40–43 ask only for the operation. The phrases «моя книга», «учитель из школы», «деревянный стол» and «поезд в три часа» moved to the explanations as «Перевод: …». | Recheck 003 F2: “the local glosses no longer combine with a Russian phrase to select the result”. |
| F2b (rechecks 002 and 003): the fish role task allows a subject reading, then cues the label | resolved in `43a1d11e` | Round 003 gave ex55 a human-speaker context. Recheck 003 found that «что ели на обед» still matched the definition of 対象 and that the parenthesis «(книги или рыбы)» named the candidates. Round 004 cues a conversation instead: «Друг спрашивает вас: «У тебя на обед был только суп?» — и вы отвечаете этой фразой.» Ex54 had the same shortcut («разговор о книгах» against «то, что читают») and now says «Друг показывает вам книгу, и вы отвечаете этой фразой.» Both give the three labels generic definitions without the parenthesis. Full translations stay after the answer. | Recheck 004 F2; `plannedAdaptations` entry “W21 recheck 003”. |
| F3 (recheck 002): time-type feedback classifies the following prompt; the record of fixed-order prompt pairs is inaccurate | resolved in `327699bf` | The evidence and the first option's rationale of ex50–53 name only the item's own expression (三時, 九時, 三時間, 二時間). The explanations of ex50 and ex51 contrast 五時 and 五時間, not a later prompt. The scope record says “in the same authored group”, adds the book and notebook pair (ex34, ex37) and separates adjacent from interleaved pairs. These immutable prompts remain worked comparisons, not independent retrieval. | Recheck 003 F3. The checker registers the ten changed fields. |
| F5 (recheck 002): the set summary counts 107 retained links | resolved in `327699bf` | The scope record's set summary counts 99 retained links, matching its omission list and the spans: 99 of 150 kept and 51 omitted. | Recheck 003 F5. |
| F6 (recheck 002): «нужный перечень» for nouns joined by と; a circular recommendation | resolved in `327699bf` | The subject-role rationales of ex34 and ex35 say «Обозначило бы падежную роль, но не соединило бы два существительных в одну группу». The basic-roles → basic-together reason says «Посмотрите, как одна частица отмечает всю группу из двух существительных». The scope record limits the terminology decision to the exercises; the articles may still call と-joined nouns a «перечень». | Recheck 003 F6. |
| F8 (recheck 002): instrumental and accusative objects coordinated in the past-copula cues | resolved in `327699bf` | The translations of ex1 and ex4 end «…окончанием в прошедшем времени; не используйте объяснительную форму с の/ん». | Recheck 003 F8. |
| F9 (recheck 003): “ten Japanese-run drops” miscounts the checker exceptions | resolved in `43a1d11e` | The scope record says “ten field exceptions covering twelve dropped Japanese-run occurrences”: eight evidence and rationale fields drop one run each, and the explanations of ex50 and ex51 drop two each. The checker and the learner data did not change. | Recheck 004 F9. |

Recheck 004 also notes, as a limit rather than a finding, that a reader showing the shared facet label (about direct objects) before an attempt would give an extra cue. W21 checked no reader or device presentation, so this stays a limit.

## Checks on the fix rounds

- **Checker:** the W21 checker reported no errors at `327699bf` and at `43a1d11e`. Recheck 003 and recheck 004 report the same result for their snapshots, without ledger mode.
- **Mutation:** fix round 003 changed only constants of the checker. [Mutation record 003](w21-mutation-sites-003.json) reruns the same 105 mutants on the new bytes with the same results as record 002: one equivalent mutant survives, with its argument recorded. Fix round 004 did not change the checker or its tests.
- **Japanese text:** each recheck compared the 64 Japanese prompts, answer keys, accepted spellings and option labels with EN and found them unchanged.

## Vocabulary review

Each recheck wrote a new proposal for its snapshot, and the author applied only the last one:

| Proposal | Snapshot | SHA-256 | Status |
|---|---|---|---|
| 001 | `52b6a1e3` | `9042a1a706f142bdfefee83ea4c77866f3c87f646e98e4ef491a8660dc0a74ad` | superseded |
| 002 | `fce1390d` | `f2eef07cbb557e3b2f7e56e613969995945292f86ef06fd62f70769c27e3e403` | superseded |
| 003 | `327699bf` | `4d69c8356bb3145b71de529682aa23a3524c148f414f9fc88c9d7b18eec58f71` | superseded |
| 004 | `43a1d11e` | `8352be4dca4cd6c9b3cd9f23b24247b83432dcf17eaa007de625cb0f215ebc34` | applied |

Proposal 004 has 64 entries, one per W21 exercise. Each names the reviewer session and the reviewed snapshot, has a context hash and the full segmentation, and keeps 99 card links, 51 omissions and nine spans never linked in EN. `tools/grammar_vocabulary.py apply --proposal` wrote it to `docs/grammar-vocabulary-review.json`, and nothing was edited by hand. Then `tools/grammar_vocabulary.py check --require-complete` reported “131/131 reviewed prompts” and `tools/validate_grammar_vocabulary.py` exited 0. The 64 W21 records join 63 W19 records and four Pilot B records.

The proposals were never committed. Their hashes are recorded here and in the recheck records.
