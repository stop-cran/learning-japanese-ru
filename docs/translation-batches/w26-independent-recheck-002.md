# W26 independent learner-content recheck 002, 2026-12-09

The same read-only native nested reviewer as [review 001](w26-independent-review-001.md), session
`93f87474-ed0c-4b31-a250-1072bb34be40`, rechecked `fc7112a0252e769f57ef37154e8ebf4fe2afe446`.
Its learner bytes are those of `a6ed69b6d6df1cf54ac27bce0c45c185b39d20e1`. The reviewer used Auto;
the underlying model is not established.

The report arrived twice. This is the second delivered text. The first differs only in the first Scope bullet:
after `manifest.json)` it says ` (9 changed lines; 容積 has two).` instead of
`, 9 changed lines (容積 has two).`. Both transmissions have the same findings and verdicts.
The fenced text is an LF transcript of the delivered message, not a hash assertion about transport bytes or
the reviewer's local file. Local paths were already redacted. [Resolution 002](w26-review-resolution-002.md)
records the author's dispositions and the precision corrections without rewriting resolution 001.
The second-delivery LF transcript is 7,690 bytes, SHA-256
`2f4dbac2d05049b153fdf3dea7045b86c3154868cb801e9b93090a76aceedcb6`.
The first-delivery LF transcript is also 7,690 bytes, SHA-256
`e6bd547cdaf46e55082f20d6c6c09b20f3096f58022ec7c01979248cdd72fa1a`.

## Report (verbatim second delivery)

```text
W26 recheck 002 (read-only)

Snapshot: RU fc7112a0252e769f57ef37154e8ebf4fe2afe446 = a6ed69b6 (learner fix) + fc7112a0 (records only); no uncommitted inputs. Compared with eb2f14a9 (review 001 snapshot), base fb4d5721 and EN d63eadfa, all read as Git objects.

Scope:
- Learner diff eb2f14a9..a6ed69b6: 9 files (kanji 燃 磨 爆; words 夕立 大学院 実る 家主 容積; manifest.json), 9 changed lines (容積 has two). Every changed line read with a word diff and set against its d63eadfa counterpart. Related RU cards read where the new text relies on them: 暴, 暮, 積.
- Records diff a6ed69b6..fc7112a0: 4 files under docs/translation-batches (review record 001 and resolution 001 read whole; reconciliation read as a diff; candidate 002 compared field by field).
- Reproduced in a fresh [local temporary path] extraction of a6ed69b6:
  - unittest tools.test_w26_closure: 27 OK;
  - w26-closure-check.py --revision a6ed69b6: exit 0, errors [], decisions restore 25 / author 60 / wrap 66 / copy-strokes 40; its JSON output equals committed candidate 002;
  - validate.py: 0 errors;
  - build_manifest.py: regenerates manifest.json byte-identical, contentVersion c06c51bf33187796;
  - check_content_budget.py: 7,071 files, 7,080 entries, 21,822,384 retained, 21,840,548 inflated, 10,527,734 local zip bytes, 0 listening media (as recorded);
  - the 13-phrase absence scan and the 5-phrase substitution scan over kanji, words, grammar, articles, counters, reading and curriculum at fb4d5721, eb2f14a9 and a6ed69b6.
- Not a second full review: lines outside these diffs were not reread.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN; records CLEAN (precision notes under Optional).

Findings (status of review 001 items):
- F1 (磨 l46): resolved. l46 is now the suggested shape comparison («У [原]… навес 厂, как у 歴, а у [座]… — навес 广, как у 磨 и 床. Это разные кандзи.»), with no substitution prose. The substitution scan gives 12 lines at fb4d5721, 12 at eb2f14a9 (催 l45 out, 磨 l46 in) and 11 at a6ed69b6 (磨 l46 out, nothing added). The reconciliation's new sentence ("compared by shape…; no lesson describes the substitution itself"), the 磨 rows and the scoped "Added: none of the 13 phrases" match.
- O1 (爆 l41): resolved. 暮 is now compared with 暴, the right part of 爆 and a lesson the learner has, so 替 no longer appears and the direction is right. The shape facts are correct: 暴 has 日 on top, and 暮 has 日 at the bottom under 莫 (RU 暮 lists 艹, 日, 大, 日 top to bottom). The line makes no etymology or reading claim. One optional note below.
- O2 (容積 l31): resolved. The bridge is hedged («можно описать по-русски как «способность вмещать»») and keeps the contrast: 容積 measures space, not ability. Source: ru.wiktionary «вместимость» (Ozhegov still not checked; see Limits).
- O3 (容積 l23): resolved. «величина площади или объёма» for 積 is supported by JMdict 積【せき】 sense 2 "volume; area" (see 体積, 面積), read through the jisho.org API, which attributes it to JMdict. It also stays within the target's "a measure of extent".
- O4 (夕立 l31): resolved. «обычно означает душ» removes the absolute claim.
- O5 (激 l57 omits 滴): not adopted; reason accepted. It is a registered pre-ruled line, and it is not false because l54 covers 滴. Status: optional, for the coordinator.
- O6 (家主 l37): resolved («…просто потому, что он член семьи.»).
- O7 (燃 l41): resolved. «При 燃える горит сам предмет, а при 燃やす и 燃す кто-то сжигает что-либо.» The transitivity is correct (intransitive ichidan 燃える, transitive godan 燃やす/燃す, matching the same line's grammar note and the target).
- O8 (大学院 l16/l29 «программы магистра и доктора»): not adopted; reason accepted. Status: optional, an open limit. Mapping 博士課程 to аспирантура or докторантура is a Russian-side claim with no checked source, so leaving the target-faithful wording is the safe choice.
- O9 (大学院 l18–19): not adopted; reason accepted. Status: optional (accurate; style only).
- O10 (大学院 l33 «послевузовского»): resolved.
- O11 (綿 l40): not adopted; reason accepted. Status: optional.
- O12 (実る l16): resolved; the word order is now natural and the meaning is unchanged.
- Limits line: carried unchanged, correctly. The 14 Russian-only guards stay UNVERIFIED, and the overlap-scan, source and mutant limits are mine and unchanged.

Regression:
- Only the 9 described lines on 8 lessons and manifest.json changed in learner content. Each edit changes only Russian wording.
- No edit adds absence, deferral or substitution prose:
  - 13-phrase scan: 405 lines in 351 files at fb4d5721; 404 in 350 at both eb2f14a9 and a6ed69b6.
  - Substitution scan: as under F1.
- 暴 and 莫 in 爆 l41 are plain text; validate.py reports 0 errors on a6ed69b6.

Records (fc7112a0):
- Review record 001: the fenced block is 8,194 B with LF line ends, SHA-256 d84bc2bb038ef02110c9c2b7057e5409cea58ff7de2fb871a616957113e32c10, as stated.
  - Its report body equals my saved report text byte for byte (8,142 B LF).
  - The remaining bytes are the closing sentence «I stay available in this session to recheck fixes.», which ended my sent message.
  - No local paths: the only path token is [local temporary path]; the session ID is not a path.
  - The kickoff disclosure matches my side: a PLACEHOLDER first prompt, then the correction plus the real kickoff. I cannot verify its timestamps or byte counts.
- Candidate 002 equals my rerun. Against candidate 001 exactly 9 fields differ: revision, plus ruRaw of the 8 edited lessons, as both the resolution and the reconciliation state.
- Resolution 001: the statuses, checker and test claims, mechanical-script counts (not rerun) and scan counts match what I reproduced.
- Reconciliation: the new paragraphs, the a6ed69b6 figures, and the coordinator notes on the 4 out-of-wave lines are accurate. 仮 l57, 授 l51, 施 l48 and 献 l60 are byte-unchanged from fb4d5721 to a6ed69b6 and do carry set-absence prose.

Optional:
- 爆 l41: 暮 also contains a 日 inside 莫 (艹, 日, 大 on top). «у 暮 — внизу, под 莫» is true of the lower 日, but «у 暮 нижний 日 стоит под 莫» would say it outright.
- Resolution, opening paragraph: «No Japanese text… changes» is slightly broad. 爆 l41's Russian prose now names 暴 and 莫 and drops 替, although no example, reading or field changed. A narrower wording would be «no Japanese example, reading…».
- Reconciliation substitution note: «12 lines at fb4d5721 and at eb2f14a9» could also say that the two sets differ (催 l45 out, 磨 l46 in), so «nothing was added» reads as net from fb4d5721 to a6ed69b6.

Limits:
- Review 001's limits stand. The 14 Russian-only guards are UNVERIFIED (no Russian usage corpus). Ozhegov «вместимость» and Daijirin シャワー were not checked. The word overlap scan and the 133 O pairs were not rerun. Only 8 of 148 mutants were reproduced.
- In this recheck I did not rerun the author's uncommitted mechanical script, and I did not reread lines outside the two diffs.
- No native-speaker, device or learning-effectiveness judgment.
- Model: the session runs in Auto mode; the underlying model cannot be established.

I stay available in this session for the acceptance-commit check.
```
