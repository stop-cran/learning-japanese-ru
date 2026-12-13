# W45 independent learner review 001

Snapshot: `08e45ffe58350e86df5d05e6f470e0ddd8579c81`; tree `73bf74ce67c6431d592f90d23cc44d338289a45a`. Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. No uncommitted repository content included. This is a provisional review, not publication or vocabulary-exception acceptance.

Scope: all 40 exercises in `grammar/benefactive-requests.json` and all 24 in `grammar/try-prepare-complete.json`: prompts, Russian instructions, answers, accepted strings, alternatives/rationales, evidence, explanations and all 152 vocabulary occurrences. Complete set/construction/relationship/group prose and prerequisites were read. Both complete RU/EN articles were read: `articles/benefactive-actions.md` and `articles/trying-preparing-and-finishing.md`; both complete fixed-source grammar sets and source ledgers were read. Historical counts were not substituted for current contexts.

Owner scope is only the new wrappers in `articles/sentence-composition-and-text-grammar.md:53,339`, the wrapper in `articles/japanese-actions-states-and-time.md:235`, and the added importance-1 next edge and its Russian reason in `connected-text-grammar-intermediate-benefit-direction`. Surrounding context was read; previously accepted unchanged owner material was not reopened as a corpus audit.

Verdicts: correctness **NEEDS FIX** for the pre-answer disclosure below; Japanese factual/grammatical correctness **CLEAN** within the read scope. Exact-scope coverage **CLEAN**. Russian naturalness and comprehensibility **CLEAN**. These are bounded findings, not absolute correctness or learning-effectiveness claims.

## Findings

**W45-L01 — major; learner-task integrity; high confidence; unresolved.** `grammar/try-prepare-complete.json:868–871` (`try-prepare-complete-letter-discarded`) and `:925–928` (`try-prepare-complete-meeting-asleep`): the hint for `困った` at `[0,3)` reads «здесь восклицание: вот беда; у меня неприятности». In each actual task the accepted label is `不本意` and the only other option is `完了`. This hint supplies the unwanted-outcome evaluation that distinguishes those labels, rather than helping identify an incidental scene word. The accepted label is explained as the unwanted result; the completion alternative is explained as neutral foregrounding of completion. With the two options visible the hint selects the unwanted-result alternative; with options hidden it still supplies that member of the instruction's full label menu without requiring interpretation of the predicate.

Fix: register an exact exception for these two occurrences only; retain `困った` in the prompt but protect it before answering. Preserve its post-answer interpretation, labels/strings, predicates and ordinary lexical help. The private complete proposal implements this provisionally, not as accepted/applied content. No global removal of `困る`, arbitrary span reduction or checker change is proposed.

Retaining control: `会議` «совещание» in the asleep task identifies the setting, not completion versus unwanted outcome, and remains a hint. `困っています` «испытывать затруднения» in the notebook transfer task does not determine who receives the intended favor and remains a hint. These controls make the exception operation-specific.

## Other disclosed occurrences

All remaining ten exact pointer occurrences were screened against every actual alternative; no further exception is proposed.

- `letter-discarded`, `大事な [4,7)`: «важный» describes the letter, not a completed or unwanted event. An important letter can be deliberately read to completion or mishandled. Retain the literal modifier; do not expand it into a translation of the mishap.
- `letters-finish`, `全部 [6,8)`: «всё; целиком» identifies quantity, not the auxiliary meaning. Reading everything can also be unwelcome. Retain it, without adding «закончить» or «до конца».
- `bread-finish`, `少し [2,4)` and `残り [7,9)`: literal amount and remainder do not themselves assert that consumption is complete or unwanted. Both alternatives still require the predicate/context. Retain them; protect stage word `もう`. The same `少し` in the cheese trial is a retaining control against treating amount as intrinsically completion-specific.
- `meeting-materials`, `明日 [0,2)` and `今夜 [8,10)`: chronology alone does not distinguish preparation from retaining an existing state; a room could also be left open tonight for tomorrow. Retain literal dates without an «in advance»/«заранее» interpretation.
- `travel-ticket`, `来週 [3,5)` and `今日 [8,10)`: today versus next week does not itself distinguish preparation from completion; a purchase can finish today. Retain dates, not a translation of the preparatory predicate.
- Both map transfer tasks, `分からなくて [2,8)`: the actual gloss is already neutral: «не знать (здесь — связующая форма в рассказе о прошлом)». It assigns neither subject nor gender and concerns motivation for the first favor, not the carrier/beneficiary of the second. Retain it. Subject-assigned alternatives such as «я не знал» or «сестра не знала» would not be equivalent safe controls; neither occurs in the candidate.

Literal contextual help can contribute to comprehension without translating the tested relation. These retaining decisions do not endorse glossing stage words, full target predicates, or adding event-specific inferences.

## Coverage and sources

Scope has 26 formation, 30 interpretation and 8 contraction-expansion operations; 24 constructions, 7 relationships, 8 groups, 130 accepted strings, 134 ordinary options, no extra-correct branches or word links. Negative requests distinguish lexical `ないで` from the outer negative auxiliary; negated/intended transfer tasks do not assert a performed favor. Variants were checked against the operation, not just the demonstration.

The independently regrouped actual Russian translation strings yield 41 cue partitions (30 benefactive, 11 trial/preparation/completion). The complete provisional proposal reconstructs all 64 prompts and retains 150 hints after the two proposed protections. Real `context_hash`, `annotations`, `vocabulary_problems`, and `accepted_cue_errors` were used privately; there was no vocabulary init/apply or repository write.

Seven-file immutable scope checks preserve all six internal next edges, verify the four registered external targets are absent, and resolve actual prerequisites, including the two preparation/completion prerequisites for contractions. The new owner edge points to the actual roles group and its Russian reason accurately requests a role refresher. Article checks retain all 20 external URL occurrences in source order and three anchor-free local occurrences, with 13 registered local occurrences flattened across 11 omission values. Full prose review found no new absence notice or changed Japanese teaching meaning in those neutralized passages. Structural checks are not the linguistic evidence.

Fresh support: Tae Kim favors/trying/unintended actions; Bunpro negative favor requests/`てやる`; Tofugu `ておく` Basics/Mixed Nuances; JLPT Sensei `てやる` level/use; full returned Jisho/JMdict `貸す` entry. These support roles, negative-request attachment, inflection, preparation/retention overlap, two `しまう` readings, contractions and `貸す／藉す`. The optional `てやる` Bunpro N1/JLPT Sensei N4 disagreement was corroborated, not harmonized or called an official syllabus.

## Optional

None required. Repeated role questions and noun-substituted expansion tasks are legitimate bounded practice but not new independent scenes merely because their IDs differ. Complete label menus containing an accepted label are not themselves disclosure.

## Limits

Reading used complete decoded nodes with explicit references to identical prior-returned strings and differing EN fields, not literal raw dumps. Over-budget attempts were superseded by bounded completed returns. Initial last-node framing extended into group tails; raw RU reads corrected ends at benefactive L2274/trial L1268. Controller corroboration must use completed returns, not ledger counts/hashes.

Both English articles contain CRLF; raw Git-blob hashes and LF-normalized hashes remain separate in coverage. Artifact byte hashes do not establish returned-content or transport identity.

Not every cited site, paywalled source or dictionary entry was freshly fetched. Tofugu and JLPT Sensei tails were truncated; cited sections were returned. EN review provenance is not RU acceptance. No native-speaker, frequency, proficiency, device, media, release or corpus-wide certification is claimed.

Paired role tasks can disclose their reciprocal answers if a renderer exposes a preceding solution on the same page; the articles also demonstrate these scenes. No renderer was run here, so this report does not establish their actual presentation or an Android defect. No word buttons exist in this scope; card-opening safety was therefore not a device-tested claim.

A branch-only app-managed rename occurred during setup, contrary to the assignment's branch-preservation restriction. HEAD, tree, repository content and index were not changed. Review outputs exist only in private session files; there were no commits, pushes or GitHub posts. Later main revisions and unchanged accepted owner bytes were deliberately outside this review.
