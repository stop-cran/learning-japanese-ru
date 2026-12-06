# W12: 31 kanji lessons and their word dependencies

[Wave #165](https://github.com/stop-cran/learning-japanese-ru/issues/165) · [program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

**Author candidate, not source acceptance.** English `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`;
Russian base `8364ea0a24af1194fdae97db2fff7f0d808480eb`; first learner revision
`b6ddbbf089bd9adcf98d12a518688880e8473db1`. All 31 planned kanji were retained.
The [candidate inventory](w12-closure-candidate-001.json) identifies the 132 learner files by path,
decision and raw SHA-256. It lists every deferred navigation destination, exclusion and reading,
the replacements for unavailable distractors, and the resulting fields on restoration cards.
The English material was read from Git objects, not from a working English directory.

| Decision | Files | What changed |
|---|---:|---|
| Author the whole kanji lesson | 31 | Russian prose, tables and labels; Japanese metadata retained apart from the documented quiz adaptations. |
| Keep stroke bytes | 31 | Raw equality with the corresponding target blob, including line endings. Existing KanjiVG attribution applies. |
| Reconcile the whole existing word | 26 | The target source delta for each word was confined to one line gaining kanji links. The Russian lessons retained their examples, sense distinctions and existing quiz decisions; 27 cohort links added. |
| Restore links only | 27 | 28 added wrappers; removing them reproduces the exact base bytes. |
| Restore quiz fields | 17 | 31 exclusion declarations restored on 13 lessons; five curated distractor positions restored. Fourteen of the 17 cards also gained 37 wrappers and received narrowly enumerated status-text edits. |

The 26 whole words are お嬢さん, 乃至, 伝統, 及ぼす, 大統領, 奨学金, 履く, 循環, 掲示, 握る, 握手, 案, 案内,
案外, 盆, 知恵, 答案, 系統, 統一, 統計, 維持, 至る, 至急, 草履, 記憶 and 高級. The checker finds all 52 source
example/reading pairs in the candidate. Among the teaching distinctions retained are the affected target versus
the effect in `及ぼす`, route `を` with intransitive `循環する`, partner `と` in `握手する`, both uses of `を` with
`案内する`, and high rank versus high quality in `高級`. A matching example or hash does not establish semantic
equivalence. Source dictionary references are retained; this is not a new visit to every cited dictionary.

## Quiz and navigation decisions

The newly available distractors are 維 on 推, 届 on 油 and 昇 on 混, 温 and 湿; each returns to its target
position. The other positions stay as at the base. A new lesson retains every available target distractor in
position; 24 positions across 17 lessons use alternatives. The actual pairs are in `replacedDistractors`.
The alternatives need independent review for the displayed Russian meanings, not just existence. Visual
comparisons include 口 in 召/司, 糸 in 約/級, 广 in 庭/店/序 and 艹 in 草/蔵; this does not assert equal difficulty.

Direct guards added to the first candidate:

| Declaration | Evidence for the particular Russian answers |
|---|---|
| 凌 → 勝 | 凌ぐ can mean to surpass; 勝's own lesson teaches superiority as well as winning. Both titles say «превосходить». |
| 序 → 元 | 序（じょ）can be the beginning; 元（もと）can be the start or source. Both titles explicitly say «начало»; this is not a claim that 元 means a book preface. |
| 昇 → 上; 昇 → 登 | The source comparison distinguishes overlapping spellings of のぼる. 上る and 昇る can describe upward movement, and 登る can denote climbing. The overlap with «подниматься» does not extend to every example of ascent or promotion. |
| 案 → 計 | An 案 is a proposed plan, while 計 can express planning; the base 計 lesson and the target 案 comparison support the plan sense. This is not an exclusion for every sense of calculation. «Предлагаемый план» distinguishes the proposal from the grammatical sentence of 文. |
| 蔵 → 貯; 蔵 → 収 | 貯蔵 names keeping supplies in storage, directly supporting the comparison with 貯. Separately, the 収 lesson includes putting things away and its title says «хранить», as does 蔵. |
| 触 → 接 | 接触（せっしょく）denotes contact; both 触れる and the «соприкасаться» sense of 接 express contact, not all senses of joining. |
| 訓 → 教 | 訓 can denote instruction and includes the reading おし.える; 教's label includes «наставлять». Search-only spelling 訓える is not a recommended substitute for 教える. |

The first candidate has 24 unordered kanji pairs sharing at least one exact semicolon-delimited title
segment with a cohort member. Each has a declaration on at least one side. The test here is **pairwise**:
it neither generates transitive exclusions nor clears all semantic overlaps in uncurated pools.
For example, the pairs in 及/至/到/達 are checked directly, not inferred from a chain; 憶's
guessing sense is separate from 奨's encouragement when both return to 推.

The seven omitted quiz readings still occur in their reading tables: 凌 `リョウ` (凌駕), `しの.ぐ` (凌ぐ);
励 `レイ` (激励), `はげ.む` (励む), `はげ.ます` (励ます); 司 `シ` (司会); 苗 `ミョウ` (名字).
The source words needed for the corresponding reading links are missing, not ungrammatical.
勧 retains the previous `カン` omission. The new lessons defer 42 exclusion pairs and 83 unique
per-card navigation destinations; the three absent kanji on whole word lessons are 乃, 領 and 環.

Across the existing cards, **65 inbound wrappers on 41 reviewed-current lessons** and **27 on 26
whole word reconciliations** are separate from the ledger count. The first candidate closes 46 recorded
cohort omissions on 25 records. One additional stale entry (建 on 建設) already had a wrapper at the base;
there is **no added 建 wrapper**. Two missing non-cohort destinations on already-current cards,
庫 on 冷蔵庫 and 練 on 訓練, were absent at the base but not recorded as such. In total the proposed
optional-link ledger changes are 47 removals and 88 additions (83 new + three whole + two historical omissions).

## Byte proof and its limits

The [status edit register](w12-status-edits.json) binds exact before/after substrings on the 13
exclusion-restoration lessons and 油 to the base and target. The coordinator authorized these corrections
because restoring the destinations makes the former unavailability or substitution statements false.
There is no prose exception for 混, 温 or 湿. Still-applicable comparisons to absent non-cohort cards
are not an invitation to revise those lessons. The checker unwraps cohort links and compares the result
with the base transformed **only** by the registered edits and permitted field lines; all other bytes,
including newlines, must match. Whole lesson translations do not carry this wrapper-only claim.

```text
python -B -X utf8 docs/translation-batches/w12-closure-check.py --revision b6ddbbf089bd9adcf98d12a518688880e8473db1
python -B -X utf8 -m unittest discover -s tools -p test_w12_closure.py
```

Default mode verifies candidate bytes, **not** the ledger. `--ledger` additionally compares each
touched record's three omission fields with the pinned source and available destinations, including
empty fields. A separate reviewed-source binding is needed before crediting source progress.

The unchanged W8–W11 checkers replayed with zero errors on their accepted revisions respectively:
`c9042d017c509e9e34b09b75ab365998936f913a`, `0d2a21d268687a5ecb7dc62acc0657e8adb1a287`,
`d9381479af052f59cfc39da44b4c87484baa3412`, `8364ea0a24af1194fdae97db2fff7f0d808480eb`.
For W8–W10 the replay materialized the historical checker's own bytes and raw `kanji`, `words` and
`strokes` blobs from Git; W11 accepts `--revision`. On the **first W12 learner candidate** the live
historical results are informational: W8 2 errors, W9 11, W10 183, W11 1 (催). No historical checker
or signed receipt was modified. None of these measurements demonstrates device behavior or release readiness.
