# W5: reconciling B260 and B261 to the pinned English source

2026-12-05 · [Wave ticket #151](https://github.com/stop-cran/learning-japanese-ru/issues/151) · [Program #7](https://github.com/stop-cran/learning-japanese-ru/issues/7)

The baseline is RU `f8c2d28f4fe06cb74aad197e8e97f7c2581394f9`, after B259. The translation target is EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. Neither later English content nor the interleaved B250–253 syncs are part of W5.

| Author intake | Unreviewed lane input | New words | Existing cards | Decision against **draft** bytes |
|---|---|---:|---:|---|
| [B260: paths, source rows, hashes, edits and deferred links](260-words-batch-99-w5-intake.json) | `71cff974`, parent `11a74391` | 30 | 4 | Change all 30 new cards. Keep four navigation edits. |
| [B261: paths, source rows, hashes, edits and deferred links](261-words-batch-100-w5-intake.json) | `71f8081b`, parent `e9f7de97` | 30 | 5 | Change all 30 new cards and two existing cards; keep three navigation edits. |

Both lane commits were read as immutable objects, not merged. Their manifests were discarded. All 60 new articles were compared with the target articles, their N2 source rows and primary JMdict families. The two intakes bind the source, lane and candidate separately and distinguish raw from LF-normalized hashes. A matching blob establishes identity, not an independent review. There is no earlier B260/B261 review to transfer.

## What changed

- **Listed examples and examples in prose are distinct.** In candidate `85be7de1`, the author checked 62 listed sentence/reading fragments in B260 and 65 in B261 (including two in existing `従兄弟`). Their parentheses, inline spacing and indented line breaks match the target. These counts do not cover examples embedded in prose; the [B260 review](260-words-batch-99-w5-independent-review-001.md) identified one such formatting difference in `手前`. Russian translations were read separately. Eight other existing cards were checked for the new navigation in the context of the full article; their old visible text was not reformatted.
- **Pinned corrections take precedence over the seeds.** In `待ち合わせる`, the complete parts are 待ち and 合わせる, but 待 and 合 write only ま and あ. `扇子` explains 子 as a nominal ending in the Chinese formation, rather than “child”. `投書` restores the target contrast with 貢献: contributing to a cause is not the same as submitting a letter. The grammatical descriptions of 形容詞 and 形容動詞 explain Japanese inflection without introducing a new claim about Russian adjectives.
- **Rebind B259, do not reinstate it.** The `乾かす` comparison and `乾燥` quiz dependency in `拭く`, and the `掘る` comparison in `彫る`, use the merged RU cards. Existing `掘る` keeps W4’s authored wording and gains the reciprocal link. The lane’s `性` edit is to `words/性.md`, not `kanji/性.md`; the latter does not acquire a link to 性別 in the EN target and is untouched.
- **Reconcile the whole changed-source card.** `words/従兄弟.md` was checked in full: the male-cousin meaning, complete reading いとこ, spelling, examples, point of the comparison with 従姉妹, and lexical source 1335290. The new English link to absent `kanji/従.md` is deferred; the link to `words/従姉妹.md` is live. The travel example now reads «Мы с двоюродным братом ездили в путешествие».
- **Two live RU-only links are intentional.** `括弧` points to `格好` at the explicit sound/spelling contrast, and `御無沙汰` points to its base `無沙汰`. These are not English omissions. No placeholder kanji or word cards were added.

## Russian quiz choices

At the author candidate the English exclusions remain in order. The additional pairs are direct, not transitive:

| Bare prompt | Additional excluded options | Evidence and boundary |
|---|---|---|
| 役者 | 俳優 | Both actual RU titles are «актёр; актриса». The secondary “clever person” sense of 役者 does not remove the acting sense. |
| 意義 | 意味 | The RU title for 意味 includes «смысл», which fits 意義, despite the latter’s emphasis on significance or value. |
| 御手洗 | お手洗い, トイレ, 手洗い | EN batch 10 `reviewEvidence.comparisonEntryFamilies["1002100"]` lists the exact spelling 御手洗, reading おてあらい and unrestricted restroom sense. Each RU option includes that sense. This does **not** teach the shrine word みたらし as “restroom”. |
| 御無沙汰 | 無沙汰, 久しぶり | The first is the base word for the same lack of contact. The second title, «после долгого перерыва», can fit a greeting after long silence; it is broader outside that setting. At this first candidate the draft’s 不通 safeguard was dropped because the Japanese words describe different things. That decision missed the breadth of the Russian answer and was reversed after F261-2 below. |

The source rows, existing comparison articles and actual Russian titles support these specific choices. No runtime option draw or device behavior was observed; neither title matching nor the repository validator establishes exhaustive semantic separation.

## Changes after the first B260 review

The intakes remain a record of `85be7de1`, not a substitute for a review of the fixes.

| Finding | Author disposition |
|---|---|
| F260-1 | Add `憎い`–`悪い`. At EN batch 64, JMdict 1403390 lists the spelling 悪い and unrestricted reading にくい with the “hateful” sense; the old card still teaches わるい. No relative frequency is asserted. |
| F260-2 | Add `憎らしい`–`嫌`: «противный» is a possible answer for the unpleasant sense of 嫌. This is separate from the pre-existing `嫌い` pair and does not turn refusal into hatred. |
| F260-3 | Restore the whole inline example `言い出した手前、断れません (いいだしたてまえ、ことわれません)` in `手前`. The author also restored target layout for the application-procedure example in `手続き`, the performer-arrival example in `主役` and the two clock examples in `刻む`. The Japanese wording, readings and Russian glosses in those passages are unchanged. |
| Optional skill-label overlap | Instead of adding two inferred pairs with `上手` and `スマート`, replace «на диво искусный (с иронией)» with «восхитительный (с иронией)» in `憎い` and its quoted comparison in `憎らしい`. The dictionary’s second sense is admiration, not limited to skill. The staging example still illustrates grudging admiration for something well done. `見事`, whose Russian title actually includes «восхитительный», already has a direct exclusion on `憎い`. |

## Changes after the first B261 review

The [B261 report](261-words-batch-100-w5-independent-review-001.md) was prepared independently against the same original candidate, not against the B260 fixes.

| Finding | Author disposition |
|---|---|
| F261-1 | EN batch 86 comparison entry 2834938 lists exact 役所 read やくどころ (“assigned role; duty; position”). For bare 役所, add `役`, `役割`, `役目`, `務め`, `義務`: each actual RU answer says «роль» or «обязанность». The author also found the unqualified «должность» on `職`, which can name an assigned position; add that direct pair, without equating every paid job with a role. Separately, add `主役`–`役目`: «роль» fits even when it is the lead role. None is inferred through a transitive chain. |
| F261-2 | Restore `御無沙汰`–`不通`: the option «отсутствие связи» can describe a person's silence even though the Japanese `不通` may describe a communications outage. The revised example explanation identifies the person who has not been in touch; the old `不通` card remains unchanged. |
| F261-3 | Add `心当たり`–`予想` and `心当たり`–`想像`. Both options include unqualified «предположение», a plausible answer for having an idea of where the keys were lost (JMdict 1360890). Prediction and imagination are not taught as synonyms. |
| F261-4 | Narrow the `役所` title to «орган государственной или местной администрации»: an office of government, not any state-owned institution. Rebind the comparison in `役人`. The main reading remains やくしょ (1538020); the second reading and its meanings are identified separately. |
| F261-5 | The interim B260 fix restored the three previously listed inline fragments of `主役` and `刻む`; also restore the `少し心得ている (すこしこころえている)` example in `心得る`. The 65 listed fragments are a separate count. |
| Optional clarity | `思いっきり` now explains the doubled consonant before き, not an independently pronounced つ. In `形容動詞`, the term «именное прилагательное» names its referent explicitly. |

## Measured ledger delta on source acceptance

| Batch | Omissions on the 30 new records (path occurrences) | Added on existing records | Removed on existing records |
|---|---:|---|---|
| B260 | 21 | None | None |
| B261 | 17 | `words/従兄弟.md` → `../kanji/従.md` | `words/掘る.md` → `彫る.md` |

The final path sets were compared against the actual ledger, including additions and removals on existing records. `words/掘る.md` still defers `../kanji/掘.md`. The 60 new records and nine updated records are the entire ledger delta. The [B260](260-words-batch-99-w5-reviewed-source.json) and [B261](261-words-batch-100-w5-reviewed-source.json) reviewed-source records enumerate the exact final blobs, direct options and live and deferred links per card. All mandatory quiz targets exist.

The [final independent recheck](w5-b260-b261-independent-recheck-001.md) binds `d5e3147e7fab6bb6a8c3089f89d290d47ab680d3`: 13 changed cards read in full, 56 unchanged checked against their reviewed bytes. The eight initial findings are resolved. All 60 new cards differ from their unreviewed seeds; seven existing navigation files match the lane bytes and two existing files (`掘る`, `従兄弟`) differ. None of the seed blobs carried an earlier B260/B261 review.

| Public corpus measure | W4 baseline | W5 reviewed learner tree |
|---|---:|---:|
| Manifest `files` (three images and two scene catalogs counted separately) | 5,884 | 5,944 |
| Content version | `c951fee5ccd73cc8` | `2ea7991fd65a2583` |
| Reviewed-current / source-changed / pending of 11,051 pinned entries | 4,884 / 1,005 / 5,154 | 4,945 / 1,004 / 5,094 |
| Reviewed drafts blocked from runtime / stale draft review | 7 / 1 | 7 / 1 |

On the signed learner revision, all 125 unit tests passed; `validate.py` reported 0 errors; grammar vocabulary remained 4/4 reviewed pilot prompts; a second manifest build was unchanged. The post-manifest archive-budget result was 5,958 files, 5,967 entries, 17,260,035 retained bytes, 17,278,199 inflated bytes, 8,660,517 local ZIP bytes, and zero task-media bytes. The two pinned W1 inventories were used to regenerate progress. The historic tracking target and checkpoint authority are unchanged. Qualified source acceptance is not ordinary RU activation, media or device approval, or release authorization.
