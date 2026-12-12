# W36 reconciliation contract

Tracker: [#215](https://github.com/stop-cran/learning-japanese-ru/issues/215), part of #7.
The generated `w36-intake.json` fixes all 50 paths, three source/base sides, link expectations,
source-hunk ranges and raw/normalized hashes. It is structural intake, not semantic acceptance.

## Boundaries

The author reconciles whole objects against accepted English `6af98cb717755690a9ca793e5454a96ebd7a8f9f`,
fixed target `d63eadfadc0f2615c8266870c5c8a3d61ddf273f` and Russian base
`b9ff8355ac1d3c788acecf71037f1450c1a18ddb`. All five tiers remain in scope.

Independent learner review covers the source-delta disposition of **all 50** objects, including
byte-identical outcomes. Previously reviewed Russian prose untouched by any source delta does not
need another semantic audit, but a target rebinding never inherits acceptance merely from unchanged
Russian bytes. Review the full affected context and all changed learner surfaces.

Preserve Russian-only links and quiz guards unless individually evidenced; keep 丘→山. For 応用 and
申請, the proposed count-zero outcomes preserve batch-249's Russian adaptations of English-polysemy
comparisons, but require explicit reasons and independent review. Longstanding source qualifications
remain qualifications. Presence-neutral prose follows #7 comment 7461897763; do not mechanically
remove an accurate source statement solely because it mentions absence.

No runtime file outside the 50-path cohort changes. No strokes are added or modified. English issues,
edits, media, devices, release and activation are out of scope.

## Author decisions

Use `w36-author-decisions.json` in the W34 form:

```json
{
  "schemaVersion": 1,
  "batch": "W36",
  "base": "b9ff8355ac1d3c788acecf71037f1450c1a18ddb",
  "source": "d63eadfadc0f2615c8266870c5c8a3d61ddf273f",
  "cards": {}
}
```

`cards` may contain the selected Markdown paths, including the article. Each optional decision is:

- `metadata`: field → `{"value": ..., "reason": "..."}`; null removes a field. Not applicable to the article.
- `links`: resolved repository path, with any fragment → `{"count": 0, "reason": "..."}`.
- `japaneseOmissions`: `{"text": "...", "reason": "..."}` entries for individually evidenced adaptations,
  not a way to silence missing translations.

Every decision needs a reason. Metadata defaults use the unchanged W34 three-way rules. Link defaults
preserve target counts plus Russian-only excess not already explained by target growth. Exact fragments
participate in occurrence counts; absent file paths are deduplicated in `omittedOptionalLinks`.

`w36-reconciliation.md` records each whole-object disposition, Russian adaptations, source/evidence
boundaries, bounded guard decisions and any unresolved claims. It does not declare independent acceptance.

## Exact article register

`w36-article-edits.json` contains:

- `baseRawSha256` and `sourceRawSha256`, from the article row in the intake.
- `edits`: a replayable list of W19-style `replace-line` or `insert-after` operations, each with
  `line` (one-based Russian base line), `before`, `after` and a nonempty `reason`.
  `replace-line` must match the complete base line. `insert-after` uses empty `before` and an
  `after` string ending in a newline. Use original base line numbers, not shifted candidate numbers.
- `sourceHunks`: copy the intake article's exact hunk objects, adding a nonempty `reason` to each.
  `acceptedRange` and `targetRange` are zero-based half-open line ranges. Explain each target delta's
  Russian disposition, including any already-covered result.

Replaying the register against the Russian base must reproduce the complete candidate article byte
for byte. This protects accepted Russian structure: no front matter is invented, and English/Russian
headings are not required to have equal lists. Exact replay proves the edit inventory, not translation quality.

## Counter

Start with the accepted Russian `counters/age.json`. Reconcile the fixed target's first four
`writtenAnswers` additions and affected explanations while preserving accepted Russian corrections.
Root `title` and `expressions[index].cue`/`explanation` are the only localization fields.
Every other value, field and array order must equal the target; JSON scalar types remain exact.

The checker calls the existing `validate_counters.check_expressions`: expression IDs, canonical
written/reading inclusion, normalized uniqueness, 1–16 written forms and 1–8 readings retain the
repository validator's actual rules. This is a format check, not Japanese acceptance.

## Commands and ownership

Controller:

```text
python -X utf8 -B docs\translation-batches\w36-intake.py --output docs\translation-batches\w36-intake.json
python -X utf8 -B -m unittest tools.test_w36_closure tools.test_w34_closure
```

Author, after committing the 50-object work and both decision files:

```text
python -X utf8 -B docs\translation-batches\w36-closure-check.py --revision <full-head> --decisions-revision <full-head> --output <private-report>
python -X utf8 -B tools\validate.py
```

The author does not edit ledger/progress/manifest. After learner acceptance, the controller adds
`w36-reviewed-source.json`, preserves unrelated tracking records and history, generates progress/manifest,
and runs the checker with `--ledger` plus the normal publication checks.

The native learner reviewer supplies a machine-readable `w36-learner-acceptance.json` alongside its
report/coverage, with `acceptedRevision` (full SHA), `reviewerSessionId`, all 50 `reviewedPaths`, and
`verdict` (`accepted` or `accepted-qualified`). The controller preserves the reviewer-produced bytes
and records their provenance. The receipt must agree with that identity/scope/revision; the checker also
compares all learner and decision/register blobs with the accepted commit.

These checks do **not** authenticate the session or establish that the reviewer really read the scope.
Native session evidence, report/coverage byte preservation and independent completed-head review remain
the provenance controls. The Japanese run/substring and example-pair checks remain limited mechanical aids,
not occurrence-sensitive fidelity, source completeness or semantic proof.
