# W44 independent learner review 001

**Disposition: NEEDS FIX; no learner acceptance issued.** The required findings
concern the actual Russian quiz labels, the available Russian answer pool and
four wording defects in new Russian prose. They are not permission to change
established Japanese evidence. All assigned material was read before this
disposition; no runtime content was edited.

## Snapshot and boundary

- Reviewed revision: `6af3cdc313e136440f8b9640c6beba0642b01ca9`; its 100 runtime
  paths are byte-identical to the author candidate.
- Author/decisions revision: `15844b774dfffc69f8f071fcec476e7dd4228244`.
- Published baseline: `e71a8c324b87ff1c83b401e0859630f5f22b2fed`.
- Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Reviewer app session: `3b2b6439-aa9b-4684-9cf5-73b9a56ddf04`. Reviewer model:
  GitHub Copilot app Auto mode; the concrete underlying model was selected
  dynamically and was not identified, so no model family should be credited.
  No delegated reviewers.
- Included uncommitted learner changes: none.

Owner boundary (verbatim): "Please proceed with the full task scope, as
planned. In this particular case, perform additional review only on
regenerated and unverified content, what is already fixed and
reviewer-verified is good to go." Accordingly, the 34 new lessons were read
whole; on the 32 existing word cards only the 33 new wrappers were judged, in
their complete sentences; accepted prose was not re-audited. All 34 stroke
assets were compared mechanically, not visually. Exact paths and hashes are in
[coverage](w44-learner-coverage-001.json); machine measurements, per-value
guard assessments and dispositions are in [result](w44-learner-result-001.json).

## Facets

| Facet | Verdict | Boundary |
|---|---|---|
| Correctness | NEEDS FIX | Unimplemented needed guards (F1), further answer ambiguities (F2, F4, F5), mistranslation (F3), two inaccurate Russian sentences (F6, F7) |
| Coverage | CLEAN | 34 lessons, 33 placements on 32 words, 34 assets; omissions match the contract |
| Russian comprehensibility | NEEDS FIX | Bare-label ambiguity (F1-F5) and one unmotivated sentence (F8); running prose is otherwise clear |
| Japanese-meaning preservation | NEEDS FIX | F3 and F7; fidelity of all other inherited explanations confirmed against the full EN lessons |
| Presence neutrality | CLEAN | All contract sites and the 12 guard-availability paragraphs read in context; no availability claims found |
| English-polysemy independence | CLEAN | 慎 (議 vs 慎重), 憲 («конституция государства»), 栓 (штамп vs пробка) explained in Russian |
| Wrapper placements | CLEAN | 33 sites, each matching the EN d63 sentence; exact reversal reproduces all 32 baseline blobs |
| Stroke raw identity | CLEAN | 34/34 Git blobs and raw SHA-256 equal EN d63; no CRLF |

`CLEAN` is bounded absence of a confirmed fixable defect, not absolute
correctness, native-speaker approval or demonstrated learning effectiveness.

## Required findings

Status of every finding: **unresolved**. For each exact pair, both sides were
checked: no `quiz_exclusions` declaration exists at the snapshot. Exclusions
are symmetric direct pairs, never transitive.

### F1 — medium — 18 of the 19 author-proposed guards are needed; none is implemented

The full per-value table is below. Retitling the W44 kanji cannot remove these
overlaps, because they come from senses taught in the W44 lesson body (or, for
旦→明, in the accepted 明 body).

| Owner→value | Assessment | Direction | Evidence (Russian snapshot lines) | Confidence |
|---|---|---|---|---|
| 懸→掲 | needed | both | 懸:23,27 подвешивать/висеть, :28 «выставлять на виду: 懸賞», :48 повесить картину vs «вывешивать; выставлять напоказ; публиковать» | high |
| 挿→閉 | needed-conservative | 挿 question | 挿:23 JMdict 挿す s5 «закрывать, запирать или застёгивать» vs «закрывать; быть закрытым»; rare sense | medium |
| 揺→迷 | needed | both | 揺:23,25,37,41 «колебаться», 動揺; Russian «колебаться» is physical and mental | high |
| 揮→呈 | needed | both | 揮:3 «проявлять способности», :36 JMdict s2 vs «…; проявлять» | high |
| 揮→司 (qualified) | needed-conservative | 揮 question | 揮:23 «переход к руководству», :25 指揮 «командование, руководство» vs «…; руководить»; word-level | medium-low |
| 操→御 | needed | both | 操:23,25,33,36,52 управлять/управление (操る, 操縦, 操作, 操車) vs «…; управлять» | high |
| 操→治 | needed | both | same vs «управлять; лечить» | high |
| 旦→明 | needed | both; declare on 旦 | 明:39,41-42,58-59 明らむ/明ける «рассветать», 夜明け «рассвет» vs 旦 «рассвет» | medium-high |
| 条→枝 | needed-conservative | 条 question | 条:27 «тонкая ветвь: 枝条», :56 «отдельное значение «ветка» (枝)», :57 柳条 | medium |
| 条→画 | needed-conservative | 条 question | 条:23,28,45 линия/полоса vs «изображение; черта» (Russian «черта» = drawn line) | low-medium |
| 渇→願 (qualified) | needed-conservative | 渇 question | 渇:23,25,33,42 «острое/страстное желание» vs «желание; просьба»; parallel to the 欲 guard | medium-low |
| 源→始 | needed | both | 源:23,25,27,40 «начало потока/явления», もと «начало», suffix «источник, начало»; 元/初/緒 already guarded | high |
| 源→序 | needed-conservative | 源 question | same vs «…; начало»; 序 already guards 始/緒/初/元 | medium |
| 瀬→所 | needed-conservative | 瀬 question | 瀬:23 «переносно — место или положение», :25 JMdict s3 «положение, место», :36 立つ瀬 | medium |
| 瀬→場 | needed-conservative | 瀬 question | same vs «место; площадка» | medium |
| 瀬→席 | optional | 瀬 question | «сиденье» fixes the seat reading; 瀬's place is figurative standing | low |
| 瀬→機 | needed | both | 瀬:25 «удобный случай, возможность» = 機's second segment | medium-high |
| 瀬→能 (qualified) | needed-conservative | 瀬 question | literal «возможность» at :25, but 能 pairs it with «способность» | low-medium |
| 瀬→際 | needed-conservative | 瀬 question | «случай» vs 瀬:25 «удобный случай»; 瀬戸際 is word-level and not used | medium-low |

**Correction boundary:** coordinator exact-value approval, then only approved
values on the W44 owner; no edits to accepted neighbor titles.

### F2 — medium — 憲/司: «должностное лицо» is taught for 憲 but unguarded

`kanji/憲.md:23` teaches the Daijisen branch «регулирование и должностных лиц»
(憲兵; 官憲 at :49), and :48 contrasts 公 with «должностное лицо — человек,
занимающий пост». The accepted 司 title is «ведать делом; должностное лицо;
руководить». The source guards 官/監/督/僚/公/任/係/士 for this branch but not 司.
**Correction:** exact guard 憲→司, or explicit acceptance. **Confidence:** qualified-medium.

### F3 — medium — 揮:34 mistranslates "exert" and collides with 努/勉

EN d63 `kanji/揮.md:34` glosses 揮う "to swing; to wield (physically); to exert";
line 36 cites JMdict 振るう s2 "to exercise (e.g. power, ability); to exhibit;
to display". RU `kanji/揮.md:34` renders it «прилагать усилия» (make an effort),
contradicting RU:36 «проявлять способности, применять силу». «прилагать усилия» is
the whole 努 title and the second 勉 segment, so a 揮 question offering them
becomes defensible. **Correction:** «взмахивать, орудовать; применять (силу,
способности)»; no guard needed after the fix. **Confidence:** high.

### F4 — medium — 浸/沈: «погружать в жидкость» is the accepted gloss of 沈める

The accepted 沈 card glosses 沈む «тонуть; погружаться» and 沈める «топить;
погружать (что-либо)» (`kanji/沈.md:32-33,38`). In a 沈 question the new 浸
label is defensible. The W44 sibling 漬 already guards 沈 for the same soaking
overlap. **Correction:** exact guard 浸→沈, or a 浸 title not shared with
沈める plus rescreen. **Confidence:** qualified-medium.

### F5 — low — eleven further qualified secondary-sense pairs

| Pair | W44 sense (line) | Neighbor label |
|---|---|---|
| 丹–真 | 丹:23 искренность (strongest of the group) | 真 «истинный; подлинный», body :37 まこと «истина; искренность» |
| 丹–情 | same | 情 body :31 «сострадание; искренность; участие» |
| 既–了 | 既:25,36 «дойти до конца», полнота (皆既) | «завершение; улаженность» |
| 淡–明 | 淡:27 淡彩 «светлая окраска», светлые тона | «светлый; ясный» |
| 狂–凝 | 狂:23,34 «неистово увлекаться» | «застывать; увлекаться» |
| 操–局, 操–政 | 操:33,52 «управление» | «управление; отделение», «политика; управление» |
| 条–事 | 条:32 «дело, обстоятельство» (別条) | «дело; событие» |
| 条–理 | 条:30 «последовательность рассуждения» (条理) | «принцип; логика» |
| 柄–権, 柄–題 | 柄:25 власть (権柄), предмет разговора (話柄) | «власть; право», «тема; вопрос» |

Each overlaps only one segment of a multi-sense label or a literary or
compound-led sense. **Correction:** per pair, conservative guard on the W44
owner or accepted residual ambiguity. **Confidence:** low to medium; frequency
and quiz necessity UNVERIFIED.

### F6 — low — 憲:53 adds an unsupported framing

«Закон государства и математическая закономерность — разные вещи.» implies that
KANJIDIC2's "law" gloss of 数 means a mathematical law; the source only
contrasts that gloss with Daijisen's senses. **Correction:** delete this first
sentence. **Confidence:** medium-high.

### F7 — low — 挿:49 inverts the 挟む/挿む relation

«[挟] … встречается в 挟む, варианте 挿む» says 挟む is a variant of 挿む. EN
d63:37/51 and RU:37 state that the JMdict entry is headed 挟む and lists 挿む as
a spelling. **Correction:** «[挟] «зажимать между» пишется в 挟む; то же слово
JMdict допускает и в записи 挿む.» **Confidence:** high.

### F8 — low — 揺:29 keeps unmotivated quiz-mechanics residue

«Не приписывайте эти четыре специальных чтения знакам 入, 見 и 休.» comes from
the source's wrong-answer rationale; a learner has no reason to link those
readings with 入/見/休. **Correction:** delete, or «Эти чтения относятся только к
перечисленным старинным словам.» **Confidence:** high.

## Optional polish

- **O1** `kanji/惑.md:48`: «Не путайте его с верхней частью 惑 — 或.» is an
  unmotivated warning; «Верхняя часть 惑 — 或.»
- **O2** `kanji/懸.md:3`: «ставить на кон» omits the first taught sense;
  «подвешивать; ставить на кон» after rescreen (掛/垂 guarded; 掲 in F1).
- **O3** `kanji/描.md:37`: «нерасцвеченный» → «нераскрашенный».
- **O4** `kanji/滝.md:31-32`: «отличайте от исконного названия водопада» →
  «Онное чтение по KANJIDIC2; пример слова здесь не приводится.»
- **O5** `kanji/淡.md:55`: «…а не синонимы всех этих слов» is unclear; the
  source point is that these senses are not exclusive to one sign.
- **O6** `kanji/狂.md:49`: «Не смешивайте …» drops the overlap point; «частично
  пересекаются с отдельными значениями 狂 (разлад, неистовство, увлечение), но…».
- **O7** `kanji/汁.md:3`: «сок растения» may read as plant sap only while fruit
  juice is taught; «сок; суп, бульон» after rescreen.

## Measurements, reading evidence and limits

- `tools/validate.py` returned `0 error(s)`, exit 0. The immutable W44 closure
  check at the exact reviewed, decisions and base revisions returned 100
  objects, no errors, `verifiedLedger: false`; omission cohorts 58 optional
  links on 25 owners, 41 exclusions on 20 owners, 5 selected readings on 4
  owners.
- Independent checks: all 100 runtime paths equal the author revision; 107
  paths differ from the baseline (100 runtime, 7 non-runtime). Frontmatter
  equals EN except the 34 titles, the 41 absent-card exclusions (order kept)
  and the selected readings 丹 タン, 撲 ボク, 浸 ひた.す/ひた.る, 漸 ゼン; full
  readings are retained. No Russian lesson has CRLF; only the EN `kanji/滝.md`
  source does.
- Removing exactly the 33 new wrappers reproduces all 32 baseline word blobs
  byte for byte. Sites: やや:25 (漸), 一旦:28, 一生懸命:29, 分析:28, 慎重:28,
  憲法:27, 挿す:28, 描く:28, 揺れる:30, 操作:29, 既に:28, 朗らか:25, 条件:27,
  柄:30, 栓:27, 歓迎:25, 殻:26, 汁:27, 汽車:24, 泡:24, 淡水:29, 渇く:25,
  滝:25, 漫画:26, 漬ける:28 (浸 in 浸ける) and :33 (漬), 濁る:28,
  瀬戸物:28 (瀬 in 瀬戸), 狂う:26, 発揮:23 (揮), 相撲:24 (first explanatory 撲),
  資源:29 (源), 迷惑:28 (惑). Each is the sentence that links the same sign in
  EN d63.
- Title screen: all 1,232 current titles (1,198 accepted plus 34 W44) were
  searched with Russian stem families for every W44 title segment and every
  body-taught sense, in both quiz directions; automated token scans were used
  only as candidate generators. Not substantiated, among others: 揮 vs
  営/治/御, 殻 vs 膚/肌/革, 渇 vs 試/験/祈, 源 vs 系, 浸 vs 浴, 漸 vs 歩/推/遅,
  狂 vs 失, 瀬 vs 件/況/座/面/顔, compound-only hits (真心, 懸命, 旦那, 淡白,
  冷淡, 立つ瀬).
- All 34 Russian lessons and the complete fixed EN lessons were read; neighbor
  cards only where needed. Inherited Japanese facts were checked for fidelity,
  not freshly re-audited. No packet index was saved; private notes record the
  per-lesson read ranges.
- No reader, app, device, native-speaker, audio/image, package, publication or
  release check. No tracking, progress, manifest or runtime edits. No
  acceptance until the coordinator decides the guard values and the changed
  bytes are rechecked by this reviewer.
