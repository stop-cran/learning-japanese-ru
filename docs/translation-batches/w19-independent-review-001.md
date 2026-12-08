# W19 independent learner-content review, 2026-12-07

Public summary of the single read-only native nested reviewer's initial review. Snapshot: RU `3a3f43901664e3049443606e000881483525933c`, which contains the learner commit `b6144b3c19d8cba7d2e151785da55ae975457462` (both new articles, both new exercise sets, the [scope record](w19-grammar-scope.json), the listing-article reconciliation and the manifest); the later commits `b037b974874d0f3f3c86925a2bac2d3168a2d244`, `c85207294e68740814fcd17b5e4be7e67ed913c8`, `df37a679dac000de132ce89b44a5e47fc9dfe289` and `3a3f43901664e3049443606e000881483525933c` change only the [listing edit register](w19-listing-reconciliation-edits.json), the W19 checker and its tests, the closure candidate and the author validation record. Base: `0816548a1fdd8c7cda256a8afe8b308f16cd02ce`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes every correction. The author's response is in the [resolution](w19-review-resolution-001.md).

The reviewer, a native nested app session named “W19 content review”, read the snapshot in its own worktree and compared it only with immutable English Git objects at the target. The app's Auto mode selected the model, so this record does not attribute the report to a model or family. It made no tracked edit, ledger acceptance or public review. Its only side effects were the untracked vocabulary proposal and a gitignored `tools/__pycache__`. Line numbers below are at the snapshot.

## Scope actually read

- **Articles:** `articles/japanese-adjective-foundations.md`, `articles/japanese-verb-foundations.md` and the whole reconciled `articles/japanese-listing-and-examples.md`, including the reconciled lines 164, 342–343 and 438–439, the anchorless link decision and the planned adaptations.
- **Exercise sets:** all 22 exercises of `grammar/n5-adjective-foundations.json` and all 41 of `grammar/n5-verb-foundations.json`: prompts, choices, accepted answers, explanations, option rationales, translations, link labels and Japanese source strings, and the group `next` entries kept or dropped by the scope record.
- **Vocabulary:** all 139 spans (43 and 96) read in their Russian exercise context; text, reading and headword compared with English.
- **Terminology:** checked against `grammar/n5-foundation-connections.json`, the listing article and the scope record's glossary.

## Verdicts

| Facet | Verdict |
|---|---|
| Japanese correctness | CLEAN |
| Declared coverage | CLEAN |
| Russian comprehensibility | CLEAN (optional polish only) |
| Vocabulary review proposal | COMPLETE: 63 entries, not applied by the reviewer |

CLEAN is not a native-speaker or learning-effectiveness certification.

## Findings

None requiring a fix. The reviewer found that forms, tense, polarity, politeness, conjugation, roles and contrasts match English in all 63 exercises, that every accepted answer and option matches English, and that no pre-answer translation, instruction or vocabulary hint discloses an answer. No span has a word link, as in English.

## Optional points

- **O1:** `grammar/n5-adjective-foundations.json:493` (n5-adjective-cheap-polite) translates the 安い predicate as «Этот хлеб недорогой», while the scope glossary and the other predicate uses (:275, :383) use «дешёвый»; the article's «стать … недорогим» (`articles/japanese-adjective-foundations.md:101`) is likewise acceptable. Stylistic consistency only.
- **O2:** `articles/japanese-verb-foundations.md:104` says «… пешком …» where `articles/japanese-listing-and-examples.md:504` and n5-foundation-connections omit it; both renderings are correct.
- **O3:** the あの gloss «тот (вдали)» is narrow for remembered or anaphoric referents in adjective exercises 7, 12, 17 and 19; harmless at N5, and keeping it unlinked is correct.
- **O4:** the pre-answer translations of verb meaning exercises 37–40 show tense, as in English; the visible time word already decides the interpretation, so this is an observation, not a leak.
- **O5:** style only: adjective lines 1035 and 927 are accurate for よくなかった and よくない.

## Limits stated in the report

- No external dictionary or corpus fetch; Japanese was verified by English parity and repository evidence only.
- No reader, device or Android check. The model family is not asserted beyond the session.

The report below is the text the reviewer sent, as received. It sits in a fenced text block, so GitHub shows it as sent instead of rendering it as Markdown; the fence lines are not part of the text. It contains no local path and nothing is replaced. It is 6,413 UTF-8 bytes with LF line ends and no final newline (SHA-256 `c464d2ae881f21f835d18d9f5aecbc2e158dc5d8a31bde1900b7c1ca5b42b46e`).

````text
W19 independent read-only learner-content review: report

Snapshot: RU 3a3f43901664e3049443606e000881483525933c. HEAD is verified and the tree is clean apart from the proposal described below. I compared only against the immutable EN Git objects at d63eadfadc0f2615c8266870c5c8a3d61ddf273f, using git show. I did no fetch or checkout, changed no EN tree and did not touch Android.

Scope (all read in full):
- articles/japanese-adjective-foundations.md
- articles/japanese-verb-foundations.md
- the whole reconciled articles/japanese-listing-and-examples.md
- grammar/n5-adjective-foundations.json: 22 exercises, 43 vocabulary spans
- grammar/n5-verb-foundations.json: 41 exercises, 96 spans

For every exercise I read the prompt, choices, acceptedAnswers, explanations and rationales, translations, link labels, Japanese source strings, and all 139 spans in context. I checked terminology against grammar/n5-foundation-connections.json and the listing article, and the scope rules against docs/translation-batches/w19-grammar-scope.json.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN (optional polish only).

Findings: none requiring a fix.
- Japanese forms, tense, polarity, politeness, conjugation, roles and contrasts match EN in all 63 exercises:
  - adjective い/な forms, including いい→よかった/よくない;
  - verb te group (exercises 21–34): って/んで/いて/いで/して, 行って, 来て, して;
  - the episode exercises (35–36) and meaning exercises (37–40) are faithful.
  - Every acceptedAnswer and option matches EN.
- No answer is disclosed in the pre-answer translations or instructions, or in any of the 139 hints. No span has a word link (same as EN), so no card example can leak the target.
- All 139 spans are byte-identical to EN in text, reading and headword, and the glosses are accurate in their actual contexts. In te-come (verb 33), 勉強します uses headword 勉強 with a verb gloss; this matches EN and is acceptable.

Optional (no learner harm; editorial choices):
1. Terminology consistency, adj 8 n5-adjective-cheap-polite, grammar/n5-adjective-foundations.json:493.
   - The translation is «Этот хлеб недорогой». The scope glossary (w19-grammar-scope.json:563) prefers «дешёвый/дёшево» for predicates, and adj :275 «была дешёвой» and :383 «было не дешёвым» follow it.
   - The Russian is natural. Consider «Этот хлеб дешёвый» for uniformity; the article's «стать … недорогим» (japanese-adjective-foundations.md:101) is likewise acceptable.
   - High confidence that this is a stylistic inconsistency only.
2. Cross-file consistency: japanese-verb-foundations.md:104 says «Я дошёл до станции пешком и сел на поезд», while japanese-listing-and-examples.md:504 and n5-foundation-connections say «Я дошёл до станции и сел на поезд». Both are correct, since 歩いて is either stated with «пешком» or implied. Unify if desired.
3. The あの gloss «тот (вдали)» (EN "that over there") is narrow for remembered or anaphoric referents: adj 7 (:437, hotel), adj 12 (dog), adj 17 (shop), adj 19 (hotel).
   - It is harmless at N5; an optional alternative is «тот (вдали; известный обоим)».
   - Keeping it unlinked is correct: words/あの.md is the interjection card.
4. Meaning exercises 37–40 (verb :2115, :2164, :2213, :2262): the pre-answer Russian translations already show tense («читаю» vs «напишу/поеду»). EN does the same, and the visible time word (毎晩/明日/来週…) already decides the interpretation, so this is an observation, not a leak.
5. Style: adj :1035 «Вчерашняя еда не была хорошей» is slightly stilted but accurate for よくなかった, so no change is needed. adj :927 «Эта ручка не хорошая» is acceptable.

Article notes (non-findings):
- The flattened topic labels and the anchorless listing link are documented decisions (anchorDecision "no-anchor").
- «студент → был студентом» is a planned adaptation.
- Reconciled listing lines 164, 342–343 and 438–439 are correct.
- The dropped next links are planned: the adjective group and the verb te group have next: [], and the finite group keeps next with a translated reason.
- The adj 0–1 boilerplate «Полное простое утвердительное сказуемое с な-прилагательным включает だ» matches EN.

Vocabulary proposal: COMPLETE. w19-review-proposal.json is READY at the repository root, untracked and not committed. All 139 spans were individually read and reviewed in context.
- 63 entries, each with file and exerciseId.
- contextSha256 recomputed with context_hash from tools/grammar_vocabulary.py on the current RU exercises.
- Full segment lists that reproduce each prompt exactly, with concise notes per exercise.
- Reviewer: "Copilot session 2bbe92fd-f203-4dd6-97c3-a00b43163204 (independent W19 learner-content review)".

I validated it read-only with repository code; apply was NOT run:
- All 63 context hashes match.
- annotations() output equals the current vocabulary for 63 of 63.
- vocabulary_problems() reports 0 problems.
- Spans and exclusions are contiguous over every prompt, and every ____ is grammar-target.

Exclusions used:
- ____ (×63) is grammar-target.
- The quoted 読みます/歩きます/書きます/行きます in the meaning exercises are grammar-target and unglossed, as in EN.
- Particles は/を/に/が/の/で/と are function, and です is function per Pilot B practice.
- 。、「」→ are punctuation.

Limits:
- No external dictionary or corpus fetch; Japanese was verified by EN parity and repository evidence only.
- No reader, device or Android check.
- Model family is not asserted beyond the session ID.
- The proposal was not applied.
- Workspace side effect: importing tools during generation created the gitignored tools/__pycache__/{grammar_vocabulary,validate_grammar_vocabulary}.cpython-313.pyc, with the same timestamp as the proposal write. git status shows only "?? w19-review-proposal.json". I did not delete the cache, to avoid further workspace changes; remove it if desired.

Waiting for coordination; no further action taken.
````
