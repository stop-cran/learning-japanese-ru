# W37 independent learner/source review 001

Reviewer: Copilot app native session b3923567-4dda-4a50-9670-7ad03f906fca (project session b6a21297-e583-44b9-b8d6-626438a5c660). Auto model selection; model family not established. No native-speaker claim.

## Snapshot
`ee118424672144d8f68be91d0de0d3c85b215eef`, tree `621039d30e9557a22a178cd74c875b5f7dbaa9b6`; RU base `60abf671…`; fixed EN `d63eadfa…` (immutable local Git objects, no remote archive). Clean worktree; no uncommitted changes. Raw bindings equal the author record: new article 22633 B `d014f02d…3750` (EN blob `d9c782eb`, 15703 B `3f500ecd…e24b`); new set 126530 B `7af3f64b…4acf` (EN blob `47397f98`, 106137 B `c8697062…0e2`); owners `0a81196b…` (base `2473f658…`), `bd896484…` (base `31642089…`), `7cf10e11…` (base `1920f305…`), connected-text set `d17467b9…` (base `12603086…`). Span registry is `{"grammar/correction-contrast-connectives.json": []}`.

## Scope actually read
- New article: all 225 RU lines beside all 233 EN lines. Mechanical: 340 Japanese runs equal in order, 38 Japanese example lines identical, 16 headings at identical levels, 3 kept local links and 8 Bunpro URLs in source order. The five omitted destinations are plain «Тема «…»» bullets (L202–204, 208–209); L149 (EN 155–156) is presence-neutral.
- New set: all 31 N3 exercises — prompt, cue, evidence, explanation, all 62 option rationales, all 221 glosses beside their EN glosses; 8 construction labels, 4 relationship labels, 4 group labels with their 8 facet labels, and 3 internal next reasons. Mechanical: 0 differences from EN outside translated fields; every span's offsets/text/reading/headword equal EN; no `word`, no extra-correct branch, empty `requires`; canonical UTF-8, indent 2, final LF.
- Bounded owners: base→head diffs are exactly two next insertions (EN index 1, importance 1; reasons read in group context) and three literal wraps of the registered labels.
- Author decisions were read only after my first pass and were not used as evidence for my verdicts; a complete re-read of every per-exercise narrative is not claimed.
- All 8 Bunpro pages fetched 2026-12-12 (level and summary sections): N3 for seven points, それに N4, matching article L13.

## Verdicts
- Japanese/source correctness: **NEEDS FIX** (F1, article fidelity). Japanese prompts, answers, accepted forms and examples are unchanged and read as natural to this reviewer; native naturalness **UNVERIFIED**, as the source itself states. Four low-severity source observations are kept in private owner notes; none is an RU defect.
- Coverage: **CLEAN** — every scoped object, field, span, next entry, link disposition and restoration matches the controls.
- Russian comprehensibility: **NEEDS FIX** (F1).

## Findings
**F1 — moderate; source fidelity + Russian comprehensibility; `articles/correction-and-contrast-connectives.md:146–147` (EN 151–153).**
The source says that with drawbacks and advantages (高い代わりに質がいい), "both can be heard, so the practice avoids that use when it contrasts the two". "The two" is the 一方で/代わりに pair, so "both" means that both connectives occur in that use. The Russian has «можно услышать оба прочтения, поэтому в заданиях такое употребление избегается там, где они противопоставляются». «оба прочтения» names two interpretations, not two expressions, so the overlap of 一方で with 代わりに is lost. «они» most readily attaches to «прочтения» or to «недостатки и достоинства», not to the connectives. This weakens the qualification that keeps the 一方で/代わりに test from being absolute. Fix, for example: «При сопоставлении недостатка и достоинства (高い代わりに質がいい, たかい かわりに しつが いい, «дорого, но взамен качество хорошее») можно услышать и 一方で, и 代わりに, поэтому в заданиях, где эти два выражения противопоставляются, такое употребление не используется.» The fix touches the article only, with no set, cue, span or context-hash change. Confidence: high on the source referent; medium-high on the effect on learners.

## Audit notes (no defect)
- Cues: partitions 8/10/7/6, no singleton, each with two primary keys. Prefixes «Определите функцию» and «Вставьте только ». Every Japanese label, reading and variant follows source order, including the definitions after the first sentence. 否定/言い換え and 逆/比較 are defined symmetrically. The insertion cues list both options and every accepted spelling (一方, いっぽうで, いっぽう; かわりに, 替わりに; 尤も). No cue switches operation.
- Disclosure: the pre-answer `translation` holds only the cue. Full Russian renderings appear only after the answer («Перевод: …»). With options hidden or shown, single and combined hints give lexical context but never name a label, the connective, or the replaced/limited relation. ほう «сторона (в сравнении)» in two むしろ items mirrors the visible より…ほうが. All 62 rationales keep the source «Подходит» / «Не подходит» direction, and rejections are contextual. Each insertion foil is ruled out by printed context, e.g. 家賃も, 昼も夜も…勉強も, a park visit that did not happen, いつも混んでいる versus a weekday-morning exception.
- Article: the five plain related-topic bullets and L149 make no availability claim. L218 drops "practice elsewhere" neutrally. The language-neutral replacement at L4 adds no Russian-only claim.
- Owners: «Повторите かえって в сопоставлении с むしろ.» and «Повторите 一方で и 代わりに в отдельных предложениях.» are faithful; the second correctly contrasts with the neighbouring connected-text entry «Продолжите с 一方で и 代わりに в тексте.»
- Priming and order (source-inherited, also recorded by the author): 16 items appear solved verbatim in the article (18 counting near matches), and primary keys come in blocks in authored order. The set is not 31 independent transfer tests.

## Vocabulary
A proposal covering all 31 contexts is delivered with complete ordered segmentations. All 221 spans are retained unchanged (no addition or removal, nothing for #195). There are 395 exclusions: punctuation, function words and grammar-target. Tested connectives in the sentence and in quotes, and the blanks, are grammar-target. The unglossed answer-bearing もう (garden-hobby) and まだ (newspaper-dictionary) are also grammar-target. A simulated apply in an isolated copy gave 523/523 pilot, with the old 492 records and the envelope equal and the set bytes unchanged. F1 does not touch set contexts, but this delivery is **not acceptance** of the snapshot; I will reconfirm every hash on the corrected head.

## Optional (not required)
- O1 article:50 and set:407 (cold-painful explanation): «не столько холодным, сколько болезненным» → «от ветра было не столько холодно, сколько больно».
- O2 article:167: ただし «для исключений из правила» narrows EN "for exceptions and rules" → «для исключений и условий в правилах».
- O3 article:80–81: «его собирались сделать полезным, а стало хуже» → «оно должно было помочь, а сделало хуже»; «зачины» → «вводные обороты». article:100: «могут оказаться близко» → «могут сближаться по смыслу».
- O4 article:65: «пожалуй, даже» (EN "if anything") → «скорее даже».
- O5 article:182–183: «Толкает ли оно в ту же сторону» → «Продолжает ли оно мысль в ту же сторону».
- O6 set:155 (sugar-salt evidence): «белую добавку к еде» → «одну белую приправу за другую».
- O7 set:1175 (sunday-home): したい «делать; здесь — хотеть» → «…хотеть (сделать)». A gloss edit changes the vocabulary bytes and would need a re-issued proposal row.
- O8 article:204: the transliterated topic name «Кото, вакэ» is opaque to a learner; «こと, わけ и формальные существительные» is clearer.

## Limits
- Reader, app and device behaviour was not exercised. Evidence and explanation are treated as post-answer per the format contract.
- Native naturalness, learning effectiveness and any device visibility are not claimed. Bunpro pages were read for levels and summaries only.
- Commands: closure check exit 0 (`errors: []`); `test_w37_closure` 11 tests OK; `validate.py` exit 0 (0 errors); live vocabulary `check` exit 1 (31 expected missing records, 492/492); simulated `apply`/`check --require-complete` exit 0. The full unittest suite was not run. One simulation helper failed: an archive extraction silently omitted files, so the first simulated run failed on missing inputs; it was rebuilt from the clean worktree plus Git-object tool/inventory copies and rerun. One oversized command output was auto-saved by the tool and deleted; the data was re-read in smaller ranges.
- Unrelated accepted text in the four owners was not re-reviewed.
