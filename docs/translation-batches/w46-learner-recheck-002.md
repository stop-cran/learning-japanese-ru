# W46 independent learner recheck 002

**Disposition: accepted-qualified.** The sole open finding from the initial learner review, F1 (`秀`–`勝`), is resolved by the exact parent-approved direct guard and the linked mutation-tested registry. No runtime prose, title, word owner, or stroke asset changed in this recheck.

## Snapshot and boundary

- Reviewed candidate and decisions revision: `4bb4c7060a4ff7a7fa0cbbbb20921ceb67744f87`.
- Initial learner candidate: `46314aa0789a91b424acd81cda83c8c993fc201d`; initial report commit: `0bc0c6a4d81f776d0f20b95f570275ca3d0489a3`.
- Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; accepted title pool: `af6ee676f8f607293617b39214309da1d1c083dc`.
- Reviewer project-session ID: `b8ccc022-e93f-4107-bd06-0f49b0ad6f40` (app session alias `455688e6-b347-4755-b5da-9dbd712a64db`); Auto mode, concrete model not identified.

Fresh reading was limited to the full `kanji/秀.md` card in context, the exact approved metadata/disposition in `w46-author-decisions.json` and `w46-reconciliation.md`, the exact-value registry and its tests, and the linked initial evidence. The other 65 reviewed text objects carry forward by exact Git-blob SHA-256 from review 001; all 34 stroke hashes also carry forward unchanged. No rereview of the already-reviewed 66-object prose scope was performed. Full path/hash coverage and source-return qualifications are in [coverage](w46-learner-recheck-002-coverage.json).

## Verdicts

| Facet | Verdict | Boundary |
|---|---|---|
| Japanese-meaning preservation | CLEAN | The approved guard preserves the distinction as an answer-protection rule; it does not assert Japanese equivalence. |
| Coverage | CLEAN | All 66 assigned paths remain bound; 65 text objects and all 34 byte-identical strokes are carried by exact hashes, with `秀` freshly rechecked. |
| Russian comprehensibility | CLEAN | The guard is metadata-only; no learner-facing wording changed. |
| Quiz-title answer safety | CLEAN, qualified | The sole initial finding is resolved by one exact symmetric direct exclusion; ordinary quiz incidence remains unobserved. |
| Wrapper placements | CLEAN | All 32 reviewed wrapper placements are byte-identical to the initial accepted candidate. |
| Stroke identity | CLEAN | All 34 raw Git blobs match the fixed source; no visual inspection. |

## F1 — resolved

The full `秀` card was read in context. `kanji/秀.md:14` now has `quiz_exclusions: [優, 傑, 英, 凌, 超, 越, 才, 最, 勝]`: the original eight values retain order and `勝` is appended at zero-based index 8. The title and prose are unchanged. The accepted `勝` title is «побеждать; превосходить»; the taught `秀でる` meaning includes «превосходить». The overlap supports conservative direct Russian-answer protection, with the original medium confidence retained because the Russian adjective/verb forms differ. `kanji/秀.md` lists fixed distractors `[木, 私, 秒]`; `kanji/勝.md` remains byte-identical and lists `[服, 助, 月]`, so neither is the other's fixed distractor. No reverse exclusion or other guard was approved.

The linked initial finding is preserved byte-for-byte: `w46-learner-result-001.json`, raw SHA-256 `c148c1828c6f218c4f3d41683f531c6c2699ab47b903c8d89e228d2e71e74ee6`. The checker registry binds that exact hash, owner, value, position, reason, confidence, and qualification; the two focused mutation controls reject changes to the exact approved metadata/evidence. The author preserved the original `titleSelfCheck` and appended a bounded adaptation note; the reconciliation keeps the initial record and appends the correction section. The 15-test W46 unit suite passed.

## Prior qualifications and limits

The initial review's `乏`–`貧` relationship remains a qualified residual, not a confirmed answer collision: the lesson mentions financial hardship, while the brief labels differ. Ordinary quiz incidence and necessity were not tested. No new residual was identified in this targeted recheck. The parent-approved guard is conservative direct answer protection, not Japanese equivalence or evidence of an observed runtime collision.

The controller's committed source-return receipt corroborates the initial 100-object reading; for fixed-source `kanji/亜.md:53`, it records a separate exact return-boundary qualification (full final metadata line immediately followed by the next source heading). This is source-return evidence, not proof of attention or semantic acceptance. No reader/UI, runtime, device, visual stroke, media, archive, publication, activation, or release check was performed. No frequency, native-speaker, proficiency, learning-effectiveness, or whole-corpus-parity claim is made.

## Verification

- `python -X utf8 -B -m unittest discover -s tools -p test_w46_closure.py` — exit 0; 15 tests passed.
- `python -X utf8 -B tools\validate.py` — exit 0; `0 error(s)`.
- `python -X utf8 -B docs\translation-batches\w46-closure-check.py --revision 4bb4c7060a4ff7a7fa0cbbbb20921ceb67744f87 --decisions-revision 4bb4c7060a4ff7a7fa0cbbbb20921ceb67744f87 --base af6ee676f8f607293617b39214309da1d1c083dc` — exit 0; 100 objects, no errors, expected omission totals. The checker reports `verifiedLedger: false`; no ledger-verification claim is made.
