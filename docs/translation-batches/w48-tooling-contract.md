# W48 card lane: 34 N1 lessons and exact inbound closure

Program: [RU #7](https://github.com/stop-cran/learning-japanese-ru/issues/7).
Tracker: [W48 #238](https://github.com/stop-cran/learning-japanese-ru/issues/238).
The parent's execution handoff freezes **100 runtime paths / 100 prospective
reviewed-current gains**, including **34 new prose-bearing lessons**, under
[the cohort ruling](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7651748470).
The parent files the issue and controls publication. This contract grants no
W50+, device, paid-media, checkpoint, ordinary-RU-activation or release authority.

## Immutable inputs and approach

The [intake](w48-intake.json) and [generator](w48-intake.py) bind:

- Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Initial Russian main: `e799afccfcaac20945853488c94c740fd96cde6c`.
- Initial W46 projection: its 100 runtime blobs at
  `46314aa0789a91b424acd81cda83c8c993fc201d`.
- Accepted English source for all 32 word owners:
  `6af98cb717755690a9ca793e5454a96ebd7a8f9f`.
- Frozen intake raw SHA-256:
  `8041ea68e89248c62356fafc3599a59780bea48eaba1363c87f12e3c24ddc45e`.

The projection is not acceptance or publication of W46. Reconcile its final
accepted runtime and titles before W48 authoring; adopt W48 only on actual
main after W46 merges. Do not repin the English source.

The parent released W48 authoring after W46's qualified acceptance of
`4bb4c7060a4ff7a7fa0cbbbb20921ceb67744f87`, integrated in W46 controller
`5e1f05c6607b8aaae60e859e7fbf599d752c787e` and then reconciled in
`2cb894afd994ed69a87e61570cc6c0ea51ae1ace`.
The real W48 authoring baseline is
`e125877158f52b4cbbfc613331df570b75536de4`.
The [launch preflight](w48-controller-author-launch-001.json) remeasures all
100 frozen W48 records and repeats all 34 title screens against 1,266 existing
titles. W46's titles are unchanged; its only runtime change from the initial
projection is the approved 秀→勝 exclusion. This release does not release W48
learner review or adoption.

The selected first successor reaches the 100-gain ceiling with 34 prose-bearing
objects. The second ranked successor requires 106 paths immediately; its capped
100-path alternative has 46 prose-bearing objects. A mechanical alternative
also has 100 paths/gains and 34 prose-bearing objects, but lacks the selected
cohort's old unrecorded link restoration. Restoration-first uses 100 paths for
66 gains, with 24 prose-bearing objects, restoring 40 optional-ledger values and
19 exclusion values. These are structural measurements, not accepted Russian.

The checker reuses published W36/W38/W40/W44 helpers. W48-specific constants,
wrapper coordinates, raw-domain qualification and acceptance bindings stay in
W48 files; historical checkers are not modified.

## Exact authoring surface

| Class | Count | Permitted change |
|---|---:|---|
| New N1 kanji lessons | 34 | Complete Russian translation, with documented presence-neutral adaptations. |
| Raw stroke assets | 34 | Exact copies of the fixed-source Git blobs. |
| Existing word owners | 32 | Exactly 34 frozen navigation wrappers; all other accepted bytes unchanged. |

New `kanji/<ID>.md`, with matching `strokes/<ID>.json`:

興 舌 芽 茉 莉 華 葬 蒔 蓄 融 衆 衝 裕 裸 訴 誇 譲 豪 賃 躍 載 輝 迫 逸 遂 郷 酢 醜 釈 鉢 鎖 隣 霜 霧

Existing `words/<ID>.md`:

余裕 公衆 家賃 故郷 活躍 興味 舌 芽 茉莉花 葬式 蒔く 蓄える 衝突 裸 解釈 訴える 誇り 譲る 豪華 載る 輝く 迫る 逸れる 遂に 酢 醜い 金融 鉢 鎖 隣 霜 霧

Read each whole new source lesson. For every existing word, read the whole
accepted English source, target English source and exact Russian base.
Source metadata and unwrapped bodies are unchanged. Retain the documented
provenance of unchanged verified Japanese facts; read the cited evidence for
new or unresolved claims. Do not silently repair Japanese facts or import
later English changes.

The author owns only these 100 runtime paths plus
`w48-author-decisions.json`, `w48-reconciliation.md`, and, if needed,
`w48-author-reading-provenance-001.json` in this directory. Tooling, tracking,
progress, manifest, reviewer artifacts and publication receipts belong to the
controller. Keep English-source concerns and private read packs outside Git.

`word_replay(path, base, sites)` in the [checker](w48-closure-check.py) defines
the only permitted word bytes. Each site binds the original line, one-based
Unicode column, character and complete line text. Multiple sites are replayed
in reverse order; existing links, images and code are protected.

- `茉莉花:26:17` adds 茉 within the already bold plant-name unit; retain the
  explanation that 茉莉 is a unit, not two everyday nouns.
- `茉莉花:27:42` restores 莉: accepted EN and target EN already have the link,
  but the Russian base has no wrapper. It has no historical omission-ledger
  entry to remove. Do not call zero ledger restorations zero old restorations.
- `豪華:29:1` and `豪華:29:45` wrap 豪 and 華 on the same original line.
- `鉢:28:90` wraps 鉢 within the existing transcription 鉢多羅, following the
  source delta without inventing an etymological explanation.

The other 30 sites are in the intake. Of all 34 wrappers, 33 follow new source
link growth and one restores the old 莉 omission. No existing word title,
prose, metadata, line ending or other link may change.

### Example-pair parse qualification

The inherited W10 example/reading pattern parses exactly one pair in the 34
fixed-source lessons. That pair is a false parse: on source line 49 of
`kanji/躍.md`, the English explanation before `(with おどる outside the Joyo
table)` is read as a Japanese sentence with a kana reading. The checker
excuses only that exact source pair for that path. In place of the missing
English-only pair, one Russian line must keep every Japanese run of that
source line at least as many times. Those runs are 跳 ×2, 跳躍, ちょうやく,
躍, おどる ×3 and おどりあがる ×2. A changed source pair or a different path
fails as a stale qualification. This is a parser correction only; it does not
approve the translation.

### Raw-hash domains

`words/隣.md` is LF in the initial Git tree. Its raw and LF SHA-256 is
`0e9f48395e51457ae42473133780260cd5b666f633b273e0b1e6f90a1357bd73`.
The historical ledger `ruRawSha256` is
`529b9582160131fa372850f9cddea1fd1acb9a18ab5510fa0262bd2f30074233`,
exactly the hash of replaying those LF bytes as CRLF. This is a verified
newline-domain relation, not evidence of an unobserved historical working file.
`base_binding_errors` accepts only this exact qualification when there is no
explicit `ruGitRawSha256`; an explicit Git-raw field must match. Preserve
historical receipts and evidence while binding new work to actual Git bytes.

Copy all 34 strokes raw. Only `strokes/莉.json` has CRLF:
raw SHA-256 `122b6b1d9c545b5cce30fc4b7459fe12419264c4eee64ad9e79e56c3f019480a`;
LF SHA-256 `b6abb5202f97b48a919245426864b27a169709edd95c3c0cc85abb6de7ed529e`.
Do not normalize it. Source prose 茉, 莉, 裕 and 霜 and the English word
茉莉花 also have CRLF. New Russian prose uses LF; retain both source domains.
The existing Russian word bytes remain exact except for their wrappers.

## Omissions, guards and preservation

Keep full dictionary reading lists, selected readings, required distractors
and nonlocalized metadata. Omit only exact absent-target source values,
preserving the order of all retained values:

| Omission | Values / owners | Treatment |
|---|---|---|
| Optional links | 53 / 24 | Flatten 54 occurrences to 48 absent targets; retain the teaching points. |
| Quiz exclusions | 46 / 24 | W8 absent-target rule; retain qualified comparisons without claiming active guards. |
| Selected readings | 0 / 0 | Every required supporting word is present; preserve both selected fields. |

No ledger-recorded earlier optional link, exclusion or selected reading is
restored. The one old unrecorded 莉 link is a separate restoration. All required
distractors resolve after W46+W48. Keep the source 茉→莉 guard; app symmetry does
not require an additional reverse entry. Do not import absent supporting cards.

Preserve the three Russian-surplus link occurrences:
`酢→酸っぱい`, `隣→横`, `隣→近く`.
Preserve all 21 Russian-only word-guard values:

- 余裕→暇; 公衆→観客; 故郷→田舎/生まれ; 活躍→役割/役; 舌→言葉.
- 衝突→喧嘩; 訴える→文句/不平; 譲る→負ける; 迫る→収める.
- 遂に→とうとう/末; 金融→経済/金銭/お金/金; 鉢→植木; 隣→横; 霧→もやもや.

Every out-of-scope link, guard and accepted title remains untouched. Compare
the complete delta with the actual publication base, not just the new cards.

`GUARD_AMENDMENTS` started empty. Any new Russian-only guard requires learner
review evidence, the parent's explicit approval of the exact owner/value list,
an evidence-bound single-value registry entry and rejecting mutation tests.
Bind append position, existing target, absence of a distractor conflict,
independent evidence path and raw hash. No reverse or transitive expansion is
authorized. A screen pointer or author suggestion is not approval.

Approved after learner review 001 (registry now holds exactly these three
values; all other author hypotheses were declined):

| Owner | Value | Index | Finding | Resulting `quiz_exclusions` |
|---|---|---|---|---|
| `kanji/譲.md` | 渡 | 14 | F1 high | [与, 移, 伝, 輸, 贈, 授, 施, 返, 売, 販, 延, 委, 退, 責, 渡] |
| `kanji/豪.md` | 英 | 9 | F2 medium-high | — |
| `kanji/豪.md` | 優 | 10 | F3 medium | [偉, 傑, 秀, 強, 力, 勇, 華, 富, 盛, 英, 優] |

Evidence: `w48-learner-result-001.json`, raw SHA-256
`fc11af76352c7fdabcbbdad0b42e0ba994f789c6c74de44d92090e529da39b26`.
The basis is the shared Russian answer «передавать» (譲 against 渡
«пересекать; передавать») and the overlap of «незаурядный» with
«выдающийся»/«превосходный» (豪 against 英/優), consistent with the existing
豪→秀. App exclusions are symmetric, so 渡, 英 and 優 stay untouched. These are
conservative answer protections; they assert no Japanese equivalence and no
observed quiz incidence. The source-omitted 屈/謙 and 剛/奇/甚 remain ordered
W8 omissions.

## Presence-neutral prose and title self-check

No existing Russian presence sentence becomes false. Preserve `家賃:24`,
`裸:40` and `載る:33`; they describe mixed reading, the form 裸の and the
already present 乗せる article respectively, not missing W48 cards.

Adapt these source guard-availability assertions at fixed EN d63eadf without
deleting their Japanese distinctions:

興:52; 舌:47; 華:48; 葬:43; 衝:44; 裕:47; 裸:43; 訴:43; 誇:42;
譲:44; 豪:44; 賃:48–49; 躍:44; 輝:44; 迫:44; 逸:49; 郷:46; 酢:44;
醜:45; 釈:49; 鉢:50; 鎖:46; 霜:61–66,71–74,75–80; 霧:45.

In 霜 retain the qualified hair/time/medicine/loss comparisons without claiming
active guards to absent 凜/宙/剤/討. `鉢:36` says 托鉢 has no word article;
it is absent in both fixed EN and projected RU, so the faithful statement is
allowed under
[ruling 7461897763](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7461897763).
Do not invent Russian-only deferral prose. These pointers are not a substitute
for reading each whole source lesson.

Before learner review, self-check every new title against all 1,266 projected
existing Russian kanji titles, refreshing W46's final accepted titles, and
against the other 33 W48 titles. Record the actual pool revision and concrete
choices. Exact-string uniqueness is not semantic disjointness.

The intake's full-token hits and focused sense pointers are separate,
nonbinding aids. Especially inspect 蓄–保/預/拾; 譲–渡/貸;
豪–優/凌/勝/勢/英/超; 輝–明/灯; 遂–済/績; and the W46-sensitive
衝–臨, 迫–狭, 隣–亜. Within W48 inspect 茉–莉, 華–豪, 華–輝 and 興–遂.
Preserve supported Japanese senses; choose natural, precise Russian labels.
Do not turn this bounded screen into a corpus-wide new shared-token audit.

## Bounded implementation plan and gates

1. Prepare the intake generator, checker, mutation tests and contract on the
   initial main plus W46 projection. Send the parent an LF issue body with its
   byte count and raw SHA-256; the parent files it.
2. Start one author only after the parent signals W46 learner acceptance.
   Reconcile the accepted W46 runtime and title pool on a real containing base.
3. Start one learner reviewer only after W46's technical reviewer is done.
   The same author handles corrections; the same reviewer rechecks only
   changed or previously unverified material. Preserve original findings,
   qualifications and exact-byte acceptance of unaffected material.
4. After actual W46 merge and W48 learner acceptance, adopt on actual main,
   preserve other lanes' accounting, regenerate progress and manifest, and run
   closure, validator, repository tests and final-manifest archive budget.
5. Obtain one technical review and final-delta clearance. Request serialized
   parent publication; supply an LF #7 closeout after merge with
   receipt-equivalent facts. No assessment blocks, W50 intake or archiving.

Tooling interfaces remain the established ones:
`build(rev=BASE)` returns the immutable cohort expectations;
`word_replay(path, base, sites)` returns exact permitted word bytes;
`audit(revision, decisions_revision, base=BASE, ledger=False)` verifies the
bounded runtime and, only with `ledger=True`, independent acceptance and the
exact history-preserving tracking mutation.

The adoption checker pins independent acceptance commit
`c6f261f9200cd0455d4eeb00bd7eeda38bed566a`. Its `ARTIFACTS` set enumerates
the exact W48 evidence and tooling paths; a `w48-` filename prefix alone is
not permission to add an unreviewed artifact. This carries forward W46's
observed scope-hardening correction: the W48 regression first rejected the
old prefix-based behavior in all eight negative cases. Accepted runtime and
author decisions are unchanged by this tooling correction.

W49 subsequently moved published main to
`e7f354f4b0458f535427ba46d25d01d0c92ed4f7`. The earlier adoption verification
001 remains a historical measurement on `23fda3a4`; verification 002 records
the regenerated shared accounting and manifest on the W49-containing base.
The 100 frozen records and accepted runtime/decisions `381aa829` remain
unchanged; this reconciliation does not reopen their learner review.

`w48-author-decisions.json` uses `batch: "W48"`, initial `base`
`e799afccfcaac20945853488c94c740fd96cde6c`, fixed `source`, and `cards`
containing exactly the 66 lesson paths. Every entry needs a nonempty
`disposition` and the intake's ordered `sourceHunks`, each with a nonempty
`reason`. Ranges are zero-based and half-open. Each new lesson additionally
needs `presenceDisposition` and `titleSelfCheck`; `adaptations` explain choices
but do not override structural expectations.

After the author is idle, corroborate full reads from actual canonical
`events.jsonl` `tool.execution_complete` returns. Requested ranges, paths,
hashes and the author's checklist alone do not prove complete returned text.
Record actual readable coverage and limits without publishing local paths.
The learner reviewer reads all 34 new lessons and all 34 wrapper placements
on the 32 owners in complete context, not unaffected previously verified prose
as a new audit. Strokes receive raw-identity checks.

Before integrating author/reviewer commits, scan their introduced blobs for
unredacted absolute or identifying paths. Reject or redact before integration;
a later cleanup commit does not remove a leak from history. The approved
`[local temporary path]` placeholder is permitted. Scan every introduced blob
in every commit in the actual main-to-head range before publication: **zero
introduced flags**. Preserve baseline-only scan findings and qualifications
separately; never call an inherited exit-1 whole-tree scan clean.

## Tests, adoption and accounting

The mutation tests exercise exact same-line and cross-line wrappers, the old
unrecorded 莉 restoration, protected markup, stale positions, raw CRLF strokes,
the narrow 隣 receipt qualification, the exact 躍 example-parse
qualification, ordered omissions, preserved selected
readings, unapproved guards, the exact approved 譲/豪 guards and their
unchanged evidence, required distractors, author dispositions,
independent acceptance bindings and other-lane ledger preservation.

```powershell
python -X utf8 -B -m unittest discover -s tools -p test_w48_closure.py
python -X utf8 -B docs\translation-batches\w48-intake.py --output docs\translation-batches\w48-intake.json
python -X utf8 -B docs\translation-batches\w48-intake.py --base <actual-W46-containing-base>
python -X utf8 -B tools\validate.py
python -X utf8 -B docs\translation-batches\w48-closure-check.py --revision <candidate> --decisions-revision <decisions> --base <actual-W46-containing-base>
```

All W48 runtime intersections with W46, W47, W49 and the 20-card formal-noun
reservation are empty. W47 and W49 share four article owners with each other,
not with W48. Shared generated accounting is reconciled, not claimed disjoint.

Initial projected omission totals (values/owners):
optional 1036/616 → 1089/640; exclusions 202/108 → 248/132;
selected readings 14/12 → 14/12.
After W46+W48: 7679 adopted / 7193 reviewed-current / 486 source-changed /
3370 pending / 2 runtime-blocked.
Including W47+W49: 7687 / 7201 / 486 / 3362 / 2.
These are projections, not completion claims. Use actual main at adoption.

Pin the independent report commit only after acceptance. The receipt
`w48-reviewed-source.json` cites itself and the independent acceptance,
report, coverage and evidence; it binds the real published baseline, decisions
revision, accepted runtime hashes, reviewer identity, facet verdicts,
finding dispositions and qualifications. Each runtime record needs nonempty
W48 adaptation notes. Keep original independent artifact blobs. Update the
32 existing tracking records, append 68 new records, and preserve unrelated
records, order, prior adaptations and evidence.

Closure with `--ledger` is allowed only against an actual main first-parent
baseline with pinned independent acceptance. Regenerate deterministically,
measure budget after the final manifest, and reconcile again if another lane
publishes first. Structural proof is not a semantic, native-speaker, learning
effectiveness, device, release or ordinary-RU-activation verdict.
