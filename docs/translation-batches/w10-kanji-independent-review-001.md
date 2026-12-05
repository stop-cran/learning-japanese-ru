# W10 — initial independent review of the kanji candidate

A native nested reviewer session (app session `4bea0c8b-b425-4e84-a242-04d503c46977`, "W10 independent content review", read-only, started by the W10 author for this wave only) returned this report on 2026-12-05 for the signed candidate `b2305703`. It covers the 34 new kanji lessons and their strokes, the 27 Russian-only exclusion pairs and 23 replacement distractors, the 23 whole reconciliations, the 12 restoration lessons, the 63 wrapper-only closure words (through its own mechanical proof), a whole-tree inbound link scan, the validation commands, and the reconciliation record with its proposed ledger omission delta, as they stand in that commit. It does not cover later commits: the first author validation record (`f09cf98f9`), the edits and records added with the [review resolution](w10-kanji-review-resolution-001.md), or the acceptance metadata (reviewed-source record, tracking and progress) added later. The report says Auto mode selected its model and it cannot attest which model produced it; do not count it as any specific model or family. Some Markdown renderers hide the angle-bracket placeholders `<k>` and `<temp>` in the text below; the stored bytes keep them. Its text below is the delivered message, unchanged; the dispositions are in the [review resolution](w10-kanji-review-resolution-001.md).

W10 independent content review 001 — read-only

Snapshot: b23057036dc87a95c031ce0516420c32d18db1b5 (own worktree, detached, git status clean, no uncommitted changes). RU base 0d2a21d268687a5ecb7dc62acc0657e8adb1a287. EN target d63eadfadc0f2615c8266870c5c8a3d61ddf273f, read only through git objects with CRLF normalized; no EN checkout was touched.

Scope (whole learner-facing bytes, not just diffs):
A. All 34 cohort lessons read line by line against the EN blob of the same path: titles, meanings, readings tables, explanations, examples and their translations, mnemonics, and the inline-Japanese format. My script diffed the front matter: besides title, quiz_exclusions, distractors and quiz-reading narrowing, every field equals EN. Exclusions: 68 kept, 31 deferred (none of the 31 targets exists in RU), 27 RU-only. Distractors: 23 replaced. Quiz-reading narrowing: 催 quizKunyomi→[], 勧 quizOnyomi→[], 阪 both→[]; this is justified because the supporting words (e.g. 大阪, 阪神) are absent. strokes/<k>.json: all 34 byte-identical to EN raw blobs.
B. All 27 RU-only pairs judged against the current RU titles of both cards, as direct pairs only. This includes the author-flagged 総–全, 貨–金, 課–科/局, 象–体/像, and 床–性 («пол»). A script scanned exact shared title segments between the 34 new titles and all RU kanji titles; every overlap is covered by a direct exclusion. The 23 replacement distractors are present in RU, do not overlap in meaning, and are plausible shape neighbours.
C. All 23 reconciled words read in full, including unchanged prose, against EN d63eadf. Base→candidate diff compared with the EN delta from the recorded sourceCommit 6af98cb to d63eadf: the EN delta is only link wrappers (plus 勧める quiz_exclusions [推薦, 提案], which RU already had), and RU follows it. Deferred 促 筆 薦 案 序 (and 鷹) stay plain text.
D. 12 restoration kanji, checked with my own script against base bytes.
- Restored exclusions are exactly the 27 W8 pairs, all present in EN.
- 布 distractors → [市, 師, 希], equal to EN. 線 → [紙, 総, 絵]: EN has 泉, which is absent in RU.
- 25 link wrappers were added; per-destination cohort link counts equal EN on all 12 cards.
- Prose edits are also present; see Finding 2.
E. 63 wrapper-only words (my own script, independent of the author checker): stripping the added cohort [x](../kanji/x.md) wrappers reproduces exact base bytes on 63/63. No base copy already had a cohort link. Per-destination counts equal EN, and each label equals its destination.
Whole-tree inbound scan: every RU .md/.json outside docs/, tools/ and .github/, excluding the cohort lessons themselves (those were covered in A). 95 cards have an EN target that links a cohort lesson (86 words + 9 restoration kanji). Their RU per-destination link counts equal EN on all 95, and 0 RU cards link a cohort lesson that EN does not. manifest.json matched my regex only as a path list and is not a link.
F. Commands:
- `python -X utf8 -B tools\validate.py`: exit 0, "0 error(s)".
- unittest discover: "Ran 146 tests … OK".
- check_content_budget: exit 0. Files 6198, entries 6207, retainedBytes 18169150, inflatedBytes 18187314, localZipBytes 9071758.
- build_manifest: "6189 files … version 08bf19502b1a0372"; `git diff --exit-code manifest.json` returned 0.
- w10-closure-check.py --output <temp>: exit 0, output byte-identical to the committed w10-kanji-intake.json.
Reconciliation record: read in full and its counts checked. They match the intake summary and my own scripts, except Finding 1. I recomputed the omission accounting independently from the trees.

Verdicts:
- correctness: CLEAN (learner-facing content)
- coverage: CLEAN (closure, links, exclusions and distractors complete for the declared scope)
- Russian comprehensibility: CLEAN
- reconciliation record accuracy: NEEDS FIX (2 low-severity documentation findings below; neither is learner-facing)

Findings:
1. Low; record accuracy; docs/translation-batches/w10-kanji-reconciliation.md:192.
- Defect: the line says "Total omittedOptionalLinks entries: 538 → 583", but the stated components give 538 − 32 + 16 + 71 = 593.
- Evidence: base docs/translation-tracking.json has 538 omittedOptionalLinks entries. My independent recomputation treated EN-target link destinations absent from the candidate tree as per-card sets and compared them with base entries. It reproduces exactly the 32 removals (25 kanji + 7 words) and 16 additions listed at lines 194–200, plus 71 new-lesson entries. So the components are right and only the total is miscomputed. omittedQuizExclusions 27 − 27 + 31 = 31 is correct.
- Consequence: the wrong total would carry into the ledger update if copied.
- Fix: 583 → 593, or re-derive after the ledger update.
- Confidence: high.
2. Low; record completeness; same file:135–140 (Restorations).
- Defect: the section lists the restored pairs, distractors and 25 wrappers, and says "their other omissions are unchanged". It does not disclose that learner-facing rationale prose was rewritten in 10 lessons (仮 房 挙 整 敷 斉 斜 献 脈 遣):
  - «Доступные здесь … исключены …; X пока отсутствует» → «Все три/Все они исключены из совместного показа в вариантах ответа.»;
  - 挙 adds «Эти три знака исключены из вариантов ответа друг друга.»;
  - 脈 «Поэтому эти карточки исключены из вариантов ответа на значение.»;
  - 遣 «Эти девять карточек исключены…»;
  - dash→comma punctuation around newly linked items.
  The dispatch also described D as "only pairs, distractors and wrappers changed".
- The edits themselves are correct and necessary, because the "still absent" claims became false. They follow EN ("The three are kept out of one another's quiz options", "These nine cards…", "…so those cards are excluded from meaning choices"). The counts hold (仮 3, 遣 9; 提–推 is a direct pair declared on 推). Quoted cohort glosses equal the current titles.
- Fix: add one sentence to the record.
- Confidence: high.

Optional (not defects):
- Quoted glosses that differ from current RU titles: contextual and acceptable, but not identical to the titles.
  - kanji: 勧:25 (力), 幣:54 (貨), 推:56 (測 «измерять; оценивать» vs title «измерять; замерять»), 稚:55 (地), 測:46 (則), 溶:22 (容).
  - Pre-existing word prose, where only the wrapper changed: 一致:28, 実施:25, 提出:27, 教授:28, 納得:28, 紙幣:27.
- Possible future direct pairs: 普 «повсеместный; широко распространённый»–布 «ткань; распространять» (shared root распростран-); 揚 «поднимать…»–登 «подниматься; взбираться»; 童 «ребёнок; детский»–幼 «раннее детство; незрелый». None is an exact shared title segment, so they are not required.
- 授業 uses half-width inline readings. This predates the wave, lies outside the delta, and I found no explicit rule against it.

Limits:
- No native-speaker, reader/device, or learning-effectiveness checks.
- External dictionaries were not re-fetched; I accepted the EN-verified Japanese facts where they are unchanged.
- The 挙 «поднимать»/«держать» W8 omission (record line 140) is outside this wave and was not judged.
- Budget and manifest checks ran on the candidate tree only.
- docs/translation-tracking.json is unchanged in the candidate, so I verified the proposed delta, not an applied ledger.
- Auto mode selected the model, so I cannot attest which model produced this report.
