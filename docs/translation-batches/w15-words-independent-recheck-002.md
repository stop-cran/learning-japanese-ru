# W15 independent recheck 002 — 2026-12-06 UTC

**Snapshot:** records commit `ccdfea7ed49e4cab1880e86d9f0ee630bd7767a0`, learner commit `2d1dd56e3fbe664d1a621aadb0f75a3667b3eef2`, checker and tests commit `549231dbff6a3ff581a1d60aa60c8b88ad7b2748`, EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The [initial review](w15-words-independent-review-001.md) read `8d862c17f78126a95221395c0262d58fca618692`.

The same read-only native reviewer session that wrote the initial review did this recheck in Auto mode; no model or model family is attributed. Its report supersedes an earlier, shorter summary from the same session, which it titled "recheck 001" and which is not recorded separately; the reviews are numbered 001 to 003 in one sequence. The coordinator's [ruling on #7](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7467321932) closed the open items, and the author's response is [resolution 002](w15-words-review-resolution-002.md).

The report follows verbatim, with its headings demoted one level.

## Snapshot

RU `ccdfea7ed49e4cab1880e86d9f0ee630bd7767a0`; previous review `8d862c17`; learner `2d1dd56e`; checker/tests `549231db`; EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

Supersedes the earlier recheck summary. Model: Auto; underlying model/family unverified. Immutable objects only; no repository/GitHub writes or delegation.

## Scope

Read complete correction diffs, resolution-001 (91 lines), recorded review-001 (62), validation-002 (403); all 18 pairs' titles/supporting senses, named rejection rationales, batch-069 Q57–Q61 and cited batch-219/223 passages. Unchanged cards were consulted only as evidence, not re-reviewed wholesale.

Read nine guarded source words' pinned entries, 縮小's comparison entry and dictionaries cited below. Compared candidate outputs; reran the checker, negative control, 15 tests and two footer mutations. Of 35 unnamed body-only hits, only the two identified examples were checked.

## Verdicts

- Japanese correctness / quiz safety: **NEEDS FIX** — F6 and F7 below.
- Declared coverage: **NEEDS FIX** for those rejection decisions; **UNVERIFIED** for the residual decisions explicitly identified below. F1–F5 themselves are resolved.
- Russian comprehensibility: **CLEAN for changed learner lines**: exclusion metadata only; prose unchanged. No whole-corpus/native-speaker certification.

## Findings

### Disposition of review-001

| Finding | Status | Verified evidence |
|---|---|---|
| F1 | resolved | `words/まもなく.md:9` adds もう; original direct «скоро» evidence still applies. |
| F2 | resolved | `words/凹む.md:9` adds 塞ぐ for the evidenced low-spirits overlap; physical senses unchanged. |
| F3 | resolved | `words/ばね.md:9` adds 刺激; resolution:17,64 retracts the lexical-rewording defence. |
| F4 | resolved | `words/ぶらさげる.md:9` adds 運ぶ; resolution:18,64 limits the guard to carrying, not stationary holding. |
| F5 | resolved | `tools/test_w15_closure.py:389–404` runs `__main__` via runpy, catching `SystemExit(1)` on a structured register error. All 15 tests pass; footer→`main()` fails exactly one test: “SystemExit not raised”. An in-process entry-path test, not a spawned-process fixture. |

The checker includes all four corrected pairs. All 27 RU-only declarations on 16 cards agree with the actual lists. Initial five guards remain intact.

### The 18 scan guards: pair-specific decisions

All 18 are supported as direct, conservative **label protections**, not Japanese synonymy, transitivity or proven quiz necessity. J = pinned JMdict entry; batch-NN = `docs/n2-vocabulary-batch-sources/batch-NN.json`. Quoted labels are current.

| Pair | Direct evidence and boundary |
|---|---|
| どっと→ふと | «внезапно» / «вдруг»; `ふと.md:16,20` teaches unexpected occurrence; J1009210.3, batch-61, confirms sudden onset. |
| どっと→ひょいと | Its «неожиданно» fits that sense; `ひょいと.md:18` shows unexpected appearance. Not equivalence of movement senses. |
| はしご→訪問 | Broad «посещение» fits successive visits; `はしご.md:16,19`, J1436480.3, batch-67. Not the ladder sense. |
| ばつ→チェック | Existing «отметка» correctly names the incorrect-answer cross. J2197150.1, batch-68; `ばつ.md:16,18`. Not the act of checking. |
| ばつ→印 | Existing «метка; знак» names that cross; `ばつ.md:19` explicitly has この印はばつです. |
| ばつ→記号 | Existing «символ; условный знак» also names ×; same exact mark entry, not an inference through 印's guards. |
| ばつ→符号 | Existing «условное обозначение» names × as an incorrect-answer indication; `符号.md:16` defines a designating sign. Not «знак числа». |
| ひとまず→かぎり | Bare «пока» also means “for now”: `ひとまず.md:18`, J1601990.1, batch-71. Not equivalence with かぎり's “as long as” construction. |
| ひとりでに→身 | Existing bare «сам» can mean involuntarily: [Russian dictionary, sense 6](https://ru.wiktionary.org/wiki/сам). `ひとりでに.md:18` itself renders the door example as «сама»; J1455660.1, batch-71. Not the body/person noun sense. |
| ひとりでに→思わず | «самопроизвольно» fits the involuntary reaction in `思わず.md:16–20`; [Daijisen, adverb 1](https://www.weblio.jp/content/思わず): absence of intention. Not every self-opening/healing event. |
| まもなく→今 | Reverse: «скоро» fits near-future 今, `今.md:24–26`, J1288850, batch-069 Q57. Not only its «сейчас» title or any fixed delay. |
| まもなく→近く | Reverse: `近く.md:44–45` teaches «вскоре»; batch-069 Q60 corroborates this temporal, not spatial, sense. |
| 全般→大体 | «в целом» fits `全般.md:16,18–19`; J1396020.1–2, batch-47. The “after a noun” restriction remains. |
| 全般→皆 | Broad «всё» names «всё в совокупности» at `全般.md:4,16`; J1396020.1. Direct evidence, not the みんな chain. |
| 全般→およそ | «в общем» fits `全般.md:16`; `およそ.md:16` teaches general statements. Not numerical approximation. |
| 凝固→縮小 | Reverse Russian polysemy: new bare «свёртывание» also names curtailment, [свёртывать I.5–6](https://ru.wiktionary.org/wiki/свёртывать). J1337630.1 in batch-14's `reviewEvidence.comparisonEntryFamilies` and `縮小.md:16,20` support reduction of scope. Not physical coagulation = business reduction. |
| 取り入れる→拾う | Existing bare «собирать» fits gathering in/harvesting; `取り入れる.md:20` explicitly says «собираем урожай». J1326880.1,3, batch-62. |
| 取り入れる→寄せる | Its bare «собирать» independently fits that harvesting sense; not inferred from 拾う/集める guards. |

### F6 — unresolved; Medium; quiz safety; high confidence

`words/どっと.md:4,9` and `docs/translation-batches/w15-words-review-resolution-001.md:46`: dismissing ばったり because its title is qualified checks only one direction. The reverse question is bare **ばったり**, with どっと's unqualified «внезапно» offered as a distractor.

`words/ばったり.md:16–24` teaches abrupt cessation, 連絡がばったり途絶えた; [Japanese Wiktionary, sense 3](https://ja.wiktionary.org/wiki/ばったり): 急に途絶えるさま. The broader Russian answer is defensible. Existing guards corroborate, not prove, this direct pair.

Fix: add どっと→ばったり, update the checker/derived records, and correct line 46. Keep the Japanese distinctions; this is not a reproduced Android grading incident.

### F7 — unresolved; Medium; quiz safety; medium confidence

`words/ひとまず.md:4,9` and resolution:40: the reference to まだ's negative title segment «пока не» does not address the reverse direction. ひとまず's bare **«пока что»** also means “up to the present and now”, not only provisional “for the time being”: [Russian Wiktionary, sense 2](https://ru.wiktionary.org/wiki/пока_что). [Daijisen 未だ, adverb 3](https://www.weblio.jp/content/まだ) defines an earlier state continuing to the reference time; `words/まだ.md:16–18` teaches that affirmative sense and :22 explicitly warns that まだ itself is not negation.

Fix: directly protect ひとまず→まだ and amend the rationale, without equating Japanese aspectual meanings. This supersedes the earlier summary's optional treatment: absence of a 一応–まだ guard does not prove safety.

### Other not-adopted decisions and evidential limits

No confirmed defect at the inspected labels for the stated grammatical/qualified distinctions: バイバイ's farewell; 本人/自身's personal “self”; 組み立てる's assembly; 実は/範囲; the five qualified sign labels; お参り/お見舞い/次々; うれしい versus a set greeting; あ's interjection; 優秀's adjective; 目的/目印. These judgments do not recertify every secondary sense of those cards.

近い/今度: no new required guard established. Q61/Q59 are correctly quoted as qualified, not direct; neither a temporal adjective gloss “soon” nor “next occasion” establishes the actual Russian answer «скоро». No transitive acceptance from もうすぐ.

まさに/今にも: **UNVERIFIED**, not cleared. Resolution:54 explains why imminent-event labels need not answer every まもなく question, but not the reverse use of broader «скоро» against their imminent senses. Daijisen [まさに 3b](https://www.weblio.jp/content/まさに) and [今にも](https://www.weblio.jp/content/今にも) attest imminence; [скоро](https://ru.wiktionary.org/wiki/скоро) includes the near future. The cited older guards do not adjudicate these two new pairs. A direct reverse-direction ruling is needed; I do not prescribe additions solely from a shared English gloss.

The rejected 儲ける–receiving group and ばね–力 likewise are not certified safe merely by the stated “English get/force” rationale: exact Russian breadth needs its own adjudication. No additional confirmed guard prescribed here.

Resolution:55's blanket claim about 35 body-only hits remains **UNVERIFIED** without its enumerated hits/matching rule. The named 紹介→推薦 and 務める→努める examples are accurate; they do not establish the other 33.

## Optional

The acknowledged clean-exit test gap remains: `main(); raise SystemExit(1)` passes all 15 tests. Add a successful-entry-path regression if desired. Actual clean checker runs exit 0, so this is not a demonstrated current checker bug or a failure to resolve the original F5 mutant.

## Limits

Review-001 is a faithful labelled summary, not verbatim: findings, severities, scope and limits remain. Resolution/validation distinguish author checks, pending review, proposed ledgers and non-exhaustive mutations.

Fresh evidence: checker exits 0 on learner/full snapshots (78 records, no errors, verifiedLedger=false), and 1 with 12 errors on e4e4d275. Candidate-003 matches the fresh output except revision. 001→003 changes only ruRaw/ruOnlyExclusions on 12 records; 002→003 changes only まもなく. Checker/test/output/manifest hashes match. Learner net diff is 23 added/removed metadata lines; the two commit diffs total the claimed 25. Status register and ledgers are unchanged; no other changed-line regression found.

Not rerun: all 197 tests, 93-mutant campaigns, manifest double-generation, budget or historical replays. Campaign 005's uncommitted input remains author evidence. No device/runtime quiz, frequency or release approval. Outstanding rejections are not CLEAN by omission.
