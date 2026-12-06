# W14 initial findings: author dispositions

2026-12-06 · The initial learner candidate is `fd8611fe92379ccd8ac9922a3e3e0022ebc7d7e2`. The revised one is `fac1c342`, reached through `7fbac1dd`: the review fixes are in `7fbac1dd`, and two further guards found by the author scan are in `fac1c342`. The following earlier records describe the earlier bytes:

- [initial review](w14-kanji-independent-review-001.md);
- [reconciliation](w14-kanji-reconciliation.md);
- [status register](w14-status-edits.json);
- [candidate output 001](w14-closure-candidate-001.json);
- [author validation 001](w14-author-validation-001.json).

They are left unchanged. Where they conflict with this record, the corrections below apply.

| Finding | Change in the revised candidate | Evidence |
|---|---|---|
| F1: 筆 vs 房 «кисть» | `kanji/筆.md:12` now declares `quiz_exclusions: [房, 書, 文, 記]`. The EN target declares none. 房 is unchanged. | Bare RU titles: 筆 «кисть для письма; написание текстов»; 房 «комната; кисть; гроздь». 房 means a tassel: `kanji/房.md:23` «кисть из нитей»; Digital Daijisen 房 ふさ sense 1. Unqualified Russian «кисть» also means a writing or painting brush (Gramota, Большой толковый словарь, «кисть», senses 3–4). That is the sense of JMdict 1487770 筆 sense 1. This is Russian polysemy; it does not claim that 房 means a brush in Japanese. One side is enough, because a direct pair is symmetric and does not chain. |
| F3: 筆 vs 書 | Same list: 書. | 筆 sense 3 (ふで) "writing (composing text)"; JMdict 1343950 書く "to write; to compose; to pen"; 書 «писать». `kanji/筆.md:50` already says that the writing meanings overlap; the reviewer cited line 49. The EN target has the same gap, and preserving it would not make the Russian pool safe. |
| F4: 弧 vs 線 | `kanji/弧.md:14`: `[曲, 円, 線, 筋]`. 曲 and 円 come from the target; 線 and 筋 are added. | 弧 «дуга; кривая линия»; 線 «линия; путь»; JMdict 1391780 線 sense 1 "line; stripe; stria". `kanji/線.md:31` and `:40` teach 曲線 «кривая линия», so the broad «линия» correctly describes 弧's curved line. The explanation keeps the geometric distinction (`弧:23`). |
| F2 (optional): duplicated kana in 堪 | `kanji/堪.md:33, 35, 42, 43` now read «たえる — …» and «こらえる — …». The 12 narrowed quiz readings are unchanged. | The EN layout `[たえる](../words/たえる.md) たえる` collapsed into a repetition once its link was removed. No Japanese form was added or removed. |
| Optional 1: 堪:23 | «заслуживать внимания зрителя или слушателя» → «заслуживать внимания ценителя». | EN "be worthy of appreciation" covers reading as well as watching or listening; «ценитель» (a connoisseur) keeps that scope. |

### Parallel guards from the author's scan

Once F1, F3 and F4 were fixed, the author checked the 35 new titles against all 848 RU kanji titles by shared five-letter stems. The same overlap types, polysemy and broad-versus-specific labels, turned up 36 unguarded candidate pairs. The scan is a search aid, not a proof of coverage. Seven more direct pairs were added:

| Declaration | Evidence |
|---|---|
| 筆 → 文 | 文 «предложение; письменный текст»; JMdict 1505090 文 sense 2 "writing; composition". Like 筆, the label names written text. |
| 筆 → 記 | 記 «запись; записывать»; JMdict 1223140 記す "to write down". This is a writing act, like 書. |
| 弧 → 筋 | 筋 «мышца; сухожилие; линия; сюжет»; JMdict 1241750 筋 sense 4 "line; stripe; streak". This is the broad «линия» again, as in F4. 筋's own list already contains 線. |
| 祭 → 拝 | 祭 «праздник; обряд; поклонение»; 拝 «поклоняться; кланяться с почтением». Both EN titles say "worship". JMdict 1295250 祭る "to deify; to worship"; `words/祭る.md:4, 16`. In `7fbac1dd`. |
| 扱 → 処 | 扱 «обращаться с чем-либо; иметь дело»; 処 «обрабатывать; разбираться с чем-либо». KANJIDIC2 gives 処 "deal with" (EN `docs/n1-sources/batch-104-comparison-kanjidic2.xml`), the exact EN segment of 扱 "handle; deal with"; JMdict 1153440 扱う. In `fac1c342`. |
| 挟 → 間 | 挟 «зажимать; держать между»; 間 «промежуток; между». KANJIDIC2 挟 "pinch, between" (EN `docs/n1-sources/batch-117/reconciliation-002/kanjidic2-records.xml`). In `fac1c342`. |
| 挟 → 持 | 持 «держать; иметь»; KANJIDIC2 "hold, have" (EN `docs/n1-sources/batch-117/reconciliation-001/kanjidic2-comparison-records.xml`). The broad «держать» covers «держать между», the same structure as F4; JMdict 1600740 挟む. In `fac1c342`. |

Non-cohort cards are not edited. Every pair is declared on the new lesson; none is inferred transitively.

## Other corrections to the initial records

- **Russian-only exclusions:** reconciliation line 82 says "Two". There are now **13 values on 7 cards**: 氏→姓; 倣→則; 筆→房, 書, 文, 記; 弧→線, 筋; 祭→拝; 扱→処; 挟→間, 持. The checker's `RU_ONLY_EXCLUSIONS` (lines 26–28) registers exactly these. Every available target exclusion is still kept, in the target's order, before the Russian-only values.
- **Overlap paragraph (lines 89–94):** the shared-segment test did not catch Russian polysemy («кисть») or broad-versus-specific labels («линия», «держать»). The statement stays accurate as written: it claims only that shared segments are guarded, and it disclaims clearing every semantic overlap. With the pairs above, it no longer describes the full set of guards.
- **Runtime-change guard (line 130):** "any other changed runtime path" means the folders listed in W13's `FOLDERS` (`w13-closure-check.py:18`): `words`, `kanji`, `strokes`, `articles`, `reading`, `grammar`, `curriculum` and `counters`. The W14 checker loads that tree through `W13["tree"]` (line 42). Outside those folders, the complete Git diff `56c24c84..fac1c342` changes only these files:
  - `manifest.json` (generated);
  - `tools/test_w14_closure.py`;
  - the W14 records under `docs/translation-batches/`.

  None of these is runtime content. Inside the folders it changes 51 `kanji`, 74 `words` and 35 `strokes` files.
- **Commands (lines 133–134):** the current learner revision is `fac1c342`, not `fd8611fe`.
- **Mutation paragraph (lines 143–149):** the checker changed only in its `RU_ONLY` data. Its SHA-256 is now `39978e5c5d97d88754b4383c6eff3da9e07ae6115a869a22766e1d5ce11f78c7`. The campaign was rerun on it: 76 mutants, none survived, none killed only by a test error. The tests are unchanged, still 12.
- **Negative controls:** the revised checker run against the earlier learner bytes:
  - `fd8611fe` exits 1 with 5 errors, one for each card that lacks its new Russian-only exclusions;
  - `7fbac1dd` exits 1 with 2 errors (扱 and 挟).

  This shows that each registered value is required.

## Author verification of the revised tree

The checker, generated manifest, candidate output 002 and these records are in the same signed commit, which follows `fac1c342`.

- `python -X utf8 -B -m unittest discover -s tools -p "test_*.py"`: 182 tests, OK. The closure suites (`test_w*_closure.py`): 55 tests, OK.
- `tools/build_manifest.py`, run twice, produced identical bytes:
  - `contentVersion` changed from `16e253cc8f6a8fa6` to `ed5dca1f5ee22bc3`;
  - the manifest is 577,197 bytes, raw SHA-256 `0df5f41f9a4b06766ba30b2a20c44566b2b23b737a209a98f9ca348f7a3c77e5`, with 6,433 files, 3 images and 2 scenes;
  - only the hashes of the six edited lessons changed (堪 弧 扱 挟 祭 筆).
- `tools/validate.py`: «0 error(s)», exit 0.
- `tools/check_content_budget.py`: exit 0. Counts: 6,442 files; 6,451 entries; 18,991,199 retained bytes; 19,009,363 inflated bytes; 9,460,798 local ZIP bytes.
- [Candidate output 002](w14-closure-candidate-002.json): 57,213 bytes, SHA-256 `1e6bbcce812e760c1b36430dcb379fa03ae4316b67ac4f25a743f4c8f4838203`. Errors `[]`; decisions 35 author, 35 copy-strokes, 25 whole, 51 wrap, 14 restore; `verifiedLedger: false`.

Independent verification belongs to the focused recheck, not to this record.

**Not adopted:**

- Optional 2 («Варианты [次] и [写]» → «Знаки …»): this wording is the corpus convention for naming distractors in comparison sentences. 凌:46 uses it, and so do 凝, 極, 激, 索 and 階 in this wave. Changing it in two lessons would make them inconsistent.
- 消極的's half-width parentheses predate W14; they are outside its scope.
- Common-word glosses that differ from the word title: the reviewer found this is not a defect.
- Stem-scan candidates whose labels name different meanings. Each label is a different word or idiom, so neither is a correct answer for the other's kanji:
  - 筆/字 «письменный знак», 筆/画 «изображение; черта», 筆/史 «история; летопись». A character, a picture or stroke, and a chronicle; none is the writing brush or the act of writing.
  - 筆/刷 «печатать; наносить кистью»: an action done with a brush, not the brush itself. In EN, 刷 "print; brush" does share "brush" with 筆; the Russian verb label is narrower than that EN segment.
  - 祭/礼 «поклон» (a bow), not «поклонение» (worship).
  - 倣/追 «следовать за» (to follow behind), not «следовать образцу» (to follow an example).
  - 倣/序 «порядок следования» (sequence).
  - 括/共 «вместе; общий» vs «связывать вместе».
  - 製/型 «форма для изготовления» (a mould).
  - 享/利 «польза» vs «пользоваться благами».
  - 扱/持 «иметь» vs the idiom «иметь дело».
  - 挟/抱 «держать на руках».
  - 挟/仲 «отношения между людьми».
  - 扱 vs 司 «ведать делом», 営 «вести дело», 係 «ответственный за дело», 事 «дело; событие», 件 «дело; случай». KANJIDIC2 gives 扱 "handle, entertain, thresh, strip", 司 "administer" and 営 "conduct (business)". 扱's label names handling a thing or person, not running affairs.
  - 的 vs counter suffixes; 耐/供; 採/例 and 挙; 般/雑; 恩/恐. These share letters only.

  The recheck may overrule any of these.

**Ledger observation, unchanged:** at the base, 26 reviewed-current records have `ruGitRawSha256` and `ruRawSha256` values that differ from their current Git blobs: 背, 船, and 24 words from 並ぶ to 警察. In each case `ruSha256` equals the LF-normalized blob. W14 changes none of these files or records, and `--ledger` rejects edits to untouched records, so they are left as they are.

**Limits retained:**

- This record establishes neither unrestricted quiz safety beyond the scanned titles nor how often any meaning occurs. It is not a device or reader test, and whether 筆 and 房 can share a quiz pool in the app was not measured.
- Proposed ledger accounting:
  - optional links 621 → 648;
  - omitted exclusions from 42 entries on 13 records to 32 on 16;
  - quiz readings from 3 records with 6 values to 11 with 18.

  The Russian-only guards add no omissions. The ledger is not yet accepted.
- No acceptance, release or device authority follows.
