# W23 independent learner-content recheck 002, 2026-12-08

This is the second report of the same single read-only native nested reviewer as [review 001](w23-independent-review-001.md): the app session named “W23 content review” (Copilot session `88dc8166-9f00-4d25-9b14-2793a91ec0a8`). Snapshot: RU `df46ea3828bfa51ba897078f0ab5879f9e2f0e76`, the candidate that [resolution 001](w23-review-resolution-001.md) describes. Base `ce67f536b1c516fc95dd5fa5425e95dd1d67abbe`; EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The author asked for the recheck at 2026-12-08T19:49:20Z. The author's response to the new findings R1, R2 and R4 is in [resolution 002](w23-review-resolution-002.md).

Attribution: the report's last limit notes that proposal 001 names the reviewer as session `bd66d459-…`. The app reports `bd66d459-c2ae-438c-ad8e-d3959b122806` as the project session ID of this same reviewer session, whose Copilot session ID is `88dc8166-9f00-4d25-9b14-2793a91ec0a8`. Both IDs name one reviewer; there was no second reviewer. The session ran with no model override, so it used the author's Auto selection; the report says “model unknown”, and this record attributes it to no model or family.

Its vocabulary proposal stayed untracked in the reviewer's worktree: `w23-review-proposal-002.json`, 60 entries, 65,658 bytes, SHA-256 `c94f0fe67cd62b8c571f071bf30c4a3a1289207e1153294288a6c492d77f174d`. It matches the snapshot. The R1 change alters the context of compound-necessary-case and compound-dangerous-case, so the proposal is not applied; a successor proposal is needed.

In the report, `C` and `N` are the two sets, numbered from zero; line numbers are at the snapshot. A local path is shown as `[local temporary path]`.

## Report (verbatim)

```text
Snapshot: RU df46ea3828bfa51ba897078f0ab5879f9e2f0e76 (signed, pushed), read only as Git objects; no uncommitted changes included. Compared with 436c224e and EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f; RU cards read at base ce67f536 (words/ and kanji/ are byte-identical between ce67f536 and df46ea38: empty diff). My untracked proposals 001/002 are not part of the snapshot.

Scope: w23-review-resolution-001.md; the scope-record and article diffs; all 37 changed exercises read in full, in authored order, choices hidden then shown, against EN and against their neighbours: compound-relations 0-5, 16-19, 21-25, 28, 29, 32-35, 38-42, 44 (27); n5-foundation-particles 0-3, 6-11 (10). The 23 unchanged exercises were checked by fresh context hash and against my 001 notes, not reread line by line. W23 checker run at --revision df46ea38.

Verdicts: correctness CLEAN; coverage NEEDS FIX (low, record-only: R2, R4); Russian comprehensibility NEEDS FIX (low: R1); disclosure CLEAN within the documented fixed-order and EN-inherited limitations; word links CLEAN (124 audited, 105 kept, 19 omitted = 9 reveal + 8 analogous + 2 UNVERIFIED; matches files and scope); vocabulary CLEAN.

Findings:
(1) Status of review 001:
- F1 resolved. C18/C19 (teacher-/plan-shared-topic) describe two compound particles after the noun or noun-phrase object without naming any form; について/に関して/のことを appear only after answering. Choice mode (について/にとって/に対して) still tests the family.
- F2 resolved. N8-N11 give only 渡る/歩く/出る/降りる with readings; the sense is in «Перевод: …». EN-inherited residual in N10/N11, see Limits.
- F3 partially resolved. C34/C35 resolved: the cue gives 遅れます/休みます with reading and sense and asks for the plain affirmative nonpast form; the の warning is post-answer. C32/C33 residual: «связующий элемент из одной каны, а не именное переосмысление» still excludes の against buttons な/の. EN has the same cue; recorded UNVERIFIED; accepted as a documented limitation.
- F4 resolved. 質問 word omitted (local gloss kept); 対象 no longer says «ответная реакция». The 歴史/調べる residual remains UNVERIFIED as recorded.
- F5 resolved. 計画 word omitted in compound-plan-koto-object (record defect R4 only).
- F6 resolved. N6 headword 勉強する; the span matches 勉強します.
- F7 resolved. «именное сказуемое со связкой»; C38-C41 feedback states correctly what こと nominalizes.
- F8 partially resolved. Recorded as fixed-order limitations in plannedAdaptations, not fixed; acceptable as documented (e.g. C0 prints 旅行について before compound-trip-form).
- F9 resolved. Scope distinctions recorded.
- F10 resolved. Rewordings adopted (book cues «книга о …», 話題 definition, article closing note); the 親切 omissions kept as UNVERIFIED precautions are acceptable. The record misquotes the shipped cue (R2).

(2) New findings:
- R1; low; Russian comprehensibility; grammar/compound-relations.json:2559 (compound-necessary-case) and :2599 (compound-dangerous-case), の option rationale «В задании слово явно используется как な-прилагательное, а не как существительное.» After F3 the cue says «прилагательное-определение» and no longer names な; the post-answer rationale uses a third term (other lines use «определение-な-прилагательное»), so one concept has three names within one item. Post-answer only; no disclosure. Fix: «…используется как прилагательное-определение, а не как существительное.» Evidence: those lines vs the cues of the same items. Confidence: medium (terminology consistency, not a factual error).
- R2; low; coverage/record; docs/translation-batches/w23-review-resolution-001.md:28 (F10 row) quotes the cue as «Составьте выражение «книга о школе/об истории», используя семейство 関する», but the shipped cue (compound-relations.json:1553 and :1620) is «Составьте выражение «книга о …» с названным существительным, используя семейство 関する. …». The record misdescribes the bytes it resolves. Fix: quote the shipped text. Confidence: high.
- R4; low; coverage/record; docs/translation-batches/w23-grammar-scope.json:805: compound-plan-koto-object span 0 (計画) has "status": "reveal" with "reveals": null, while its basis (line 806) says the card models "the whole one-character fill", and the other 8 reveal entries name what they reveal. Fix: "reveals": "を". Confidence: high.
- Withdrawn before reporting: a candidate claim that japaneseAdaptations misses the 8 changed explanation paths (C18, C19, C34, C35, N8-N11). The checker register (w23-closure-check.py:27-28, 270-273) records only dropped Japanese runs; these fields only add runs, and nothing is dropped.

(3) Regression check: all 37 changed exercises, hidden and shown, in order. No new formation cue, no pre-answer translation that solves an interpretation item, no new cross-item leak beyond the documented fixed-order pairs, no absence prose. Keys, ids, labels, Japanese prompts and accepted answers unchanged against EN; spans unchanged except the two word removals and one headword. Optional polish from 001 adopted (N lines 66, 115, 164, 214). C38 omits the 学生 link (card 私は学生です) while C40 keeps 先生 (its base card has no です/である example): the asymmetry is justified.

Checker at --revision df46ea38 (extracted to [local temporary path]): without --ledger {"verifiedLedger": false, "decisions": {"author": 3}, "errors": []}, rc 0; with --ledger rc 1, only "ledger record missing" for the 3 W23 paths (expected before closure).

Optional:
- «определение-な-прилагательное» at compound-relations.json:2442, 2509, 2544, 2554, 2584, 2594 could become «прилагательное-определение» together with R1.
- The 話題 definition drops EN "investigated"; fine for Russian, noted only.
- Article «ответная реакция» (lines 3, 38, 80, 164) differs from the set's 対象 definition; C2/C3 post-answer text still says «ответной реакции». Harmonize if wanted.
- C15 note: «напечатанный вопрос/проблему» (lines 1415, 1484) reads slightly odd; «вопрос/проблема из газеты» or similar.
- N10/N11: 出発点 «место или транспорт, которые покидают» plus the glosses «дом»/«автобус» point to departure before the verb is read (EN-inherited).

Limits:
- Android behaviour is from reading main 70159e53, not run on a device; no native-speaker validation.
- EN-inherited cues kept: N7 «частица места действия» points to で; N10/N11 as above; C32/C33 choice-mode residual; C16/C17 in choice mode name the 関する family and only one button (に関する) belongs to it.
- «является студентом/учителем» (C38, C40) naturalness remains UNVERIFIED (post-answer text only).
- Unchanged exercises were not reread beyond 001 and the hash check.
- Attribution: proposal 001 named reviewer session bd66d459-…, which does not match the committed 001 record (88dc8166). Proposal 002 uses 88dc8166, this session.

Vocabulary proposal: w23-review-proposal-002.json (untracked, worktree root), 60 entries (compound-relations 0-47, then n5-foundation-particles 0-11), 65,658 bytes, SHA-256 c94f0fe67cd62b8c571f071bf30c4a3a1289207e1153294288a6c492d77f174d. Reviewer «Copilot session 88dc8166-9f00-4d25-9b14-2793a91ec0a8 (independent W23 learner-content review)». Built from 001 with three corrections (C2 質問 word removed; C21 計画 word removed; N6 headword 勉強する); fresh notes for the 37 changed items, 001 notes kept for the 23 unchanged ones; 60 unique non-empty notes. Verified: all 60 contextSha256 equal fresh recomputations at df46ea38; each segmentation reproduces its prompt with exactly one standalone ["____","grammar-target"]; lexical segments equal the snapshot spans (142, in order); a dry run of the tool's own annotations() plus vocabulary_problems() at df46ea38 gives 0 problems and hints identical to the snapshot for 60/60. Not applied.

Model: model unknown (Auto mode).
```
