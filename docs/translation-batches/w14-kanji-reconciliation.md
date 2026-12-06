# W14: 35 kanji lessons, 25 whole word reconciliations and restored quiz fields

[Wave #169](https://github.com/stop-cran/learning-japanese-ru/issues/169) · [program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

**Author candidate, not source acceptance.** English `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`;
Russian base `56c24c84b3c0563b7d5369d88f2f16d6123c8da2`; first learner revision
`fd8611fe92379ccd8ac9922a3e3e0022ebc7d7e2`. All 35 planned kanji were retained. As in W12, the
[candidate inventory](w14-closure-candidate-001.json) is the per-file intake: it identifies the 160 learner files
by path, decision and raw SHA-256, and lists for each the added links, deferred navigation destinations,
exclusions and readings, replaced distractors, extra links, Russian-only exclusions and restored fields.
The English material was read from Git objects, not from a working English directory.

| Decision | Files | What changed |
|---|---:|---|
| Author the whole kanji lesson | 35 | Russian prose, tables and labels; Japanese metadata retained apart from the documented quiz adaptations. |
| Keep stroke bytes | 35 | Raw equality with the corresponding target blob, including line endings. Existing KanjiVG attribution applies. |
| Reconcile the whole existing word | 25 | Source-changed cards that link a cohort kanji. 27 cohort links added; two registered prose additions (below). |
| Restore links only | 51 | 49 words plus kanji 執 and 糸: 53 added wrappers to 26 destinations; removing them reproduces the base bytes. |
| Restore quiz fields | 14 | 30 exclusion declarations on 13 lessons and three distractor positions on 及, 級 and 設. The 13 lessons also gained 34 wrappers; 設 gained none. |

Together the wrap and restore cards make **64 reviewed-current cards with 87 inbound wrappers**.

The 25 whole words are 主張, 作製, 倣う, 刺激, 引っ張る, 急激, 恩, 拡張, 極める, 欲張り, 比較的, 消極的,
激しい, 激増, 的確, 目的, 積極的, 索引, 緊張, 製品, 製造, 道徳, 鉛筆, 鑑賞 and 随筆. Between their recorded
`sourceCommit` `6af98cb7` and the target, 23 changed only by kanji links. Two also gained one English sentence,
adapted under the [status register](w14-status-edits.json):

- 極める adds «Редкая запись 窮める（きわめる）с кандзи 窮 …», which keeps the target's point that this spelling does not
  merge the article with 究める（きわめる）.
- 激しい adds «Словарь JMdict фиксирует также 烈しい — редко употребляемое написание того же прилагательного …».

Both spellings were checked on the full [jisho.org](https://jisho.org/word/%E6%A5%B5%E3%82%81%E3%82%8B) pages, whose
notes mark 窮める and 烈しい as «Rarely-used kanji form»; the search API omits that note. The checker finds all 49
source example/reading pairs. Among the teaching points retained are the adverbial `積極的に` and attributive
`積極的な`, the target `に` with `消極的` and `倣う`, the pulled object with `を` in `引っ張る`, and the owed
person with `には` in `恩がある`. All 47 target `quiz_exclusions` entries on these 25 name a word present at the base;
the earlier Russian-only exclusions on eight of them (主張, 急激, 恩, 欲張り, 比較的, 激増, 緊張, 製品) are unchanged.
A matching example or hash does not establish semantic equivalence.

## Quiz and navigation decisions

The restored fields follow the target's order and keep every Russian-only exclusion already on those cards:

| Lesson | Restored | Still deferred |
|---|---|---|
| 及 | exclusion 且; distractor 扱 (吸 投 級 → 吸 扱 級) | — |
| 司 | 管 | 監, 督 |
| 奨 | 賞 | 督 |
| 循 | 倣 | 準, 応 |
| 恵 | 恩, 享, 徳, 賢 | — |
| 握 | 挟, 扱, 管, 詰 | — |
| 盆 | 皿, 缶, 凹, 谷, 祭, 氏 | 器, 盤 |
| 系 | 般, 弧, 氏, 封 | 派, 隊 |
| 級 | exclusion 階; distractor 扱 (吸 約 給 → 吸 扱 給) | — |
| 統 | 括 | 結 |
| 維 | 索, 括, 絡, 挟 | 結, 保 |
| 至 | 極 | — |
| 薦 | 畳 | — |
| 設 | distractor 般 (役 投 段 → 役 投 般) | — |

No sentence was restored under the coordinator's ruling. W12's sentences on these cards compare shapes or meanings
neutrally; none omitted a comparison only because a cohort kanji was absent. For example, 及 line 52 still
compares 投, which remains a valid shape contrast after 扱 returns to the options. Each of the three distractor
records gains a note superseding its W12 substitution note.

A new lesson keeps every available target distractor in position. 16 positions on 12 lessons use alternatives:

| Lesson | Replacements | Lesson | Replacements |
|---|---|---|---|
| 凝 | 准→次, 冗→写 | 般 | 航→設 |
| 激 | 撃→敷, 滴→漢, 漱→洗 | 詰 | 誌→読 |
| 耐 | 寸→付 | 階 | 陸→陽, 隅→院 |
| 製 | 袋→表 | 索 | 素→系 |
| 凹 | 凸→出 | 極 | 橋→横 |
| 畳 | 曇→量 | 祭 | 禁→察 |

The alternatives are visual: for example 氵 in 激/漢/洗, 方 and 攵 in 激/敷, 阝 in 階/陽/院, 木 in 極/横 and 衣 in 製/表. This does not
assert equal difficulty. Where a lesson's comparison sentence names an alternative or a kept target distractor,
it links that lesson; the checker lists these extra links: 倣→則; 凝→写, 欠, 次; 凹→出; 極→吸, 急, 横;
激→敷, 洗, 漢; 索→系; 耐→付; 製→表; 階→限, 院, 陽.

Two Russian-only exclusions are added, each with direct evidence for the particular Russian answers:

| Declaration | Evidence |
|---|---|
| 氏 → 姓 | Both titles contain «фамилия»; JMdict 1375190 glosses 姓 as surname. The target lesson says 姓 "is a useful comparison, not a safe wrong answer for this card", but declares no exclusion. |
| 倣 → 則 | JMdict 則る "conform to; follow (a model, rule)" and 倣う "imitate; follow (an example)"; both Russian labels contain «следовать образцу». The 倣 lesson explains the difference. |

No new title creates an exact collision with an existing Russian kanji title. Shared semicolon-delimited segments are
each guarded on at least one side: 堪/凌 «выдерживать», 堪/耐 «терпеть», 括/包 «охватывать», 氏/姓 «фамилия»,
恩/恵 «благодеяние» and 倣/則. The test is **pairwise**; it neither generates transitive exclusions nor clears every
semantic overlap in uncurated pools. The clusters 堪/耐 (both た.える), 凹/凸, 積極的/消極的, 恩/恵, 挟/握/扱,
括/絡/結, 張/拡張/緊張, 製/造, 管/監 and 賞/奨 are explained in the lessons. Where the other kanji is absent (結, 造,
監), its exclusion is deferred rather than replaced; 凸 is a target distractor on 凹 and is replaced by 出.

The new lessons defer 20 exclusion pairs: 激→暴, 摩, 鋭; 堪→抵; 耐→忍, 抗, 抵; 張→述; 製→造, 創, 築; 括→結;
徳→義, 功, 援, 豊; 恩→謝, 義; 索→査, 偵. Twelve readings stay in their reading tables but leave the quiz lists until
their words exist: 凝 `ギョウ` (凝固), `こ.る` (凝る), `こ.らす` (凝らす); 的 `まと` (的); 堪 `た.える`, `こら.える`;
耐 `タイ` (忍耐, 耐震), `た.える`; 且 `か.つ` (且つ); 享 `キョウ` (享受); 凹 `へこ.む` (凹む); 倣 `ホウ` (模倣).
No learner text says a question is disabled or a card is absent. 勧, 凌 and 励 keep their earlier narrowing.

## Ledger accounting

Records grow from 6,363 to 6,433 (35 lessons and 35 stroke files).

**Optional links: 621 → 648 (52 removed, 79 added).** 48 removed entries name a cohort kanji, on 28 records:
34 on the 15 kanji records the dispatch counted (the 13 restoration lessons, 糸→絡 and 執→筆) and 14 on 13 word
records (お皿, 執筆, 張り切る, 恩恵, 感激, 括弧 ×2, 挟まる, 挟む, 採る, 氏名, 薬缶, 製作, 階段). Four removed entries
were stale at the base: each card already linked that existing destination (階段→段; 欲張り→欲, 欲しい; 製造→発明).
The 79 added are 62 on the new lessons, 9 on whole words (拡張→拡; 極める→窮; 比較的→比, 較; 激しい→烈; 緊張→緊;
鉛筆→鉛; 鑑賞→鑑; 随筆→随; 製造→造 was already recorded) and 8 on wrap cards whose source already linked an absent
destination that the base did not record (でこぼこ→two onomatopoeia articles and 凸; 凹凸→凸; 封筒→筒; 採掘→掘;
灰皿→灰; 瓶詰→瓶), as W12 did for 庫 and 練.

**Omitted exclusions: 42 entries on 13 records → 32 on 16 (30 removed, 20 added).** The removed 30 are the
restorations above; the 12 still deferred stay on 司, 奨, 循, 盆, 系, 統 and 維; the 20 added are on 9 new lessons.

**Omitted quiz readings: 3 records with 6 values → 11 with 18** (12 values added on 8 new lessons).

## Byte proof and its limits

The [status register](w14-status-edits.json) binds the two added sentences to the base and target. The
[checker](w14-closure-check.py) reads the pinned English and Russian commits from Git. For each cohort lesson it
requires the target metadata apart from title and the quiz fields, every Japanese run of the target body, each
narrowed reading as a table row, every available target exclusion plus only the registered Russian-only ones, the
target distractors or the registered replacements, and the target outbound links plus only the listed extra links.
Each stroke file must equal the target blob. For each wrap and restore card it compares wrapper counts
with the target. After unwrapping cohort links, the bytes must equal the base with only the restored field lines
applied, newlines included. Whole words must carry every source pair and their added links; their prose is not
covered by a wrapper-only claim. Any other changed runtime path is an error. The register's SHA-256 is pinned.

```text
python -X utf8 -B docs/translation-batches/w14-closure-check.py --revision fd8611fe92379ccd8ac9922a3e3e0022ebc7d7e2
python -X utf8 -B -m unittest discover -s tools -p test_w14_closure.py
```

Default mode verifies the candidate bytes, **not** the ledger. `--ledger` additionally compares each touched
record's omission fields and hashes with the source and the present destinations, including empty fields, requires
an accepted complete record with W14 evidence, and rejects a change to any other record.
The candidate output has no errors (exit 0): 35 author, 35 copy-strokes, 25 whole, 51 wrap and 14 restore.
Counts and byte equality do not establish that a gloss is correct.

The 12 fixture tests pass with the unmodified checker. A first campaign of 75 single-site mutants left three survivors
(the whole-card skip, the cohort skip in the existing-card loop, and restoration extended to kanji only); tests and an
explicit guard were added. The second campaign, 76 mutants, replaced each `expect` condition with `True` (28), dropped
each `errors.append` (10) or removed a named semantic guard (38), including the exit status and the pinned register hash.
Every mutant produced an assertion failure; none survived and none was killed only by a test error. The campaign is
not exhaustive. The CLI tests call `main` with an injected loader and with patched Git object reads; only the
invocation above exercises real Git.

The W8–W13 checkers are historical receipts, not forward-compatible W14 gates. Each returned exit 0 with zero
errors on its own accepted tree: W8 `c9042d017c509e9e34b09b75ab365998936f913a`, W9
`0d2a21d268687a5ecb7dc62acc0657e8adb1a287`, W10 `d9381479af052f59cfc39da44b4c87484baa3412`, W11
`8364ea0a24af1194fdae97db2fff7f0d808480eb`, W12 `1ea9a086ddee149ac23b7a4b034e702bd39d637f`, W13
`84f30c232864b979f6dd3ed8c51e6ff829963c9b`. For W8–W10 the replay materialized the historical checker's own bytes
and raw `kanji`, `words` and `strokes` blobs from Git; W11–W13 accept `--revision`. On this candidate the live
results are informational: W8 3 errors, W9 13, W10 385, W11 1 (催). W12 reports 206: 204 paths as "unexpected
runtime change" and one kanji and one word whose wrapper-stripped bytes differ, because W14 changed cards it
covered. W13 reports 160: 157 paths as "unexpected runtime change" and three kanji whose wrapper-stripped bytes
differ. All seven closure test modules (W8–W14, 55 tests) pass on this branch. No historical checker or signed
receipt was modified. None of these measurements demonstrates device behavior or release readiness.

No ordinary Russian entry, release, media, device or checkpoint authority is claimed.
