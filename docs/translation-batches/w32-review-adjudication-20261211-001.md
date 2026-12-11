# W32 learner-review adjudication — 2026-12-11

Starting reviewed RU snapshot: `038932d826af20bc3b407edaab7d8aa1a6c5753c`.
Pinned EN evidence: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
W31 RU base: `9513d7bb3c899e52a024ce29d9e59552a577d76f`.

This is the author's disposition of F1–F3 and U1–U2 relayed by the coordinator, not a new independent review or acceptance receipt. The same independent reviewer must recheck the corrected bytes. The commit containing this record binds the candidate; the six raw card hashes are below.

The historical `w32-reconciliation.md`, including its earlier example/order addendum, is unchanged: raw SHA-256 `9a5c96fa389292a5cf6d65d9141ee41d0be9600e1e02ecc5c83da031545da9e4`. The qualifications below supersede its specified conclusions without rewriting the signed history.

## Finding dispositions and bounded effects

Positions below refer to the corrected cards unless explicitly marked “old”. `resolved` means corrected and checked by the author; independent recheck is pending for every row.

| Finding | Status | Exact change and basis |
|---|---|---|
| F1: 隊 and gloss homonyms | resolved | `kanji/隊.md:51–53` now distinguishes organized groups and troop units from commercial companies, bodies/forms and seconds. Other group/member/department comparisons remain comparisons rather than blanket synonyms. The paragraph separates inherited option exclusions from lexical senses. All 15 link occurrences in these three paragraphs and the complete 18-value exclusion list at line 14 are unchanged. JMdict 1956610 gives a group/team and a company **of troops**; 1499430 gives a military force/unit. Neither supplies the proposed commercial, anatomical or time-unit senses. |
| F2: 料亭 wording | resolved | `words/料亭.md:20`: «поесть в рёти» → «поесть в таком ресторане». Line 24 replaces «ресторан, связанный с приготовленной кухней» with a natural modifier-plus-place explanation, «заведение, где подают приготовленные блюда», explicitly not word history. The component links, readings, morphology and both example lines are unchanged. The bounded EN paragraph is `words/料亭.md`, “How the kanji combine”, at the pinned source. |
| F3: 漠 missing noun | resolved | `kanji/漠.md:44`: «с дикой или пустошью» → «с дикой местностью или пустошью». This inserts the missing noun only; no Japanese claim, link or metadata changes. |
| U1: 冶→処 | resolved | Add `quiz_exclusions: [処]` at `kanji/冶.md:14`: position **1** of a previously absent list, **+1** Russian-only value. New explanation at line 51. Existing 処 remains untouched. Its actual title is «обрабатывать; разбираться с чем-либо»; the second segment does not restrict the first to matters. RU `words/処理.md:16` explicitly includes materials. JMdict 1342510 supplies “processing; dealing with; treatment; disposition; disposal”; its captured entry does **not** explicitly enumerate materials. Together these support a conservative guard for the broad Russian answer «обрабатывать», not a claim that 処 means “smelt”, that 処理 specifically means metallurgy, or that a learner encountered this option. Practical client necessity remains UNVERIFIED. |
| U2: 贈呈→賞 | resolved | Remove only the final **position 10** 賞 from `words/贈呈.md:8`: **−1** Russian-only value. Positions 1–9 remain exactly the source-ordered list `[贈る, 贈り物, プレゼント, 差し上げる, あげる, 与える, 寄付, 渡す, くれる]`. New line 32 distinguishes the act of presenting (1403570) from the award itself (1351910). The earlier added-guard rationale is withdrawn. Keeping inherited gift-noun guards is not independent proof that every inherited pair is necessary. |

**Dependent runtime qualification, not a new review scope.** The requested check for an actually affected claim found one at `kanji/懐.md:64`: the old bullet used 愛's “attachment” without its Buddhist restriction and called it the same attachment as 懐く. Only this bullet is corrected. The ordinary-affection comparison now rests on 1150410 sense 1 (“love; affection; care”) and KANJIDIC2 懐 “become attached to”. Sense 2 (“attachment; craving; desire”) is explicitly marked Buddhism and is not the basis for this comparison. The existing 懐→愛 guard, all other prose and all links are unchanged. This is the sixth runtime file, under the coordinator's permission to correct an actual affected claim rather than expand runtime merely for a record qualification.

## Qualifications of the older record

References in this section are to `w32-reconciliation.md` at the starting snapshot.

- **Lines 45 and 308, 隊:** the prior claim that the Russian explanation did not rely on English gloss homonyms was not true of the reviewed text. F1 repairs the learner explanation. The retained metadata is inherited mechanical coverage, not newly demonstrated semantic equivalence for all listed pairs.
- **Line 279, 冶/処:** withdraw the claim that «разбираться с чем-либо» fixes all uses of «обрабатывать» to handling matters. U1 replaces that judgment with the direct, conservative Russian-label guard above.
- **Line 270 and the older order addendum, 贈呈/賞:** withdraw the analogy from inherited gift nouns to the award noun. The exact entry distinguishes the presenting act from the presented thing; the candidate list therefore has nine inherited values, not the old ten. No inherited guard is removed.
- **Line 266, 懐/愛:** sense 2 of 1150410 is restricted to Buddhism. It cannot be cited as unrestricted ordinary affection. The ordinary sense 1 and its narrower comparison are retained; actual client necessity is still UNVERIFIED. The affected learner bullet is corrected as described above.
- **Line 287, 冴/晴:** withdraw the universal “冴 has no weather sense”. The full 1297050 entry includes sense 6, becoming frigid/intensely cold, marked as the original and now somewhat old-fashioned meaning. This does not establish equivalence with 晴 or settle whether that exact pair needs a guard. The existing 冴 card already teaches the old cold sense; no runtime weather edit or new weather guard is made.
- **Line 288, tree/animal titles:** withdraw the blanket exclusion of tree or animal meanings simply because a title names a species. A species/hypernym relationship is not disproved by nonidentical titles or the absence of a token hit. This correction does not itself establish that every such pair needs a guard. Those unguarded pair judgments remain UNVERIFIED in this bounded recheck. The named cards 柳, 松, 桃, 羊, 鹿, 豚 and 鯨 contain no counterpart of the record's universal negative and are unchanged.
- **Lines 255, 261 and 321, “shown” need:** the freshly repeated screen confirms the visible shared segments «сокол» for 隼/鷹 and «ясный» for 冴/明. This proves label overlap, not that the client would otherwise present the pair, that a learner saw it, or measured learning harm. No client run was performed here. Practical necessity is UNVERIFIED, including those formerly labelled “shown”; lexical support and conservative protection are separate judgments.

These are corrections to specified claims, not a re-audit or blanket reaffirmation of every dictionary claim in the old record. No new English issue is filed.

## Guard and screen reconciliation

Exactly one value is added and one removed. The total remains **21 Russian-only values on 17 cards**: now **20 on 16 kanji** and **one on the word 冴える**, instead of 19 on 15 kanji and two on two words. The 冴える guard はっきり remains the final value at position 16, after all 15 source values. All other metadata is unchanged.

The W32-declared W15-style S/E/A screen was rerun on the current titles: 1,143 kanji and 5,013 words; 52,593 and 60,078 unordered same-family pairs touching the cohort, respectively. All titles are unchanged. There are again **44 candidate pairs**, **27 kanji + 17 words**, and no identical full title. Kanji hits now have **20 guards (12 inherited + 8 Russian-only)** and 7 unguarded hits, rather than 19 and 8. Word hits remain **9 inherited guards** and 8 unguarded hits. 冶/処 is the newly guarded A hit; 贈呈/賞 was not a literal S/E/A hit. These are screening counts, not semantic acceptance.

## Exact evidence locators

All EN paths below belong to `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`, not to an arbitrary local directory. Each named full JMdict entry was read, including its sense/field restrictions. XML line numbers refer to the decoded text; for gzip this is the decompressed XML, not the compressed bytes.

| Claim | Pinned EN path | Entry and decoded XML lines |
|---|---|---|
| 隊 / 部隊 | `docs/n1-reviews/batch-113-closure/packet/captured/evidence/jmdict-families.xml.gz` | 1956610: 2226–2251; 1499430: 1721–1742 |
| 処理 | `docs/n1-sources/batch-195-jmdict.xml` | 1342510: 2352–2376 |
| 贈呈 | `docs/n1-sources/batch-159-jmdict.xml` | 1403570: 1266–1284 |
| 賞 | `docs/n1-reviews/batch-184-closure/author/b184-before-author-corrections/runtime/docs/n1-sources/batch-184-jmdict.xml` | 1351910: 1889–1909 |
| 愛 | `docs/n1-sources/batch-121/reconciliation-001/jmdict-records.xml` | 1150410: 27–67, especially the field on sense 2 |
| 冴える | `docs/n1-sources/batch-080-jmdict.xml` | 1297050: 32–91, including sense 6 |
| 懐 | `docs/n1-sources/kanjidic2-selected.xml` | Full 懐 character record; meaning “become attached to” |

For 隊/部隊, both entries were verified in the single batch-113 gzip; this record does not cite batch-189 as a locator for 部隊. The raw gzip SHA-256 is `4b481a09e72772bad9574711f8809122718b80fa6be2a8ba9ac757b55ed9b78e`; the decompressed XML SHA-256 is `51c23dc55866528ae8d32a20dfed50bf8946fbe3da3ae96977058cfd80d118c3`. These are different hash domains.

The local Russian support is also pinned: at the starting RU commit, `kanji/処.md` has raw SHA-256 `62b31246035eeb8948233c2c583ca13a5cfeed8e6e468867f30a70927530a504`, and `words/処理.md` has raw SHA-256 `d2cca4694de11ad250f74d6d322865421eab286d759d3549f253a5c8354edba2`. Both remain unchanged.

## Corrected raw card SHA-256

| Path | Candidate raw SHA-256 |
|---|---|
| `kanji/冶.md` | `f2ac3527146f351b48d9813d287afc3edad81eb3697217a395d87d764adcf6f6` |
| `kanji/懐.md` | `e1c6842bb0b38b99a42c027f9547518235932b04424ef6281cb2ed6165bf8fb1` |
| `kanji/漠.md` | `639dbb8c57d0176c7eaaf52e762ab3ea1350211b46b6205db55bb2beb193715d` |
| `kanji/隊.md` | `844bf872591ecc1c699642448c0df9a3626024d73ea1da244e10a761af34d6ff` |
| `words/料亭.md` | `61df34c6e9cf8ffb9b5ab36be749e22b36ed114a2c822510b85b294859d55711` |
| `words/贈呈.md` | `54a71f6e3370045b05643f615a06581dcd00e7d188835345c756e2c960613f05` |

## Author checks and remaining gates

The bounded check compared all 59 cohort cards against the starting RU commit and the pinned EN source. Only the six runtime paths above changed; within them only the stated line ranges changed. All relative-link multiplicities, all eight substitute-link comparisons, the existing-card closures and the seven deferred cards remain unchanged. The deferred cards also remain byte-identical to the W31 base.

All **24 complete sentence–separator–parenthesized-reading triples** on the 12 words equal the source in source order and occur once each. W13 normalizes CRLF to LF for this comparison; the source blobs of 冴える and 冶金 contain CRLF. All 24 Russian example translations are byte-identical to the reviewed snapshot. Metadata changes are exactly 冶 +処 and 贈呈 −賞; the two affected word source-prefix lists are intact.

`python -X utf8 -B tools\validate.py` returned exit code 0 and `0 error(s)` with the 47 pinned stroke assets temporarily materialized. Each raw copy matched the intake `strokeRaw` hash; only those newly created files were removed after the check. No permanent stroke files are included here.

No manifest, budget, public archive, register, ledger, reader/device run, generation, activation, release, PR or push is part of this author correction. Structural checks are not linguistic acceptance. Independent recheck and all integration/publication gates remain with the coordinator.
