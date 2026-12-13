# English-source review candidates (unadjudicated)

- **English source:** stop-cran/learning-japanese, pinned at EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f` ("EN d63eadf"). Line numbers and item IDs refer to that commit unless stated.
- **Origin:** collected by the Russian translation waves of stop-cran/learning-japanese-ru (Q1–Q12 from W5–W11, then W13–W59) while adapting the English content.
- **Not confirmed defects.** Every entry is an unadjudicated review candidate. Per owner instruction, no English issue was filed and no English content was edited. The list is kept for a joint owner review after the Russian translation.
- **Why this is public now.** Until 2026-12-13 these notes were kept private ([#7 7651748470](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7651748470)). They are published here under the owner's 2026-12-13 wrap-up instruction to commit or describe all work in progress so the program can be taken over from another machine. Publication files no English work item and adjudicates nothing; the owner may move or remove this file.
- **Status is preserved.** Each item keeps the verification status recorded when it was noted (for example "child report, not verified by coordinator", "author-only, unadjudicated", "UNVERIFIED", "coordinator-verified"). No status has been upgraded here, and recorded qualifications and corrections are retained.
- **Device/app behaviour was not tested** unless an item says so. Disclosure, ordering and distractor observations are content readings, not reproduced client failures.
- **Later English revisions** (after d63eadf) must be checked separately before acting on any item; some items may already be changed or fixed upstream.
- W57 and W59 were still in progress when their notes were taken; their items are provisional.
- Roles: "child"/"author" = the wave's translating session; "reviewer"/"learner reviewer" = the wave's independent RU reviewer; "controller"/"intake" = the wave's controlling session; "coordinator" = the RU program coordinator.

## Summary

Item counts are the numbered entries in each section below (context notes not counted).

| Wave / group | Items | EN paths involved (short) |
|---|---:|---|
| Q1–Q12 (W5, W8, W11) | 12 | words/御手洗, お手洗い, トイレ, 手洗い, 役者, 俳優, 意義, 意味, 悪い, 憎い, 役所, 主役, 役目, ずるい, もしかしたら, もしかすると, 各自, 一人一人; kanji/挙, 献, 辞 |
| W13 | 6 | words/存じる, 存ずる, 信ずる, 信じる, さじ, スプーン, 出迎え, 迎え, 加速度, しつこい |
| W14 | 5 | kanji/凝, 握, 堪, 激; RU-only guard set |
| W15 | 1 | RU-only guard set (17 cards) |
| W16 | 4 | kanji/毒, 害, 査, 派; words/ウーマン, 女の人, スクール, 学校 |
| W18 | 2 | kanji/逆, 反, 材, 木, 料 |
| W19 | 1 | grammar set n5-verb-te-come |
| W21 | 3 | grammar/basic-particles.json |
| W22 | 0 | — |
| W23 | 4 | grammar/compound-relations.json, n5-foundation-particles.json |
| W24 | 0 | — |
| W25 | 5 | grammar/listing-and-examples.json |
| W26 | 1 | 大して / なにも cards |
| W27 | 4 | grammar/comparison-role-relations.json; articles/comparison-and-role-relations.md |
| W28 | 2 | kanji/航, 齢 |
| W31 | 5 | grammar/connected-text-grammar.json, sentence-composition-intermediate.json; sentence-composition article |
| W33 | 4 | grammar/connected-text-grammar-intermediate.json |
| W34 | 2 | kanji/王, 子 |
| W35 | 6 | grammar/result-topic-connectives.json; articles/result-and-topic-connectives.md |
| W37 | 12 | grammar/correction-contrast-connectives.json; articles/correction-and-contrast-connectives.md |
| W38 | 6 | words/ひんやり, 砕く; kanji/安, 流, 騒 |
| W39 | 8 | grammar/n5-actions-time.json, time-linking.json |
| W40 | 5 | N1 kanji cards (救/盛/覧 comparisons, 煮やす, 瞬, 展, 敵) |
| W41 | 2 | conditionals-core, conditionals-contexts; japanese-conditionals article |
| W42 | 2 | 画, 唇 kanji sources |
| W43 | 8 | descriptive-contexts set; articles/ease-methods-and-descriptive-forms.md |
| W44 | 3 | kanji/慎, 憲, 栓 |
| W45 | 5 | try-prepare and onomatopoeia sets; docs/grammar-benefactive-requests-sources.json |
| W46 | 5 | kanji/穏, 耗, 紫, 腐, 魔 |
| W47 | 7 | ability-perception.json, n5-requests-rules.json |
| W48 | 1 | boundary note (guard/availability text, 魔) |
| W49 | 4 | transitivity-results.json, passive-participants.json |
| W50 | 4 | kanji/弐, 桟, 勇, 官; words/二, 芝居 |
| W51 | 6 | articles/volition-plans-and-goals.md; plans-goals.json |
| W53 | 16 | grammar/causative-perspective, hopes-wishes, degree-and-polarity, means-and-scope, quantity-zutsu (.json) |
| W55 | 4 | tendency-noun-suffixes set |
| W57 (in progress) | 8 | hearsay-naming-frames set; quantity-zutsu.json; quantity companion article |
| W59 (in progress) | 9 | quantity-zutsu, degree-and-polarity, means-and-scope (.json); Quantity and Numbers articles |
| **Total** | **182** | |

Not counted above: 2 existing related reports, 10 RU-side follow-ups and 3 non-content notes (sections at the start and end).

## Existing related reports (context, not new findings)

- [English issue 62](https://github.com/stop-cran/learning-japanese/issues/62) already reports three inherited pilot explanations involving the wood kanji, the large-tree word and the volcano/forest-fire contrast. These are historical reports, not newly verified findings at EN d63eadf; check the selected source and current upstream before deciding on further work.
- The [November 25 handoff](https://github.com/stop-cran/learning-japanese-ru/blob/38351f9e2eee9a40d70dfad32a8246efafc82d2b/docs/translation-batches/ru-handoff-20261125.md) (RU `38351f9e2eee9a40d70dfad32a8246efafc82d2b`) records source-hint leakage and okurigana follow-ups. Its qualifications and already-fixed cases must be retained; it is not evidence that every concern remains present at EN d63eadf.

## Q1–Q12 (W5, W8, W11)

Q1–Q3 status: observed by the W5 child (2026-12-05), coordinator spot-checked; needs verification. Data observations, not device failures: Android label de-duplication or other option-selection rules may already prevent some options. RU impact: each RU wave that adapts these cards decides its own RU pairs.

- **Q1** `words/御手洗.md` (title "shrine purification font") lines 33 and 37 acknowledge that the same spelling 御手洗 is also おてあらい "restroom" (JMdict 1002100; also `docs/n2-vocabulary-batch-sources/batch-10.json` comparisonEntryFamilies). `words/お手洗い.md:4` "restroom", `words/トイレ.md:4` "toilet; restroom" and `words/手洗い.md:4` "handwashing; restroom" (its `quiz_exclusions` lists お手洗い and トイレ, not 御手洗) have no direct pair with 御手洗. Risk: a bare written 御手洗 prompt with a "restroom" distractor. Distinct titles and written forms, so it remains observed after the qualification below.
- **Q2** `words/役者.md:4` and `words/俳優.md:4` are both titled "actor; actress"; 役者 line 36 and 俳優 line 32 acknowledge the synonymy; 役者 `quiz_exclusions` omits 俳優 and 俳優 has none.
- **Q3** `words/意義.md:4` and `words/意味.md:4` are both titled "meaning; significance"; 意義 lines 32–33 acknowledge overlap; 意義 `quiz_exclusions` is only [価値].
  - **Qualification (W5 child, coordinator verified):** EN `docs/content-format.md` lines ~190–200 at d63eadf document that the candidate builder deduplicates exact titles and written forms, and exclusion-aware versions honour `quiz_exclusions`. Q2 (役者/俳優) and Q3 (意義/意味) have byte-identical titles, so they are covered by documented exact-title de-duplication: not defects. The same qualification applies to the other identical-title pairs below (Q10, Q11, W13.1–W13.3, W16.4). Q1 has distinct titles and written forms, so it remains observed.
- **Q4** `words/悪い.md:34` (title "bad; poor; at fault") says the spelling also has separate にくい entries; `docs/n2-vocabulary-batch-sources/batch-64.json` entryFamilies[1403390] lists 悪い with にくい, sense "hateful/detestable". `words/憎い.md:4` "hateful; ironically admirable" has a long `quiz_exclusions` list that omits 悪い; titles and spellings differ. Possible bare written-prompt ambiguity, low severity (わるい remains the ordinary reading). Status: observed. The 憎らしい/嫌 pair the W5 child added is RU-specific («противный»), not an EN observation.
- **Q5** `words/役所.md` (title "government office; public office") distinguishes やくしょ from やくどころ, but its `quiz_exclusions` cover only office words; `docs/n2-vocabulary-batch-sources/batch-86.json` comparisonEntryFamilies[2834938] lists 役所 read やくどころ "assigned role; duty; position". Role/duty titles on 役, 役割, 役目, 務め, 義務 are distinct, so exact-title dedup does not cover them. Status: observed, low.
- **Q6** `words/主役.md` excludes 役 and 役割 but not 役目 ("duty; role; function"), and 役目 does not list 主役. Status: observed, low. Weaker, not counted: 心当たり vs 想像 ("supposition"), context-dependent.
- **Q7** (W5 child; low uncertainty; not filed) `words/ずるい.md:20` renders 自分だけ楽をする with an added "others do the work" context and drops the だけ exclusivity ("only oneself"). RU follows EN.
- **Q8** (W8 child, 2026-12-05; not verified by coordinator) `kanji/挙.md` cites JMdict's dated child-rearing sense, then calls 育/養 ordinary wrong options without that qualification. RU W8 keeps the dated sense and avoids the unconditional quiz claim. Later status: W8 merged (RU `c9042d01`) with RU keeping the dated 挙 sense and no unconditional 育/養 quiz claim; independently reviewed. Owner to decide whether EN should qualify the 育/養 statement.
- **Q9** (W8 independent review, 2026-12-05) `kanji/献.md` (last "Notes" paragraph) says 建, 検, 今, 金 and 近, which also read ケン/コン, "are never offered as wrong answers": an untested claim about the app's wrong-answer generator. RU W8 replaced it with a reading-only statement (W8 review finding 1, resolved; RU `docs/translation-batches/w8-kanji-review-resolution-001.md:7`). Owner to decide whether EN should keep a generator-behaviour claim in learner prose, and whether the generator actually guarantees it.
- **Q10** (W11 child, 2026-12-06; not verified by coordinator) `words/もしかしたら.md`:9,33 and `words/もしかすると.md`:9,31 have identical "perhaps; maybe" titles and call each other close alternatives, but neither `quiz_exclusions` list names the other. JMdict 1012510 and 1012530 both support the shared sense. RU W11 adds a direct exclusion pair on もしかしたら because the Russian titles are identical. Inventory gap, not a demonstrated grading failure: identical-label de-duplication and actual quiz behaviour were not tested.
- **Q11** (W11 independent review, 2026-12-06; not verified by coordinator) `words/各自.md`:4,9,27 and `words/一人一人.md`:4,15–17 both have the title "each person; individually", but neither lists the other as an exclusion. JMdict 1205010 and 1612530 (in batch-14.json) confirm the person-by-person overlap. EN quiz behaviour not tested. RU W11 adds the pair RU-only, with evidence.
- **Q12** (W11 independent review, 2026-12-06; not verified by coordinator) `kanji/辞.md`:10 lists the reading いな.む, but the table (:29–32) and the explanation leave it out. KANJIDIC2 (`docs/n1-sources/batch-068-kanjidic2.xml`) confirms the reading, and JMdict 1482910 (否む) lists 辞む（いなむ） "refuse; decline" as a rare spelling. RU W11 adds it in its reconciliation of 辞. Owner to decide whether EN should cover いな.む in the table or drop it from the front matter.
  - Addendum (W11 final report; not verified by coordinator): `kanji/辞.md`:48–50 keeps JMdict 1319000, whose link to this kanji is unverified but not disproved. Its continuation cites 1318950 (`words/辞める.md`:48), whereas `words/辞典.md`:33 cites 1595270. Owner to decide whether the 辞 citations need reconciling.

## W13 (RU #167)

Child report unless stated. Uncertainty for W13.1–W13.4: they may intentionally rely on the client's title de-duplication; the target records nothing either way.

- **W13.1** `words/存じる.md` and `words/存ずる.md` share the title "know; think (humble)" and neither lists the other in `quiz_exclusions`; both exclude 知る 思う 考える 感じる 感ずる 信じる 信ずる 分かる 心得る ご存じ. JMdict 1406140 and 1983710 give the same humble senses. RU adds a Russian-only guard 存じる→存ずる.
- **W13.2** `words/信ずる.md` shares the title "believe; trust" with `words/信じる.md`. 信ずる's `quiz_exclusions` [思う, 信用, 信頼, 信仰] omit 信じる, and 信じる excludes only 思う. JMdict 1359070 and 1359040 give the same senses. RU adds 信ずる→信じる; RU 感ずる already excludes 感じる.
- **W13.3** `words/さじ.md` has the title "spoon", the same as `words/スプーン.md`, and neither has `quiz_exclusions`. RU adds さじ→スプーン.
- **W13.4** `words/出迎え.md` excludes 迎える and 出迎える but not 迎え, although both have the title "meeting an arrival; pickup". 出迎える does exclude 迎え. RU adds 出迎え→迎え.
- **W13.5** Minor: 加速度 does not list 加速, while 加速 lists 加速度. Symmetric in the client and harmless.
- **W13.6** (W13 final report addition; child, not verified by coordinator; low confidence) `words/しつこい.md` has no `quiz_exclusions` to 強引 or うるさい, although JMdict 1005550 sense 1 and 1481920 sense 2 overlap ("persistent; importunate"). RU W13 adds しつこい→強引 and うるさい as Russian-only exclusions.
- Context note (coordinator): kanji 駕 has no card or stroke file at d63eadf; `words/凌駕.md` lists `kanji: [凌, 駕]`. Consistent, since a link is needed only to an existing kanji; recorded only to explain why 駕 is not an RU cohort member.

## W14 (RU #169)

- **W14.1** (coordinator-verified) `kanji/凝.md` declares no `quiz_exclusions`, although its title "congeal; become absorbed" overlaps 凍 "freeze; frozen" and 固 "firm; harden". RU W14 adds the Russian-only guard 凝→凍 固 (from the PR self-review); 硬 is noted for later because it had no RU lesson yet.
- **W14.2** (child report relayed in the coordinator's W14 merge closeout, RU #7 comment 7458469920; not verified by coordinator) The target declares none of RU's 16 Russian-only exclusions (氏→姓; 倣→則; 筆→房 書 文 記 画; 弧→線 筋; 祭→拝 礼; 扱→処; 挟→間 持; 凝→凍 固). Except 筆→房, which comes only from Russian «кисть», they answer overlaps in the Japanese meanings.
- **W14.3** (child report) EN 握→扱 rests only on the English gloss "handle".
- **W14.4** (child report) `kanji/堪.md` shows the same kana twice (link label, then plain text) on lines 33, 35, 42 and 43.
- **W14.5** (child report) `kanji/激.md` compares itself with 摩 through the shared English gloss "chafe"; RU withdrew the equivalent Russian claim (review F9).

## W15 (RU #171)

Child record (relayed in the coordinator's W15 merge closeout, RU #7 comment 7471164652): no English-content defect found.

- **W15.1** The target declares none of RU W15's 36 Russian-only guards on 17 cards (e.g. まもなく→もう 今 近く まさに 今にも; ばつ→チェック 印 記号 符号; 儲ける→もらう 受け取る 受ける いただく). They are label protections against Russian-gloss overlap, not claims of Japanese synonymy. Owner may consider whether any reflect real English-side overlaps (e.g. 全般→大体 皆 およそ; ひとりでに→自分 身 思わず).

## W16 (RU #173)

- **W16.1** (child report relayed in the coordinator's W16 merge closeout, RU #7 comment 7477359537; low confidence, not verified by coordinator) `kanji/毒` and `kanji/害` overlap on "harm" with no exclusion either way; RU W16 added the Russian-only guard 毒→害 from review (and also 掃→払).
- **W16.2** (same child report) The 査 note is inconsistent with the 検査 article.
- **W16.3** (same child report) 派 "faction" sits near the group kanji without guards.
- **W16.4** (coordinator pre-scan for W17, at RU `c53399a1`) ウーマン/女の人 ("woman") and スクール/学校 ("school") have exactly equal titles at the target, with no mutual exclusion; スクール excludes 教室. Possible EN observation, pending W17's adjudication (no W17 adjudication appears in the inputs to this compilation).

## W18 (RU #177, PR #178; reported 2026-12-07)

- **W18.1** 逆/反 share "reverse": `kanji/逆.md` l3 "reverse; opposite", `kanji/反.md` l3 "oppose; reverse"; neither has `quiz_exclusions` (逆 has only distractors 送 進 迎). A meaning quiz could offer one as a wrong answer for the other. RU guards with `quiz_exclusions: [反]` on 逆. Uncertain: depends on the EN app's automatic-foil selection (not run).
- **W18.2** 材 vs 木/料: `kanji/材.md` l3 "timber; material", 料 l3 "materials, fee", 木 l3 "tree, wood". 材 has no `quiz_exclusions`, though 材 l39 calls 木 and 材 "useful comparisons, not reliably wrong answers for one another"; 料's "materials" overlaps 材's "material". RU guards with `quiz_exclusions: [木, 料]` on 材. Uncertain: l39 may be prose only.

## W19 (grammar pilot)

- **W19.1** No English defect found. Note only: grammar set n5-verb-te-come explanation says "来て and 来た are both read with き-": correct but terse; Russian spells out きて/きた. No action.

## W21 (RU #183, PR #184): `grammar/basic-particles.json`

Reported 2026-12-08 by the W21 child; found in independent review 001, present in the EN blob; RU fixed without changing keys, IDs or prompts. Uncertainty: none is a wrong key; device presentation order and reader interpretation of "pre-answer" not tested.

- **W21.1** Formation cues print the answer family or recipe (translation field): L900 basic-self-student-negative and L1068 basic-brother-teacher-negative ("Use the ordinary ありません or ないです endings after では/じゃ" / "standard ない ending after では/じゃ"); L3487 basic-walk-start and L3551 basic-work-start ("Use the basic から/まで range pattern", prompt already prints まで); L790/L958 nonpast items ("だ/です-series noun ending"); L4158 basic-library-topic, L4213 basic-park-inclusion ("add exactly one は/も particle").
- **W21.2** Pre-answer translations solve interpretation tasks: L3869/L3911/L3953/L3995 (basic-three-oclock, basic-nine-oclock, basic-three-hours, basic-two-hours: "at three" vs "for three hours"); L4037 basic-topic-book-object, L4102 basic-included-fish-object; L3375 basic-wood-modifier-part, L3431 basic-train-time-modifier ("Type only the noun expression BEFORE の").
- **W21.3** Feedback prints the next item's answer in authored order: L2012 basic-train-library ("バスで"), L2267 basic-train-ride ("バスに乗りません"). Adjacent immutable prompts give each other's blank: siblings-come-list/siblings-group-case, walk-start/walk-end, work-start/work-end.

## W22 (RU #185, PR #186)

None reported by the child.

## W23 (RU #187, PR #188): `grammar/compound-relations.json`, `grammar/n5-foundation-particles.json`

Reported 2026-12-08 by the W23 child; found in independent review 001/recheck 003 of RU; recorded in RU as limitations and not fixed; coordinator did not re-read the EN blob. Uncertainty: none is a wrong key; device presentation order not tested.

- **W23.1** C16/C17 compound-relations related-book pair: the choice mode lets the pair be solved without the intended contrast (EN-inherited; residual UNVERIFIED).
- **W23.2** C32/C33 compound-necessary-case / compound-dangerous-case: the cue plus the な/の buttons makes a one-kana connector choice; whether this works as worked attachment is UNVERIFIED (RU review F3).
- **W23.3** F8 fixed-order leaks: earlier quoted prompts and correct-answer feedback print later items' keys (trip-topic → trip-form, workplaces-nominalizer → reading-choices, work-japan → read-books, travel-book → history-book). RU records them as worked sequences, not independent attempts (11 limitation entries).
- **W23.4** N7 (n5-foundation-particles) wait-school cue, and N10/N11 departure labels: inherited cue/label wording that may give away or blur the answer (reviewer marked them EN-inherited; RU unchanged).

## W24 (RU #189, PR #190)

None reported by the child (reconciliation record l459).

## W25 (RU #191, PR #192): `grammar/listing-and-examples.json`

Reported 2026-12-09 in the W25 scope record plannedAdaptations [12]–[16] and review 001; recorded in RU as limitations and not fixed; coordinator did not re-read the EN blob. Uncertainty: none is a wrong key; these are fixed-order/worked-sequence disclosure effects; device presentation order not tested.

- **W25.1** The immutable option labels of listing-tari-hot-weather .. listing-tari-negative-breakfast (暑いし, にぎやかだし, にぎやかで, 休みだし, 食べないし) print し- and で-forms before listing-shi-quiet-cafe .. listing-te-quiet-bright ask for them; 休みだし is also the accepted fill of listing-shi-day-off.
- **W25.2** listing-shi-day-off and listing-shi-negative-plan translate the し clause as a reason ("so") before listing-meaning-rain-reason .. listing-meaning-hunger-reason ask which relation し expresses.
- **W25.3** The meaning groups print all three labels with readings and definitions before every answer (labels are the options).
- **W25.4** Shared nouns across items: 静か (3 items), パン (3), 休み (3).
- **W25.5** Review 001 disclosure: #29 explains でも, など and とか before #30 asks about them.

## W26 (RU #193, PR #194)

Reported 2026-12-09 by the W26 child (record 7563022591); coordinator did not re-read the EN blob.

- **W26.1** The 大して and なにも cards are not guarded against each other as quiz distractors; JMdict 1188490 sense 3 overlaps their meanings. RU added a guard (RU commit `f64aaa66`).

## W27 (RU #195, PR #196)

Received 2026-12-10T00:29:32Z; notes only. None changes a Japanese prompt or answer or shows a device defect.

- **W27.1** `grammar/comparison-role-relations.json`:114–117 and 261–264: snowfall counts are given, but the conclusion is rendered as snow quantity; equal counts do not establish equal accumulation.
- **W27.2** `articles/comparison-and-role-relations.md`:159–160: the table gives で = place/setting and と = partner; the same lesson's スマホでの支払い (l142) uses means and 人との関係 (l172) names a party to a relationship. Qualifies the table; not a defect if read as row glosses only.
- **W27.3** `articles/comparison-and-role-relations.md`:148–149: the separate-set claim is EN-specific; RU keeps the grammar distinction without promising that unit.
- **W27.4** `grammar/comparison-role-relations.json`:115 and 262: variant notes list forms across candidates that are not valid for every blank; RU conditions acceptance on the frame fitting.

## W28 (RU #197, PR #198)

Received 2026-12-10; notes only. No occurrence frequency or device failure observed.

- **W28.1** `kanji/航.md`:34: 渡航 とこう glossed "voyage; travelling" (JMdict 1444700); Digital Daijisen (weblio) defines it as going overseas by aircraft or vessel. The EN gloss omits the overseas condition. RU qualifies the gloss, keeping the Japanese word and reading.
- **W28.2** `kanji/齢.md`: 歯 is a curated distractor, yet the same card and `docs/n2-batch-sources/batch-25.json` (JMdict 1557940) list 歯/齢 as spellings of よわい "age". The Russian age label can answer bare 歯. RU guards the pair on the incoming lesson and keeps its two non-conflicting original distractors.

## W31 (RU #203, PR #204; 2026-12-11)

The independent Russian learner review and recheck identified answer-disclosing hints in 14 exercises. The reviewer compared the 34 removed occurrences with the pinned English span objects and their glosses; the coordinator has not separately re-audited English-language presentation. Scoped English review candidates, not a claim that the current English app exhibits each Russian symptom. Evidence: RU `docs/translation-batches/w31-independent-review-001.md` at RU `4ca79cfb6572da4b358b2b31fa79a65e26ed9dd1`, followed by `w31-independent-recheck-002.md` at RU `6d46d32` (learner bytes RU `82715c08`). The recheck accepted the Russian correction: 919 hints retained, no Japanese or key change. W31 was not yet merged when the note was written.

- **W31.1** `grammar/connected-text-grammar.json`, six `stages` exercises: the classroom-preparation, changed-meeting-place and cooking-handover pairs reveal completed versus outstanding actions through hints on past/result expressions, negation and まだ/もう. RU removed 26 occurrences across both members of the three pairs, retaining neutral nouns and safe lexical hints.
- **W31.2** Same file, six `rules` exercises: 必要 in the classroom-membership and already-submitted pairs, and いりません in the lunch-opt-out pair, disclose the required/optional contrast in combination with the other hints. RU removed six occurrences, not every negation or membership hint.
- **W31.3** `grammar/sentence-composition-intermediate.json`, lost-wallet and bedtime-stories: glossing 見つけてくれました and 読んでくれました with a recipient resolves the beneficiary assignment tested by のおかげで versus は. RU removed these two hints without changing the prompts, keys or other vocabulary.
- **W31.4** In the immutable authored order of the closing set, all six pairs put required/arranged first and optional/prepare second. The marathon/commute ordering items repeat the tame-b key. Retained fixed-order limitations, not wrong-key findings; no device ordering or learning-effectiveness claim.
- **W31.5** The sentence-composition article contains worked answers or role explanations related to later exercises (Russian review references lines 27, 37, 57, 72 and 77). They support scaffolded practice, not evidence of unseen transfer. Resolve the corresponding pinned-English locations before proposing an upstream change.

## W33 (RU #209; 2026-12-11)

Scope: `grammar/connected-text-grammar-intermediate.json`. The coordinator read the review, coverage and exact source-span register (and, for the follow-up, all eight exact registered source objects and the full final Russian report/coverage), but did not independently audit English presentation or run either client. Not wrong-key findings or reproduced English client failures. Evidence: initial reviewer snapshot RU `3035ee2f5357199f5dcdd4a120e56f19b18c47f8`, preserved review/coverage/provenance at RU `024aaa7a4` (native W33 reviewer), original-author correction RU `0708da227bf6b90a7e1390e9c0baf723591e9726`; qualified Russian learner/source acceptance later binds RU `1b6b646e740f6a6e40373001858912bd0834d5d9` (same-reviewer report/coverage 003 resolves F1–F5 within their exact surfaces, retaining source-language, fixed-order, ordinary-feedback and conditional-reverse carryover limits).

- **W33.1** (preliminary review candidate) Four cross-item restatement hints, exact pinned-source objects recorded in `w33-span-changes.json` with 言いかえれば, headword 言いかえる, English gloss "put another way": library-rules-a [83,89), library-rules-c [82,88), weekend-survey-a [139,145), weekend-survey-b [141,147) (IDs prefixed connected-text-grammar-intermediate-). The partner slots in library-rules-b and weekend-survey-c choose つまり against また/あるいは. The Russian review found that the translated restatement gloss supplies the tested relation, including in forward authored order; the source English gloss is a candidate for owner review. The RU correction removes the four Russian hints while preserving Japanese prompts and keys. Related forward and reverse carryover cases remained under the same Russian review, not confirmed additional English findings.
- **W33.2** (final source-span register) trip-email-a 話 [120,121), gloss "topic; talk", together with 変わります [122,127), gloss "changes": the pair can supply the topic-change relation at trip-email-b's corresponding blank.
- **W33.3** (final register) kitten-garden-b 見ると [41,44), gloss "looking (out)": perception supplies the partner's discovery relation if b is seen before unanswered a.
- **W33.4** (final register) street-lights-b おかげで [63,67), gloss "thanks to that": beneficial causation supplies the partner's result relation under the same reverse condition.
- Not attributed to English: the RU correction also masks the two named b-translation slots and removes added Russian perception wording before the masked kitten slot. No additional removal was required for 結局, その後 or 一方 (conclusion, chronology and contrast/coexistence differ from the partners' tested relations). F2 duration and F3 comparative-quantity gloss corrections are Russian-specific.

## W34 (author editorial notes, 2026-12-12)

Reported by the native W34 author via the W34 controller; not independently verified by the coordinator. Optional wording/redundancy concerns only; NOT established factual defects.

- **W34.1** `kanji/王.md` lines 49–50 appear to repeat JMdict entries (redundancy).
- **W34.2** `kanji/子.md` line 56 places adjacent parenthetical annotations on 硝子.

## W35: `grammar/result-topic-connectives.json`, `articles/result-and-topic-connectives.md`

P1–P4: W35 learner review 001 unpublished notes (independent W35 learner reviewer; RU target `c995a8e8`, source d63eadf); not verified by the coordinator. A-items: W35 author unpublished notes (recorded against the author's signed session head `d3df0753818fc72de8a77311bf449bdb40b3887e`, which was never pushed; the public W35 author commits are `c995a8e8` and `16dd34dc`), not independent findings.

- **W35.P1** (UNVERIFIED) Items tsumari-part-time-party, tsumari-family-time and tsumari-manual-meaning accept すなわち as extra-correct in casual つまり contexts; the article (lines ~149–153) says neither word is wrong in the other's contexts. Review 001 cited the Bunpro 即ち page (fetched, HTTP 200) as contrasting formal 即ち with casual つまり and cautioning that 即ち conveys correspondence while つまり is "purely summarisation". No source read establishes 「すなわち、どういうこと？」 or casual summary use after いろいろ話したけど as natural. The owner may re-examine these acceptances. Not an RU correction: answer classes were immutable and RU retains the formality qualification. Independent, but overlaps the author's register note (W35.A1).
  - **P1 qualification (controller report ~04:50Z, same reviewer's supplemental read):** the Bunpro 即ち explanation distinguishes correspondence from summarisation. It does NOT establish the formal-versus-casual contrast that review 001 attributed to it. The lack of an exact casual example does not show the accepted すなわち is wrong. P1 therefore remains only an UNVERIFIED naturalness question with no established supporting citation. Review 001's page attribution gets an append-only correction in the corrected-head recheck.
- **W35.P2** Article lines ~159–161 and the sunawachi-earth-rotation explanation say ちょうど一回転 in 24 hours. NAOJ koyomi wiki 恒星時と太陽時 (HTTP 200): one rotation per mean solar day (24 h) relative to the Sun, one per sidereal day (≈23 h 56 m) relative to the vernal equinox; the claim holds only in the solar frame and as a mean. Source-precision note; no RU learner defect; RU faithful. Independently checked by the reviewer; the W35 author raised the same point but marked it UNVERIFIED and did not source it.
- **W35.P3** Span この度 in sate-letter-business is glossed "on this occasion; recently (formal)"; JMdict 此の度 gives "this occasion; at this time; now", without "recently". Minor gloss note. RU F1 (calque «по этому случаю») is a separate RU matter.
- **W35.P4** zensha-dictionary-heavy, zensha-dog-walk, kousha-night-class and kousha-bus-traffic rely on ordinary-world defaults (author's list: physical vs software weight, daily dog walk vs a particular cat's habits, daytime work vs morning class, train vs road bus). The prompts print the decisive attributes (重い, 散歩, 昼間働いている, 道が混む). No action recommended; RU uses the ordinary scenario.
- **W35.A1** (author-only, unadjudicated) Register claims at article lines 95, 106–108 and 149–153, in sate-letter-business and in seven tsumari/sunawachi extra-correct branches: the source asserts letter-guide acceptance of ところで and interchangeable つまり/すなわち. The author did not fetch the Bunpro pages or the unnamed letter guides.
- **W35.A2** (author-only, unadjudicated) Authored order/article: 43 items in primary-key blocks (3/3/3…); the article supplies many exact completed prompts; definition/entity hints scaffold; five former/latter tasks have explicit cue definitions. Not 43 independent transfer tests; reader visibility untested.

## W37: `articles/correction-and-contrast-connectives.md`, `grammar/correction-contrast-connectives.json`

EN-1–EN-4: W37 learner reviewer notes (also in the W37 controller's owner notes); native/source naturalness UNVERIFIED; qualified learner acceptance at RU `0a2ba0b1d5a6c96d2b21f3e38ffb42a7b770c629`. A-items: attributed to the W37 author (author head RU `ee118424672144d8f68be91d0de0d3c85b215eef`), author-only, unadjudicated; exercise numbers as reported (ex 7 possibly zero-based).

- **W37.EN-1** (low; editorial) Article lines 151–153, "…both can be heard, so the practice avoids that use when it contrasts the two.": the referent of "both / the two" is implicit (reviewer reading: 一方で and 代わりに; controller summary: one-versus-other connectives vs readings). Likely cause of RU F1, resolved in RU. Suggestion: name the pair. Confidence high on the ambiguity; no Japanese fact affected.
- **W37.EN-2** (low; UNVERIFIED) Article line 47 says というより "often follows a noun or な-adjective directly; だ optional". The Bunpro というより page (fetched 2026-12-12) shows （だ）, but its prose says nouns/な-adjectives take だ except in casual speech (omission framed as casual). Corpus frequency not checked; not a demonstrated error. Suggestion: qualify or cite.
- **W37.EN-3** (very low) The mushiro items' ほう gloss "side (in comparisons)" mildly echoes the 比較 label. Judged non-disclosing because より…ほうが is printed in the prompt; RU kept it. Optional: "side; direction".
- **W37.EN-4** (very low) Explanations for exercises 6 (toiuyori-teacher-friend) and 20 (ippoude-work-study) use she/her for Yamada; the Japanese is gender-unspecified. RU inherits the feminine. No learning impact established.
- **W37.A1** Article formation row "Noun + の／である" before 一方で: のである一方で is natural, bare の一方で questionable.
- **W37.A2** Ex 7 rationale "もう…ようだ marks the better wording" is imprecise; that is not the というより mechanism.
- **W37.A3** Ex 17 says "because they were cheap" for 安いと思って; RU is literal «думая, что она дешёвая».
- **W37.A4** "Two seasonings" for sugar and salt; RU names сахар и соль.
- **W37.A5** Evidence strings in ex 24/29/30 state the tested relation ("in return for", "another advantage", "more exercise"); pre-answer visibility not exercised in a reader.
- **W37.A6** 反って "also seen" and the って言うより variant were not dictionary-checked.
- **W37.A7** Hint notes: ほう in ex 8/9; ex 24 もらった/手伝って/ごちそうした and ex 17 高くついた/安い narrate without naming the relation.
- **W37.L1** Source-inherited limits (already public in RU): blocked primary-key authored order plus article priming (16 items verbatim, 18 including near matches; 18 of 31 exercises reuse an article example), so the set is not 31 independent transfer tests.

## W38: words/ひんやり, words/砕く, kanji/安, kanji/流, kanji/騒

W38 intake: no EN defect. Author items are author-only; learner items were reported publicly only as a Low RU precision item.

- **W38.1** (intake/author) `words/ひんやり.md` L26–27: "`[ひやひや](ひやひや.md)` … but its card focuses on apprehension" is presence-dependent. RU handled it by D4 (sense contrast from JMdict senses 1–2 of ひやひや).
- **W38.2** (intake) `words/砕く.md`: "砕 has its own kanji card, linked above." is a presence statement (砕 is outside the default cohort).
- **W38.3** (author) `kanji/安.md` "Additional word pair: [JMdict] … entries 1154070." gives one ID for 安らぎ and 安泰; not verified which word it is or whether a second ID was intended.
- **W38.4** (author; wording only) `kanji/流.md` uses plural "entries 1489300" / "entries 1428720" for single IDs.
- **W38.5** (author) `kanji/安.md` labels its Kotobank URLs "Digital Daijisen"; not re-opened.
- **W38.6** (author + learner) `kanji/騒.md` "うれい is listed only by KANJIDIC2": the author only confirmed that the Weblio Digital Daijisen 騒 entry lacks うれい (the other absence claims are inherited). The learner found the claim holds within the named sources (Joyo table p.99 gives ソウ/さわぐ; Digital Daijisen gives [訓] さわぐ; JMdict has no 騒 word read うれい), but Japanese Wiktionary (via Weblio mirror) lists うれい as a 表外 kun reading, so "only" is bounded by the consulted sources.
- Not EN issues (learner): "restless and unsettled" is fine in EN (RU wording matter); `kanji/気.md`:47 is not an EN issue.

## W39: `grammar/n5-actions-time.json`, `grammar/time-linking.json`

Sources: W39 controller intake (no CLEAN verdict; feedback, external sources and device not reviewed), W39 learner round 1, W39 author notes. Content-reading observations, not Android defects; not verified by the coordinator unless stated.

- **W39.1** n5-time-running-habit and n5-time-teaching-habit: hint spans 毎朝 [1,3) "every morning" and 毎週 [1,3) "every week" gloss the exact recurrence evidence for the 習慣 key. RU F01 removed them under the #195 comment 7570718913 exception; the same spans are still present in EN at d63eadf.
- **W39.2** n5-time-experience-kyoto/-sushi and n5-time-episode-kyoto/-sushi share the pre-answer cue "経験 (けいけん: たことがある, having an experience)"; たことがある is printed in the prompts, so a string match yields all four keys. RU F02 moved the mapping answer-side only.
- **W39.3** n5-actions-time (24 distinct cues): the 18 interpretation items (exercise starts at lines 96, 150, 212, 258, 304, 358, 420, 471, 522, 573, 632, 683, 734, 793, 1224, 1265, 1306, 1355; translation five lines after each ID) begin with a solved English scene, e.g. "The window is already open and stays open; nobody is in the middle of opening it in this scene", "I have not eaten lunch yet". RU moved these post-answer.
- **W39.4** (author) time-linking acceptedAnswers for 原因 include げいいん (rain-stopped-train, dark-road, train-no-arrival-negative-reason, quoted-commute-accounts-negative-reason); the reading is げんいん, so this looks like a typo or a tolerance entry; preserved in RU.
- **W39.5** (author) Wording "present the arrival/departure as not presented as already completed" doubles "presented".
- **W39.6** (author) Evidence strings refer to a "supplied scene" / "supplied past-employment context".
- **W39.7** (author) hot-room-window condition-message: 窓を開けたら、外で鳥が鳴いていました is a discovery たら; the label "condition/trigger for the result" fits loosely; the source explanation already says there is no causation; kept.
- **W39.8** (author attention points) time-linking-hot-room-window-concession-message negative cooling gloss; 6/8/4 grouping; article priming.
- Not defects (intake): time-linking has 20 single-use formation cues plus 6 interpretation/deadline partitions; the formation cues are deliberate.

## W40 (24 N1 kanji): W40 author notes (2026-12-12)

Author-only; not a new audit of all 76 objects and not a global audit. No EN availability claims were inherited (compound-sound article; 覧/輩 lists; 診/看, 瞳, 熟, 益).

- **W40.1** The EN comparisons 救–貯/保 ("save"), 盛–仕 ("serve") and 覧–仰 ("look") are partly English-lexical; they do not hold under the Russian labels. Source guards are conservative and kept; RU states the relations without manufactured synonymy (仰 is absent in RU).
- **W40.2** 煮やす gloss "to cook inside" (JMdict 1322530, batch-146) is a misleading calque in the author's view. 精選版日本国語大辞典 にや・す (Kotobank 3138569): sense 1 よく煮る/沸かす (cooking thoroughly), sense 2 業を煮やす; JMdict 1877800 marks 業を煮やす as an idiom. RU uses «как следует проварить» and the attested idiom.
- **W40.3** The EN shorthand about further Kanjipedia readings for 瞬 does not enumerate the overlapping JMdict forms: batch-147 records 1341200 (またたく/まばたく/まだたく), 2831001 (archaic めたたく) and 2831002 (しばたたく/しばたく) support the comparison, but the EN wording is loose.
- **W40.4** (from W40 F2) The 展 lesson's "unrolling or rolling it" can suggest rolling an object up. Digital Daijisen てん【展】 senses 3–5 and てん‐てん【展転】 distinguish looking end to end, opening something rolled, and rolling (intransitive).
- **W40.5** (from W40 F5) JMdict 1582000 敵 (batch-142) sense 2 (menace, danger, threat, enemy) carries no "figurative" label; check whether the EN lesson labels it figurative. RU removed the label.

## W41: conditionals-core (30), conditionals-contexts (34), japanese-conditionals article

W41 controller notes; mechanical screen only.

- **W41.1** Mechanical screen: 118 hint spans in 45 contexts, 33 cue-run/prompt hits in 26 contexts, 44 timing/polarity cues with completed English meanings. These are pointers for review, not defects.
- **W41.2** Judged legitimate in the screen: 毎日 in cond2-ba-do is form-building; the rain/no-rain pair tests polarity; 毎朝 in cond2-hypothesis-not-student has a counterfactual role; なら/場合は and one-character hits are not automatic disclosure.

## W42

W42 reviewer/boundary note: no confirmed EN correction. W42 intake note: no new EN defect; the minute/hall/lie passages and guard wording are RU localization; no dictionary review.

- **W42.1** Kanjipedia 画る supports 計画する / はか－る with △.
- **W42.2** The Kotobank 唇 fetch did not verify the Jitsu block; the Jitsu attribution stays inherited with its qualifications, not verified for the おどろく sense.

## W43: descriptive-contexts set, `articles/ease-methods-and-descriptive-forms.md`

W43 intake candidates are UNVERIFIED; author and learner/reader reviewer notes as marked (W43 RU snapshot `f103cd34f08912462122f16a4992f11ef503d4f7`). No reader run.

- **W43.1** (intake; UNVERIFIED) Hint-disclosure candidates:
  - descriptive-contexts-nonmetal-lid: 本体, ふた, 木 (金属 is a negative control).
  - reply-to-work-style-antecedent / -already-doing: できます, しています, もう, 働いています.
  - lid-versus-body-lid / -body-too: 不明, 本体, ふた, 木.
  - voice-without-singing-quality / -singing: 何も, 話していません, 歌っている.
  - expression-not-motive-appearance / -genuine-feeling: 困った, 顔, 演技, 分かりません, 本当に, 困っていて, 分かります.
- **W43.2** (author) Nonmetal-lid exception candidate (RU #195 comment 7570718913). EN repo instructions at `6af98cb` (descriptive-contexts.json L1656–1665) already record the hazard; 265 spans kept.
- **W43.3** (intake + learner) All nine pairs put 言える first; pair positions 5/6, 7/8, 9/10, 15/16, 17/18, 19/20, 25/26, 27/28, 29/30.
- **W43.4** (intake) Opening scope wording, article lines 13, 14, 211, 317, 318: the opening calls the bridges recognition-only, while section 5 and the ending describe the scored 30-item set; section 6 really is recognition-only. (Learner: the productive ledger's recognition-only characterization is qualified by a later scored follow-up.)
- **W43.5** (intake) Article priming.
- **W43.6** (author + learner) IDs used as URL fragments describe status (…-recycled-card-direction-reversed, …-watch-not-manufacturing-assembling, …-reply-to-work-style-already-doing); the learner treats ID exposure as a conditional concern.
- **W43.7** (author) Article line 352 has an external URL to docs/grammar-descriptive-contexts-sources.json pointing at EN main; kept.
- **W43.8** (learner) EN glosses at the W43-R1–R4 addresses express the same labels; this does not order an EN report. The learner rejected overbroad leak interpretations.

## W44: kanji/慎, kanji/憲, kanji/栓

No fresh defect; adaptation pointers only.

- **W44.1** `kanji/慎.md` 51–52: "deliberate".
- **W44.2** `kanji/憲.md` 86, 122: officeholder/public; legal vs physical constitution; mathematical vs legal law.
- **W44.3** `kanji/栓.md` 57, 59: "seal" (stopper vs stamp); 判 guard.

## W45: try-prepare / onomatopoeia / benefactive sets

W45 intake and author notes; no reader run.

- **W45.1** try-prepare-complete-letter-discarded and -meeting-asleep: 困った [0,3) (こまった/困る) glossed "oh no; I am in trouble in this exclamation". Strong 不本意 vs 完了 hint candidate; RU gloss «здесь восклицание: вот беда; у меня неприятности»; #195 adjudication pending.
- **W45.2** Onomatopoeia cohort 2/3/4: the guide is an entry point; the literal accepted answer appears in cues in 59/61 exercises.
- **W45.3** onomatopoeia-feelings-and-manner: 59 literal matches in 64 singleton cues.
- **W45.4** `docs/grammar-benefactive-requests-sources.json`: the ledger says 36 exercises/78 spans vs the current 40/106 (four transfer tasks); the historical receipt is not acceptance of the current bytes.
- **W45.5** Fixed-order cueing is a hypothesis only.

## W46: kanji/穏, kanji/耗, kanji/紫, kanji/腐, kanji/魔

- **W46.1** `kanji/穏.md`:48 says "three Starter distractors fill every wrong slot … in all pools", but the pinned QuizBuilder.options reads candidates from the supplied `all` list. Merits a bounded owner investigation; callers not traced; not a demonstrated device defect.
- **W46.2** 耗/紫: unresolved qualifications must be preserved (not adjudicated).
- **W46.3** `kanji/腐.md`:49 "spoil" (decay vs pampering): adaptation pointer.
- **W46.4** `kanji/耗.md`:92–95 English "letter": adaptation pointer.
- **W46.5** 魔 must be read at d63eadf; the B196 draft is not authority (see Non-content notes).

## W47: `ability-perception.json`, `n5-requests-rules.json`

W47 author and W47 intake notes; bounded screen. Negative screens are clean (no word buttons, no 困った/しまった, zero equal cue/prompt runs). The first 14 n5-requests-rules formation items are legitimate. The author kept 137 memberships. Offsets as recorded (start:end).

- **W47.1** (author + intake) recording-machine L1437: 機械 2:4; its reading きかい equals an accepted answer for 機会.
- **W47.2** (author + intake) transfer-road-access L1935: 新しい 12:15, 道 15:16, できた 17:20 (vs 運転 0:2); できた glossed "was built" (RU «появляться; здесь о дороге — её построили»).
- **W47.3** (author + intake) Learning/continuation glosses: swim-training L818 習った 5:8; play-training L891 練習 4:6; transfer-piano-training L1854 練習 14:16, 続けた 17:20 (vs 練習場所 0:4, 前 5:6, 今 23:24).
- **W47.4** (intake) room-reservation L964 予約 2:4; airport-ticket L1021 切符 2:4.
- **W47.5** (intake) transfer-library-announcement L2032 and -recording L2129 share 予約した 16:20 (feedback carryover possible).
- **W47.6** (intake) n5-requests-rules: n5-rules-short-no-eating L818, -no-drinking L859, -homework L908 and -go L949 say "must not" / "have to" pre-answer while the task asks 禁止 vs 義務.
- **W47.7** (intake) n5-requests-rules: strong-enter L981, strong-touch L1022, polite-enter L1054 and polite-touch L1095 contain "forceful warning" / "ordinary polite instruction", which names the register.

## W48

- **W48.1** No new defect. Guard/availability text gets presence-neutral translation; the B196 魔 draft is outside d63eadf; structural title pointers and source-only readings remain unverified linguistic questions.

## W49: `transitivity-results.json`, `passive-participants.json`

Do not auto-approve; #195 exceptions needed.

- **W49.1** transitivity-results L1488 transfer-meeting-chairs and L1617 transfer-meeting-spares: もう [18,20) "already", まだ [34,36) "not yet".
- **W49.2** passive-participants L1453 ichidan-potential 治った [2,5) "healed; recovered"; L1584 kuru-potential 休み [3,5) "a day off".
- **W49.3** transitivity-results L1375 transfer-open-fridge: わざと [25,28) "deliberately" and 分かりません [43,49) "do not know".
- **W49.4** transitivity-results L1754 transfer-cancelled-meeting-namecards: 中止 [3,5) "cancellation".

## W50: kanji/弐, words/二, kanji/桟, kanji/勇, kanji/官, words/芝居

W50 intake notes.

- **W50.1** `kanji/弐.md` and `words/二.md` have no guard between "two (formal numeral)" and "two": a possible EN meaning-quiz overlap (app not run). The titles differ, so exact-title de-duplication would not apply; the same-family neighbour `kanji/二.md` is titled "two".
- **W50.2** `kanji/桟.md` excludes 架/欄 without the usual "These N cards are excluded…" paragraph.
- **W50.3** `kanji/勇.md` dash style and `kanji/官.md` parenthesized reading style differ from neighbouring cards.
- **W50.4** `words/芝居.md` 芝 gloss changed "grass; turf" → "turf; lawn", consistent with `kanji/芝.md`; recorded only.

## W51: `articles/volition-plans-and-goals.md`, `plans-goals.json`

W51 controller notes; W51 learner reviewer notes (reviewed RU `a9ce837490901e79c02413a2f02d304dcc7c7db9`, non-final).

- **W51.1** Article lines 280–287: the "original" 17+8=25 count vs the current 27 (two transfers); a historical count.
- **W51.2** plans-goals.json:1499 cue "not evidence that nothing is planned" may narrow the interpretation.
- **W51.3** Article lines 307 and 309: two external URLs point at mutable EN main; RU evidence should bind to d63eadf.
- **W51.4** photo-permission 撮りたい [33,37), いい [57,59); grandmother 祈りました [21,26): known candidates (see W53.2, W53.7).
- **W51.5** (learner) transfer-weather-dependent-festival: the source instruction contains cancellation-vs-no-plan reasoning; W51-L1 was adjudicated against RU bytes only.
- **W51.6** (learner) The Bunpro よていだ page's caution reverses the modifier/modifiee direction; do not use it as authority.

## W53: causative-perspective, hopes-wishes, degree-and-polarity, means-and-scope, quantity-zutsu

W53 unpublished planning notes (EN-source and presentation candidates; planning only, no approved edits). W53's intake screened five sets; only causative-perspective and hopes-wishes were adopted in W53, and the other three moved to W59. Mechanical screens of `grammar/causative-perspective.json`, `grammar/hopes-wishes.json`, `grammar/degree-and-polarity.json`, `grammar/means-and-scope.json`, `grammar/quantity-zutsu.json`. Limits: no external linguistic sources reopened; no independent learner verdict; no actual reader/Android/device observation; no membership exception approved. Dispositions exist only where stated; other entries are screen results.

- **W53.1** causative-perspective transfer-made-to-sing L2738: cue runs 先生 and 生徒 appear in the prompt.
- **W53.2** causative-perspective transfer-photo-permission L2827: hints 撮りたい [33,37) "want to take" and いい [57,59) "fine". Disposition: candidate (wish and evaluation glosses can supply permission evidence).
- **W53.3** causative-perspective: 15 identical-prompt clusters (cause and cp past/negative pairs, cp shortened/expanded forms, causer/actor/object role triples, transfer-running causer/runner pair). Disposition "shared-role-feedback": candidate (role triples and runner-pair feedback teach the counterpart; distinguish practice from transfer).
- **W53.4** Disposition "full-short-pair-sequence": candidate (sister conversion cues and prior explanations supply the other form; inspect the actual reader sequence).
- **W53.5** hopes-wishes: the cue run ですね appears in the prompt for sports-day-weather L216, classroom-warmth L267, library-quiet L318, monday-off L369, avoid-oversleeping L420, ticket-price L471, work-complexity L522, morning-rain L585. Disposition: operation-specific review (printed ですね and entity-code definitions are legitimate operation context; do not ban blindly).
- **W53.6** hopes-wishes claim predicates: 望んでいる [23,28) "hoping for" in negative-exam-hope-supported L948 and -not-supported L1037; 望んでいます [40,46) "is hoping for" in new-person-responsible-supported L1126; 決まっています [40,47) "has been decided" in -not-supported L1231. Disposition "claim-predicates": candidate (assess against each whole interpretation operation).
- **W53.7** hopes-wishes grandmother-return-wish-supported L1336 and -not-supported L1465: 祈りました [21,26) "prayed/hoped". Disposition "grandmother-role": candidate (a Russian feminine past gloss may identify the outer participant; unaccepted example «молиться (здесь — прошедшее время)»).
- **W53.8** Disposition "supported-first": candidate (all three hopes claim pairs are supported-first in source exercise/group order; no reader run).
- **W53.9** hopes-wishes: the prompt 「明日の朝は____ですね。」 is shared by two items (one identical-prompt cluster).
- **W53.10** Near-kana screen: 今日 きょう at [19,21) and [48,50) in transfer-photo-permission vs answer きょか; 帰る [36,38) かえる in grandmother-return-wish-supported vs いえる. Disposition: screen-only, no demonstrated disclosure (three distance-one pairs are not equal readings or homophones; no removal follows).
- **W53.11** degree-and-polarity cue runs in prompts: books-most-present L736 and books-hardly-present L880 (あります, ほとんど); meal-nearly-eaten L1032 (食べました, ほとんど); meal-barely-touched L1145 (ほとんど); classes-most-attended L1258 (出席しました, ほとんど); classes-hardly-attended L1371 (ほとんど).
- **W53.12** degree-and-polarity: まだ "yet" in books-most-present [16,18) and books-hardly-present [33,35).
- **W53.13** degree-and-polarity: いい "good; acceptable" [33,35) in casual-positive-permission L1940 and casual-positive-prohibition L2054.
- **W53.14** degree-and-polarity exact readings equal to the answer: meal-nearly-eaten 食べました [29,34) "ate" = たべました; classes-most-attended 出席しました [28,34) "attended" = しゅっせきしました.
- **W53.15** means-and-scope: form-rule-not-event-already-submitted L883 もう [35,37) "already"; unsolved-category-negative-property L2326 まだ [9,11) and [32,34) "yet"; unsolved-category-already-solvable L2447 まだ [9,11) "yet" and もう [32,34) "already".
- **W53.16** quantity-zutsu: cue run ずつ in the prompt of stickers-not-established L827 and finished-photos-not-established L1103; 7 identical-prompt clusters.

## W55: tendency-noun-suffixes

Screening candidates, not confirmed English defects; no external source audit performed.

- **W55.1** tendency-noun-suffixes-ppoi-childish / -ppoi-grown-up: stage adverbs can carry discriminating evidence; inspect the actual RU operation before deciding.
- **W55.2** tendency-noun-suffixes-mi-painkiller: span 止め [9,11) (どめ): segmentation next to the target inside a lexical compound.
- **W55.3** tendency-noun-suffixes-muki-picnic-weather: do not add the suitability conclusion to the RU instruction.
- **W55.4** gachi/gimi/ppanashi/sa/teki/muke occurrences: lexical hints can gloss exactly the target evidence; no blanket removal approved.

## W57: hearsay-naming-frames, quantity-zutsu (wave in progress)

Unpublished W57 intake observations; UNVERIFIED candidates for later operation-specific independent review, not confirmed defects or an acceptance verdict; no adjudication. Limits: no live external linguistic source pages reopened; no native-speaker, actual-reader, device or learning-effectiveness verdict; the chosen source was read completely via bounded packets, alternatives received structural inventory and targeted samples; no candidate is a preapproved hint exception. Exercise IDs below are prefixed hearsay-naming-frames- unless shown in full.

- **W57.P1** dog-lover, tv-left-on, senpai-idea: the source dog-lover explanation uses an inferred female pronoun, while accepted first-person variants include masculine-associated forms; the Japanese response does not itself establish a categorical speaker gender. Do not infer a confirmed Japanese or grading defect from the English pronoun alone.
- **W57.P2** walked-home, tv-left-on, senpai-idea: three vocabulary occurrences (どうして, 妹, 先輩) exactly match an accepted string through text, reading and headword; each is already among the cue's supplied alternatives. Nine field-level hits are three occurrences, not nine independent leaks.
- **W57.P3** rain-any-moment, three-hours, bitter-medicine, nekojita-def, practice-enough, dog-or-cat, night-person, film-boring: hints such as 今にも, じゃあ, どうして, 意味, 見て ("judging"), 方 and うーん may gloss decisive contextual evidence or protected grammatical material. Presence of a relevant gloss does not by itself prove disclosure.
- **W57.P4** walked-home: span しまって [48,52) is auxiliary material inside a larger verbal construction, not ordinary lexical segmentation; no edit/removal decided.
- **W57.P5** quantity-zutsu-stickers-unit 二枚 [12,14) (two-item gloss) and quantity-zutsu-containers-unit 百ミリリットル [11,18) (100-millilitre gloss) can expose the requested per-unit numeric answer; later total questions share the same scenes. Alternate-unit candidate, not an approved exception or proof that every numeral hint is unsafe.
- **W57.P6** The quantity companion describes absent quantity-scope practice and app discovery controls; interpreting-only serial claims can also be primed by earlier feedback or a fixed supported-first arrangement. The quantity corpus was structurally measured and sampled, not fully independently reviewed.
- **W57.P7** sister-cold: the rationale/evidence calls the speaker far away, but the Japanese names the sister's residence and yesterday's weather and does not state the speaker's location. The reported source and past time support the intended answer independently. Narrow source-explanation observation; no change to the Japanese prompt or accepted strings.
- **W57.P8** hanami-meaning (learner slice 2, U01): the source rejects という in 「花見」____、桜を見ながら食べたり飲んだりすることです。 with the rationale "a comma follows, and the rest of the sentence explains the word". The complete alternative 「花見」という、…ことです would be a topicless, elliptical naming reading (the という phrase modifying こと), available only with outside context. Coordinator adjudication for RU: key kept, not a grading defect for this isolated definitional item; the source rationale leans on the comma, which is a supporting rather than decisive cue. Not an external corpus certification.

## W59: quantity-zutsu, degree-and-polarity, means-and-scope, Quantity/Numbers articles (wave in progress)

Unpublished intake observations; verdict UNADJUDICATED. Limits: no independent learner review, Russian draft, live-reader execution or device test; no hint removal, gloss guard, Japanese correction or ordering change authorized. Scope of the hint inventory: all 621 original hint occurrences and complete segmentation; each proposed exception would need an occurrence-specific independent finding. Several items overlap W53/W57.

- **W59.1** Numerals/counters directly gloss the requested quantity: quantity-zutsu-stickers-unit L162 二枚 [12,14) (accepted 2); containers-unit L306 百ミリリットル [11,18) (100); reading-days-unit L450 三ページ [14,18) (3); entry-groups-unit L610 二人 [8,10) (2). Open question: numerical decoding, per-unit interpretation or both; no blanket numeral removal.
- **W59.2** Hints translate the exact stage/polarity evidence: seven もう/まだ occurrences, the degree little-sleep negative predicate, the means unsolved-category negative/positive claim predicates, and zutsu completed-photos evidence.
- **W59.3** Permission/evaluation words: degree casual-positive permission/prohibition いい [33,35); means app-not-best-tool-best-tool よい [36,38) with 一番 [34,36). Literal "good" alone is not proof of safety.
- **W59.4** Cue boundaries: all 21 global cue strings / 22 per-set memberships, particularly the first six degree items and all zutsu claims, may pre-translate the conclusion; zutsu claims belong in the cue and must not disappear.
- **W59.5** Ordered pairs: 22 supported-first pairs (degree 13–24, means 1–24, zutsu 9–16); seven zutsu repeated-prompt clusters; the sticker prompt repeats at positions 1, 2, 9, 10.
- **W59.6** Study cards: four article-card links, zero exercise word buttons; the 全然 card includes 全然いいよ and the ほとんど card includes the sleep sentence.
- **W59.7** Spelling collisions: two exact span occurrences with four text/reading hits, meal-nearly-eaten 食べました [29,34) and classes-most-attended 出席しました [28,34); the cues already provide both predicate alternatives, so exact equality does not decide leakage; near-kana/homophone coverage not exhaustive.
- **W59.8** Gender (RU-gloss risk): invited-subset 名簿 participants and first-person attendance/meal/distribution reports; do not invent Japanese grammatical gender or participant identity; the grandmother-role precedent (W53.7) is not an automatic defect here.
- **W59.9** Presence: the Quantity article L632–677 describes quantity-scope's 52 exercises, which are absent from the supplied RU wave; earlier practice references and the Numbers article L303–316 / L821–827 also need source-qualification review.

## Waves without recorded EN-source notes

W22 and W24 explicitly recorded none. Waves not listed above had no EN-source notes in the inputs to this compilation; absence here does not mean a wave found nothing.

## RU-side follow-ups noted

These are Russian-repository matters recorded alongside the English observations; they are not English candidates. They were recorded when noticed; later waves may already have resolved some of them, so verify against current `main` before acting.

- RU `NOTICE.md`:60 still names EN `6af98cb` rather than the d63eadf target (W14 child report; W15 note), for the later NOTICE/attribution refresh.
- W15 (coordinator-verified): `words/忍耐.md` (`kanji: [忍, 耐]`) and `words/模倣.md` (`kanji: [模, 倣]`) depend on N1 kanji 忍 and 模, which had no RU lesson yet; `words/耐震.md` depends on N2 震 (W16 cohort). Only 耐震 is unblocked by W16; 忍耐 and 模倣 wait for an N1 kanji wave.
- W23: naturalness of RU «является студентом/учителем» UNVERIFIED.
- W37: nine swapped rationale directions were caught and fixed before submission (RU process).
- W38: EN removed "騒 has no card yet." from `words/物騒.md` once `kanji/騒` was authored; RU had it at L26 (resolved on RU main by W38: the sentence is gone and the card links `kanji/騒`).
- W39: the article's "-ing" comparison (lines 3–5) is an RU adaptation need, not an EN defect.
- W40: F1/F3 RU glosses «тушить»/«вид» are RU-side (JMdict 1322540, 1610960).
- W41: seven absent-target links into five files need RU adaptation.
- W45: 19 onomatopoeia cohort guide links are absent in RU.
- W50: RU `kanji/煩.md` readings ハン/ボン/わずら.う rely on examples absent in RU (煩う, 煩悩, 煩雑), leaving empty lists; availability counts in 趣.md:45, 飼.md:44, 鮮.md:43 and 黙.md:47 (nine/four/ten/two cards).

## Non-content notes

- Host/tooling (W40): a default Windows `git archive` adds a terminal CR to EN stroke exports. Not a content issue.
- Whitespace (W35): `git diff --check` flagged 46 EN Japanese blockquote hard-break lines with two trailing spaces; these are intentional Markdown hard breaks and were kept.
- Post-target English publication B196 (reported 2026-12-04 by the separately owned English N1 coordinator; publication checks not independently repeated by the RU coordinator): content commit EN `65605f46fc79c86c327b9b1b4ee28f34d0c61bdf`, receipt commit EN `55f0e01814ffe56766b00faf4d07cfb8f56c6a4c`; reported scope ten new kanji, 14 new words and 19 reused entries, with new direct meaning exclusions for 還元 and 輪郭; [owner checkpoint and publication receipt](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7419284885). CI, immutable ZIP and anonymous indexed-release checks were reported passed; the separate English issue 72 repair was not yet a translation baseline. Disposition: post-target reconciliation candidate, outside the d63eadf scope of this list (not part of W1's 11,051-object inventory); per W46/W48, the B196 魔 draft is not authority for d63eadf items.
