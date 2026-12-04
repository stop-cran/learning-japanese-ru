# B257 (words batch 96) — W2 independent recheck 001

Date: 2026-12-04. Wave W2 of [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7), ticket [#145](https://github.com/stop-cran/learning-japanese-ru/issues/145).
Reviewer: the same native nested read-only app session as [review 001](257-words-batch-96-w2-independent-review-001.md) ("B257 W2 independent review"); the underlying model was selected by Auto mode and is not identified.
Recheck target: RU `a41c5e30c3f20b7932c6e7eec3aa3162d20aa8dc`, which follows review 001's snapshot `ec8403d7` by `00c198ef` (bytecode removal) and `a41c5e30` (review fixes). The report below is reproduced as returned.

## Report

Snapshot: RU a41c5e30c3f20b7932c6e7eec3aa3162d20aa8dc (local branch romanko-microsoft-w2-b257-recovery-145). The delta since my snapshot ec8403d7 is two commits: 00c198ef and a41c5e30, both signed G with key 9D94B9D311BD26A7. No uncommitted changes. EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f. Reviewer model: unavailable (Auto mode).

Scope (recheck): the full diff ec8403d7..a41c5e30, which touches 7 files: manifest.json, two deleted tools/__pycache__/*.pyc, and one line each in words/下旬.md, 写る.md, 日の出.md and 映す.md. I compared each changed line with the corresponding EN d63eadf line. The 32 other learner files in scope are byte-unchanged since ec8403d7 (diff --stat), so my earlier reading of them stands.
Mechanical checks on a fresh full scratch checkout of a41c5e30:
- python -X utf8 -B tools/validate.py printed "0 error(s)", exit 0.
- tools/build_manifest.py printed "manifest.json: 5829 files incl. 3 images, 2 scene catalogs, 0 listening passages, 0 curriculum catalogs, 0 listening tasks, version 128552be0a916cc1". The regenerated file is byte-identical to the committed manifest.json (SHA256 D419A895…DCB7F for both).
- The SHA256 of each of the four changed cards equals its manifest entry.
- git ls-tree a41c5e30 contains no __pycache__ or .pyc paths.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN.

Findings:
1. words/日の出.md:9 quiz pair. Status: resolved.
   - quiz_exclusions changed from [昇る] to [昇る, 夜明け, 明け方], so 日の出 now has direct pairs with 夜明け «рассвет; утренняя заря» and 明け方 «время около рассвета».
   - Both targets exist at a41c5e30. Their own front matter is unchanged (夜明け has no list; 明け方 has [夜明け, 朝]); the pairs are symmetric, so one side is enough.
   - The existing 明け方–夜明け pair now completes an explicit, directly justified triangle. Nothing relies on transitive closure.
   - This is an RU-only addition beyond EN, which has no quiz_exclusions on 日の出. It is the safe direction, and the reason is RU-specific: «рассвет» covers the moment the sun appears.
   - No regression: the title, body and links are unchanged.

Optional items from the first report:
- 写る:17 resolved. «…отмечается が, а сама фотография может отмечаться に» now matches EN "the photograph can take に". The が rule stays firm, and the examples on lines 19 and 34 (写真の右側に…, 花が写真に写る) remain consistent with it.
- 映す:19 resolved. «Я посмотрелся в зеркало (букв. «отразил своё лицо в зеркале»)» is natural Russian. The literal gloss keeps the mapping to を = what is reflected and に = surface, which line 16 teaches («に — поверхность: экран или зеркало»). That literal gloss matches EN "I reflected my face in the mirror". The Japanese is unchanged.
- 下旬:35 resolved. «四月下旬 не означает конец года или последние десять дней любого произвольного периода» keeps EN's two points: it is not about the year, and not about an arbitrary period. It drops only the English "last third" wording, which no longer clashes with the RU title «последняя декада». Lines 36–37 are unchanged and still consistent.
- Removing the .pyc files is resolved. 00c198ef deletes exactly those two files, and the head contains no others.
- kanji/明: 夜明け is still plain text. The author declined this as pre-existing and outside the diff. I accept that: it was optional, it is not a defect in this batch, and the validator does not require the link. It remains a possible future navigation nicety.
- No other optional items were raised; 早口 and the earlier notes needed no action.

Optional: none new.

Limits:
- I did not reread the whole files; I reviewed only the changed lines plus the surrounding sections they interact with (日の出 front matter and line 32; 写る lines 17–19 and 34; 映す lines 16–19; 下旬 lines 34–37).
- One docs file (docs/translation-batches/091-…-semantic-freeze-001.json) could not be materialized in the scratch checkout because of the Windows path length. It is developer docs, not runtime content, and the validator passed without it.
- I did not run check_content_budget.py; the change is 4 one-line text edits, 2 deletions and the manifest.
- The first report's limits still apply: no app or device quiz run, no native-speaker check, and most JMdict entry numbers not re-verified.
