# W28 — 34 N2 kanji, 19 N1 kanji and five words

Author reconciliation for [#197](https://github.com/stop-cran/learning-japanese-ru/issues/197), part of [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7). This is not a review, checkpoint or release approval.

The immutable English target is `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; the Russian base is `5cac72e7089fd550ba98fbe7776ebdec03fff156`. No working English directory is an input. An adapted Russian title or explanation does not change the source identity of the Japanese lesson. Existing KanjiVG attribution and its CC BY-SA 3.0 exception apply to the raw stroke copies.

## Title rule declared before comparison

Apply the W15 screen to the Russian titles, not the English headwords. Split at semicolons outside parentheses; S means a shared normalized segment. Lowercase, fold ё to е and tokenize runs of Cyrillic or Latin letters. E means equal whole-title sets of tokens; A means a proper subset in either direction. Compare every cohort kanji to every other available kanji and every cohort word to every other available word, including its fellow cohort members. Enumerate identical full titles separately. A title hit is a candidate, not an inferred synonym. The client deduplicates equal displayed titles and applies direct exclusions in either direction; a chain of exclusions is not a guard. Examine the named Japanese meaning neighbours as well, even if a Russian token does not match.

## Intake

At this base 953 target kanji are absent (62 N2 and 891 N1). Of the 62 N2 lessons, 34 have no word-metadata dependency requiring a source-changed word edit; the other 28 stay out. Of the words closed by the selected kanji, five enter this wave; リットル is explicitly reserved for a later unit. No cohort member is dropped.

The independent preflight counts 79 reviewed-current inbound cards with 92 link occurrences, and 53 matching optional-link ledger entries on 46 records. Four additional inbound occurrences are deferred with their source-changed linkers untouched: `kanji/国.md` → `words/帝国.md`, `kanji/教.md` → `words/准教授.md`, and `words/また.md` and `words/または.md` → `kanji/又.md`.

The ticket's thirteen absence phrases, searched case-insensitively in the seven named runtime families, match 408 physical lines at the base (330 words, 68 kanji, six grammar, three articles, one counters), versus 399 reported in the ticket. This procedure gives 404 at the preceding card-wave merge, not 399. Six lines at the base mention a cohort name; only 授:51 describes the absence of the incoming lesson. The other five concern a different word or a different sense. The count is limited to this lexicon, not a proof of absence of equivalent prose.

The [source and dependency inventory](w28-intake.json) gives paths, decisions and hashes per lesson. The 53 strokes are separate runtime and tracking entries in addition to the 58 cards: 111 additions, not 58. Thus the anticipated accepted counts are **7,175** tracking records, **6,307** reviewed-current and **3,874** pending, not the ticket's 7,122 / 6,254 / 3,927. This is a denominator correction, not an expansion. The specified weighting gives 92 + 53 + 2×19 + 3×1 = 186 gross debt items, or 182.25 after the 15 quarter-point costs. Neither equals 184; these are counts of the fixed cohort, not a reconstruction of the earlier 61-card trial. The actual 准教授 source has CRLF without empty lines between its front-matter keys.

## What changed

The cohort retains all 34 selected N2 kanji, 19 N1 kanji and five words. None of the five words introduces a word, kanji, quiz or media dependency outside the materialized tree. Source JLPT fields are preserved; the missing levels on 准教授, 帝国 and 皇帝 were not inferred. A reading printed next to an example is not an additional quiz reading. In the new cards the Japanese token screen identified three target strings not repeated verbatim: 鼻はな and 年齢ねんれい are printed with parenthesized readings; the 齢 note presents 齢 and its dictionary reading とし separately, not as an attested word example. All ten Japanese sentence/reading fragments on the five word cards retain the original Japanese text and separator. No new lesson advertises the absence of a question or card: the 辰 table's ジン note concerns the limit of the evidence for a specific reading.

The [registered edits](w28-existing-edits.json) give the original line numbers, full before/after texts and nulls for deletions, including the blank after 皇:34. There are 91 distinct existing cards: 68 with wrappers only and 23 with quiz restoration. Of 92 inbound occurrences, 28 are on 16 kanji and 64 on 63 words; 60 on 59 words are forced by word metadata. They are restored to the English occurrence counts, whether or not a prior author recorded a link omission. The 53 *ledger destinations* removed are not 53 wrapper occurrences. The register contains 129 changed physical lines, including metadata. The [checker](w28-closure-check.py) compares raw bytes after applying these edits at the original offsets and independently strips all new wrappers from wrapper-only files.

The 19 curated positions on 18 existing lessons return to source order apart from 凌's 次/冬 (for 冶/冴), 凝's 写 (for 冗), 激's 敷 (for 撃) and 磨's 座 (for 庫). The six restored exclusions are 激→摩, 創→樹, 唇→畔, 皇→帝, 荘→寮 and 鼓→扇. 皇's コウ example 皇帝 is available again, so the practiced list becomes `[コウ, オウ]`; 倣 is untouched. No source-changed card is revised. In particular there is no attempt to record a new omission *on* one of the four deferred source-changed records.

The eight new curated substitutions are positional: 准 冴→集, 冶→進, 隼→難 (compare the 隹 shape); 畔 畜→町 (田); 寮 寧→字 (宀); 環 琴→球 (王 on the left of 球); 貢 罰→員, 奪→買 (貝 below a different upper element). These are available, distinct shapes with different meanings, not substitutes for dictionary senses. The seven new omitted quiz exclusions are 扇→督, 又→繰, 彫→削, 寮→亭, 悔→哀/惜 and 環→旋. No new narrowed readings. The 17 deferred outbound destinations are 珍→article `ayashii-and-related-words`; 貢→article `compound-sound-changes`; 扇→督; 辰→巳; 畔→畝/畜; 巡→純; 帝→締; 彫→word 彫塑 and kanji 影/削; 寮→寧/亭; 悔→哀/惜; 環→琴/旋. A deferred link is plain text, not a runtime link to a missing file.

## Russian quiz decisions

The screen compared 80,143 unordered same-family pairs touching this cohort (pools of 1,068 kanji and 4,997 words). Both the initial and revised screen returned 38 candidate pairs. Initially 帝 and 皇 shared the full title «император; императорский». The content validator rejected it despite client-side deduplication. 帝 now reads «император; императорская власть», reflecting the pinned explanation, and 皇 restores its source exclusion. There are no remaining equal full titles. The comparisons below concern standalone choices, not bilingual equivalence in every sentence.

| Cohort card → Russian-only guards | Direct reason for each pair |
|---|---|
| 械→機; 樹→木, 設 | 機械 identifies a mechanism; the two labels share «механизм». 樹木 supplies the tree reading of both labels. 樹立 and 設立 can both describe establishing an institution. 樹/創 needs no Russian addition: 創 restores its source guard. |
| 歴→史; 況→情; 珍→希 | 歴史 supports «история»; 状況 and 事情 both describe circumstances; 珍しい and 希有 both support «редкий» without implying identical register. |
| 枯→燥, 乾, 干; 燥→乾, 干 | 枯れる is withering or drying up, not just removal of moisture. 乾く and 乾燥する express drying out; 干る can refer to water drying up, unlike the transitive 干す. Each named pair has a drying sense, without making plants, objects and tides interchangeable. |
| 濯→洗, 漱; 療→治 | 洗濯 and 洗う support «мыть»; the unrestricted «полоскать» can include rinsing one's mouth, which 漱 specifically names. 療 and 治 both occur in 治療 and support «лечить». |
| 畔→岸; 翌→次; 齢→歳 | At the waterside 畔 and 岸 support «берег», not necessarily a paddy boundary. 翌日 is a succeeding day, a specific instance of «следующий». 年齢 and an age in ～歳 both support «возраст». |
| 肯→張, 承; 腕→手, 技 | «Утверждать» can be assent (肯定) or assertion (主張); «соглашаться» is available with 肯 and 承. Russian «рука» covers hand and arm; «мастерство» covers 腕 and 技, independently of the anatomy pair. |
| 膚→皮, 肌; 舟→船; 航→飛, 泳 | 皮膚 and 肌 both support the skin choice. 舟 and 船 can both be ふね, a boat. 航空 and 飛行 concern flight. 航 on water is navigation, not swimming; 泳 is guarded only because the *Russian* bare «плавать» on its card does not identify a swimmer. |
| 荷→貨; 軒→宇; 隅→角 | 荷物 and 貨物 motivate «груз». 軒 and 宇 each have a roof-eaves sense. 隅 and 角 can each name a corner, without making their spatial viewpoints the same. |
| 軟→優, 温 | The three labels can each say «мягкий». Physical softness, kindness and a mild manner are not the same Japanese sense. The two guards prevent an underspecified Russian option; they are not derived from 温's exclusion of 優. |

These are **31 direct values on 21 new lessons**. The necessity in actual practice of the conservative dry/softness, broad-verb and near-synonym guards is **UNVERIFIED**; no learner-performance claim follows. For each pair the bound lesson and the named opposite card, not a transitively connected third card, supply the observed title and context.

Source or restored guards already cover 又/且, 又/再, 帝/皇, 彫/刻, 環/囲, 環/輪, 貢/献, 摩/擦, 摩/磨, 擦/磨, 悔/恨 and 寮/宿. The two word pairs 准教授/助教授 and 皇帝/天皇 are guarded at source; the former terms are distinguished by the 2007 change in rank terminology, and 天皇 is the Japanese emperor's particular title. «Доцент» is not «ассистент профессора». The study of おかず concerns dishes eaten with rice, not an appetizer course.

No guard for 環/鳴: a ring-shaped object and a ringing sound coincide in English, not Russian. A desk 机 is not the card 台 «подставка; счётное слово для техники». 隻 counts ships, it does not mean «лодка» or «судно»; its paired-member sense does not make it the numeral 一. 漱 names an operation, not the body part 口. «Место» alone omits what makes 隅 a corner. These distinctions also explain the three unguarded A hits 漱/口, 隅/所 and 隻/一. 卓, 惜 and 舎 have no kanji lesson at this base. Title screening is not a semantic search of every sense in the corpus.
