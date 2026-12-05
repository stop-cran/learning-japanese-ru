# W8 — initial independent review of the kanji candidate

A native nested reviewer session, started by the W8 author for this wave only, returned this report on 2026-12-05 for the signed candidate `42681641`. It covers the 30 new kanji lessons, their 30 stroke assets, the 19 whole word reconciliations, the 106 wrapper-only closure cards (through a mechanical proof only), the exclusion tooling and the W8 author documents as they stand in that commit. It does not cover later fixes, acceptance metadata added later (the reviewed-source record, tracking and progress), or a manifest regenerated later. The report does not state which model produced it. Its text below is the delivered message, unchanged; the dispositions of its findings are in the [review resolution](w8-kanji-review-resolution-001.md).

W8 independent review (read-only) - stop-cran/learning-japanese-ru #157 / program #7

Snapshot: candidate 42681641aca705b9e2226480ce682b083126b54f (contains signed tooling 52ed8777a0dad998ae68aae62ee8d98e937d95ce); RU base 0d4b31de3650f333e4995b60ef0d3c1f22cdff7b; EN target d63eadfadc0f2615c8266870c5c8a3d61ddf273f (Git objects only). Tree clean at HEAD=candidate, no uncommitted files included. No tracked file touched.

Scope actually read:
- 30 new kanji lessons, all bytes. 塗 央 境 斉 整 敷 遣 房 献 挙: line-by-line vs EN. 脈 斜 敬 改 札 芸 幹 線 湿 片 仮 温 角 接 混 農 防 算 鉄 布: full RU read plus script diff vs EN of Japanese tokens, numbers and link multisets (not line-by-line vs EN).
- 19 reconciled words: full base->candidate diffs; EN-vs-RU front-matter diff and Japanese-token/link diff for all 19; prose not re-read line-by-line vs EN.
- Tooling: validate.py port, tests, content-format-reference.md (+35), manifest.json, checker, intake JSON, reconciliation doc.
- 106 inbound cards: wrapper proof only (not a fresh semantic read of unchanged bodies).
- 塗/央/境 treated as new authoring; historical reviews not relied on.

Commands/results (all exit 0 unless noted):
- git diff base..candidate: 192 files +8091/-299 = 30 kanji + 30 strokes + 3 docs added; 124 words + 糸 + manifest + validate.py + test_validate.py + format-reference modified. No other md changed.
- Author checker w8-closure-check.py: errorCount 0; 110 added links, 106 changed closure cards, 2 deferred (暖まる/暖める unchanged), 41 kept + 27 deferred source exclusions, 10 added RU exclusions, 67 omitted-link entries, 19 whole-reconciled, 30 lessons.
- python tools/validate.py on candidate: 0 errors.
- unittest discover tools: 127 OK. 6 EN kanji-exclusion tests pass vs RU validator; 3 new RU tests fail on base validator (26 subtests) as claimed.
- validate.py port lines byte-identical to EN d63eadfa.
- tools/build_manifest.py regenerated manifest: byte-identical (contentVersion b53229146a7c4ae8), tree still clean; 6069 files incl. 3 images + 2 scene catalogs. Manifest delta base->candidate: +60 paths (30 kanji + 30 strokes), 125 changed hashes (糸 + 124 words), 0 removed; 6004->6064.
- Strokes: 30/30 candidate blob OIDs equal EN target blob OIDs (none existed at base).
- Independent wrapper proof (own script): 119 cohort-link wrappers in candidate vs 9 pre-existing at base = 110 added. After unwrapping, base==candidate in all 106 files (97 restore exact bytes by unwrapping alone). Placement: 104 in "Как сочетаются кандзи", 2 in 糸, 1 in 線 "Значение"; none in front matter or examples. Per-destination cohort-link counts equal EN in all changed files and all 30 lessons. 暖まる/暖める unchanged.
- Own exclusion/distractor audit (exaudit.py): kanji tree 748 = base 718 + 30; kept 41, dropped 27 (all absent targets, none copied), added 10; no absent/self/duplicate target, no distractor-vs-exclusion conflict, no distractor absent from tree.
- Omission audit: 76 EN-only link occurrences = 67 distinct (lesson,target) pairs (equals checker's 67); all 67 targets absent from the candidate tree; RU wording marks deferral ("пока отсутствует"). RU-only links 刷 界 尊 工 路 途 道 優 組 all exist. The EN-only 光線 homonym-comparison omissions (桁/軽い) are intentional, not absent-link cases.

Distractors/exclusions (judged against actual base card titles, not string match):
- 13 replacements (献 札 線 湿 挙 片 仮 温 混 農 算 鉄 布): each dropped EN distractor is absent from RU; replacements are present cards with no meaning overlap with the target title; no replacement is in the target's exclusions.
- 10 added exclusions supported by title overlap: 優 "мягкий; превосходный" vs 温 "тёплый; мягкий"; 尊 "почитать; уважать" vs 敬 "уважать; почитать"; 路/途/道 each contain "путь" as does 線 "линия; путь"; 工 "ремесло; строительство" vs 芸 "...ремесло"; 組 "группа; соединять" vs 接 "соприкасаться; соединять". 刷-塗, 中-央, 界-境 are plausible direct pairs; no transitive closure claimed. Kept source exclusions: 斉 整 敷 遣 房 献 脈 斜 挙 仮.
- 挙: RU "Это не отменяет упомянутого выше устаревшего значения 挙げる, связанного с детьми... не делает его обычной заменой 育てる" is conservative and accurate; 育/養 are in neither 挙 distractors nor exclusions. JMdict via Jisho API lists 挙げる sense "to have (a child); to bear; to raise (children)" among 11 senses, so removing EN's unconditional "ordinary wrong options" claim is justified.
- 斉: RU keeps "[双] ... остаётся допустимым неверным вариантом"; 双 is not in 斉's exclusions; no conflicting secondary sense found (not independently source-checked beyond that).

Layout: 39 listed reconciled sentences follow target layout; both inline and two-line layouts already coexist in the RU tree (3427 fullwidth-inline, 490 ASCII-inline, 209 JP-line-then-reading). 脱線/調整 two-line examples are existing examples reformatted (base diff shows same sentences split), not new content.

Verdicts:
- Correctness: CLEAN within bounded scope (no confirmed Japanese or logic defect; Japanese tokens, readings, JMdict ids, strokes preserved).
- Coverage: CLEAN (30 lessons, 30 byte-identical strokes, 106 wrapper-only closures/110 occurrences, 19 whole reconciliations, exclusions per amendment, absent IDs deferred, 暖まる/暖める deferred, validator/schema/docs/tests ported).
- Russian comprehensibility: CLEAN; one Low notes item below.

Findings:
1. Low | facet: correctness/traceability | kanji/献.md:61 | EN says other ケン/コン kanji (建 検 今 金 近) "are never offered as wrong answers"; RU replaces this with "такое чтение нельзя считать неверным лишь потому, что оно принадлежит другому знаку". The RU claim is safe and arguably better, and this is not a quiz-behavior claim, but the change is not recorded in w8-kanji-reconciliation.md (grep finds only the 挙 note) and the Russian is slightly ambiguous. Consequence: undocumented semantic deviation from EN; no learner harm found. Correction: add one line to the reconciliation doc (or restate to "эти кандзи не входят в варианты ответа/исключения"). Evidence: EN vs RU line diff; doc grep. Confidence: high on the diff, medium on author intent. Status: open (documentation only).
2. Low | facet: Russian comprehensibility | 房.md:51, 献.md:59, 斉.md:33 and others (e.g. 房/整/斜.md:53) | 46 of 107 quoted neighbour glosses «...» differ from the actual base card title; all are readable subsets/paraphrases, e.g. 文 «письменность» vs title "предложение; письменный текст"; 傾 «наклонять; склоняться» vs "наклон; склонность"; 理 «причина; логика» vs "принцип; логика"; 反 «противиться; обратный» vs "противоположность; обратное направление". None is used to justify an exclusion (those quote exact titles, see above). Consequence: learner may see a slightly different gloss than on the linked card. Correction: optional; align quoted glosses to titles. Confidence: high. Status: optional, not blocking.

Optional:
- RU tests are narrower than EN (missing: alias-key case, exact-case, non-list values, supplementary-plane noncharacter, unrelated-legacy-keys preservation; old legacy-kanji-behaviour test removed). Core rule is covered.
- 犬 (献) and 手 (挙) are each card's own radical used as a distractor; the lesson text discloses this (献.md:60, 挙.md:60), so no defect; a radical can still read as an unfair option.
- 改善 keeps «кайдзэн» without カイゼン (present at base; not W8).
- 幹: EN is CRLF, RU is LF (normalization only).

Limits:
- The 106 unchanged bodies are covered only by the wrapper proof. 13 lessons and the 19 words were not compared line-by-line with EN prose (token/number/link diff plus full RU reading).
- External evidence: only the Jisho API (JMdict mirror) for 挙げる. Cited dictionary entries and JMdict ids were not re-opened; they are checked only as preserved vs EN.
- No native-speaker, device, Android or app-behavior verification; Android c253e65 symmetry/removal behaviour is the coordinator's code reading and is not independently tested. The "never offered" generator behaviour (finding 1) was not tested.
- Intake JSON and counts are author evidence, not acceptance; tracking/progress not assessed (intentionally not updated).
- Structural passes (validate, tests, checker, manifest) do not by themselves establish semantic acceptance; the verdicts above rest on the readings listed.

I remain available for a same-scope fix recheck.
