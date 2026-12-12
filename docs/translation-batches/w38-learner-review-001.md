# W38 independent learner-focused review 001

Snapshot: `c825e09abdaa354c53bd2d24d43e80dd457180b0`; clean worktree, no uncommitted changes included; learner bytes of all 54 objects equal author commit `bd33e83648bdfaa30d05047c491dc718579e3c7f`. Decisions: `ce5c45d7f2a6c2c3df7fc015bc8bd822266766a7`.
RU base: `badac2b66e87a56af0e934e75b61eedb5a7c759c`. EN accepted/target: `6af98cb717755690a9ca793e5454a96ebd7a8f9f` / `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
Reviewer: native session `2d4a6a2c-45df-4ed5-8c54-6a4534afb860`, Auto-mode AI agent; the concrete model is not established and no model family is claimed. This is AI review, not a human native-speaker assessment.

Scope: the 53 intake cards (A10/B7/C6/D7/E23) plus `strokes/騒.json` (mechanical identity only). Read from immutable Git objects in bounded packets: every complete RU candidate (including the whole new `kanji/騒.md` and the six Tier D word cards), all LF-normalized EN `6af98cb`→`d63eadf` hunks and all RU `badac2b`→`c825e09` hunks with three context lines, the full EN target 騒 card, every author decision record, and four fixed-target EN articles as context for D1 (ki-expressions, nouns-from-verbs-and-adjectives, compound-sound-changes, ways-arts-and-teachings). Unchanged previously accepted RU prose was read as context only, not re-audited. Per-path identities, ranges and limits: [coverage](w38-learner-coverage-001.json).

Verdicts: **correctness CLEAN; scoped coverage/dependencies CLEAN; Russian comprehensibility CLEAN**, with two Low non-blocking items and optional polish below. **Accepted-qualified**.

## Findings

1. **Low; Russian comprehensibility/precision; `kanji/気.md:52`.** The D1 adaptation says «Многие частые выражения и сложные слова с 気 … Учите каждое из них целиком: значение задают окружающие частицы и глагол, а не один знак 気». For compounds such as 元気, 人気, 本気 (named on line 50) there are no particles or verb; their meaning is set by the whole word. Fix: «значение задаёт всё выражение или слово целиком (в выражениях — также частицы и глагол), а не один знак 気». Evidence: EN target `kanji/気.md:47` is only an article pointer; the fixed-target ki-expressions article ties the verb and particles to phrases (lines 4-5) and has a separate section, "Nouns and compounds: use the other kanji as a clue" (line 183). Confidence: high that the wording over-generalizes; low learner impact.
2. **Low; Japanese correctness (source-bounded wording); `kanji/騒.md:36`.** «Чтение うれい приводит только KANJIDIC2: ни таблица дзёё, ни запись Daijisen…». Verified for the sources named: Joyo table p.99 gives only ソウ (騒動, 騒音, 物騒) and さわぐ (騒ぐ, 騒ぎ, 騒がしい); the Daijisen character entry gives only [訓] さわぐ; a JMdict search found no 騒 word read うれい. But «только» reads as universal, while at least one other reference (Japanese Wiktionary) lists うれい as an out-of-table kun reading. Fix: «Из проверенных здесь источников чтение うれい приводит только KANJIDIC2…». Learner impact minimal: うれい is not quizzed and has no example. Confidence: medium.

Optional (style, not defects):
- `kanji/騒.md:21` «беспокойство и неустроенность»: «неустроенность» suggests unsettled living arrangements; «беспокойство и неспокойная обстановка» or «смятение» fits the sense better.
- `words/気付く.md:76` «а не то, что человек заметил подтверждение» is a calque; clearer: «а не то, что человек действительно что-то обнаружил».
- `words/雰囲気.md:46` «Как и 空気, другие сложные слова с 気 учите…» is compressed; clearer: «Как 雰囲気 и 空気, другие сложные слова с 気 учите…».

## Independent dispositions

- **Tier A (10, D1):** article-navigation clauses are dropped; comparisons are rendered as standalone explanations. 気になる/気にする/気に入る/気づく/気を付ける/気がする distinctions, and 元気 vs やる気/本気/平気, 空気, 雰囲気 and 天気, match the fixed-target article. New glosses checked against JMdict (やる気 motivation, 本気 seriousness, 気がする feel as if). Particle notes are explained by Japanese function, not mapped to Russian cases.
- **Tier B (7):** 安 gains the やす row (安らぐ godan intransitive «успокаиваться», 安らぎ noun from the ます-stem, 安らか na-adjective), confirmed in the Digital Daijisen blocks on Kotobank and JMdict. The source's caution that this is a word family, not a general ～らか→～らぎ rule, is kept. 安泰 is added, and the now-false sentence about a dictionary-only やす is correctly removed. 休み/帰り (ます-stem nouns), 広さ (さ vs み as a tendency, not a rule), 泳ぎ vs 泳ぐの, 考え and 読み/読み方 follow the nouns-from-verbs article without claiming its publication.
- **Tier C (6):** 失敗 っぱ is /p/ after the small っ, not rendaku. 学校 がっ is a doubled consonant, and 花火 び is limited to this compound. 流 adds 自己流 with a school/style caveat (JMdict: one's own style). 術/道/教 are clues, not strict rules. 医学 vs 医術 is a difference of emphasis, not a rigid split (Daijisen 医術: 病気や傷を診察・治療する技術).
- **Tier D (7, D3):** `kanji/騒.md` faithfully renders the EN card and its qualifications. Strokes 18, radical 馬 No. 187, on ソウ, kun さわ.ぐ/うれい/さわ.がしい match KANJIDIC2. The Joyo citation matches p.99. The three Daijisen senses, 潮騒 しおさい as a difficult reading, and the separate 離騒 («Ли сао», Цюй Юань) entry are confirmed. The mnemonic is labelled non-etymological. Quiz readings omit うれい with «не доказывает, что оно неверно». The title «шуметь; переполох» follows the two-sense kanji-title convention. It differs from distractors 験 «испытание; проверка», 駐 «размещаться; стоянка» and 掃 «подметать; сметать». It differs from excluded 乱/叫/音/鳴/激, whose RU glosses in the card match their pool titles. The other noise/worry titles in the 1144-card pool (号 «номер; обозначение; крик», 悩 «беспокоиться; мучиться») are not plausible answers for it. Five link-only cards (騒ぐ, 騒音, 騒ぎ, 騒がしい, 騒々しい) are wrapper-only restorations of `[騒](../kanji/騒.md)`; text and metadata are otherwise unchanged. 物騒 drops only the absent-card sentence and keeps «Эта ассоциация — не утверждение об историческом происхождении слова» (`words/物騒.md:26`). Source 騒 guard arrays are unchanged; reverse guards are out of scope.
- **Tier E (23, D2/D4):** 20 plain «Для сравнения: …» lines carry the EN partner forms exactly, with no presence claim. ねばねば adds the kanji section (kana usual; 粘々/粘粘 are rarely used dictionary spellings per JMdict; 粘 writes ねば, 々 repeats) and 粘る (sticky; persist). はらはら keeps the ひやひや overlap, the emphasis-not-boundary caution and «Значения падения у ひやひや нет». ひんやり is presence-neutral (D4): ひやひや has both the skin-cold and apprehension senses (JMdict 1-2), with no card/focus claim.

## Structural checks (independent)

All 52 reconciled cards keep frontmatter identical to the base. 騒 frontmatter equals the EN target except the title. No CR in any candidate. All 71 incoming Japanese runs are present. 74 RU-only exclusions on 27 cards are preserved. There are 12 RU-only excess-link occurrences, and every candidate's per-target link count equals the intake's expected count. 104 absent-link occurrences vs 103 omission values on 47 cards (安らぎ twice in 安). Six inbound `[騒]` restorations. The 21 two-line ономатопея pointers are byte-identical. `strokes/騒.json`: 4277 bytes, raw SHA-256 `e52650523ffcbdafba1db9f1d4b467e1deac5ae45c0d08ec2d99c538fd1050fa`, raw-equal to the EN target blob, no CR.

## Commands

- `python -X utf8 -B docs/translation-batches/w38-closure-check.py --revision c825e09abdaa354c53bd2d24d43e80dd457180b0 --decisions-revision ce5c45d7f2a6c2c3df7fc015bc8bd822266766a7 --output <private>`: exit 0, `errors: []`, objects 54, `verifiedLedger: false` (expected before receipt).
- `python -X utf8 -B tools/validate.py` on the clean `c825e09` worktree: exit 0, `0 error(s)`.

## Limits

- CLEAN means no confirmed fixable defect within this delta boundary, not absolute correctness, full-corpus parity, native-speaker approval or learning effectiveness.
- Inherited provenance (JMdict entry IDs, KANJIDIC2 snapshot 2026-11-02, continuation snapshot 2026-12-01) was not re-captured. Dictionary checks used Jisho/JMdict, Weblio and Kotobank Daijisen pages and the Joyo PDF, not search snippets.
- The D1 articles were used as fixed-source context; their RU publication was not assessed (D5).
- Stroke data checked only for raw identity, not rendered or inspected on a device. No media, reader, device, package, activation or release approval.
- D7 stale cohort omissions and reverse quiz guards are controller ledger work, not reviewed here.
- Acceptance identifies the exact candidate `c825e09`, not this report-only commit or future integration bytes.
