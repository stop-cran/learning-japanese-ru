# W50 card lane: 48 new lessons, 22 owners and exact inbound closure

Program: [RU #7](https://github.com/stop-cran/learning-japanese-ru/issues/7).
Tracker: [W50 #243](https://github.com/stop-cran/learning-japanese-ru/issues/243).
The parent's execution handoff freezes **100 runtime paths / 100 prospective
reviewed-current gains**, of which **60 objects carry substantive new or
changed learner prose**: 48 new lessons, 11 prose owners and 1 presence edit.
This stays within [the cohort ruling](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7651748470).
The parent files the issue and controls publication. This contract grants no
W52+, device, paid-media, checkpoint, ordinary-RU-activation or release authority.

## Immutable inputs and approach

The [intake](w50-intake.json) and [generator](w50-intake.py) bind:

- Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Initial Russian main: `23fda3a4b326b9522a62fcea1fbe6067792ab452`
  (the W46 merge).
- Initial W48 projection: its 100 runtime blobs at the W48 author candidate
  `279f3f7837bd1376ee96b3b878a8dd16ed9cc296`, bound to the W48 freeze with raw
  SHA-256 `8041ea68e89248c62356fafc3599a59780bea48eaba1363c87f12e3c24ddc45e`.
- Accepted English source for all 22 existing owners:
  `6af98cb717755690a9ca793e5454a96ebd7a8f9f`.
- Frozen intake raw SHA-256:
  `f809180597bc63d779f2be34fc3ee66c58b65dacc9fa340674f2ccdb8cbe15b5`.

The projection is not acceptance or publication of W48. Reconcile W48's final
accepted runtime and titles before W50 authoring; adopt W50 only on actual
main after W48 merges. Do not repin the English source. `build(rev)` on any
later base requires every W48 runtime path and unchanged W50 owner bytes.

Selection: among cohorts measured on the same projected base, six reach
100 objects / 100 gains and three of those also use all 60 prose slots and take
the frontier's only gain-neutral restoration (勇→勇ましい). The tie-break,
frozen by the parent, minimizes new omission debt: owners, then values, then
selected readings. This cohort creates 28 values on 9 owners. W48's ranked
first successor reaches 100/100 with 47 prose-bearing objects but creates 158
values on 45 owners and restores nothing. The best word-centric alternative
reaches 79 gains in 100 objects, because its restorations need zero-gain owner
edits. These are structural measurements, not accepted Russian.

The checker reuses published W36/W38/W40 helpers. W50-specific constants,
wrapper sites, raw-domain qualification and acceptance bindings stay in W50
files; historical checkers are not modified.

## Exact authoring surface

| Class | Count | Permitted change |
|---|---:|---|
| New kanji lessons | 30 | Complete Russian translation, with documented presence-neutral adaptations. |
| New word lessons | 18 | Complete Russian translation, with documented presence-neutral adaptations. |
| Raw stroke assets | 30 | Exact copies of the fixed-source Git blobs. |
| Prose owners | 11 | Complete translation of the accepted-to-fixed source delta; unchanged accepted Russian stays byte-identical. |
| Presence-edit owner | 1 | One wrapper and removal of one false presence sentence. |
| Link-only owners | 10 | Nine frozen wrappers; `およそ` keeps every byte. |

New `kanji/<ID>.md`, with matching `strokes/<ID>.json`:

俵 傍 債 匁 叔 叙 吏 喪 嗣 坪 壇 奴 婆 婿 宴 尿 弐 往 桟 棺 浪 煩 翁 芝 趣 銭 項 飼 鮮 黙

New `words/<ID>.md`:

俵 傍観 勇ましい 匁 叔母 叙情 喪失 嗣子 坪 壇 奴 婿 官吏 尿 棺 浪費 翁 負債

Existing owners: kanji 勇 官 情 母 観 負 費; words おばあさん 二 宴会 芝居
(prose); 往復 (presence edit); うるさい およそ 新鮮 消費 芝生 趣味 金銭 項目
飼う 黙る (link-only).

Read each whole new source lesson. For every existing owner, read the whole
accepted English source, target English source and exact Russian base.
Retain the documented provenance of unchanged verified Japanese facts; read
the cited evidence for new or unresolved claims. Do not silently repair
Japanese facts or import later English changes.

The author owns only these 100 runtime paths plus `w50-author-decisions.json`,
`w50-reconciliation.md` and, if needed, `w50-author-reading-provenance-001.json`
in this directory. Tooling, tracking, progress, manifest, reviewer artifacts
and publication receipts belong to the controller. Keep English-source
concerns and private read packs outside Git.

### Prose owners

Each prose owner translates only its frozen source hunks. Russian text whose
source is unchanged keeps its accepted bytes; the checker binds the exact
Russian line delta in `ruHunks`.

- `勇:38` restores the unrecorded accepted-source link `[勇ましい](../words/勇ましい.md)`.
  Keep 勇敢 unlinked, add the fixed-source 蛮勇 example unlinked and update
  the metadata line. The parent approved this restoration.
- 官, 情, 母, 観, 負 each add the fixed-source example line linking 官吏,
  叙情, 叔母 (おば, also しゅくぼ), 傍観 and 負債; 費 adds 浪費 and the source
  metadata continuation line.
- `おばあさん:23` adds the source statement that 婆 is read ばあ, linking
  `[婆](../kanji/婆.md)`.
- `二` adds the source paragraph on the formal spelling `[弐](../kanji/弐.md)`
  and its source line.
- `宴会:27–29` wraps 宴; the source rewrites the paragraph.
- `芝居:28` wraps 芝; the source changes the gloss from "grass; turf" to
  "turf; lawn".
- `往復:29` wraps 往; its source deletes the counterpart of `往復:31`.

### Link-only wrappers

`replay(path, base, sites)` in the [checker](w50-closure-check.py) defines
the only permitted bytes of the nine link-only owners. Each site binds the
original line, one-based Unicode column, text, destination and complete line
text. Existing links, images and code are protected.

| Owner | Line:column | Wrapper |
|---|---|---|
| うるさい | 30:32 | `[煩](../kanji/煩.md)` in 煩い |
| 新鮮 | 27:36 | `[鮮](../kanji/鮮.md)` |
| 消費 | 28:92 | `[浪費](浪費.md)` |
| 芝生 | 27:1 | `[芝](../kanji/芝.md)` |
| 趣味 | 35:1 | `[趣](../kanji/趣.md)` |
| 金銭 | 27:65 | `[銭](../kanji/銭.md)` |
| 項目 | 25:1 | `[項](../kanji/項.md)` |
| 飼う | 25:1 | `[飼](../kanji/飼.md)` |
| 黙る | 24:1 | `[黙](../kanji/黙.md)` |

`およそ` rebinds without a Russian byte change: 凡 stays absent and is recorded
as an optional-link omission.

### Raw-hash domains

The fixed-source lessons `kanji/匁.md`, `kanji/弐.md`, `kanji/母.md` and
`words/匁.md` contain CRLF. Bind their raw and LF hashes separately; Russian
lessons use LF, and the Russian base of 母 is LF. The 30 strokes contain no
CRLF; copy them byte for byte and never normalize them.

`words/おばあさん.md` is LF in the initial Git tree, raw SHA-256
`76dec6539ede232b28e7721ee09604262b81b2a4e91b9205229d1972436fe8e2`. Its
historical ledger `ruRawSha256`
`653f1b192f1fc340c9ed86d48fb1083712ea926db3ce9805d40fd2b36f08c994` is exactly
the hash of replaying those bytes as CRLF. This is a verified newline-domain
relation, not evidence of an unobserved historical working file. The checker
accepts only this exact qualification; an explicit Git-raw field must match.

The inherited W10 example/reading pattern finds no false English parse in the
48 new sources, so no parser qualification applies. Its genuine Japanese
example pairs must survive translation.

## Omissions, guards and preservation

Keep full dictionary reading lists, required distractors and nonlocalized
metadata. Omit only exact absent-target source values, preserving the order of
all retained values:

| Omission | New values / owners | Values |
|---|---|---|
| Optional links | 15 / 9 | 勇 勇敢, 蛮勇; 桟 桟橋; 煩 煩う, 煩悩, 煩雑, 憂; 趣 旨, 粋; 飼 牧, 養; 鮮 澄; 黙 寂; およそ 凡; 勇ましい 勇敢 |
| Quiz exclusions | 9 / 6 | 桟 架, 欄; 煩 憂; 趣 旨, 粋; 飼 牧, 養; 鮮 澄; 黙 寂 |
| Selected readings | 4 / 2 | 桟 サン; 煩 ハン, ボン, わずら.う |

桟 and 煩 end with empty selected-reading lists, which the parent tolerates.
Regeneration removes one stale optional-link value: the `うるさい` record lists
`静か.md`, but the Russian base already links it. No ledger-recorded earlier
link, exclusion or reading targets a W50 card; the only restoration is the
unrecorded 勇→勇ましい link. Totals after W48+W50: optional links 1105/650,
exclusions 257/138, selected readings 18/14.

Preserve the four Russian-only links (母→毎; うるさい→大きな; おばあさん→おじいさん
and 祖母) and the 13 Russian-only word-guard values:
うるさい 賑やか; おばあさん 女, 女性, 女の人, 女子, 婦人; 二 二つ; 往復 切符;
新鮮 新しい; 趣味 楽しみ, 味; 金銭 経済; 飼う 持つ.

Nine references in the new lessons depend on earlier lanes:
傍→隣, 趣→興 (exclusions and link), 趣→誇, 銭→鉢 (distractors) need W48;
嗣→継, 鮮→乏 (exclusion and link) and 鮮→腐 (distractor) need W46, now on
main. Adopt only on actual main after the W48 merge.

`GUARD_AMENDMENTS` starts empty. Any new Russian-only guard requires learner
review evidence, the parent's explicit approval of the exact owner/value list,
an evidence-bound single-value registry entry and rejecting mutation tests.
Exclusions are symmetric in the app (`QuizBuilder.kt:26` at app `2919dd40`).
A screen pointer or author suggestion is not approval.

## Presence-neutral prose and title self-check

Two existing sentences become false and must go without absence announcements:
`宴会:29` and `往復:31`. Both state that the kanji has no card. Do not change
`新鮮:42`; it is not a presence claim.

Adapt these source availability assertions without deleting their Japanese
distinctions: 趣:45 (旨, 粋 absent), 飼:44 (養, 牧 absent), 鮮:43 (澄 absent),
黙:47 (寂 absent), and 煩:48, where the 憂 comparison stays unlinked. Do not
invent deferral sentences for absent words. A lesson's references to its own
metadata or quiz are not presence claims; translate them naturally.

Before learner review, self-check every new title against the full pool of the
real authoring base, including W48's final titles and the other W50 titles.
Record the pool revision and concrete choices. The checker rejects an exact
repeat of a kanji title: drawing shows that title as its prompt
(`DrawScreen.kt:130`), and no Russian or English kanji title repeats. Word
meaning quizzes keep exact title duplicates apart (`Words.kt:190–201`), and
the base already repeats 50 word titles, so an exact word repeat is reported as
a reviewer pointer. Exact-string uniqueness is not semantic disjointness.

The intake's pointers are nonbinding aids. Especially inspect 弐–二 (no source
guard either way); 飼–持/握/抱/挟; 趣–品/要; 嗣–紹; 喪–悔; 坪–畝/場;
往–昨/元; 煩–悔/飽/辛; 傍–親; and the words 匁–グラム, 坪–面積,
勇ましい–勇気, 奴–恋人/者. Within W50 inspect 婆–翁, 吏–官, 債–負, 叔–婆
and 銭–債. Preserve supported Japanese senses; choose natural, precise
Russian labels.

## Bounded implementation plan and gates

1. Prepare the intake generator, checker, mutation tests and contract on the
   initial main plus the W48 projection. Send the parent an LF issue body with
   its byte count and raw SHA-256; the parent files it.
2. Start one author only after the parent signals W48 learner acceptance.
   Reconcile W48's accepted runtime and title pool on a real containing base.
3. Start one learner reviewer only after W48's technical reviewer is done.
   The reviewer reads all 48 new lessons in full, every changed region of the
   21 changed owners in complete context and the unchanged `およそ`; strokes
   receive raw-identity checks. Unaffected, previously verified prose is not
   a new audit. The same author handles corrections; the same reviewer
   rechecks only regenerated or unverified material.
4. After the actual W48 merge and W50 learner acceptance, adopt on actual main,
   preserve other lanes' accounting, regenerate progress and manifest, and run
   closure, validator, repository tests and final-manifest archive budget.
5. Obtain one technical review and final-delta clearance. Request serialized
   parent publication; supply an LF #7 closeout after merge. No assessment
   blocks, W52 intake or archiving.

Interfaces: `build(rev=BASE)` returns the immutable expectations;
`replay(path, base, sites)` returns exact link-only bytes;
`audit(revision, decisions_revision, base=BASE, ledger=False)` verifies the
bounded runtime and, only with `ledger=True`, independent acceptance and the
exact history-preserving tracking mutation.

`w50-author-decisions.json` uses `batch: "W50"`, the initial `base`, the fixed
`source` and `cards` with exactly the 70 lesson paths. Every entry needs a
nonempty `disposition` and the intake's ordered `sourceHunks`, each with a
nonempty `reason`; ranges are zero-based and half-open. New lessons add
`presenceDisposition` and `titleSelfCheck`; 宴会 and 往復 add
`presenceDisposition`. Prose and presence-edit owners add `ruHunks`: the exact
ordered line opcodes from Russian base to candidate (`op`, `baseRange`,
`candidateRange`), each with a `reason`. `adaptations` explain choices but do
not override structural expectations.

After the author is idle, corroborate full reads from canonical `events.jsonl`
`tool.execution_complete` returns. Requested ranges, paths, hashes and
checklists alone do not prove complete returned text. Record actual coverage
and limits without publishing local paths.

Before integrating author or reviewer commits, scan their introduced blobs for
unredacted absolute or identifying paths; a later cleanup does not remove a
leak from history. The approved `[local temporary path]` placeholder is
permitted. Before publication, every introduced blob in the main-to-head range
must have **zero introduced flags**.

## Tests, adoption and accounting

The mutation tests exercise text and link wrappers, stale, overlapping and
protected sites, the byte-exact `およそ` rebind, the 勇 restoration and
absent-target omissions, Russian-only links, guards and titles, false and new
presence wording, exact `ruHunks` and dispositions, new-word guard filtering,
dropped selected readings, kanji title repeats, the narrow おばあさん
qualification, unapproved guards, other-lane ledger preservation, the exact
artifact inventory and independent acceptance bindings.

```powershell
python -X utf8 -B -m unittest discover -s tools -p test_w50_closure.py
python -X utf8 -B docs\translation-batches\w50-intake.py --output docs\translation-batches\w50-intake.json
python -X utf8 -B docs\translation-batches\w50-intake.py --base <actual-W48-containing-base>
python -X utf8 -B tools\validate.py
python -X utf8 -B docs\translation-batches\w50-closure-check.py --revision <candidate> --decisions-revision <decisions> --base <actual-W48-containing-base>
```

All W50 runtime intersections with W46, W48, W49, W51 and the 20-card
formal-noun reservation are empty. Shared generated accounting is reconciled,
not claimed disjoint.

Projected accounting (adopted / reviewed-current / source-changed / pending /
runtime-blocked): initial main 7615 / 7097 / 518 / 3434 / 2; after W48
7683 / 7197 / 486 / 3366 / 2; after W48+W50 7761 / 7297 / 464 / 3288 / 2;
after all of W46–W51 7769 / 7305 / 464 / 3280 / 2. W50 adds 78 pending and
22 source-changed objects. These are projections, not completion claims.

Pin the independent report commit only after acceptance. The receipt
`w50-reviewed-source.json` cites itself and the independent acceptance,
report, coverage and evidence. It binds the real published baseline, decisions
revision, accepted runtime hashes, reviewer identity, facet verdicts, finding
dispositions and qualifications. Each runtime record needs nonempty W50
adaptation notes. Keep the original independent artifact blobs. Update the 22
existing tracking records, append 78 new records, and preserve unrelated
records, order, prior adaptations and evidence.

Closure with `--ledger` is allowed only against an actual main first-parent
baseline with pinned independent acceptance. Regenerate deterministically,
measure budget after the final manifest, and reconcile again if another lane
publishes first. Structural proof is not a semantic, native-speaker,
learning-effectiveness, device, release or ordinary-RU-activation verdict.
