# B263 — independent review of the W7 author candidate

2026-12-05 · [#155](https://github.com/stop-cran/learning-japanese-ru/issues/155). The single native nested reviewer returned this initial pass on the original immutable candidate. Its [first recheck](w7-b263-independent-recheck-001.md) corrects this pass's provenance: the reviewer created a scratch clone, so the pass was not wholly read-only. This report is not a recheck or acceptance of corrected bytes.

Snapshot: RU candidate f0c926c316b0cf99ba57c3e7aa014823ba7e229e (read only via Git objects; clean shared --no-checkout clone at f0c926c3 for tools); base 4b888753c881ed2cb1822a0244f520488c616fad; EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f (and 6af98cb for 帯 history); draft 33724b0a hash-checked only. No uncommitted changes included.

Scope / read ledger:
- 30 new words/ cards: each RU card read fully side by side with EN d63eadf (front matter, title, quiz_exclusions, every section, examples, readings, prose notes): サークル 体積 分量 寄せる 寒帯 寝台 寮 寺院 対照 寿命 専制 将棋 小便 小学生 小指 小数 小遣い 少なくとも 尖る 就任 屋外 岬 峠 巡る 巡査 工事 工員 工芸 帰す 平日. EN citations followed as far as the cards cite them (n2 TSV rows/source refs); RU-specific additions checked against what the card cites (Kuznetsov in 寒帯/専制; Daijisen «мелкие» for 小遣い).
- 11 existing cards: full diff vs 4b888753 (kanji 寺 専 将 帯; words 外 対立 引き返す 整数 構造 職人 面積); 帯 whole-card reconciliation vs EN 6af98cb→d63eadf (携帯 item, JMdict 1250680 continuation).
- Intake JSON (41 payloads), reconciliation .md, manifest.json.
- W6 rebinding: RU main 4b888753 words/児童.md title «дети; младшие школьники» (quoted/linked by 小学生), 引き返す→帰す link in W6 text.
- Quiz: all RU words/ front-matter titles at f0c926c3 split on ';' — exact/core-label scan, token-stem scan and manual semantic stem review; related cards read (放す, 送る, 神社, 寺, 教会, お参り, 祭る, 返す, 戻す, 休日, 祭日, 修繕, 工場, 職人, 以上, 最低, etc.).

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN (one optional note); Russian quiz choices NEEDS FIX (F263-1, F263-3; F263-2 low).

Verified technical results:
- Diff 4b888753..f0c926c3: 44 files, +3931/−26, two commits (c40ac9fb, f0c926c3); 32 added files; 30 new word paths absent at base.
- All 41 intake hashes recomputed and matching (EN d63eadf source blobs, candidate, draft 33724b0a, base 4b888753).
- sourceInternalLinks/currentInternalLinks equal links extracted from EN and RU bytes.
- omittedOptionalLinks = exactly EN−RU link difference: 19 occurrences, 18 distinct targets (kanji 寮 就 岬 峠 崎 巡 整 査 棋 照 芸 造 遣 量; words せめて 包帯 半島 携帯); every listed target absent in RU at f0c926c3; no unlisted absent target. Receipt counts exact: newRecordEntries 15, existingRecordAdditions 4, existingRecordRemovals 2 (外→屋外, 引き返す→帰す), alreadyAbsentAt6af98cb 2.
- No broken links; every quiz_exclusions target exists; exact-label overlaps all paired (分量–多少/数/量; 寄せる–拾う/採る/足す/集める; 寝台–ベッド; 峠–頂点; 巡る–関わる; 巡査–おまわりさん/警官).
- At f0c926c3: tools/validate.py 0 errors; tools/build_manifest.py → 6009 files, contentVersion 9336f44a0c32edf4, regenerated manifest byte-identical to committed; tools/check_content_budget.py exit 0 (files 6018, entries 6027, retained 17450181, inflated 17468345, local zip 8755274); `python -X utf8 -B -m unittest discover -s tools -p "test_*.py"` 125 tests OK.
- All Japanese examples identical to EN; sentence+reading pairs keep space + ASCII parentheses; single-word readings keep （）.
- Lessons checked: 帰す transitivity/roles correct («Учитель рано отпустил учеников домой»; 帰る/返す/還す/帰らせる/きす handled); no reversed comparisons or hedge→categorical strengthening found; 尖る "sour" kept as mood, not taste; 平日 ひらび sense-2 restriction kept; 寺院 broad-use hedge kept.

Findings:

F263-1 — Medium; facet 4 (quiz); words/帰す.md:4 (title), :9 (quiz_exclusions [返す, 戻す]).
Defect: RU title «отпускать домой; отправлять назад» vs existing words/放す.md:4 «отпускать; выпускать на волю». For a 帰す prompt, the 放す label «отпускать» is a defensible answer (帰す's own example: «Учитель рано отпустил учеников домой»); conversely «отпускать домой» is a plausible pick for 放す. Neither card lists the other. Overlap is RU-introduced: EN "send home; send back" vs "release; let go" does not share a label.
Fix: add direct pair (放す in 帰す quiz_exclusions, and/or 帰す in 放す) with an intake/reconciliation row, or reword the 帰す title to avoid bare «отпускать».
Evidence: RU f0c926c3 words/帰す.md:4, words/放す.md:4; EN d63eadf words/帰す.md:4, words/放す.md:4 "release; let go". Confidence: high.

F263-2 — Low; facet 4; words/帰す.md:4,9.
Defect: «отправлять назад» vs words/送る.md:4 «отправлять; провожать» (exclusions [連れる, 案内, 運ぶ, 伝える, 渡す, 出す, 入れる]). Bare «отправлять» covers sending a person back, and 送る with a person object means taking someone home/to a destination (送る card body). Inherited from EN ("send home; send back" vs "send; escort"), unpaired there too.
Fix: add direct pair 帰す–送る (either side). Confidence: medium.

F263-3 — Medium; facet 4; words/寺院.md:4 (title «храм; культовое сооружение»), :9 ([寺, 教会]).
Defect: existing words/神社.md:5 «синтоистское святилище» has no exclusions; 寺院 does not list 神社. For a 神社 prompt, «храм; культовое сооружение» is a defensible answer: a shrine is literally a «культовое сооружение», and Russian routinely says «синтоистский храм». The 寺院 card itself contrasts 神社 (:27) and says 寺院 can name other religions' buildings (:16, :31). Partly inherited (EN "temple; religious building" vs "Shinto shrine", also unpaired), but the Russian «храм» widens it. 寺 and 教会 are paired; 神社 is the missing sibling.
Fix: add 神社 to 寺院 quiz_exclusions (direct pair) and record it, or narrow the title. Evidence: RU f0c926c3 words/寺院.md:4,9,16,27,31; words/神社.md:5; EN d63eadf words/寺院.md:4,9, words/神社.md title. Confidence: medium-high.

Optional:
- words/小学生.md:25: EN warns against using 小 "alone to infer someone's school level"; RU «одно 小 не говорит, сколько ребёнку лет; на это указывает ступень школы» shifts to age and implies school level indicates age, which sits uneasily with :33 (a fixed age is not the definition). Suggest: «…а не по одному 小 судить о ступени обучения».
- Reconciliation documentary scope: at base, navigation-only cards also left other EN-linked targets plain and unlisted (e.g. 寺院, 専制, 将棋, 寒帯, 対照, 工員, 体積, 工事, 小数, which existed only after W7); W7 resolves them by linking, but the reconciliation names only 包帯/造/整 as older unlisted omissions. Consider scoping that sentence to "among targets still absent".
- Out of scope, pre-existing: words/児童.md quiz_exclusions lists 児童 itself; words/外.md links 中 where EN leaves it plain.

Limits: semantic quiz review = stem scans + manual judgment over all RU titles, not an exhaustive pairwise semantic audit; source captures/TSV not independently re-verified beyond what cards cite; I did not recompute the reconciliation's 62 sentence/reading fragment, 83 ASCII-span and 24 layout-only counts (card reading is consistent with the conventions); no app/old-reader/device check; no native-speaker judgment.

Model: unknown (Auto mode; underlying model not established).
