# W44 independent learner recheck 002

**Disposition: ACCEPTED-QUALIFIED.** All eight required findings of
[review 001](w44-learner-review-001.md) are resolved at the snapshot below, and the
25 coordinator-approved guards are implemented exactly. The seven declined
pairs remain recorded low qualifications. No new finding. The acceptance
record is [w44-learner-acceptance.json](w44-learner-acceptance.json). No
runtime content was edited.

## Snapshot and boundary

- Reviewed and accepted revision: `df283031a4066723bd87c1a1de5106afe60dba75`; it contains the review-001
  commit `4ecc6e36b77a5bac186603132bdc44cc5b319cc3`.
- Prior review snapshot: `6af3cdc313e136440f8b9640c6beba0642b01ca9`; prior
  author revision `15844b774dfffc69f8f071fcec476e7dd4228244`; result 001 raw
  SHA-256 `5fb5a89a33e4bcf5133b455ce4f1f0829fe4aecb83b7479982dfdecc7395a102`. The
  `GUARD_AMENDMENTS` registry binds this same value.
- Published baseline: `8ded5ad6697db2f3cc88976502a644bb5448be63` (W43 main). From
  `e71a8c32` to `8ded5ad6` no path under `kanji/`, `words/` or `strokes/` changes.
  The 001 title pool and word baselines therefore carry over unchanged.
- Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Reviewer session `e6585832-8504-447e-9b0a-e0403fa183bd`. The reviewer model is
  GitHub Copilot app Auto mode; the concrete model was not identified, so no
  model family may be credited. No delegated reviewers. Included uncommitted
  learner changes: none.

Owner boundary (verbatim): "Please proceed with the full task scope, as
planned. In this particular case, perform additional review only on
regenerated and unverified content, what is already fixed and
reviewer-verified is good to go."

Fresh reading in this pass:
- The full runtime diff `15844b77..df283031`. It touches 19 kanji files (27
  lines changed) and no words or strokes.
- Every changed line, with ±2 lines of context.
- The changed bytes of the decisions, reconciliation, contract, registry and
  tests.
- The 汁 title rescreen.
- 24 wrapper lines, read with ±2 lines of plain `git show` output.

Unchanged lessons, unchanged lines and the remaining 9 placements are carried
from 001 by exact raw SHA-256. Per-path hashes are in
[coverage](w44-learner-recheck-002-coverage.json); dispositions and measurements
are in [result](w44-learner-recheck-002-result.json).

## Facets

| Facet | Verdict | Boundary |
|---|---|---|
| Correctness | CLEAN | All changed sites and the 25 guards; residual frequency questions are qualifications, not defects |
| Coverage | CLEAN | 66 paths, 33 placements, 34 assets; omission totals match the contract |
| Russian comprehensibility | CLEAN | Changed sentences are clear and natural; no bare-label ambiguity left beyond the qualified residuals |
| Japanese-meaning preservation | CLEAN | 揮:34 and 挿:49 now match the source senses and relation |
| Presence neutrality | CLEAN | No changed line claims a card, lesson, quiz or guard is available or unavailable |
| Wrapper placements | CLEAN | 33 of 33: correct target and occurrence; reverse exactly to `8ded5ad6` |
| Guard implementation | CLEAN | 25 values, exact order and positions, prefixes preserved, partners untouched |
| Qualified-guard/residual frequency | UNVERIFIED | Ordinary quiz incidence not measurable from the sources used |

## Finding dispositions

| ID | Status | Evidence at the snapshot |
|---|---|---|
| F1 | resolved | All 18 needed or needed-conservative values implemented exactly. 瀬→席 was declined; it was optional in 001. |
| F2 | resolved | 憲→司 at position 36. |
| F3 | resolved | 揮:34 now reads «взмахивать, орудовать; применять силу, проявлять способности», matching JMdict 振るう and RU:36. The 努/勉 collision is gone. Rescreened against 採, 力, 勢, 精, 才 and 能: not substantiated. |
| F4 | resolved | 浸→沈 at position 2. |
| F5 | resolved (qualified) | 5 pairs guarded: 丹→真, 淡→明, 狂→凝, 操→局, 操→政. The coordinator accepted 6 as residual ambiguity (丹–情, 既–了, 条–事, 条–理, 柄–権, 柄–題), an outcome the 001 correction boundary allowed. |
| F6 | resolved | 憲:53: the math-law sentence was deleted. The 数 sentence keeps the source point. |
| F7 | resolved | 挿:49: «зажимать между» is now given under 挟む (with a link to 挟), and 挿む is another spelling of the same word. The direction is correct. |
| F8 | resolved | 揺:29: the quiz-mechanics residue was removed. The Daijisen and JMdict content is unchanged. |
| O1 | resolved | 惑:48 «Верхняя часть 惑 — 或.» |
| O2 | optional | The 懸 title is kept by coordinator decision. This is not a defect and is not reopened. |
| O3 | resolved | 描:37 «нераскрашенный». |
| O4 | resolved | 滝:31–32 «Чтение указано в KANJIDIC2.» |
| O5 | resolved | 淡:55: example 薄い «бледный» (colour) / «слабый» (taste), consistent with JMdict 薄い. |
| O6 | resolved | 狂:49 now describes partial overlaps with the 狂 senses and adds an explicit limit. All links are kept. |
| O7 | resolved | 汁:3 and 17 «сок; суп, бульон». The title matches the body at line 23, the reading table and the word card; see the rescreen below. |

No changed line regressed in its ±2 context. The validator found no broken
link, including the new link to 挟 at 挿:49.

## Approved guards verified

Each value is appended to `quiz_exclusions` on line 14 of the owner. The
source prefix is preserved and no partner file changed; 明.md is untouched.
Exclusions are symmetric, so one declaration covers both quiz directions.

| Owner → value | Position | Value title | 001 basis |
|---|---|---|---|
| 懸 → 掲 | 6 | «вывешивать; выставлять напоказ; публиковать» | F1 needed |
| 挿 → 閉 | 5 | «закрывать; быть закрытым» | F1 needed-conservative |
| 揺 → 迷 | 3 | «заблудиться; колебаться» | F1 needed |
| 揮 → 呈 | 7 | «преподносить; предлагать; проявлять» | F1 needed |
| 揮 → 司 | 8 | «ведать делом; должностное лицо; руководить» | F1 needed-conservative |
| 操 → 御 | 3 | «почтительный префикс; управлять» | F1 needed |
| 操 → 治 | 4 | «управлять; лечить» | F1 needed |
| 操 → 局 | 5 | «управление; отделение» | F5 qualified |
| 操 → 政 | 6 | «политика; управление» | F5 qualified |
| 旦 → 明 | 2 | «светлый; ясный» | F1 needed |
| 条 → 枝 | 11 | «ветка; веточка» | F1 needed-conservative |
| 条 → 画 | 12 | «изображение; черта» | F1 needed-conservative |
| 渇 → 願 | 7 | «желание; просьба» | F1 needed-conservative |
| 源 → 始 | 12 | «начало; начинать» | F1 needed |
| 源 → 序 | 13 | «порядок следования; предисловие; начало» | F1 needed-conservative |
| 瀬 → 所 | 6 | «место» | F1 needed-conservative |
| 瀬 → 場 | 7 | «место; площадка» | F1 needed-conservative |
| 瀬 → 機 | 8 | «механизм; удобный случай» | F1 needed |
| 瀬 → 能 | 9 | «способность; возможность» | F1 needed-conservative |
| 瀬 → 際 | 10 | «край; случай» | F1 needed-conservative |
| 憲 → 司 | 36 | «ведать делом; должностное лицо; руководить» | F2 |
| 浸 → 沈 | 2 | «тонуть; оседать» | F4 |
| 丹 → 真 | 3 | «истинный; подлинный» | F5 qualified |
| 淡 → 明 | 8 | «светлый; ясный» | F5 qualified |
| 狂 → 凝 | 8 | «застывать; увлекаться» | F5 qualified |

These protect actual Russian answers; they are not Japanese equivalences or
transitive groups.

## Declined residuals (qualifications)

None of these is declared on either side.

| Pair | Labels | 001 basis |
|---|---|---|
| 瀬–席 | «речная отмель; перекат» / «место; сиденье» | F1 optional (low) |
| 丹–情 | «киноварь; искренность» / «чувство; обстоятельства» | F5 qualified (low-to-medium; frequency UNVERIFIED) |
| 既–了 | «уже (к моменту отсчёта)» / «завершение; улаженность» | F5 qualified (low-to-medium; frequency UNVERIFIED) |
| 条–事 | «пункт договора или закона» / «дело; событие» | F5 qualified (low-to-medium; frequency UNVERIFIED) |
| 条–理 | «пункт договора или закона» / «принцип; логика» | F5 qualified (low-to-medium; frequency UNVERIFIED) |
| 柄–権 | «рукоятка; узор ткани» / «власть; право» | F5 qualified (low-to-medium; frequency UNVERIFIED) |
| 柄–題 | «рукоятка; узор ткани» / «тема; вопрос» | F5 qualified (low-to-medium; frequency UNVERIFIED) |

## 汁 title rescreen

The new title is «сок; суп, бульон». The pool has 1232 titles (the 1198 base
titles plus the 34 W44 titles), and none of «сок», «суп» or «бульон» occurs in
any title other than 汁's. In both directions (汁 → Russian choices, and
Russian label → kanji choices), no distractor offers a defensible second
answer:
- Body mentions in 具, 巣, 煮, 殻 and 炊 are example words, not label senses.
- The liquid neighbours 液, 湯, 乳, 滴, 水, 汗 and 涙 are already source
  exclusions of 汁.

No new guard is needed.

## Wrapper lines

Read fresh in this pass, each with ±2 lines of plain `git show` output (24):
一生懸命:29 (懸), 慎重:28 (慎), 憲法:27 (憲), 挿す:28 (挿), 描く:28 (描), 操作:29 (操), 既に:28 (既), 朗らか:25 (朗), 柄:30 (柄), 栓:27 (栓), 歓迎:25 (歓), 汁:27 (汁), 泡:24 (泡), 淡水:29 (淡), 渇く:25 (渇), 滝:25 (滝), 漫画:26 (漫), 濁る:28 (濁), 瀬戸物:28 (瀬), 狂う:26 (狂), 発揮:23 (揮), 相撲:24 (撲), 資源:29 (源), 迷惑:28 (惑).

Carried from the 001 verbatim returns (9): やや:25 (漸), 一旦:28 (旦), 分析:28 (析), 揺れる:30 (揺), 条件:27 (条), 殻:26 (殻), 汽車:24 (汽), 漬ける:28 (浸), 漬ける:33 (漬).

Each placement wraps the intended sign at the intended occurrence and fits its
sentence. For example, 瀬戸物:28 wraps 瀬 inside 瀬戸; 相撲:24 wraps the first
explanatory 撲; and in 漫画:26 only 漫 is new (the 画 link was already there).
Removing the 33 wrappers reproduces all 32 `8ded5ad6` word files byte for byte.
The word bytes are unchanged since 001.

## Measurements

- **W44 closure check** (`--revision`/`--decisions-revision df283031`,
  `--base 8ded5ad6`): exit 0, 100 objects, errors `[]`, verifiedLedger false.
  - Omitted optional links: cohort 58/25 (after: 976/588).
  - Omitted quiz exclusions: cohort 41/20 (after: 160/85).
  - Omitted readings: cohort 5/4 (after: 11/10).
  - Active Russian guard amendments: 15 owners, 25 values.
- **`tools.test_w44_closure`:** 14 tests OK.
- **`python -X utf8 -B tools/validate.py`:** exit 0, "0 error(s)".
- **Mechanical checks:**
  - All 34 strokes are identical to EN d63 (Git blob and raw SHA-256).
  - The 15 unchanged lessons match their 001 hashes.
  - No CRLF in any lesson or stroke; `kanji/滝.md` is LF.

## Optional

None new. O2 remains optional.

## Limits

- Frequency and ordinary quiz necessity are UNVERIFIED for these values:
  - qualified guards: 揮→司, 渇→願, 瀬→能, 憲→司, 浸→沈;
  - conservative guards: 操→局, 操→政, 丹→真, 淡→明, 狂→凝;
  - the seven declined residuals.
- Unchanged prose verified in 001 was not reread (owner boundary).
- Word cards are accepted only for their wrappers.
- Partner cards receive no renewed acceptance.
- No reader, app, device, archive-budget, media, visual, native-speaker or
  release check.
- The acceptance carries no checkpoint, publication or activation authority.
