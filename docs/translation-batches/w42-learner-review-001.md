# W42 independent learner review 001

**Disposition: NEEDS FIX; no learner acceptance issued.** The required findings
below concern actual Russian quiz labels and the available Russian answer pool,
not permission to change established Japanese evidence. All assigned material
was read before this disposition; no runtime content was edited.

## Snapshot and boundary

- Reviewed revision: `b37102f7a9549d494a70852d9e3126d4eb955078`.
- Author/decisions revision: `eba29204249a097147a69c54590afcb963593a52`.
- Published baseline: `de78cd6a7a8e0515dd30f58ca49d7fea9f07b30f`.
- Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Reviewer app session: `c08a1e67-6a63-4e55-aa5b-bcf42b0ab1ae`;
  reviewer model: GPT-6.1 Sol (`gpt-6.1-sol`). No delegated reviewers.
- Included uncommitted learner changes: none.

Whole-lesson review covers all titles, metadata, explanations, mnemonics,
readings, tables, examples, contrasts, notes and sources of the 30 new lessons.
Wrapper-in-full-context review covers all 41 placements on all 40 existing word
cards. Their underlying prose was read for context, but its previous acceptance
is not reopened or extended by this report. All 30 stroke assets were compared
mechanically, not visually. The exact paths and hashes are in
[coverage](w42-learner-coverage-001.json); machine measurements and dispositions
are in [result](w42-learner-result-001.json).

## Facets

| Facet | Verdict | Boundary |
|---|---|---|
| Correctness | NEEDS FIX | Russian meaning-answer ambiguity in F1-F8; no separate confirmed mistranslation of the inherited Japanese explanations |
| Coverage | CLEAN | All 70 assigned semantic paths, 41 wrapper sites and 30 mechanical assets; not whole-corpus acceptance |
| Russian comprehensibility | NEEDS FIX | Bare quiz labels require disambiguation/protection; running prose is otherwise understandable in the reviewed boundary |
| Japanese-meaning preservation | CLEAN | Compared complete fixed-source lessons and their qualifications; relies on established source evidence, not a fresh dictionary audit of every inherited fact |
| Wrapper placements | CLEAN | All approved placements fit their surrounding explanations; no renewed verdict on unchanged word prose |

`CLEAN` is bounded absence of a confirmed fixable defect, not absolute
correctness, native-speaker approval or demonstrated learning effectiveness.

## Required findings

All findings are **medium severity**, facet **Russian quiz-answer safety**,
status **unresolved**. The consequence is a potentially defensible answer being
offered as a wrong alternative in a bare meaning question. A concise title is
itself learner-facing: an explanation lower in the article does not constrain
it at answer time.

The measurements checked both sides of each pair: none of the **18 exact pairs**
below has a `quiz_exclusions` declaration on either side at the reviewed
revision. Existing guards are symmetric, not transitive. These are direct
Russian-pool protections, not claims that the Japanese signs or all their
meanings are interchangeable. E/A/B scan matches were treated as candidates,
not automatically as findings.

### F1 — 企 / 画: an existing secondary reading admits the new answer

**Location:** `kanji/企.md:3,16`; comparison `kanji/画.md:27-42`.
The new answer contains **«замышлять»**. The actual existing 画 card, whose
title is **«изображение; черта»**, explicitly teaches 画る（はかる）as
**«замышлять, планировать»** at line 40. Its main title does not exhaust its
meanings. This is a standalone lexical example, not a word inferred by splitting
計画.

**Correction:** narrow the new label without losing its supported meaning, or
request the exact conservative **企–画** guard amendment; do not silently add it.
**Evidence:** immutable RU lines above; the linked Kanjipedia 画る entry
`https://www.kanjipedia.jp/kotoba/0000740100` was retrieved in this review and
actually gives はか－る and 計画する. Its △ notation and the RU card's
reference-reading qualifications remain; neither establishes everyday frequency.
**Confidence:** high for lexical overlap; ordinary quiz frequency/necessity
was not measured. The recommendation is conservative within a bare-label quiz.

### F2 — 健 / 固 and 健 / 濃: unrestricted Russian «крепкий»

**Location:** `kanji/健.md:3,17`; comparisons `kanji/固.md:20,34,38` and
`kanji/濃.md:21,32,36`.
The new **«здоровый; крепкий»** label leaves «крепкий» unqualified.
The existing titles are **固 «твёрдый; твердеть»** and
**濃 «насыщенный; концентрированный»**. Their actual lessons explicitly teach
固い as **«твёрдый; крепкий»** and 濃い as **«крепкий; тёмный; густой»**.
Physical robustness, firmness and concentration differ in Japanese, but the
bare Russian answer does not say which is intended.

**Correction:** qualify the new robustness label, then rescreen it, or seek
the exact **健–固** and **健–濃** amendments. **Evidence:** full existing
lessons and their retained JMdict-based standalone adjective examples; the
new 健 lesson itself restricts its explanation to health and vitality.
**Confidence:** high. No new equivalence or frequency claim is made.

### F3 — 博 / 展: «выставка» is not exclusive to 博

**Location:** `kanji/博.md:3,17`; comparison `kanji/展.md:23,31,39,46`.
The new title **«обширные знания; докторская степень; выставка»** supplies
«выставка» as an independent answer sense. The existing title of 展 is
**«разворачивать; расширять»**, but line 46 explicitly teaches 展 as a
shortened designation of an exhibition. This is stronger evidence than the
mere occurrence of 展覧会 elsewhere.

**Correction:** refine the new label or request **博–展** as a direct guard.
**Evidence:** complete accepted 展 lesson, including its Daijisen attribution
and explicit restriction that not every word containing 展 means exhibition.
**Confidence:** high within that qualified exhibition use; not a claim that
every 展 and 博 compound has the same meaning.

### F4 — 姿 / 景, 格, 色, 装, 香: two Russian polysemous answer senses

**Location:** `kanji/姿.md:3,17`.
The new **«облик; фигура; поза»** avoids bare «вид», but still has these direct
body-supported collisions:

| Exact pair | Actual existing title | Evidence at the reviewed revision |
|---|---|---|
| 姿–景 | вид; пейзаж | `kanji/景.md:24-32`: the attributed sign meanings include «вид; облик; пейзаж» |
| 姿–格 | ранг; характер | `kanji/格.md:24-35`: the attributed sign meanings include «облик; достоинство; положение» |
| 姿–色 | цвет | `kanji/色.md:20-23`: explicitly extends the sign's meaning to «облик» |
| 姿–装 | наряд; снаряжение; притворяться | `kanji/装.md:20,33`: 装い（よそおい）is «одежда; наряд; облик» |
| 姿–香 | аромат; благовоние | `kanji/香.md:20,49`: independent 香（きょう）is the abbreviated name of a shogi piece, a «фигура» |

The last row is Russian polysemy, not a claim that a person's figure is a shogi
piece. The other rows are not dismissed merely because their main titles omit
«облик». No finding is inferred from a mnemonic's «фигура» or «облик знака».

**Correction:** give the new label sufficiently specific Russian senses and
rescreen them, or request only the exact independently supported pairs above.
**Evidence:** full comparison cards and their own explicit source/readings
qualifications, including the independent 香 abbreviation, not just 香車
segmentation. **Confidence:** high for bare-label collision; medium for the
editorial breadth of the existing 景/格/色 glosses, whose inherited Japanese
source judgments are retained rather than re-audited here.

### F5 — 志 / 宗: an explicitly taught standalone secondary sense

**Location:** `kanji/志.md:3,17`; comparison `kanji/宗.md:43,47`.
The new **«воля; устремление; намерение»** includes «намерение».
宗 is titled **«религия; религиозная школа»**, but its complete lesson teaches
standalone 宗（むね）as **«принцип; цель; основное намерение»**, explicitly
restricting the shared JMdict sense to the applicable spelling. This is not
an inference from a compound or a claim that all senses of 旨 apply to 宗.
Omission of むね from selected reading practice does not remove that meaning.

**Correction:** refine the new title or request exact **志–宗** protection.
**Evidence:** both complete new lessons; 宗's inherited JMdict spelling
restriction is preserved. **Confidence:** high for this restricted sense.

### F6 — 滞 / 支: «задерживаться» is explicitly supported outside the title

**Location:** `kanji/滞.md:3,17`; comparison `kanji/支.md:24-31,48-51`.
The new **«застаиваться; задерживаться»** can answer a meaning of 支, whose
actual title is **«поддержка; ответвление»**. The latter's attributed sign
meanings include **«застревать, задерживаться»**; it also discusses つかえる
and its spelling qualifications. A different principal reading/title does
not make the broad Russian answer reliably false.

**Correction:** refine the new label or seek **滞–支** protection.
**Evidence:** complete 支 card, specifically its Kanjipedia-attributed sign
meaning, not a deduction from the example 支障 alone.
**Confidence:** high for the qualified secondary meaning; no frequency claim.

### F7 — 驚 / 侵 and 驚 / 唇: Russian polysemy and a qualified inherited sense

**Location:** `kanji/驚.md:3,17`; comparisons `kanji/侵.md:34,44,47` and
`kanji/唇.md:48`.
The new **«удивляться; поражать»** leaves «поражать» unrestricted.
Existing **侵 «вторгаться; посягать»** explicitly teaches 侵す as
**«поражать (о болезни)»**. The bare Russian answer lacks the emotional
qualification that distinguishes 驚.

Separately, existing **唇 «губы»** retains a specifically attributed Jitsu
sign sense おどろく, **«пугаться; удивляться»**, at line 48. It explicitly
does not present this as another pronunciation of ordinary くちびる.
The new «удивляться» answer collides with that inherited reference sense.
Earlier exclusions of 恐/怖/震 on 唇 do not imply a new 驚 exclusion.

**Correction:** qualify the emotional «поражать» label; for the remaining
qualified overlap request exact **驚–唇** adjudication/protection, or otherwise
resolve its label safety without changing the accepted 唇 prose. The exact
two current unprotected pairs are **驚–侵** and **驚–唇**.
**Evidence:** the complete immutable comparison lessons and their explicit
source limitations. The fresh Kotobank fetch returned encyclopedia material,
not the named Jitsu block; it is **not** claimed as fresh verification of Jitsu.
**Confidence:** high for the Russian polysemy with 侵; qualified/medium for
the conservative 唇 protection, relying on the established accepted attribution.
Contemporary frequency and ordinary quiz necessity of the Jitsu sense remain
UNVERIFIED; this is not a request to teach it as a new everyday meaning.

### F8 — five broad-label/subtype pairs remain unprotected

**Locations:** `kanji/博.md:3,17`, `kanji/奏.md:3,17`,
`kanji/宗.md:3,17`; comparison title metadata at line 3 in each target.

| Exact pair | New answer segment | Actual existing answer segment |
|---|---|---|
| 博–度 | докторская степень | градус; степень; число раз |
| 博–程 | докторская степень | степень; мера |
| 奏–執 | исполнять музыку | браться; исполнять; цепляться |
| 奏–履 | исполнять музыку | обувь; обуваться; исполнять |
| 宗–校 | религиозная школа | школа |

The unrestricted existing answers **«степень»**, **«исполнять»** and
**«школа»** also cover the narrower Russian sense in the new answer.
Reading `kanji/度.md:20`, `程.md:20-22`, `執.md:23-32`,
`履.md:23-29,57` and `校.md:20-24,44` confirms that the Japanese distinctions
really differ: degree/extent versus academic degree, duty versus musical
performance, educational institution versus religious school. That makes this
a Russian-label protection issue, not a claim of Japanese synonymy.
宗's explanatory distinction at line 56 is useful but is not shown in a bare
quiz answer.

**Correction:** prefer unambiguous noun/qualified labels in the new titles
where possible, then rescreen; otherwise request only these five exact
conservative guard amendments. Do not edit the accepted neighbor titles or
weaken source guards to make the scan green.
**Confidence:** high for the textual containment and Russian breadth;
medium for conservative guard necessity absent an actual quiz run.

## Optional polish

**O1 — optional; low navigation polish; high confidence.**
`kanji/傑.md:38` directs the learner to an article on compound sound changes
without a link; `articles/compound-sound-changes.md` is absent from this tree.
The full relevant explanation is already self-contained at line 36, so this
is not a missing instructional prerequisite or a required omission gate.
The sentence can be omitted or made a general further-reading suggestion.
No new article or dependency is requested.

## Measurements, reading evidence and limits

- Actual validator returned `0 error(s)`; immutable W42 closure returned
  100 objects and no errors at the exact reviewed/decisions revisions.
  `verifiedLedger: false` is intentional, not learner acceptance.
- Independent byte checks confirmed all 100 runtime objects equal the author's
  objects; all 30 stroke Git IDs and raw SHA-256 values match fixed EN.
  `strokes/企.json` retains CRLF. This is not a visual stroke assessment.
- Reversing exactly the approved 41 wrappers at their fixed lines reproduces
  all 40 baseline word blobs byte-for-byte, including metadata. Thus the five
  RU-only links, 23 RU-only word exclusions and four intentionally retained
  sentences remain intact. 傘 uses line 31; 健康 has both wrappers.
- New metadata exactly matches ordered source metadata except Russian titles,
  the 21 presence-filtered exclusions, and the four approved selected-reading
  omissions. Full readings, including 伯's explicit empty selected lists,
  remain intact. Missing optional links/selected readings are not new findings.
- All 108 indexed packets were actually returned in full. Saved completed
  `view` results were compared with packet contents, normalizing only CRLF
  and terminal newlines. The private index maps repository/revision/path,
  inclusive source ranges and packet ranges; preparation/hashes alone were
  not credited as reading.
- The bounded title screen used all 1,198 current kanji titles (1,168 baseline
  plus 30 new), producing 6 E, 10 A and 91 B candidate rows. All returned
  candidate rows were considered. Incidental shared-token O expansion was
  not performed. Mnemonic shapes, quotations of another sign, unrelated
  example nouns, conjunction «или», and antonymic «едва заметный»/«заметный»
  do not prove an overlap. Compound-only hits such as 元気, 了簡 and
  思し召し were not promoted to independent component senses.
- Complete source lessons and decisions were read; no fresh authoritative
  re-audit of every inherited Japanese fact, level, rarity or historical
  reading is claimed. Comparison-card reading establishes the actual accepted
  pool, not renewed acceptance of those older cards.
- Private evidence comprises `w42-read-packets/index.json`,
  `w42-return-corroboration.json`, supplementary returned-read corroboration,
  mechanical evidence and title-scan/disposition files in this reviewer
  session's private files directory. Saved result-string hashes are not
  network-byte hashes. English-source-only notes remain private.
- No reader/app/device/native-speaker, audio/image, package, checkpoint,
  ordinary activation, publication or release approval. No tracking, progress,
  manifest or runtime edits. No acceptance artifact until required findings
  have been resolved/adjudicated and the exact changed bytes rechecked by
  this same reviewer.
