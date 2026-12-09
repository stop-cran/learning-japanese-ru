# W24 review 001 findings: author dispositions

2026-12-09 · The reviewed snapshot is `b0c2c9022ff88cc2cdad0a40fffc9ce104b5e555`; its learner bytes are those of
`ad0e15f70ae8b1922eeb65165a11a2d0ccfdb091`. The revised learner revision is
`af8b53d7e8f6a987fe9ce57e58093203bf644378`. It changes seven new lessons and nothing else:

- `kanji/稿.md` lines 23, 34 and 48;
- `words/原稿.md` lines 27 and 31;
- English-gloss quoting in `kanji/垣.md` line 23, `kanji/塊.md` line 23, `kanji/墨.md` line 23, `kanji/荘.md` lines 49,
  50, 52 and 54, and `kanji/卑.md` lines 23 and 48.

No front matter, title, link, example, existing card, the [checker](w24-closure-check.py), its
[tests](../../tools/test_w24_closure.py) or the [status register](w24-status-edits.json) changes.
[Candidate output 002](w24-closure-candidate-002.json) is the checker result on `af8b53d7`: no errors, decisions defer
6, author 60, wrap 28, restore 3 and copy-strokes 30. It differs from candidate output 001 only in the revision and in
the raw hashes of the seven lessons. [Candidate output 001](w24-closure-candidate-001.json),
[author validation 001](w24-author-validation-001.json), [mutation sites 001](w24-mutation-sites-001.json) and the
[intake](w24-mixed-intake.json) describe the earlier bytes and are left unchanged; their hashes for the seven lessons
are those of `ad0e15f7`. The [reconciliation](w24-mixed-reconciliation.md) is updated to the revised bytes. Where they
conflict with this record, this record applies. The reviewer's reports are in
[review record 001](w24-independent-review-001.md) (the first report and its correction) and
[review record 002](w24-independent-review-002.md) (the superseding report).

| Finding | Status | Change in the revised revision | Evidence |
|---|---|---|---|
| F2: «копия» for 稿 and 原稿, used to justify 写 (稿 l48) | resolved | Line 48 lists the meanings 稿 and 原稿 share with 案, 文, 書, 筆, 著 and 記 as «черновик», «текст», «текст для набора», «материал для публикации» and «версия». It says 写 and 献 meet 原稿 only through the English words "copy" and "contribution" in JMdict's gloss, which there mean text for typesetting and material sent for publication, not a copy or a donation. All eight exclusions stay; the line calls those of 写 and 献 cautious only. Line 23 now quotes the JMdict gloss in English and renders "copy" as «текст для набора». | JMdict 1280660 (稿: manuscript, version, draft) and 1261340 (原稿: manuscript; copy; draft; notes; contribution), complete entries in the target's batch-147 packet; Digital Daijisen 原稿 as read by the reviewer. The front matter `quiz_exclusions: [案, 写, 文, 書, 筆, 著, 記, 献]` is byte-unchanged, so the checker's exclusion projection is unchanged. |
| F3: kana-only label merged with the kanji spelling 藁 (稿 l34) | resolved | Line 34 reads: «в JMdict слово «солома» записано как 藁（わら）с пометой «обычно пишется только каной». Указанное словарём написание с кандзи — 藁, а не 稿, поэтому обычное слово с 稿 здесь не подтверждено». The source-only disposition of わら is kept. | JMdict 1562710; the target line 34 keeps the label apart from the spelling. «Не подтверждено» follows the reviewer's suggested wording and says what the cited sources show; it is not a claim that no such word exists. |
| Records: the reconciliation said no English-only comparison was carried over | resolved | The reconciliation's section "Explanations adapted for Russian" now says such comparisons were meant to be dropped, names 稿 l48 as the one review record 002 found, and links this record. A new 稿 row records the l34 and l48 changes; the 原稿 row records the l27 and l31 changes. | Reconciliation, section "Explanations adapted for Russian". |
| F1: «вклад или пожертвование» contrast (原稿 l31) | applied (optional in review 002) | Line 31 ends «В издательском деле 原稿 — это присланный или заказанный для публикации текст.», matching 稿 line 23. | The contrast rested on the English gloss "contribution", which the learner does not see. |
| O2: コピー narrowed to «дубликат» (原稿 l27) | applied | Line 27 reads `[コピー](コピー.md) в значении «копия; копировать» — это дубликат, а не исходный текст.` | JMdict 1050590 also has advertising senses; the linked card teaches the copy sense. |
| O3: English gloss unquoted in Russian prose (稿 l23) | applied and extended | 稿 line 23 quotes the gloss. The same quoting is applied to the English glosses in 垣 l23, 塊 l23, 墨 l23, 荘 l49, l50, l52 and l54, and 卑 l23 and l48, as 但 line 23 already did. Only quotation marks are added; the Russian renderings are unchanged. | `git diff --word-diff b0c2c902 af8b53d7` shows quotation marks only on those lines. |
| O1: neighbour glosses | no change needed | — | Report 1 gives three grounds: a gloss that differs from a title abbreviates it (低 at 侵 l50), 創 l56 glosses the radical 刀 rather than the separate word 刀, and the remaining neighbours (墓, 旧, 寮, 鏡, 豆, 琴) have no Russian card, so they have no title to match. |
| O4: «кронен-пробка» (王冠) | kept | — | 王冠 line 15 already explains it as a metal crown-shaped bottle cap; the title is the quiz label and stays. |
| O5: 謙虚な unlinked (威張る l29) | kept | — | The target leaves it unlinked too; linking it would add a link outside the target. |

Two items the first report left UNVERIFIED are now supported by review 002: `words/国籍.md` line 32 (Gramota's entries
for «гражданство» and «национальность») and `words/インキ.md` line 32 (printing sources and ГОСТ Р 72473.2-2026 §3.6
«печатная краска (printing ink)»). Both are supported as terminology, not as measured frequency. The four conservative
Russian-only guards (皇子 [息子], 冠 [国王], 上旬 [開始], 初旬 [開始]) stay as recorded, accepted in their protective scope
with their necessity UNVERIFIED; 河 [川] is required and 辛 [鋭] defensible.

## Title overlap after review

The overlap scan declared in the reconciliation was rerun on the revised working tree with the same rule. No title
changed, and the rows equal those of the last pre-review scan. Pools: 975 kanji and 4,972 word titles. Kanji: 2 rows,
S+A 1 guarded and A 1 unguarded. Words: 145 rows, A 2 guarded and 1 unguarded, B 12 and 19, O 3 and 62, R 14 and 25,
S 5 guarded, and S+E 2 unguarded. No conflict.

## Validation of the revised revision

- Checker on `af8b53d7`: exit 0, no errors; candidate output 002. The checker (Git blob
  `4a11e74628664187a172cfd1499f1edc3e94ef92`, SHA-256
  `ab9173a920e0ed825f2f06bab7aa722d168dab7413ce7ebf9e94eecdb9662447`) and `tools/test_w24_closure.py` (Git blob
  `2a1d280b225f46f9e01a83d645e306a16eda09e1`, SHA-256
  `5f3a4956e58f26e0ffc2ad9847e76146cae9cbf9adc666fea9a2076607467e27`) are byte-identical to the reviewed snapshot,
  so mutation sites 001 still describes them and no new campaign was run.
- `tools/test_w24_closure.py`: 25 tests pass. The full unit suite (`tools/test_*.py`, 360 tests) passes on the
  `af8b53d7` working tree with this record's uncommitted files.
- `tools/validate.py`: 0 errors. `tools/build_manifest.py` twice: identical output, content version
  `b43f61455d96f216` (author validation 001: `422b35f49a585be0`), committed with this record.
  `tools/check_content_budget.py`: 6,970 files, 6,979 entries and 21,354,592 retained bytes, 512 more than in author
  validation 001.
- Absence-marker scan of the changed learner lines: 稿 line 34 qualifies what JMdict, Daijisen and KANJIDIC2 show, as
  above. 原稿 line 31 keeps its earlier meaning contrast («Само слово не значит…»). 稿 line 48 contrasts meanings («а
  не копию или вклад»). None claims that a form, use or file is absent.
- The historical checkers were not rerun on the revised revision. Their earlier replays are recorded in the
  reconciliation.

The reviewer's [recheck 003](w24-independent-recheck-003.md) of the revised revision found one layout defect in this
table (F4: the “Records” row was split across two lines). That row and the O1 evidence cell were corrected after the
recheck; the recheck record gives the author disposition.
