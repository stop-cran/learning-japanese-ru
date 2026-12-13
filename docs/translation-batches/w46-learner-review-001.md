# W46 independent learner review 001

**Disposition: no learner acceptance issued.** The assigned review is complete,
but one consequential Russian quiz-title ambiguity remains unresolved for the
coordinator. No runtime or authoring files were changed.

## Snapshot and scope

- Reviewed candidate: `46314aa0789a91b424acd81cda83c8c993fc201d`.
- Author decisions: `e6d08a872eb82b25598da0c17fd705e275852ede`.
- Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- W46 intake/base: `8ded5ad6697db2f3cc88976502a644bb5448be63`.
- Accepted W44 title-pool base: `af6ee676f8f607293617b39214309da1d1c083dc` (1,232 titles).
- Reviewer session: `b8ccc022-e93f-4107-bd06-0f49b0ad6f40`. Auto mode; concrete
  model not identified.

All 34 new kanji lessons were read in full against their fixed-source lessons,
including learner-facing text, titles, readings, examples, contrasts, metadata,
and availability adaptations. All 32 word owners were read in full in context;
only the single new wrapper per owner was reviewed, not the previously accepted
word prose. All 34 stroke files were compared byte-for-byte with the fixed
English-source Git blobs; this was not a visual review. Exact ranges, hashes,
facets, and limitations are recorded in
[coverage](w46-learner-coverage-001.json).

## Verdicts

| Facet | Verdict | Boundary |
|---|---|---|
| Japanese-meaning preservation | CLEAN | New lesson meanings, examples, and reading distinctions preserved against the fixed source; no suspected source error found |
| Coverage | CLEAN | All 66 textual objects reviewed; wrapper and omission deltas match the frozen scope |
| Russian comprehensibility | CLEAN | Learner-facing explanations are understandable in Russian without English |
| Quiz-title answer safety | UNVERIFIED | One direct title-pair candidate needs coordinator disposition before acceptance |
| Wrapper placements | CLEAN | 32 placements; exact reversal reproduces the accepted W44 checker-base blobs |
| Stroke raw identity | CLEAN | 34/34 raw Git blobs equal the fixed source; no visual assessment |

`CLEAN` is bounded to this assigned snapshot and scope; it is not absolute
correctness, native-speaker approval, or evidence of learning effectiveness.

## Findings

**F1 — low severity; quiz-answer disambiguation; unresolved.** Consider the
direct pair `秀` → `勝` (symmetric if used as a quiz exclusion). The W46 title
is `秀` «выдающийся; превосходный» (`kanji/秀.md:3`). Its lesson says the sign
means standing out or being especially good and gives `秀でる` as «превосходить;
быть лучше (других в чём-либо)» (`kanji/秀.md:23,34`). The accepted-pool title
for `勝` is «побеждать; превосходить»; its lesson describes `勝る` as
superiority by a quality and glosses it «превосходить; перевешивать»
(`kanji/勝.md:3,24,37`). The shared Japanese “surpass / be superior” sense is
direct evidence, not merely overlap between English glosses. The Russian
adjective-versus-verb distinction makes this a qualified rather than certain
answer collision. Coordinator review of this exact pair is needed; no guard was
added or approved. **Confidence: medium.** Ordinary quiz incidence and runtime
presentation were not tested.

The other author proposals were assessed against the exact Russian labels and
the meanings taught in each card. `乏`–`欠` (adjective of scarcity versus
«нехватка; пробел»), `乏`–`少` («скудный» versus «мало; немного»), `睡`–`夢`
(verb labels «спать; дремать» versus noun «сон; мечта»), `沖`–`登`
(«взмывать ввысь» versus «подниматься; взбираться»), `礎`–`由` (foundation
versus cause/grounds), `穏`–`軟` (calm/peaceful versus soft/pliant), and
`狭`–`込` (adjective versus verb) did not establish another direct title
collision. The `礎`–`玉` token overlap is only “краеугольный камень” versus
“драгоценный камень”; `綱`–`厚/太` does not split the complete «толстый канат»
label into a stand-alone meaning «толстый». The `乏` lesson itself notes
financial-hardship overlap at line 22; its title «скудный; недостаточный» and
`貧` title «бедный; испытывающий нужду» remain distinct labels. That contextual
overlap is not independently established as an ordinary quiz collision.

## Проверки

- `python -X utf8 -B tools\validate.py` — exit 0, `0 error(s)`.
- `python -X utf8 -B docs\translation-batches\w46-closure-check.py --revision 46314aa0789a91b424acd81cda83c8c993fc201d --decisions-revision e6d08a872eb82b25598da0c17fd705e275852ede --base af6ee676f8f607293617b39214309da1d1c083dc` — exit 0; 100 objects, no errors, expected omission counts. The tool reported `verifiedLedger: false`; no ledger-verification claim is made.

## Optional

None.

## Limits

- The possible `秀`–`勝` collision is not confirmed through an observed quiz
  attempt; quiz frequency and necessity are unknown. The coordinator must
  decide whether to retain the residual ambiguity or request a direct guard
  and mutation-tested registry update.
- Stroke files were checked only for raw identity, not appearance or rendering.
- No reader, app, device, archive, media, activation, or release check was
  performed. No native-speaker, proficiency, learning-effectiveness, or
  whole-corpus-parity claim is made.
- Previously accepted word prose was not re-reviewed; only the 32 new wrapper
  placements and preservation of the other owner bytes were assessed.
