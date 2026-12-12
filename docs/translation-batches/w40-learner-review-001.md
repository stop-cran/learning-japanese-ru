Snapshot: candidate = decisions = c00f127e1ceccb5583479b9aacddcdfdcb0ce4ff (no uncommitted changes included). Base 189360b894a2237d611d6c6e5854603886f31ee1; fixed source d63eadfadc0f2615c8266870c5c8a3d61ddf273f.
Reviewer: independent single reviewer (session 9053a4c0-3703-4c91-89ba-426ea957ac1f), read-only.

Scope (actually read):
- 24 new kanji lessons, whole text, every learner-facing section, front matter, title, quiz_exclusions; side by side with the fixed source for facts, qualifications, readings, examples, links.
- 52 word files (53 wrappers): final changed line and 1-3 neighbouring lines in the final text, source counterpart, byte-level base-to-candidate diff. All 4 presence edits (崩す 崩れる 砕く 砕ける) read in full context.
- 24 stroke assets: mechanical only (bytes, git blob, raw sha256; see coverage file).
- Quiz/title check: adjacency titles of all 24 owners, W8-suppressed exclusions, lexical scan of the 24 titles against all 1168 kanji titles in the tree.
- Not re-audited: unrelated accepted prose in the 52 words.

Verdicts: correctness NEEDS FIX; coverage CLEAN (within stated limits); Russian comprehensibility NEEDS FIX.
No accepted / accepted-qualified verdict is issued. Two small, localized fixes (F1, F2) are consequential; F3-F5 are low-severity recommendations. A same-reviewer recheck of the changed lines should suffice.

Confirmed OK (checked, not assumed)
- Front matter equals the source except `title` and `quiz_exclusions` on all 24; headings equal titles; no CR; no broken links; no RU-only link additions.
- All 47 omitted link occurrences point to cards absent from the tree (怠惰, 旺盛, 好き嫌い, 嫌がる, compound-sound-changes, and the absent kanji); the plain-Japanese treatment keeps reading and meaning. 怠 keeps `quiz_exclusions: []`. Every omitted exclusion target is absent; every kept target exists.
- 井/輩 sound-change navigation is flattened with the substance kept (と→ど, ショウ→じょう; ハイ→ぱい explained directly).
- 診→看: unlinked, no guard claimed. 瞬: 瞳 not claimed. 砕: 崩 and 滅 guards kept, no 崩→砕. 覧 and 輩: comparisons only, no claim that all are active guards.
- No availability wording remains on the 24 cards or the 4 edited words; the 4 words lose exactly «Карточки кандзи … пока нет.», with no positive replacement, links/forms/readings intact.
- 53 wrappers: each is a pure insertion `[X](../kanji/X.md)` (no other byte changed) on the explanatory character occurrence of the RU line; adjacent qualifiers, existing links and word forms intact; 展覧会 wraps both 展 and 覧; 無駄 wraps 駄 only (無 has no new card). Link counts per kanji equal the source minus the 4 words absent from the RU tree.
- Word-card glosses in «Частые слова» equal the accepted word titles except six cosmetic differences (O5). 瞬: しばたたく/しばたく «часто моргать», «обычно каной» agrees with JMdict.
- Japanese facts checked for internal and cited-source consistency: readings, rendaku/gemination, ateji (無駄, 滅多に), whole-word readings (雪崩, 煮麺, 許嫁, 棚機), historical/dated/kana-use qualifications. No other Japanese error found.

Findings
F1 Moderate; Russian label ambiguity; kanji/煮.md:3 (also :14, :17), kanji/消.md:3. 煮 = «варить в жидкости; тушить», existing 消 = «тушить; стирать». «тушить» means "stew" for 煮 and "extinguish" for 消; both are real learner choices. 煮 exclusions are [沸, 炊] only; 消 declares none, so the pair is unguarded (guards are symmetric, not transitive). A learner can pick 消 for 煮 on a shared word. Fix: add 消 to 煮's quiz_exclusions (bare 煮/消 is a direct pair, not a chain), or retitle 煮 without the bare «тушить» (e.g. «варить в жидкости; томить»). If an exclusion is added, check the W8 rule that it is not also a distractor. Evidence: front matter of both cards, lexical scan. Confidence high on the overlap, medium on which fix the author prefers.

F2 Moderate; Japanese correctness/source fidelity; kanji/展.md:23. «Среди словарных значений 展 есть также «обозревать», «разворачивать» и «сворачивать в рулон»». The cited source (Digital Daijisen, 展, via Weblio) lists: 1 平らに広げ並べる, 2 どこまでも伸び広がる, 3 隅から隅まで見る (обозревать), 4 巻いたものを開く (разворачивать свёрнутое), 5 ころがる (as in 展転). No sense means rolling up; 4 is the opposite direction. Impact: learner may take 展 to mean «свернуть». Fix: replace «сворачивать в рулон» with «катиться (展転)» or drop it; keep «разворачивать». The Notes line 44 («катящимся движением» with 転) already matches sense 5. Evidence: Daijisen page fetched during review. Confidence high.

F3 Low-Moderate; Russian label ambiguity; kanji/眺.md:3, :14. Title ends with the bare «вид»; unguarded cards: 様 «вид; почтительный суффикс», 種 «семя; вид», 類 «вид; категория» (景 is guarded). «вид» is "view" for 眺 but "kind/appearance" there. Fix: reword the tail («вид на пейзаж», «панорама») or add direct guards for the pairs actually judged confusable. Confidence medium.

F4 Low; source fidelity; kanji/煮.md:37. 煮やす (にやす) glossed «как следует проварить». The JMdict entry gives only "to cook inside" (non-common); the stronger Russian wording is not in the source. Fix: «варить (по JMdict: «приготовить внутри»)» or keep it only as the base of 業を煮やす. Confidence medium.

F5 Low; source fidelity; kanji/敵.md:23. «переносно, по JMdict, — угроза, опасность»: JMdict's second sense (menace; danger; threat; enemy) carries no figurative tag. Fix: drop «переносно» («ещё по JMdict — …»). Confidence medium-high.

Optional (not defects)
O1 嫁.md:36: «оценочное обозначение … по мнению говорящего» for 嫁き遅れ is a sensible caution but not a source tag (JMdict gives none); consider «по определению JMdict».
O2 嫁.md:23: the lesson opens with JMdict glosses of the word, not a kanji-level statement; acceptable.
O3 煮.md:55: «Само совпадение произношения ещё не даёт перевода» is vague; 荷 «ноша» vs actual title «груз; багаж; бремя».
O4 Cryptic sentences: 棚.md:37 («это не ещё одно произносимое начало слова»), 救.md:49 («по нему различать знаки нельзя»), 駄.md:42 («озвончался бы в обратную сторону: た → だ»). Rephrase for beginners.
O5 Word-gloss differences from accepted word titles (cosmetic): 嫌 (嫌い «неприязнь; «не нравится»»), 怠 (怠る, 怠ける), 煮 (煮える), 盛 (盛る), 覧 (御覧).
O6 Note glosses differ from the linked card's current title: 砕→倒/割, 盛→活/旬/積/重/店, 眺→相/望, 滅→亡/殺, 診→珍, 棚→店, 敵→反, 異→違, 煮→似/荷, 駄→下, 救→教, 炊→灯, 覧→眺. Meanings are compatible; align if tidy. 壊 is glossed «ломать» (崩) but «разрушать» (滅, 砕); 怪 «подозрительный; странный» (嫌) vs «подозрительный; жуткий» (異).
O7 嫁 and 滅 lose the short "outside the practice set is not an invalid reading" caution in places; 井, 崩, 棚, 敵 keep it. Not required by the contract.

Limits
- Live source re-checks only for 展 (Daijisen), 煮やす, 行き遅れ, しばたたく, 敵 (JMdict via Jisho). Other source claims were checked for consistency with the cited sources, not recaptured; this is not independent dictionary recapture.
- Quiz review covers source adjacency, W8 exclusions and title lexical overlap; it is not a corpus-wide quiz audit and not a runtime check.
- Strokes: mechanical identity only. No runtime, device, native-speaker, release or learning-effectiveness claims.
- Uncovered ranges: none of the 76 cards; for the 52 words only the changed lines and neighbours were read, as scoped.

Status after fixes: F1, F2 unresolved; F3-F5 recommended; O* optional.
