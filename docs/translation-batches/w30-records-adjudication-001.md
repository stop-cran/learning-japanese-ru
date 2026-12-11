# W30 records adjudication 001 (T1 timestamp correction), 2026-12-10

This append-only adjudication applies to PR [#202](https://github.com/stop-cran/learning-japanese-ru/pull/202) after signed head `b4aa6089339b30f25a6836eb3862f58c0c35982a`.

## Reason

[Ticket #201](https://github.com/stop-cran/learning-japanese-ru/issues/201) requires a dated adjudication that preserves the signed record.

At `b4aa6089`, T1 was handled by in-place edits in two signed records:
- `docs/translation-batches/w30-independent-recheck-002.md` line 5
- `docs/translation-batches/w30-source-acceptance-001.json` key `recheckTiming`

This adjudication restores those two records to their signed `2f502cdb633aa0dc3ded970e62910d5a09fab485` text and records the correction here instead.

## Correction

For [the recheck-running comment](https://github.com/stop-cran/learning-japanese-ru/pull/202#issuecomment-7591411353):
- GitHub API `created_at` is **2026-12-10T15:38:45Z**.
- The **15:38:44Z** value was an approximate author log time written in the running comment text.

Neither timestamp is an independently recorded recheck start or delivery time.

## Superseded statements

[Recheck 003](w30-independent-recheck-003.md), paragraph 3, and `independentRecordsRecheck.finding` in [author validation 002](w30-author-validation-002.json) describe where the correction was made at `b4aa6089`. That description remains accurate for that revision only. On the restored tree, use this adjudication for T1. The original reviewer transcript and `independentRecordsRecheck.limit` are unchanged.

## Scope and limits

- Records-only correction.
- No learner content, stroke assets, tracker payload or checker logic changed.
- The independent content reviewer did not recheck this records-only correction. The qualification on the source acceptance is unchanged.
