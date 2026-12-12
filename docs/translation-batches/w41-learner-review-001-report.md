# W41 learner review 001 — conditionals (read-only)

Snapshot: candidate `00bae481d35198acbec18f62e0276ab692858379` (tree `c65e985c2239c36e2399b30f96893afb7505f6d3`), clean checkout, no uncommitted changes included. Compared with RU baseline `c57f4cba08d9147d98b50a210c740602c3b70fa2` and fixed EN source `d63eadfadc0f2615c8266870c5c8a3d61ddf273f` (blobs core `7069aefe`, contexts `9875c180`, article `b8996bc6`), all read from Git objects.

Scope (actually checked):
- `grammar/conditionals-core.json`: all 30 exercises; `grammar/conditionals-contexts.json`: all 34. For each, read prompt, pre-answer translation, answer, every accepted string (722), every option id/label/order (138, no extra-correct branches) with its rationale, evidence, explanation, and every span (431) with gloss, headword and word (293 links to 144 cards). Also read set titles, constructions, relationships, groups, facets and `next` reasons.
- `articles/japanese-conditionals.md`: all 249 lines, compared line by line with the source.
- Owner deltas, exact only: `articles/about-targets-and-perspectives.md:315`, `articles/japanese-listing-and-examples.md:62`, `words/場合.md:48`, and `grammar/time-linking.json` (`time-linking-concession-messages`, `next` → `conditionals-contexts-timing`, importance 2, Russian reason).
- Linked cards: read in full 中止, 予定, 美術館, 利用, ボタン, 到着, 着く, もう, まだ, 先, 後, 途中. Mechanically screened all 144 linked cards, plus the cards they link to, for exact accepted strings, option labels and conditional morphemes.
- Structural cross-checks: prompts, IDs, answers, accepted lists, option ids/labels and span geometry/reading/headword/word match the source; `promptSha256` and offsets are valid; Japanese runs in instructions and feedback match the source apart from reordering.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN (optional polish only); assessment integrity NEEDS FIX.

Findings:
- F1 · Medium · assessment integrity · `grammar/conditionals-core.json` `cond-form-baai-rain` `vocabulary` span [11-16] 中止します, `word: 中止`. Consequence: before answering, the card example 「雨のため、試合は中止になりました。」 (same rain/match/cancellation scene) shows 雨の before a formal noun. That is the accepted answer 雨の (あめの in its reading), the noun-modifying connector the instruction deliberately withholds. The second hop 中止 → 延期 repeats 雨のため. Fix: remove only `word` from this span; keep text, reading, headword and gloss «отменим». Evidence: `words/中止.md` example 1. Confidence: high.
- F2 · Medium · assessment integrity · `grammar/conditionals-contexts.json` `cond2-device-press`, spans [7-10] and [22-25] ボタン, `word: ボタン`. Consequence: the card example 「このボタンを押すと、ドアが開きます。」 contains the accepted 押すと in the same button → device-consequence frame. It settles both the form and the polarity before answering, in typed and choice modes. Fix: remove `word` from both spans; keep the local gloss «кнопка». Evidence: `words/ボタン.md` example 2. Confidence: high.
- F3 · Low · assessment integrity · `grammar/conditionals-core.json` `cond-premise-future-visit` span [10-12] 予定. Consequence: the card's rule «Чтобы сказать, что запланировано, перед 予定 ставят глагол в простой непрошедшей форме» and its example 行く予定 give a "planned → plain nonpast" heuristic with the same verb. This primes the tested choice 行く/行った before なら. Fix: remove `word` from this span only (the 予定 link in `cond-positive-time` is unaffected). Evidence: `words/予定.md` «Значение». Confidence: medium.
- F4 · Low · assessment integrity · `grammar/conditionals-contexts.json` `cond2-trigger-arrival` span [3-5] 到着. Consequence: the card example 「ホテルに到着したら、電話してください。」 repeats the tested arrival → call trigger, which the context already states, so this first hop is marginal. But the card's own link `[着く](着く.md)` opens 「家に着いたら、電話してください。」, which is the exact accepted 着いたら in the same frame; in typed mode that supplies the assembled form. Fix: remove `word` from this span. Evidence: `words/到着.md` example 2 and «Синонимы»; `words/着く.md` example 2. Confidence: medium, because in-card link navigation in the app was not verified. Article l.129 teaches the same frame; that is teaching, whereas the card gives access to it inside the task before answering.
- F5 · Low · assessment integrity · `grammar/conditionals-contexts.json` `cond2-device-not-press` span [20-23] ボタン. Consequence: this item's own answer is not disclosed, but the card shows 押すと, which is the answer of its partner (shared `exampleKey` lamp-button), together with a ready と template built on the same verb. If this item is presented before its partner, the partner's answer is exposed. Fix: removing `word` is recommended; keep the gloss. Confidence: medium.

Pointers judged safe, each checked in its own context:
- 美術館 in both visit items: the card has only the citation 美術館に行く, used for に/で, with no tense rule.
- 利用 in `cond2-case-completed-use`: the card has only the citations 利用する and 人を利用する, with no tense cue; the partner prints its own base form.
- 着く in `cond-mixed-regret-hours`: 着いたら is generic たら on a different verb, while the tested element is the polarity of the 確認する condition.
- Glosses for もう/まだ/不要/通常 and the «бы» glosses: they give the meaning of visible cues already stated in the Russian context line, or they are shared by both options. They do not supply the form choice.

All 64 items were checked for answer-independent instructions:
- Formation prompts («Образуйте») name the base form and the form type, never the assembled answer.
- Selection prompts («Выберите») give the context and main clause.
- Where an option would be revealed, the full translation appears only after the answer.
- No accepted alternative is penalised: every wrong option either reverses the polarity, uses the wrong tense, or ignores a named form.

Article:
- Visible Japanese runs, heading hierarchy and the 7 external URLs (in order) are preserved.
- The 場合 card link and the link to the W39 article without an anchor are correct; the heading «とき и относительный порядок событий» exists in the target.
- The 7 omitted links (5 files) are presence-neutral («относится к теме «…»»), consistent with the accepted RU convention, with no claims about practice. The comparisons are not weakened.

Owner deltas:
- The three wrappers link exactly the stated phrase to the existing article.
- In the time-linking reason «Повторите исходные сопоставления подготовки, события-рубежа и действия в процессе.», «Повторите» matches the RU style for review edges, and the content matches the target group's facets. Accepted.

Optional (polish; none blocks acceptance):
- O1 `articles/japanese-conditionals.md:154`: after the link was removed, ないかぎり is left unexplained; a short gloss could be added, e.g. «(если только не…)».
- O2 `cond2-case-planned-use` translation: «…забронируйте её…» has no Russian antecedent before the answer; «…забронируйте, пожалуйста, ещё сегодня» would avoid this.
- O3 `cond2-hypothesis-not-member` explanation: «Принимаются соответствующие простые でない/ではない/じゃない…» may read as accepting bare でない; suggested wording: «варианты с простыми でない/ではない/じゃない (например, じゃないなら)».

Limits:
- 132 linked cards were screened mechanically, not read in full.
- Several items reuse near-identical article examples (l.102, 112, 115, 123, 129, 194; e.g. l.112 「このボタンを押すと…」). This is teach-then-practice priming; I make no claim about transfer depth.
- After the answer, partner explanations reveal the contrasting form; this is the paired design.
- Not verified: reader order and pairing, whether facet/target labels are shown before the answer, and whether links inside cards can be followed.
- No claims are made about devices, the reader, native speakers, learning effectiveness, activation, media or release.
- Reviewer runs in Auto mode; the underlying model is unverified.
- The vocabulary proposal and cue registry are deferred until the corrected pin is accepted.

Status of the five findings: open, pending the same author's fix. I will recheck the delta at the new pin; unaffected items keep this reading.
