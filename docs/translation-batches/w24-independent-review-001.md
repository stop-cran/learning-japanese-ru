# W24 independent review 001, 2026-12-09

Public summary of the single read-only native nested reviewer's initial report and of its correction. Snapshot: RU
`b0c2c9022ff88cc2cdad0a40fffc9ce104b5e555`, which contains the learner revision
`ad0e15f70ae8b1922eeb65165a11a2d0ccfdb091` (the 30 kanji lessons, 30 stroke files and 30 word lessons, the wrapper
closure and restorations on 31 existing cards, the [checker](w24-closure-check.py), its
[tests](../../tools/test_w24_closure.py), the [status register](w24-status-edits.json) and the manifest). The later
commits `7dbbda2b1b280662b1669b938fe1b65e18d869fa` and `b0c2c9022ff88cc2cdad0a40fffc9ce104b5e555` add only the
[intake](w24-mixed-intake.json), [candidate output 001](w24-closure-candidate-001.json),
[mutation sites 001](w24-mutation-sites-001.json), the [reconciliation](w24-mixed-reconciliation.md) and the
[author validation](w24-author-validation-001.json). Base: `3a3d151eadcd1e59e06877a29e774dbd1b3a6c6a`. EN:
`d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes every correction. The author's response is in the
[resolution](w24-review-resolution-001.md).

The reviewer, a native nested app session named “W24 independent review”, created at 2026-12-09T00:39:57Z (start
[comment](https://github.com/stop-cran/learning-japanese-ru/pull/190#issuecomment-7536120693)), read immutable Git
objects and a temporary tree materialized from the snapshot with a temporary index. It returned its first report to
the author session at about 01:00Z and a correction at about 01:03Z. The app's Auto mode selected the model, so this
record does not attribute either text to a model or family; the report says the same. The reviewer made no repository
write, ledger acceptance or public review. Line numbers below are at the snapshot.

**This record is history, not acceptance.** The correction withdrew the report's Japanese-correctness CLEAN because
the pinned source files had been checked by hash, not read. The reviewer then read them and sent a superseding report,
kept in [review 002](w24-independent-review-002.md). Where the two differ, review 002 applies.

## Scope actually read

- **Lessons:** all 60 new cards in full, each paired line by line with its English card: front matter, readings and
  quiz readings, meanings, examples and translations, explanations and source lines (JMdict entry numbers, URLs, JLPT
  level, radical, stroke count).
- **Evidence:** pinned evidence files checked by raw SHA-256 only; dictionary content was not read or re-fetched. This
  is the gap the correction names.
- **Strokes:** the 30 blob ids are equal at the snapshot and the target; none exists at the base.
- **Neighbours:** the existence of every Japanese neighbour a new card names; absent ones stay plain, present ones are
  linked only where the target links them.
- **Clusters:** 皇/王/帝, 創/作/造/製, 鑑/鏡/観, 旬/句/旧 and 唇/辰; the two-sense kanji 兼, 冠, 創, 鑑, 荘 and 辛; and
  every word comparison the ticket names.
- **Quiz:** the Russian titles of the 60 cards and of every overlap-scan neighbour; the 18 replacement distractors; the
  6 Russian-only exclusions; the 47 omitted exclusions; 皇's quiz reading [オウ].
- **Closure:** the full base-to-snapshot diff of the 31 existing cards: 32 wrapper tokens on 28 cards, plus 嬢, 骨 and
  製 with their restorations and pre-ruled lines (35 wrappers).
- **Records:** the reconciliation and the checker in full; 240 payload and 60 nested evidence hashes of the intake;
  candidate output 001 (rerun); mutation sites 001 (137 mutants); author validation 001; the status register hash; the
  25 test names (bodies skimmed).
- **Reproduced:** the W24 tests (25, OK), `tools/validate.py` (0 errors) and the checker (exit 0; equal to candidate
  output 001 except for the revision field).
- **Not reproduced:** the 360-test suite, the mutation campaign, the W8–W23 replays, the manifest, the budget and the
  progress report.

## Verdicts

| Facet | Verdict in report 1 | After the correction |
|---|---|---|
| Japanese correctness | CLEAN | withdrawn; see review 002 |
| Declared coverage | CLEAN | unchanged |
| Russian comprehensibility | NEEDS FIX | unchanged |
| Records | CLEAN | unchanged; see review 002 |

## Findings

- **F1 (minor; Russian comprehensibility):** `words/原稿.md` line 31 ends «…это присланный или заказанный текст, а не
  любой вклад или пожертвование». The target line exists to disambiguate the English gloss "contribution"; the Russian
  drops the gloss but keeps the contrast, which nothing on the card or in its title suggests. No Japanese fact is
  wrong. Fix: delete the contrast, or end with «…присланный или заказанный для публикации текст», as in `kanji/稿.md`
  line 23. Confidence medium-high. Review 002 reclassified it as optional.

## Optional

- **O1:** none needed; neighbour glosses that differ from a title are abbreviations, radical glosses or name kanji
  with no Russian card.
- **O2:** `words/原稿.md` line 27 narrows コピー to «дубликат»; コピー may also have an advertising-copy sense.
- **O3:** `kanji/稿.md` line 23 quotes the JMdict English gloss unquoted inside Russian prose; mark it or drop it.
- **O4:** `words/王冠.md`: «кронен-пробка» may be unfamiliar; «крышка бутылки (кронен-пробка)» would read more easily.
- **O5:** `words/威張る.md` line 29 leaves 謙虚な plain while `words/謙虚.md` exists; the target also leaves it unlinked.

## Limits

- UNVERIFIED in report 1: `words/国籍.md` line 32 and `words/インキ.md` line 32, the two new claims about Russian usage;
  no Russian dictionary or corpus was consulted. Review 002 supports both.
- UNVERIFIED: the four conservative Russian-only guards, as the reconciliation itself records.
- Equal-title deduplication rests on the W17 and W20 records; no app code was read for this wave.
- No dictionary page was re-fetched, and no native-speaker, proficiency or learning-effectiveness judgment is made.

## Verbatim report

Both texts as returned, each with line endings normalized to LF and one terminal LF. The app showed `<`, `>` and `&`
as the HTML entities `&lt;`, `&gt;` and `&amp;`; the texts below decode them. The reviewer wrote
`[local temporary path]` itself, so the author made no redaction.

Report 1 (8,351 bytes, SHA-256 `b1f6bd0717c07d449b838d1c5e6839213bad6b677b1e3c6295f5af49c4233fa7`):

```text
W24 independent review of b0c2c902. Reply in this session and I will recheck fixes.

Snapshot: RU b0c2c9022ff88cc2cdad0a40fffc9ce104b5e555 (ad0e15f7 content/checker/tests/register/manifest; 7dbbda2b records; b0c2c902 author validation). Base 3a3d151e, English target d63eadfa. No uncommitted inputs. Everything was read from immutable Git objects or a temporary tree at [local temporary path], materialized with a temporary index (`git archive` drops docs/ and tools/ by export-ignore). No repository writes.

Scope:
- 60 new cards read in full, paired line by line with the EN card at d63eadfa: front matter, readings and quiz readings, meanings, examples and translations, explanations, and source lines (JMdict entry numbers, URLs, JLPT, radical, stroke count). Evidence files verified by raw SHA-256 only; dictionary content not re-fetched.
- Strokes: 30 blob ids equal at b0c2c902 and d63eadfa; none exists at base (`cat-file -e`).
- Existence checked for every Japanese neighbour each new card names. Absent and plain: kanji 寮 鏡 舎 旧 豆 監 鬼 妙 撃 拍 扇 帝 句 辰 笛 琴 剣 倹 魅 墓 板 涙 汗 純 星 呈 旺 典 冗 怪; words 胃腸 威嚇 脅す 鼓膜 皇帝 皇太子 水飲み場 絵本 しょっぱい ドラム 和太鼓 タンバリン 侵略 月初め 口唇. Present ones are linked only where the EN links them (checker-enforced).
- Clusters named in the request, all read: 皇/王/帝, 創/作/造/製, 鑑/鏡/観, 旬/句/旧, 唇/辰; the two-sense kanji 兼 冠 創 鑑 荘 辛; 兼ねる vs -かねる (incl. -かねない); 威張る; 侵入 vs 侵略; 上旬/中旬/初旬 vs 下旬; 但し; 卑怯 vs ずるい; インキ/インク; 墨/インク; 天皇 vs 皇帝; 皇子 vs 王子; 王冠; 冠 vs 帽子; 創作 vs 制作/製作; 別荘 («дача» qualified at l30), 図鑑 (l31), 娯楽 (l33). Voice, transitivity, roles and comparison direction all agree with the EN, except F1.
- Quiz: RU titles of all 60 cards and of every overlap-scan neighbour; the 18 replacement distractors (境 塩 泳 洗 港 準 早 泉 全 理 真 写 喜 技 割 刻 姉 待): each exists, none is excluded and none is a correct answer; the 6 RU-only exclusions; the 47 omitted exclusions (absent kanji only); 皇 quizOnyomi [オウ]; the adjudications at reconciliation l214-227.
- Closure: full diff 3a3d151e..b0c2c902 on the 31 existing cards. 28 cards: 32 wrapper tokens only. 嬢 [好→娯] + l50; 骨 [育→胃] + l44; 製 +創 in quiz_exclusions + l51 (equals w24-status-edits before/after). That makes 35 wrappers.
- Absence prose: #7 comment 7461897763 read; marker scan over the 60 cards (62 hits).
- Records: reconciliation and checker read in full. Intake: 240 top-level payload hashes and 60 nested evidence hashes recomputed, 0 mismatches. Candidate 001 rerun. Mutation sites 001: 137 mutants (40 expect-true, 12 drop-append, 85 semantic), every one with failures+errors >0, and every expect-true/drop-append site line holds the named construct. Author validation 001: cross-checked. w24-status-edits.json SHA-256 equals the pinned 386e9cae…. Checker ab9173a9…, tests 5f3a4956…, candidate ad0dbd78…: all equal the recorded values. Test file: 25 test names read; bodies skimmed, not audited line by line.
- Reproduced in the temporary tree, with GIT_DIR set to the common git dir:
  - `python -X utf8 -B -m unittest tools.test_w24_closure` → Ran 25, OK.
  - `python -X utf8 -B tools/validate.py` → 0 error(s).
  - `python -X utf8 -B docs/translation-batches/w24-closure-check.py --revision b0c2c902 --output <tmp>` → exit 0, errors []: author 60, copy-strokes 30, wrap 28, restore 3, defer 6. Output equals candidate 001 except the revision field.
- Not reproduced: the 360-test suite, mutation campaigns, W8-W23 replays, manifest, budget, progress report.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility NEEDS FIX (one Minor, F1); records CLEAN.

Findings:
- F1; Minor; Russian comprehensibility; words/原稿.md:31. «…это присланный или заказанный текст, а не любой вклад или пожертвование».
  - Defect: the EN line ("English 'contribution' here concerns a contributed text, not any donation or helpful act") exists to disambiguate an English gloss. The RU drops the gloss but keeps the contrast, so it warns the learner against a «вклад/пожертвование» reading that nothing on the card or in its title («рукопись; черновик») suggests. The contrast now rests only on an English gloss the learner never sees.
  - Consequence: a puzzling, unmotivated contrast; no Japanese fact is wrong.
  - Fix: delete «, а не любой вклад или пожертвование», or end the sentence with «…присланный или заказанный для публикации текст», which matches kanji/稿 l23 «материал для публикации».
  - Evidence: EN words/原稿.md shades section at d63eadfa; precedent 191-words-batch-30-review-comprehensibility-001.md:15. Confidence: medium-high.

Adjudications reviewed, no finding:
- インキ/インク and 上旬/初旬 (equal titles): accepted on the deduplication precedent (w17 reconciliation l71, w20 l64). 河 [川]: a needed direct guard (river overlap), symmetric under content-format-reference.md:133.
- 辛 [鋭]: plausible (sharp/pungent).
- 皇子 [息子], 冠 [国王], 上旬/初旬 [開始]: conservative guards; UNVERIFIED as the record itself states, harmless.
- 但/何 and 但し/何 A-class («что» conjunction vs pronoun): acceptable without a guard.
- 皇 narrowed to [オウ]: consistent with 皇帝 being absent; its omitted-reading record is pending.
- Closure: no line on the 31 cards became false. 嬢 l50 still names 好 and 骨 l44 still names 育 as visual neighbours, which stays true. No stale line found elsewhere.
- Absence prose: every cohort hit either says a reading is "not selected", reports a named source's content (但 l25, 垣 l25/l38, 塊 l36-42, 荘 l34, 液 l40), or is the faithful 唇 l34 (口唇 absent in both trees). This complies with the ruling; no Russian-only absence prose.

Optional:
- O1: none needed. Inline neighbour glosses that differ from a title are abbreviations (侵 l50 低 «низкий» vs «низкий; низко расположенный»), a radical gloss (創 l56 刀 «меч; нож»; words/刀 «меч; катана» is the separate word), or name kanji with no RU card (墓 旧 寮 鏡 豆 琴), so there is no title to match.
- O2: words/原稿.md:27 narrows コピー to «дубликат». Hypothesis (not checked against a pinned JMdict capture): コピー also has an advertising-copy sense, so «обычно — дубликат» would be safer. The EN avoids the claim by talking about the English label.
- O3: kanji/稿.md:23 quotes the JMdict English gloss unquoted inside Russian prose; mark it as the dictionary's English gloss or drop it, since the Russian follows.
- O4: words/王冠.md: «кронен-пробка» may be unfamiliar; «крышка бутылки (кронен-пробка)» would read more easily.
- O5: words/威張る.md:29: 謙虚な stays plain while words/謙虚 exists. The EN also leaves it unlinked, so this is not a defect; linking it would need an EXTRA_LINKS entry.

Limits:
- UNVERIFIED: words/国籍.md:32 («национальность» often means ethnicity, so «гражданство» is safer) and words/インキ.md:32 («краска» in printing). Both are plausible and consistent with the EN warnings, but no Russian dictionary or corpus was consulted; a Russian usage source (e.g. a ruscorpora query or an explanatory dictionary entry) is needed to move them to CLEAN.
- UNVERIFIED: the four conservative RU-only guards (as recorded).
- Equal-title deduplication relies on the w17/w20 records; app code not read for this wave.
- Dictionary pages (JMdict, Daijisen, Kanjipedia, KANJIDIC2) were not re-fetched; Japanese facts were checked as equal to the EN cards and their hash-pinned evidence, not re-derived.
- No native-speaker, proficiency or learning-effectiveness judgment.
- Model: Auto mode selected the model dynamically; I cannot establish which underlying model prepared this report. No subagents were used.
```

Correction (366 bytes, SHA-256 `61143e9ee813195531f3905b6f3fce06c37a9896963b30569488a4609401f130`):

```text
Correction to the earlier W24 report: its CLEAN Japanese-correctness verdict exceeded the evidence reviewed—the pinned source files were hash-checked, not read substantively. I am completing that missing source-to-card review at b0c2c902 in this same read-only session. Do not treat the earlier correctness verdict as acceptance; I will send a superseding report.
```
