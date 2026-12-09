# W24 independent review 002, 2026-12-09

Public summary of the reviewer's superseding report on the same snapshot as [review 001](w24-independent-review-001.md):
RU `b0c2c9022ff88cc2cdad0a40fffc9ce104b5e555`. Base: `3a3d151eadcd1e59e06877a29e774dbd1b3a6c6a`. EN:
`d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The same native nested app session, “W24 independent review”, returned it
to the author session at about 01:28Z, after the correction in review 001 withdrew its earlier Japanese-correctness
CLEAN. It precedes every correction. The author's response is in the [resolution](w24-review-resolution-001.md).

The reviewer stayed read-only: its own checkout stayed clean at the base, with no tracked edit, commit, push, branch
switch or GitHub post. The app's Auto mode selected the model, so this record attributes the text to no model or
family; the report says the same. Line numbers below are at the snapshot.

## Scope actually read

- **Lessons:** every learner-facing section, metadata, example, translation, reading and note of the 30 new kanji and
  30 new word cards, against their English counterparts, including every named comparison cluster, both new claims
  about Russian usage, voice and transitivity, and the line between a word's meaning and a component association.
- **Closure:** the changes on all 31 existing cards; the 18 replacement distractors, the six Russian-only guards, the
  omitted links and exclusions, 皇's narrowed quiz reading and the six unchanged deferred cards.
- **Sources, read substantively:** the 30 pinned character-metadata rows; the 27 N2 primary lexical families with
  their curriculum and source rows; the three N1 companion-word families; and the cited N1 lexical entries in the
  packets of batches 076, 079, 100, 111, 114, 125 (with its supplement), 128, 137, 138, 140, 147, 149, 153, 155 and 183.
  Complete entries were read, with spelling and reading restrictions, sense-local labels and other senses, together
  with the comparison families 制作/製作/作る and コピー.
- **Further sources:** the relevant Digital Daijisen captures, Kanjipedia data and source observations; the jōyō rows of
  威, 塊, 垣, 噴, 墨, 稿, 荘, 鑑, 卑 and 鼓. The archived 垣 capture holds navigation, not the entry, so the reviewer read
  the current Daijisen 垣 entry; it also read the current Daijisen 原稿 entry and Kanjipedia 皇.
- **Records:** the reconciliation, the checker and its tests in full (309 and 638 lines); the intake payload and pin
  fields, candidate output 001, the status register, mutation sites 001 and author validation 001, against immutable
  objects. The mutation campaign and the historical replays were not rerun.
- **Reproduced** in a temporary tree confirmed equal to the snapshot: the W24 tests (25, OK), the checker (exit 0,
  `errors` empty, decisions defer 6, author 60, wrap 28, restore 3, copy-strokes 30) and `tools/validate.py` (0 errors).
  Also verified: the raw equality of the 30 stroke blobs, the 240 payload and 60 nested evidence hashes, and the
  unchanged ledger.
- **Russian usage:** Gramota entries for «гражданство» and «национальность»; printing sources and ГОСТ Р 72473.2-2026
  §3.6 «печатная краска (printing ink)».

## Verdicts

| Facet | Verdict |
|---|---|
| Japanese correctness | NEEDS FIX (F2, F3) |
| Declared coverage | CLEAN within the assigned cohort and closure |
| Russian comprehensibility | NEEDS FIX (F2, F3) |
| Records | NEEDS FIX for the semantic assertion named in F2; the mechanical hashes, counts and proofs are consistent |

## Findings

- **F2 (medium; Japanese-to-Russian semantics):** `kanji/稿.md` line 48 gives 稿 and 原稿 the Russian «копия» and uses
  it to justify the comparison with 写 «копировать; фотографировать». That confuses the publishing sense of English
  "copy" (text for typesetting or publication) with a duplicate. It contradicts «текст для набора» at line 23 and the
  distinction at `words/原稿.md` line 27. JMdict 1280660 gives 稿 manuscript, version and draft; JMdict 1261340 gives
  原稿 the publishing gloss "copy"; Daijisen defines 原稿 as source material for printing or publication and a speech
  draft. Fix: say «текст для набора/публикации» and do not justify a Russian equivalence with 写 through English "copy"
  alone; a conservative exclusion may stay with an accurately bounded explanation. The reconciliation's statement that
  English-only comparisons were not carried over must be reconciled with this defect. Confidence high.
- **F3 (medium; orthography and Russian explanation):** `kanji/稿.md` line 34, «Слово обычно пишется только каной —
  знаком 藁, а не 稿», calls kana-only spelling a spelling with the kanji 藁. In JMdict 1562710, 藁 is the kanji spelling,
  わら and ワラ are readings, and the sense carries the label "usually written using kana alone"; the English line 34
  keeps the two apart. Fix: keep the label distinct from the kanji spelling 藁 and keep the source-only reading
  disposition. Confidence high.

## Other conclusions

- The 河 [川] guard is required: both cards give «река». 辛 [鋭] is a defensible guard for Russian polysemy. The guards
  皇子 [息子], 冠 [国王], 上旬 [開始] and 初旬 [開始] are accepted in their declared protective scope; their necessity
  stays UNVERIFIED.
- The overlap scan reproduced over 975 kanji and 4,972 word titles matches the reconciliation. インキ/インク and
  上旬/初旬 share displayed titles; equal-label deduplication rests on the W17 and W20 records, not on a new app run.
- No replacement distractor is a correct answer for its card; the 47 omitted exclusions name absent destinations; the
  77 omitted outbound links and 皇's unselected コウ are recorded, not passed off as full runtime parity.
- All 35 inbound wrappers are accounted for, and unwrapping reproduces the base apart from the declared restorations
  and 製 line 51. The six deferred cards are unchanged. No other wave-induced stale statement was found in the checked
  closure and absence prose.
- `words/国籍.md` line 32 and `words/インキ.md` line 32 are now supported as terminology by the sources named above,
  not as measured frequency or a rule for every kind of ink.

## Optional

- Former F1, `words/原稿.md` line 31: reclassified as optional; the contrast is unnecessary but not a false Japanese
  claim.
- Former O2, `words/原稿.md` line 27: «в значении копии» could bound the コピー contrast; JMdict 1050590 also has
  advertising senses, which the linked base card does not teach.

## Limits

- No native-speaker, proficiency, learning-effectiveness, device, rendered-reader or public-archive acceptance.
- Not rerun: the full suite, the 137-mutant campaign, the historical checkers, manifest generation and the archive
  budget. Ledger acceptance is pending.
- No app-level proof of equal-label deduplication and no exhaustive all-pairs semantic exclusion audit.
- Current source access supplements the pinned evidence; not every historical page was re-fetched. A fresh 但 fetch
  failed with HTTP 500 and a Russian «копия» lookup with HTTP 429; neither failure was used as evidence.

## Verbatim report

The report as returned, with line endings normalized to LF and one terminal LF (10,650 bytes, SHA-256
`db1b8841c47f19a3a211ae9e9ed7971e183b4f948313f4417ef3498d9b2b7b67`). The app showed `&` as `&amp;`; the text below decodes it. The reviewer wrote `[local temporary path]`
itself, so the author made no redaction.

```text
Snapshot: RU b0c2c9022ff88cc2cdad0a40fffc9ce104b5e555; base 3a3d151eadcd1e59e06877a29e774dbd1b3a6c6a; EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f. No uncommitted content inputs. All line references below are to that RU head.

Correction: This report supersedes my initial report. Its correctness CLEAN was not justified by checking source hashes without reading the underlying evidence. The substantive source reading described below is now completed; two confirmed defects remain. The initial report is historical, not acceptance.

Scope:
- Read all learner-facing sections, metadata, examples/translations, readings and notes of these 30 new kanji cards against their EN counterparts: 但 侵 兼 冠 創 卑 唇 噴 垣 塊 墨 威 娯 径 旬 棒 欧 河 沸 液 涼 湖 皇 稿 籍 胃 荘 辛 鑑 鼓.
- Likewise all 30 new word cards: インキ 上旬 中旬 但し 侵入 兼ねる 兼任 冠 初旬 別荘 創作 半径 卑怯 原稿 口紅 唇 噴水 噴火 図鑑 国籍 垣根 塊 塩辛い 墨 天皇 太鼓 威張る 娯楽 王冠 皇子. This includes every named comparison cluster in the assignment, both Russian usage additions, voice/transitivity and the distinction between word meanings and component associations.
- Read the closure changes on all 31 existing cards: kanji 固 塩 嬢 張 根 紅 製 骨; words インク 下旬 書籍 棒 欧州 欧米 河 沸かす 沸く 泥棒 液体 涼しい 涼む 湖 湖畔 溶岩 直径 胃 血液 辛い 遊園地 運河 鑑賞. Reviewed the 18 replacement distractors, six RU-only guards, omitted links/exclusions, 皇 narrowing and unchanged deferred cards.
- Substantively read the 30 pinned character-metadata rows, the 27 N2 primary lexical families and corresponding curriculum/source rows, the three N1 companion-word families, and the cited N1 lexical entries relevant to the cards. N1 packet coverage includes batches 076, 079, 100, 111, 114, 125 plus its supplement, 128, 137, 138, 140, 147, 149, 153, 155 and 183. Complete selected entries were read with spelling/reading restrictions, sense-local labels and alternate senses, not just search hits or gloss headings. Also read the selected comparison families, including 制作/製作/作る and コピー.
- Read the available relevant Daijisen captures, supplemental Kanjipedia data and source observations; checked the returned Joyo rows for 威 塊 垣 噴 墨 稿 荘 鑑 卑 鼓. The archived 垣 capture contains navigation rather than its entry: I read the actual current Daijisen 垣 entry separately. Also directly read current Daijisen 原稿 and Kanjipedia 皇. Source-only readings remain qualified; source observations are not described as independently fetched full pages.
- Read the reconciliation and complete checker/tests (309 and 638 lines). Checked intake payload/pin fields, candidate 001, status edits, mutation-site records and author validation 001 against immutable objects. This is not a new execution of the author's full mutation campaign or historical replay.

Reproduced in the immutable temporary tree, after confirming it matches b0c2c902 under Git comparison:
`python -X utf8 -B -m unittest tools.test_w24_closure` — 25 tests, OK.
`python -X utf8 -B docs\translation-batches\w24-closure-check.py --revision b0c2c902 --output [local temporary path]` — exit 0, errors [], decisions defer 6 / author 60 / wrap 28 / restore 3 / copy-strokes 30; verifiedLedger false.
`python -X utf8 -B tools\validate.py` — exit 0, `0 error(s)`.

Separately verified raw equality of all 30 stroke blobs, all 240 payload hashes and 60 nested evidence hashes. Candidate 001 equals the reproduced checker output except for its revision field. The ledger is byte-unchanged from the base, as intended. The reviewer worktree remains clean at the base; no tracked edits, commits, pushes, branch switches or GitHub posts.

Verdicts: correctness NEEDS FIX; coverage CLEAN within the assigned cohort/closure; Russian comprehensibility NEEDS FIX; records NEEDS FIX for the semantic assertion identified in F2, while mechanical hashes/counts/proofs are consistent.

Findings:
F2; medium; Japanese-to-Russian semantics; kanji/稿.md:48; unresolved; high confidence.
The paragraph explicitly assigns «копия» to 稿/原稿 and uses that supposed meaning to justify the comparison with 写 «копировать; фотографировать». This confuses publishing English “copy” (source text/material for publication) with a duplicate. It contradicts the correct «текст для набора» at line 23 and the distinction in words/原稿.md:27. Complete JMdict 1280660 gives 稿 manuscript/version/draft; 1261340 gives 原稿 the publishing gloss “copy”. Actual Daijisen 原稿 defines source material for printing/publication and a speech draft, not the claimed duplicate sense: https://www.weblio.jp/content/原稿. The pinned Daijisen 稿 capture likewise defines a draft of writing.
Fix: use «текст для набора/публикации» instead of «копия» and do not justify a Russian semantic equivalence with 写 solely through English “copy”. Preserve any conservative exclusion only with an accurately bounded explanation; this finding does not by itself require removing a source exclusion. Reconciliation lines 244–246 currently assert that English-only comparisons were not carried over; reconcile that assertion with this defect and its correction.

F3; medium; orthography and Russian explanation; kanji/稿.md:34; unresolved; high confidence.
«Слово обычно пишется только каной — знаком 藁, а не 稿» says kana-only spelling is spelling with the kanji 藁. It collapses two distinct source facts and teaches a contradictory kana/kanji distinction. In the complete pinned JMdict entry 1562710, 藁 is the kanji spelling; わら and kana-only ワラ are readings/forms, and the sense has the “usually written using kana alone” label. EN line 34 kept that label distinct from the cited kanji spelling.
Fix, for example: «В JMdict слово “солома” записано как 藁（わら）с пометой “обычно пишется каной”. Указанное словарём написание с кандзи — 藁, не 稿; обычный пример с 稿 здесь не подтверждён». Keep the source-only reading disposition. Evidence for F2/F3: EN docs/n1-reviews/batch-147-closure/packet/evidence/jmdict-families.xml.gz, complete entries 1261340, 1280660 and 1562710.

Other conclusions:
- 河/川 needs its direct guard: both supply «река». 辛/鋭 is a defensible Russian polysemy guard, not a claim that blade sharpness and taste are the same Japanese meaning. The other four guards remain conservative: 皇子/息子, 冠/国王, 上旬/開始 and 初旬/開始. I accept their declared protective scope, not a claim that their necessity or synonymy has been proven.
- Independently reproduced the S/E/A scan over 975 kanji and 4,972 word titles; its counts and pairs match the reconciliation. インキ/インク and 上旬/初旬 have identical displayed titles. The 但/何, 但し/何 conjunction-versus-pronoun distinction is coherent. Exact-label deduplication is inherited from the cited W17/W20 record, not newly verified app execution. The broader B/R scan is a review aid, not an exhaustive proof of semantic quiz safety.
- None of the 18 replacement distractors' inspected meanings is a correct meaning answer for its new card. The 47 omitted exclusions name absent destinations; the 77 omitted outbound links and 皇's unselected コウ are recorded rather than silently accepted as full runtime parity. Full reading metadata and the コウ explanation are preserved.
- All 35 inbound wrappers are accounted for: 32 on 28 ordinary closure cards, plus one each on 嬢/骨/製. Unwrapping reproduces the base except for the declared restorations and 製 line 51. The six deferred source-changed cards remain unchanged. I found no additional wave-induced stale statement in the checked closure/absence prose; this is not a semantic audit of every pre-existing article.
- 国籍.md:32 is supported as a terminology distinction by Gramota's entries for «гражданство» (state/legal membership) and «национальность» (ethnic membership): https://gramota.ru/poisk?query=гражданство&mode=slovari and https://gramota.ru/poisk?query=национальность&mode=slovari. インキ.md:32's printing «краска» is supported by the inspected printing/manufacturer sources and ГОСТ Р 72473.2-2026 §3.6 «печатная краска (printing ink)». These checks establish the stated terminology, not measured frequency or a universal rule for every kind of ink.
- The absence-prose ruling was read directly. The full new-card reading and marker inspection found no separate violation of that ruling; preservation of a qualified source-only reading is not an assertion that it is invalid.

Optional:
Prior F1, words/原稿.md:31: classify as optional, not a required semantic correction. «А не любой вклад или пожертвование» is an unnecessary English-“contribution” contrast, but is not itself a false Japanese claim. It can be shortened to «присланный или заказанный для публикации текст».
Prior O2, words/原稿.md:27: «в значении копии» could bound the コピー contrast. Complete JMdict 1050590 also contains advertising/blurb senses, but the linked baseline card explicitly teaches the copy/photocopy sense; omission of those other senses is not a new defect here.

Limits:
No native-speaker, proficiency, learning-effectiveness, device, rendered-reader or public-archive acceptance is claimed. I did not rerun the full 360-test suite, 137-mutant campaign, historical checkers, manifest generation or archive budget; those remain author-reported measurements with checked records, not my executions. Ledger acceptance is still pending. No new app-level proof of equal-label deduplication or exhaustive all-pairs semantic exclusion audit was performed. The four conservative guards' necessity remains UNVERIFIED. Current source access supplements, rather than rewrites, the pinned evidence; not every historical web page was refetched. A fresh 但 fetch failed with HTTP 500 and a fresh Russian «копия» lookup with HTTP 429; neither failure was used as evidence of a word's absence.

Model: Auto mode selects dynamically; I cannot establish which underlying model prepared this report.
```
