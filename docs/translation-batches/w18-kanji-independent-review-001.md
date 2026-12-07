# W18 independent learner review, 2026-12-07

Public summary of the single read-only nested reviewer's initial review. Snapshot: RU `4056b2e1d223d779a6bc98af2442c4a52d6a913a`, which contains the learner commits `a18e85625591f36821f25a01154bb9e252daaa80` (lessons, strokes, wrappers, restorations and ruled edits) and `1badd7b82bfa3814c726aed5bad818ec3ee43a8a` (eight Russian-only exclusion pairs on six lessons); the later commits change only the checker, tests, candidate and validation JSON, records and manifest. Base: `964f534b7c58b40ba9887f8f2062d915f9234d55`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes every correction. The author's response is in the [resolution](w18-kanji-review-resolution-001.md).

The reviewer, a native nested app session, read a detached clean checkout of the snapshot and included no uncommitted material. It says the app's Auto model selection chose the model, so this record does not attribute the report to a model or family. It made no tracked edit, ledger acceptance or public review. Line numbers below are at the snapshot.

## Scope actually read

- **60 new lessons** against their English blobs: titles, facts, readings and examples, tables, vocabulary, glosses, grammar, register, mnemonics, visual comparisons, navigation, curated and fallback choices; structural metadata, headings, citation IDs and URLs and inline readings checked separately from meaning. All 60 community N2 designations match the pinned list. Readings, primary stroke counts and radical glyphs and numbers match all 60 pinned extracts (17 English batch files; KANJIDIC2 file version 4, database 2026-294, created 2026-10-21). All 60 stroke blobs are raw-identical. 預 correctly changes viewpoint, not transitivity (預ける/預かる, 荷物を in both examples); 編む/組む have independently attested braiding senses. No newly written sentence announces an absent or disabled card or question.
- **28 restore cards:** every diff, and the remaining prose and tables for statements the restorations make false. The 13 ruled edits (A4, B2, C7) match the register; 贈 correctly gets no 層 link in its edited bullet. No other changed prose on existing lessons. It counted 34 changed positions (29 incoming values, 21 distinct; five reorder positions); 札 keeps 木, 統 keeps 流.
- **Inbound wrappers:** all 179 on 171 cards (149 words, 22 kanji) have the correct visible glyph and target multiplicities. Stripping them reproduces the base bytes on the 157 link-only cards; on restore cards only the registered edits and restored fields remain. `words/こぼす.md` is byte-identical to the base, with its one 零 link deferred (the English card changed at its 愚痴 link).
- **Records and tooling:** the reconciliation, inventory, status register, validation record, checker and tests; all 306 inventory rows and the manifest checked independently. It reproduced the 14 adapted positions on 12 lessons, the 38 Russian-only exclusions on 24 lessons, the 945-title S/E/A scan (19 directed rows, 18 unordered pairs, all guarded, none a curated conflict), the 35-line restore-class scan and the scoped absence scan (base 632 marker lines, 19 naming the cohort; candidate 627 and 14). Omitted optional destinations: 603 on 423 base records, 57 removed, 24 added, proposed 570 on 403; the actual ledger is unchanged. An in-memory manifest rebuild equals the committed serialization (6,742 entries). No doubled evidence path or local-filesystem prefix in the W18 records.
- **Runs:** the checker on `1badd7b8` (exit 0, no errors, ledger not verified), the 21 W18 tests (OK) and `tools/validate.py` (0 errors).

## Verdicts

| Facet | Verdict |
|---|---|
| Japanese correctness | NEEDS FIX (F1, F4) |
| Declared coverage | NEEDS FIX: file inventory and restorations CLEAN; semantic quiz coverage not clean (F2, F3) |
| Russian comprehensibility | NEEDS FIX (F1, F4) |
| Records and tooling | NEEDS FIX (F5–F7) |

CLEAN is not a native-speaker or learning-effectiveness certification.

## Findings

- **F1 (high; Japanese meaning and Russian).** `kanji/濃.md:41`: «薄い может противопоставляться слабой концентрации или бледному цвету» makes 薄い the opposite of the very properties it describes (compare `words/薄い.md:16–17` and `words/濃い.md:16,29`). Suggested: «При слабой концентрации или бледном цвете говорят 薄い, при высокой концентрации или насыщенном цвете — 濃い», keeping the separate 厚い distinction for a thick book.
- **F2 (high; curated answer).** `kanji/腰.md:11,45`: the replacement distractor 背 offers «спина; рост» against 腰 «поясница; талия». The reviewed `words/腰.md:32–34` contrasts the whole back with its lower part, and pinned JMdict 1288340 sense 1 is “lower back”, so bare «спина» is a doubtful answer, unlike 腹 «живот». Replace 背 with an available shape foil whose Russian title cannot answer 腰, adjudicate a direct 腰–背 fallback guard, and update the rationale, checker and inventory; do not keep both a curated edge and an exclusion. No claim that 背 and 腰 are interchangeable words.
- **F3 (high; fallback quiz coverage).** Reconciliation lines 198–224 and 229–232: title matching misses defensible answers in bare or custom pools; with only 輪 and 丸 available, «круг» correctly describes 輪（わ） and cannot mark a wrong answer. Each pair was checked in both endpoint lists and has no guard; the arrow runs from the prompt to another card's plausible answer and does not assert synonymy:
  - 輪→円 and 輪→丸 («круг»; JMdict 1555710); 鈍→遅 («медленный» fits 鈍い, JMdict 1582430 sense 4; `words/鈍い.md:9` already excludes 遅い, and dropping «медлительный» from the new title only hides the match);
  - 札→符 («амулет», JMdict 1298970 sense 5); 便→郵 (standalone 便（びん） can mean «почта», `kanji/便.md:59–60`); 辺→岸 («берег» fits the taught ほとり, JMdict 2842190); 頭→脳 («разум», JMdict 1582310 sense 3; `kanji/脳.md:45` acknowledges both mental senses);
  - 層→階 («этаж»: English batch-06 KANJIDIC2 lists “story, floor” for 層, JMdict 1164340 sense 3 gives 一層 as the lowest floor, and `kanji/階.md:3,20` gives «этаж»); 練→習 («практиковаться», 練る JMdict 1559140 sense 3);
  - 装→衣 (装い «одежда; наряд», `kanji/装.md:30–33`, JMdict 1855190); 柱→支 (figurative 柱 «главная опора», JMdict 1426480 sense 2, `words/柱.md:32–33`); 預→委 and 預→任 («поручать»; 預ける JMdict 1544990 sense 2; the existing 委–任 guard covers neither pair);
  - 長→永 («долгий срок» fits the temporal sense; `kanji/永.md:38` links 永い to 長い; JMdict 1429750), separate from 永–久.

  Add direct guards or disambiguate the labels, document direction and evidence and recompute the inventory. Also resolve 濃–深 explicitly: the reconciliation rejects 深 as doubtful for colour, but neither side excludes it. The fallback consequence follows the pairwise contract in `docs/content-format-reference.md:84–96`, not a device run.
- **F4 (medium; Japanese and Russian terminology).** `kanji/橋.md:40` calls はし one «слог» that voices to ばし; only initial は→ば changes. Suggested: «В さんばし начальное は слова はし озвончается до ば». `kanji/辺.md:44` calls 辺り（ほとり） «неправильная окуригана»; pinned JMdict 2842190 marks the spelling “irregular okurigana usage”, not an error. Suggested: «нестандартная запись окончания каной; обычно это слово пишут каной».
- **F5 (medium; evidence).** Reconciliation lines 207–210: the cited English 府 line 37 compares 庁, not 局 or 署, so «as for 府» is not direct evidence for each 署 pair; the word guard 預かる–保存 does not itself justify 預–蔵, –収 and –保, nor 著す–書く the distinct 著–筆. Document the actual pair, direction and Russian title segment, and distinguish conservative design from lexical identity; the necessity of 預–保 is UNVERIFIED by the cited evidence, not disproved.
- **F6 (medium; records).** Reconciliation lines 7–8, 112–114, 123–125 and 222, and `w18-author-validation-001.json:210`. Across 945 lessons, 136 have exclusions: 571 directed entries, 569 distinct unordered exclusions; 2,573 are distinct unordered distractor pairs; the intersection is empty. The second learner commit adds eight pairs on six lessons, not six pairs. 製 l50, 貯 l43 and 線 l23 are byte-unchanged; the actual wrappers are 製 l27 and l49 (three), 貯 l22 and 線 l54. Narrow «no direct relation» at lines 231–232 to what was checked, particularly for 層/階.
- **F7 (medium; tooling and proof).** `w18-closure-check.py:201–221`: counts plus unwrapping do not prove the visible-glyph rule. In the existing fixture, changing `[新](../kanji/新.md) и старое.` to `新 и [старое](../kanji/新.md).` yields no errors, although the wrong text now opens 新. Require the visible label to equal the destination glyph for each cohort wrapper on existing cards and add this negative test (separate from which repeated occurrence was linked). No mislabeled wrapper was found among the actual 179. Also scope the proof description (reconciliation lines 295–304): W13's tree enumerates eight namespaces, not every runtime file (for example `scenes` and `audio`), and the ledger and deferred-source checks run only with `--ledger`. The reviewer's full-tree diff found no extra learner changes.

## Optional point

- **O1:** `kanji/泉.md:41` can teach «泉 — родник; весна — 春» without the detour through English “spring”; the current text does explain that gloss in Russian.

## Limits stated in the report

- No mutation campaign, historical replay, full test suite, device or app run, or release or archive check.
- The dictionary checks apply to the pinned entries and fields; corpus frequency, all possible nonliteral answer pairs, and native-speaker or learning-effectiveness claims are not verified.
