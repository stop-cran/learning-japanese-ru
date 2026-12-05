# W7 — independent recheck of the B263 fixes

The same native nested reviewer that wrote the [initial review](263-words-batch-102-w7-independent-review-001.md) returned this report on 2026-12-05, after the signed fix commit `a0ab825f`. It covers learner content and the two W7 documents as of that commit. It does not cover the later F263-4 fix, acceptance metadata added later (the reviewed-source record, tracking and progress), or a manifest regenerated later. Its limits include a provenance correction to the initial review: in the first pass the reviewer created a scratch clone, so the initial report's read-only claim is qualified. The initial report's text is preserved unchanged.

Snapshot: Recheck a0ab825f2f8ad12e925ae2efafcfc67971124615, parent f0c926c316b0cf99ba57c3e7aa014823ba7e229e; RU baseline 4b888753c881ed2cb1822a0244f520488c616fad; EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f, with 6af98cb717755690a9ca793e5454a96ebd7a8f9f for source history; draft 33724b0a0255eaabf1fe4d4ec5d74d60c86ad7a3 for byte bindings only. No working-copy changes included.

Scope / read ledger:
Repeated the substantive review from immutable objects, then checked all seven files in f0c926c3..a0ab825f. Fully reread all 30 RU/EN word-card pairs: サークル 体積 分量 寄せる 寒帯 寝台 寮 寺院 対照 寿命 専制 将棋 小便 小学生 小指 小数 小遣い 少なくとも 尖る 就任 屋外 岬 峠 巡る 巡査 工事 工員 工芸 帰す 平日. Read every section, front matter, example and reading. Read whole kanji/帯.md and its EN history; inspected the other ten existing-card navigation diffs. Read intake decisions, reconciliation and persisted initial report; verified W6 rebinding and baseline tracking records for all 11 existing cards.
Read all 30 corresponding docs/n2-vocabulary-sources.tsv rows and full entryFamilies objects (including additional senses, spelling/reading restrictions and flags) in EN docs/n2-vocabulary-batch-sources/batch-{09,13,18,25,26,28,29,30,33,37,38,39,41,43,46,49,59,60,76,81,83,88,89}.json. Main entries: 1054850,1409560,1504430,1219560,1210460,1580570,1554230,1315250,1410080,1330240,1389810,1347640,1580280,1347880,1348170,1348370,1348030,1595610,1389970,1331780,1182680,1611700,1454420,1342050,1342110,1278130,1277980,1278090,1221240,1507720. Additional comparisons read: 1221270,1512130,2410530,1360230,1309650,1365190,1538250,1182730,1537270,1266980; KANJIDIC2 峠 record; batch-22 entry 1397580 and EN/RU 組み立てる/組む cards.
Quiz comparison scanned all 4,543 word front-matter titles; 57 new semicolon-separated labels. Manually considered 528 broad semantic-neighborhood matches and read relevant comparison bodies, including 放す,送る,神社,組み立てる,組む,集金,修繕,修理,期間,期限,きつい,動かす. This remains a bounded semantic review, not proof of every possible answer pairing.

Verdicts: correctness CLEAN; coverage CLEAN (assigned content, source/link accounting); Russian comprehensibility CLEAN; Russian quiz choices NEEDS FIX (new F263-4).

Verified technical results:
- a0ab825f intake: 41 payloads, 350 Git/raw/LF hash fields checked; 0 discrepancies. Titles, quiz lists, keep/change decisions and navigation-only visible-text invariants also match.
- EN/RU internal-link inventories recomputed. Omitted links are exactly 19 card-target records / 18 distinct destinations, not a count of rendered link occurrences. Every listed target is absent in both baseline and candidate; no unlisted absent target or broken link within the 41 payloads. Receipt deltas match actual baseline tracking: 15 new, 4 existing additions, 2 removals; 2 additions already absent at 6af98cb.
- Recomputed all 6,009 manifest payload hashes entirely in memory. Canonical manifest bytes match at both f0c926c3 (9336f44a0c32edf4) and a0ab825f (35b3f68192c4d30a). Recheck changes only the three expected card hashes; original delta is 30 new entries and 11 changed hashes.
- All 62 listed Japanese sentence/reading fragments match EN exactly, including their spaces, parentheses and embedded line breaks. Prose readings also inspected while reading cards.
- Six exact-label word-pair overlaps, all already directly excluded. The three requested new pairs are present. All 3,373 quiz_exclusions fields across 5,261 word/kanji cards parse as inline lists; none contains its own ID.
- Reviewer worktree remains at 4b888753 with empty git status. No validator, tests, budget tool or generator was executed in this repeat; the author's suite results are not independent results from this pass.

Findings / dispositions:
F263-1 resolved: 帰す:9 now directly excludes 放す. F263-2 resolved: the same line directly excludes 送る. F263-3 resolved: 寺院:9 now directly excludes 神社. Matching intake declarations and reconciliation rows are present; no transitive or cross-ID-space pairing was introduced. These metadata-only edits leave the card bodies unchanged.
Optional 小学生 resolved: :25 now concerns school level, matching EN :25, without inferring age. Optional omission wording resolved: reconciliation :26-31 matches the 11 baseline tracking records and actual plain-text omissions.
Prior 児童 self-exclusion assertion withdrawn: it was erroneous, not an author defect. Baseline and candidate list [子, 子供, 少年, 生徒]; the corpus-wide inline-list check also found no self-exclusions. 外→中 remains pre-existing and outside this change.

F263-4 — Medium; facet 4; unresolved; words/寄せる.md:4,9 (same lines at f0c926c3 and a0ab825f).
The unqualified Russian option «собирать» is defensible for the existing prompts 組み立てる and 組む in their assembly senses. Neither direct pair is excluded. 組み立てる has title «собирать из деталей; выстраивать (рассказ, фразу)» (:4), and its example says «Я собрал стеллаж» (:18). 組む explicitly teaches «собрать, составить X» (:15-19) and assembling a table frame. Thus the new broad label can be an ostensibly wrong but valid Russian answer to either existing prompt. This is Russian polysemy, not a claim that 寄せる itself means assembling furniture, and not a regression caused by a0ab825f.
Fix: independently add 組み立てる and 組む to 寄せる.quiz_exclusions (or otherwise remove the ambiguous broad label), recording the two direct reasons and rebinding intake/manifest. Do not infer one pair transitively from the other.
Evidence: RU lines above; EN d63eadf words/組み立てる.md:16-18,31,37 and words/組む.md:15-19; pinned batch-22 entry 1397580 sense 1 explicitly has assemble/put together, while batch-88 entry 1219560 sense 2 has collect/gather. Confidence: high.

Optional: none beyond the resolved notes above.

Limits / provenance correction:
The earlier phase created/extracted a scratch clone, violating the assignment's no-file-creation restriction; its claim to be wholly read-only must not stand unqualified. This repeat did not reuse or delete that scratch material: candidate evidence came from Git objects and in-memory transforms only. The host automatically spooled three oversized tool outputs before bounded rereads, so I cannot certify literally zero host-side file creation. No repository content, branch, commit or remote was changed in this repeat. Preserve the historical report and attach this correction rather than silently rewriting it.
Pinned JSON families were actually read; public dictionary pages and original dictionary XML were not freshly reacquired, and author inspection summaries were not treated as fresh independent retrieval. No app/old-reader/device/native-speaker check. The reconciliation's separate 83 prose-span / 24 layout-only counts were not independently reproduced; the 62 listed fragments were. CLEAN is limited to the content and evidence stated above, not release acceptance.

Model: unknown (Auto mode; actual report model not independently established).
