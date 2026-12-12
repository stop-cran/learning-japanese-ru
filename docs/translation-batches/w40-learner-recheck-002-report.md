Snapshot: accepted candidate 461c6129ad50d4c35315c298819c7b0b11658d98 (sole parent c00f127e1ceccb5583479b9aacddcdfdcb0ce4ff, the review 001 candidate). Decisions: c00f127e1ceccb5583479b9aacddcdfdcb0ce4ff (decisions blob unchanged). No uncommitted changes included.
Reviewer: same independent reviewer as 001 (session 9053a4c0-3703-4c91-89ba-426ea957ac1f). Read-only targeted recheck, not a new general pass.

Scope
1. Repair: the whole-tree diff from 001 to 002 is exactly 10 lines in 4 lessons: 展 23; 敵 23; 煮 3, 17, 34, 37, 47; 眺 3, 17, 34. Each repaired line was read in its full section next to the fixed EN counterpart. The new 煮 and 眺 titles were compared against all 1168 kanji titles in the repaired tree and the related word labels. A search for the old wording finds no stale copies.
2. Unchanged content, by identity only: the other 72 cards, all 24 stroke assets and the batch records (decisions, intake, contract, reconciliation, closure check) have the same blobs in 001 and 002. Their 001 results carry over and were not re-reviewed.
3. Return gaps from 001 closed with numbered, bounded returns:
   - Raw front-matter lines 1-15 (1-17 for 煮 and 眺, to include the heading) of the EN target and repaired RU for 22 new lessons, including 展 1-15.
   - EN target 駄 lines 1-15. RU 駄 was returned whole in 001 and is unchanged. 井 was already corroborated.
   - Four presence-edit words: the whole explanatory section ("How the kanji combine" / «Как сочетаются кандзи») in the EN target, RU base and final. 崩す and 砕ける were also returned whole in 001; 崩れる and 砕く were not read as whole files, and this recheck does not claim they were.
4. Not requested and not redone: O1-O7, unaffected old prose in the 52 words.

What the scope means per class
- 24 new lessons: whole text reviewed in 001. In 002, only the 10 repaired lines and the front-matter headers were read.
- 4 presence edits: contextual edits. The affected section was reviewed in full in all three revisions.
- 48 wrapper-only words: contextual edits. Changed line plus neighbours (001).
- 24 assets: mechanical identity only.

Verdicts: correctness CLEAN; coverage CLEAN (within the scope above); Russian comprehensibility NEEDS FIX, for one Low non-blocking residual only (F1).
Overall: accepted-qualified.

Finding dispositions
F1 (was Moderate) partially resolved; residual Low; non-blocking. kanji/煮.md:3,17; kanji/消.md:3.
- Resolved: the 煮 title is now «варить в жидкости; тушить продукты», consistent with the body («продукты варят, томят или тушат») and with the EN "boil; simmer; stew". A 消 prompt no longer sees a bare «тушить» in the 煮 option.
- Residual: the unchanged 消 title «тушить; стирать» still gives a bare «тушить» (which can also mean "stew") when 煮 is the prompt. The repository guards the analogous case 映画 vs 絵 «рисунок; картина», even though «рисунок» disambiguates. Risk is low because the correct, more specific 煮 option is shown alongside it, and «стирать» points to the other sense.
- Correction to my 001 advice: retitling alone, which I offered as an alternative, closes only one direction.
- Recommendation (optional hardening): add 消 to 煮 quiz_exclusions. 消 exists and is not a 煮 distractor, so the guard would be active. That would need only a mechanical recheck.

F2 (was Moderate) resolved. kanji/展.md:23 now reads «Среди значений 展 в Daijisen есть «обозревать» и «разворачивать то, что было свёрнуто». Отдельно словарь даёт значение «катиться», как в 展転（てんてん）.»
- This matches Digital Daijisen 展 senses 3 (隅から隅まで見る), 4 (巻いたものを開く) and 5 (ころがる「展転」).
- The Daijisen 展転 entry is read てんてん, sense 1 ころがること (checked live).
- The Notes line «катящимся движением … [転]» is now consistent with it. No unsupported sense remains.

F3 (was Low-Moderate) resolved. kanji/眺.md:3,17,34. The title is now «вглядываться; обозревать; панорама».
- «вид» no longer overlaps 様/種/類, and «панорама» appears in no other kanji title.
- The overlaps with 景 «вид; пейзаж» and 覧 «обозревать; …» are guarded (眺→景, 覧→眺).
- The title matches the 眺め word title «открывающийся вид; панорама» and the dictionary sense of 眺め/眺望 (scene; view; vista; panorama).

F4 (was Low) resolved. kanji/煮.md:37. The unsupported «как следует проварить» is removed. The に.やす row now shows the reading through 業を煮やす（ごうをにやす）— «потерять терпение» (перевод всего выражения), consistent with line 41. Qualification: the standalone dictionary gloss of 煮やす is no longer given; line 41 still signals that the idiom is not about cooking.

F5 (was Low) resolved. kanji/敵.md:23 now reads «… противник, соперник, враг. JMdict приводит также значения «угроза, опасность».» The second sense is rendered without an unsupported register tag.

Return-gap results (from the numbered returns)
- All 23 returned headers match the EN target in every field except `title` and `quiz_exclusions`: kanji, jlpt, tags, strokes, radical, radicalNumber, onyomi, kunyomi, quizOnyomi, quizKunyomi, distractors.
- Exclusion differences are exactly the order-preserving omissions of absent cards: 29 values on 18 cards, including 怠 kept as `[]`. 展 嫁 態 炊 診 keep the source list. Headings equal titles on 煮 and 眺.
- The 22 titles in the returned headers were re-read against the EN titles. No new issue beyond F1/F3, which are now dispositioned above.
- Four words: in each section, final = base minus the «Карточки кандзи … пока нет.» sentence, plus the `[X](../kanji/X.md)` wrapper.
  - Retained: 崩れる «Запоминайте くずれる вместе с … くずす», 砕く 摧く, 砕ける «Общий знак помогает…».
  - No positive "linked above" availability wording was added, and the links resolve.

Optional
- O1-O7 from 001: not rechecked; they remain optional.
- O8 (new, cosmetic): the 煮 card gloss «варить или тушить продукты» (lines 34, 47) is more specific than the word title 煮る «варить; тушить». Compatible meaning.

Limits
- Live source rechecks in 002: Digital Daijisen 展 and 展転 only. Other claims were checked for consistency with the cited sources, not recaptured.
- Quiz review: source adjacency, omitted exclusions and a scan of the titles across the tree. It is not a corpus-wide or runtime audit. Distractor-draw frequency is unknown.
- Repair signature: local git reports a good signature with key 9D94B9D311BD26A7. GitHub verification was unavailable because the commit was not on the remote when checked.
- No runtime, device, native-speaker, release or learning-effectiveness claims.
