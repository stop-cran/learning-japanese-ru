# W6 — independent recheck of the B262 fixes

The same native nested reviewer that wrote the [initial review](262-words-batch-101-w6-independent-review-001.md) returned this report on 2026-12-05, after the signed fix commit `0c249970`. It covers learner content and the two W6 documents as of that commit. It does not cover acceptance metadata added later: the reviewed-source record, tracking, progress and the manifest that includes them.

Snapshot
RU 0c2499706706dff45eaf1e982a79a37d620b220c; rechecked against 708e096af9f2b5d46d63070900e8b20f2d86c2ed. The intervening 4e579d6cbac2b45d3751defddf1bbb292583cacd adds the initial report only. EN target: d63eadfadc0f2615c8266870c5c8a3d61ddf273f. No uncommitted bytes reviewed. Model unknown. Read-only throughout.

Scope / read ledger
All 19 changed paths were examined. All changed lines in these 15 cards were read: words/{学年,客間,差し引き,幼稚,幼稚園,幾分,店屋,座敷,引き分け,引き算,引っ掛かる,張り切る,強引,強気,当日}.md. 引っ掛かる, 幼稚 and 幼稚園 were also reread in full. The other three documents are under docs/translation-batches/: w6-b262-reconciliation.md and the added 262-words-batch-101-w6-independent-review-001.md were read in full; the changed passage of 259-words-batch-98-w6-erratum-adjudication-001.md was checked against the already-read historical evidence and fresh four-record/blob comparisons. Manifest maps, changed payload hashes and contentVersion were checked.
Across all 30 new cards, I audited Japanese/reading annotations, rechecked the 61 listed/standalone fragments and 12 repaired prose spans, and read the seven residual annotation contexts below against EN. This is not a second full semantic/dictionary reread of all 37 original cards: unchanged material retains the explicitly bounded first-pass review. Active instructions are unchanged.

Verdicts — snapshot 0c2499706706dff45eaf1e982a79a37d620b220c
Correctness CLEAN; coverage/source fidelity CLEAN within the distinctions below; Russian comprehensibility CLEAN; Russian quiz choices CLEAN. F262-1 through F262-8 are resolved. No new consequential regression found. This does NOT certify literal identity of every Japanese/reading annotation with EN: seven accurate RU-added reading aids remain and are expressly distinguished from source-provided paired spans below.

Findings / dispositions
F262-1 — resolved; words/引っ掛かる.md:35. The new construction-dependent warning correctly says that «зацепиться» and «попасться» do not exhaust the uses. It no longer offers unrestricted «ловить» as an equivalent. The spray remains the grammatical subject in the surrounding example. This does not prohibit contextual transitive Russian renderings of other senses. Evidence: EN same path:45–55; batch-70.json entry 1169350, the seven-sense family read in the first pass. Confidence high.

F262-2 — resolved; words/幼稚.md:33. «Может прозвучать пренебрежительно» preserves EN's possible dismissive effect without asserting rejection of the proposal. Evidence: EN:42–43; batch-87.json entry 1545250 sense 2. Confidence high.

F262-3 — resolved; words/幼稚園.md:27. «Учреждения дневного присмотра за детьми дошкольного возраста» removes the under-three restriction introduced by «ясли» without denying the distinction from 幼稚園. Evidence: unchanged EN discussion; batch-87.json entries 1513300/1583990 and the first pass's actual 保育園/保育所 and ясли II dictionary-body checks. Confidence high. Batch filenames in these dispositions refer to EN docs/n2-vocabulary-batch-sources/.

F262-4 — resolved; words/店屋.md:9. Direct guards with 書店, 洋品店 and 八百屋 are present. The actual partner titles are «книжный магазин», «магазин одежды и аксессуаров западного стиля» and «овощная лавка; продавец овощей и фруктов»; broad «магазин; лавка» can fit those narrower prompts. This is not an assertion that every 店屋 is each subtype. Evidence: current cards, batch-81 entry 1910260, batch-40 entry 1344120, batch-88 entry 1794470 and 八百屋:15–16. Confidence high.

F262-5 — resolved; words/差し引き.md:9. The direct 違い guard is present. Its actual «различие; разница» title and numerical-difference explanation support the overlap with «итоговая разница». Evidence: current 違い card and batch-31 entry 1291090 sense 1. Confidence high.

F262-6 — resolved; words/強引.md:9. The direct うるさい guard is present. The overlap is «навязчивый»/«назойливый», not a claim that forcefulness and noise are synonymous. Evidence: current うるさい title/body:16–18 and batch-25 entry 1236170. Confidence high.

F262-7 — resolved; words/客間.md:9. 応接 is removed; no reverse edge remains in the unchanged 応接 card. The reconciliation:41 now correctly distinguishes receiving guests as an activity from the room. Evidence: current titles/metadata and batch-20 entries 1226710/1179930. Confidence high.

F262-8 — resolved for the reported source-span formatting defect. All eight originally named spans plus the four additional comparable spans now match EN literally, including the line break in 幾分. Current locations: 学年:16; 差し引き:21 (two); 幾分:21–22; 座敷:33; 引き分け:21; 引き算:21; 引っ掛かる:21; 張り切る:33; 強気:23,35; 当日:22 (all under words/, .md). That is 12 source-provided paired spans in 10 cards. The 61 listed/standalone fragments still match; source full-width examples in 座布団 were not normalized to ASCII. No further mismatched EN-supplied multi-word prose/reading pair was found. Confidence high.

There ARE seven additional multi-word annotations that are not literal EN paired spans. Each already existed at 708e096a; EN supplies the Japanese expression at the cited location but not that parenthesized reading:
- words/幾分.md:34 — 幾分よくなった（いくぶんよくなった）; EN:43.
- words/広場.md:32 — 小さな広場（ちいさなひろば）; EN:40.
- words/建つ.md:31 — 家を建てる（いえをたてる） and 家が建つ（いえがたつ）; EN:36–37.
- words/引き受ける.md:33 — 仕事を引き受ける（しごとをひきうける）; EN:50.
- words/引っ掛かる.md:35 — 車のしぶきが引っ掛かる（くるまのしぶきがひっかかる）; EN:52.
- words/引っ込む.md:34 — 引っ込んでいろ（ひっこんでいろ）; EN:44.
I checked these kana against the unchanged Japanese expressions and accept them as accurate RU reading aids under .github/copilot-instructions.md:112, not as verbatim source reproduction. They neither replace an EN-supplied reading nor constitute a regression in this fix. This is explicit independent review of those additions, not evidence that EN contained them. Do not count them as another seven source-verbatim paired spans or infer universal prose-byte parity from F262-8's resolution.

Document / mechanical regression results
The reconciliation's quiz table:29–39 accurately records four retained draft-origin guards and five review-origin guards (the three 店屋 edges, 差し引き–違い and 強引–うるさい). English exclusion prefixes remain ordered; the only exclusion deltas are those five additions and removal of 客間–応接. Declaring each pair on the new card only is sufficient: docs/content-format-reference.md:98 defines direct symmetric pairs, not a transitive group. Partner cards are unchanged.
The dispositions at reconciliation:49–56 match the actual fixes; its 12-span statement is valid for EN-supplied paired spans, subject to the added-reading distinction above. The intake remains the historical 708e096a record as stated at :45, not a hash receipt for this fix. The newly added initial-review document is explicitly not acceptance of corrected bytes.
Erratum:35 is accurate: the four complete affected tracking records and learner blobs (kanji/乾.md; words/湿気.md, 箒.md, 片仮名.md) are identical between W4 f8c2d28f4fe06cb74aad197e8e97f7c2581394f9 and W5 0f1d7eae5d858ab53a967250778ed587fc4de76a; the whole tracking file differs. Other historical claims retain the first review's independently checked basis.
Exactly 15 manifest payload hashes changed, for exactly the 15 cards. Each matches its LF-normalized current bytes; recomputed contentVersion is 0bb5ba7e8fbe251f. No other manifest-map/schema/language changes. No duplicate front-matter keys or unintended metadata changes were found. Changed-card link sequences are unchanged and live targets resolve. Japanese wording/kana sequences are unchanged; Russian word-sequence changes are confined to the three intended semantic fixes. Intake, tracking, translation ledger and progress bytes remain unchanged from 708e096a.

Optional
Clarify reconciliation:15/56 as “12 EN-supplied prose sentence/reading pairs” and distinguish the seven RU-added aids; deleting correct reading help is unnecessary. At :41, “dictionary-attested てんや reading illustrated by a literary example” is more precise than “literary reading”: the evidence did not establish its modern frequency or an exclusively literary register. Declining the optional 店屋–レストラン/食堂 guards is acceptable; their necessity remains unestablished, not disproved. No mandatory new pair or frequency-research gate is introduced.

Limits
No full corpus semantic/exclusion-closure audit; no fresh full primary-family reread or new frequency/native-speaker claim. No validator/unit/budget execution, signature verification, rendered reader/device test or runtime option draw. Mechanical comparisons do not prove educational effectiveness. Tracking/progress binding, checkpoint/publication/activation and release acceptance are outside this recheck; later bytes require their own appropriate verification. No files were created, edited or deleted, no Git/GitHub writes occurred, and no other reviewer or background process was launched.
