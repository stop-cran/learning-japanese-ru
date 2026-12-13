# W48 independent learner review 001

**Disposition: no learner acceptance issued.** The assigned review is complete,
but unguarded title pairs leave consequential quiz-answer ambiguity unresolved.
No runtime or authoring files were changed.

## Snapshot and scope

- Reviewed snapshot: `7b27e1534fde8503bbff1ad34f09e8e6aac1090e`.
- Author decisions: `279f3f7837bd1376ee96b3b878a8dd16ed9cc296`.
- Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Accepted English source for the 32 word owners: `6af98cb717755690a9ca793e5454a96ebd7a8f9f`.
- Title-pool base: `e125877158f52b4cbbfc613331df570b75536de4` (1,266 existing
  titles).
- Reviewer session: `3fe22a9e-b361-42d6-8967-52addf276674`. Auto mode; concrete
  model not identified.

Read all 34 new Russian kanji lessons and their fixed-source English lessons in
full, including learner-facing text, readings, examples, contrasts, metadata,
and source-presence adaptations. Read all 32 Russian word owners in full
context; reviewed the 34 new wrapper placements without renewing acceptance of
unchanged word prose. Compared all 34 stroke Git blobs byte-for-byte with the
fixed source; this was not a visual review. Screened all 34 new titles against
the 1,266-title pool and each other. Per-file hashes, read ranges, wrapper
coordinates, and asset hashes are in
[coverage](w48-learner-coverage-001.json).

## Verdicts

| Facet | Verdict | Boundary |
|---|---|---|
| Correctness | UNVERIFIED | Direct title overlaps F1–F3 remain unguarded; Japanese-meaning preservation itself is CLEAN |
| Coverage | CLEAN | All 66 textual objects and all 34 exact wrapper sites reviewed |
| Russian comprehensibility | CLEAN | Learner-facing explanations are understandable in Russian without English |
| Japanese-meaning preservation | CLEAN | New lesson meanings, examples, and reading distinctions are preserved against the fixed source |
| Source-presence adaptations | CLEAN | Omissions retain the teaching distinctions without promising unavailable links or guards |
| Title-pool answer safety | UNVERIFIED | F1–F3 need coordinator disposition; no guard was approved or added |
| Wrapper placements | CLEAN | 34 placements on 32 owners; bounded closure check confirms exact replay |
| Stroke raw identity | CLEAN | 34/34 blobs match the fixed source; appearance was not inspected |

`CLEAN` is limited to this snapshot and scope; it is not absolute correctness,
native-speaker approval, or evidence of learning effectiveness.

## Findings

**F1 — low severity; quiz-answer disambiguation; unresolved.** `譲` →
`渡` is a direct, unguarded title collision. The W48 title is `譲` «передавать
другому; уступать» (`kanji/譲.md:3`); the accepted-pool title is `渡`
«пересекать; передавать» (`kanji/渡.md:3`). The fixed source describes 譲 as
handing something over to another person (`d63eadfadc0f2615c8266870c5c8a3d61ddf273f:kanji/譲.md:23`), while the
accepted Russian 渡 lesson says 渡す means «передавать кому-то»
(`e125877158f52b4cbbfc613331df570b75536de4:kanji/渡.md:20–23`). The current 譲 exclusion list omits 渡
(`kanji/譲.md:14`); 渡 has no `quiz_exclusions` field (`kanji/渡.md:1–12`).
Consider a direct symmetric exclusion; none was added or approved.
**Confidence: high** that the
meanings overlap; quiz incidence and necessity were not tested.

**F2 — low severity; quiz-answer disambiguation; unresolved.** `豪` → `英`
has near-synonymous Russian title values without a guard: `豪` «мощный;
незаурядный» (`kanji/豪.md:3`) and `英` «английский; выдающийся»
(`e125877158f52b4cbbfc613331df570b75536de4:kanji/英.md:3`). The fixed source says 豪 describes great power and
anything beyond the ordinary, including a person standing out in ability
(`d63eadfadc0f2615c8266870c5c8a3d61ddf273f:kanji/豪.md:23`); the accepted 英 lesson gives its “outstanding,
excellent” sense (`e125877158f52b4cbbfc613331df570b75536de4:kanji/英.md:20–24`). Neither card excludes the
other (`kanji/豪.md:14`; `kanji/英.md:1–12`). Consider a direct pair review before
acceptance; no guard was added or approved. **Confidence: medium-high** for
semantic overlap; ordinary quiz frequency and necessity are unknown.

**F3 — low severity; quiz-answer disambiguation; unresolved.** `豪` → `優`
also has a plausible unguarded quality overlap: `豪` «мощный; незаурядный»
(`kanji/豪.md:3`) versus `優` «мягкий; превосходный»
(`e125877158f52b4cbbfc613331df570b75536de4:kanji/優.md:3`). 豪’s fixed-source sense includes people who stand
out in ability; the accepted 優 lesson explicitly covers superiority and
`優れる` (`e125877158f52b4cbbfc613331df570b75536de4:kanji/優.md:20–24`). The grammatical and evaluative
differences reduce certainty but do not settle whether «незаурядный» and
«превосходный» can compete as answers. Neither direction is guarded
(`kanji/豪.md:14`; `kanji/優.md:1–12`). Consider
the exact pair before acceptance; no guard was added or approved.
**Confidence: medium.** Quiz incidence and necessity were not tested.

The other bounded title hypotheses were assessed against the exact Russian
labels and taught meanings. They did not establish another direct title
collision: `蓄`–`保/預/拾`, `譲`–`貸`, `豪`–`凌/勝/勢/超`, `輝`–`明/灯`,
`遂`–`済/績`, `衝`–`撲`, W46-sensitive `衝`–`臨`, `迫`–`狭`, `隣`–`亜`,
and within-W48 `茉`–`莉`, `華`–`豪/輝`, `興`–`遂`. Related concepts,
shared roots, and parts of speech alone were not treated as proof of collision.
The targeted screen also distinguished `載` «грузить» from `貨` «груз»,
`衆` «народные массы» from `塊` «масса», and the qualified «обращаться» senses
in `融/訴` from `扱`. Pair-by-pair dispositions and limits are in the result
JSON.

## Проверки

- `python -X utf8 -B tools\validate.py` — exit 0, `0 error(s)`.
- `python -X utf8 -B docs\translation-batches\w48-closure-check.py --revision 7b27e1534fde8503bbff1ad34f09e8e6aac1090e --decisions-revision 279f3f7837bd1376ee96b3b878a8dd16ed9cc296 --base e125877158f52b4cbbfc613331df570b75536de4` — exit 0; 100 objects, no errors; omitted optional-link values/owners 53/24, quiz-exclusion values/owners 46/24, selected-reading omissions 0/0. `verifiedLedger: false`; no ledger-verification claim is made.
- The narrow `躍` source-line qualification retains each required Japanese run at least as often as fixed-source line 49; this does not approve the translation.

## Optional

None.

## Limits

- No acceptance is issued while F1–F3 remain unresolved. No new RU-only guard
  was proposed as approved or applied; the coordinator owns any guard decision.
- Quiz incidence, frequency, answer acceptance behavior, reader/UI presentation,
  and guard necessity were not tested.
- Strokes were checked only for raw identity, not visual accuracy or rendering.
- No reader, app, device, media, archive, activation, publication, or release
  check was performed. No native-speaker, proficiency, learning-effectiveness,
  or whole-corpus-parity claim is made.
- Unchanged accepted word prose was not re-reviewed; only its context and exact
  wrapper placement/preservation were assessed.
