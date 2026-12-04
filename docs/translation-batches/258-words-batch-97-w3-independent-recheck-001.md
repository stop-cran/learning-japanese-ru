# B258 (words batch 97) — W3 independent recheck 001

Date: 2026-12-04. Wave W3 of [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7), ticket [#147](https://github.com/stop-cran/learning-japanese-ru/issues/147).
Reviewer: the same native nested read-only app session as [review 001](258-words-batch-97-w3-independent-review-001.md) ("B258 W3 independent review"); the underlying model was selected by Auto mode and is not identified.
Recheck target: RU `a8b14662d0fe40cbb2a8352688be368b69a23058` (review fixes), which follows review 001's snapshot `90e03b9f`. The report below is reproduced as returned.

## Report

Snapshot: RU stop-cran/learning-japanese-ru a8b14662d0fe40cbb2a8352688be368b69a23058 (PR #148 head, signature G; its parent is the previously reviewed 90e03b9f0965e576eeae70efad5a225d547c5f05; base 97c87fcfeb0ca44516dee35ab433cda5479721d2). EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f, read through Git objects only. Uncommitted changes: none (RU worktree untouched, still detached at 90e03b9f, 0 porcelain lines). Reviewer model: unavailable (Auto mode).

Scope (delta recheck only):
- Read `git diff 90e03b9f a8b14662` in full: 5 files, +31/-31 (words/方程式.md, words/敬語.md, manifest.json, the reconciliation md, the intake JSON).
- Materialized a8b14662 read-only into a temp directory with a temporary index and checkout-index, because git archive omits tools/ and docs/ (export-ignore). The temp tree had 8433 files, equal to ls-tree, and was deleted afterwards. In that temp tree:
  - `python -X utf8 -B tools/validate.py` printed "0 error(s)", exit code 0.
  - tools/build_manifest.py reproduced manifest.json byte-for-byte (sha256 b1ac84ab..., version 0063d93a9c399f49).
- Checked the intake against a8b14662 bytes and Git blob IDs (all 41 payloads); checked the reconciliation table hash prefixes (all 41 rows).
- Re-swept every RU word title containing «формул»/«уравнен» (4393 titles) and 方程式's quiz_exclusions.
No whole-batch re-review.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN

Findings:
1. 方程式 title (words/方程式.md:4, :12): RESOLVED.
   - The title and heading now read «уравнение; формула», matching EN "equation; formula".
   - The figurative sense stays in the body (lines 38-42), with «формула успеха» correctly attached to 成功の方程式 at line 39.
   - No regression: front matter is otherwise unchanged, and the intake metadataDifferences entry now records the same final title.
2. Progress-frame wording (reconciliation md, Progress frame): RESOLVED.
   - The text now says that at candidate stage the progress file is unchanged and still reports B257 (content version 128552be0a916cc1), with no source progress promoted, and that it is regenerated at acceptance.
   - This matches the snapshot: docs/translation-progress.json is untouched in 97c87fcf..a8b14662. It is also consistent with the intake ("No source progress promoted at candidate stage").

Regression and accuracy checks (no defect):
- words/敬語.md:20: the translation now ends «召し上がる（めしあがる）». It matches the Japanese example on the same line and the card's full-width parenthesis style; the Japanese line is unchanged.
- Intake vs a8b14662 bytes:
  - All 41 payloads: candidateGitBlob equals `git rev-parse a8b14662:<path>`, and candidateRawSha256 equals sha256 of the blob. This includes the new 敬語 dc4886ea / a859dcaa... and 方程式 30486993 / 6b1e7607....
  - candidateValidation.manifestRawSha256 b1ac84ab... equals sha256 of a8b14662:manifest.json.
  - contentVersion 0063d93a9c399f49 matches the manifest.
  - No stale 8505d983 or old blob/sha values remain in the intake.
- Reconciliation:
  - Line 10 (128552be0a916cc1 → 0063d93a9c399f49; first candidate 90e03b9f had 8505d983afef6aef; 5824 → 5854) is accurate. The manifest has 5854 file keys.
  - All 41 table hash prefixes, including the updated 敬語 a859dcaacfc65123 and 方程式 6b1e7607e6e1af4c, equal the first 16 hex characters of the raw sha256 at a8b14662.
- Manifest: every file hash matches the a8b14662 Git blob, either raw or LF-normalized (strokes/*.json are stored with CRLF and hashed LF-normalized; this is pre-existing and outside the delta). A rebuild is byte-identical.
- 方程式 quiz_exclusions [式, 公式, 型, 方法, 仕方, 手段, 法, 様, 道, 方] are unchanged and identical to EN. They still fit the narrower title:
  - The only exact shared label «формула» is with 式 «церемония; формула» and 公式 «официальный; формула»; both are direct pairs (symmetric by contract).
  - The other targets guard the body's figurative "way/method" sense. Keeping them only shrinks the distractor pool and is harmless.
  - Other titles: あてはめる «подставлять (в формулу)» and 用語 «формулировка» share only a token, are semantically distinct, and need no pair.
- Declined optional items (gender variation, 敷く:25, 文体) remain optional; they are not defects.

Optional: none new.

Limits:
- The validator and manifest rebuild ran on a temp materialization of a8b14662, not a checkout. The temp tree's bytes equal the Git blobs for all 41 payloads.
- The intake's run timestamps and merged-output hashes record the author's runs; they were not reproduced byte-for-byte, though my own validate and build_manifest results agree.
- The full test suite and the content-budget check were not rerun.
- No app or device quiz run.
