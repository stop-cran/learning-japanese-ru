# W46 card lane: 34 N1 lessons and exact inbound closure

Program: [RU #7](https://github.com/stop-cran/learning-japanese-ru/issues/7).
The parent's bounded execution handoff adopts the intake's author decisions
under [the cohort ruling](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7651748470):
**100 runtime paths / 100 prospective reviewed-current gains**, with only
**34 new prose-bearing lessons**. The parent files the wave issue and controls
publication. This contract grants no later-wave, device, paid-media, checkpoint,
ordinary-RU-activation or release authority.

## Immutable inputs and approach

The [intake](w46-intake.json) and its [generator](w46-intake.py) bind:

- Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Initial Russian main: `8ded5ad6697db2f3cc88976502a644bb5448be63`, containing W43.
- Structural W44 projection: exactly its 100 runtime blobs at
  `78506c260da6785124d3c0fbcb15f89f5d3df34c`.
- Accepted English source for all 32 word owners:
  `6af98cb717755690a9ca793e5454a96ebd7a8f9f`.
- Frozen intake raw SHA-256:
  `6870f7fa31da1234f5f65db1a9f7e67919b8db4ffe14a0c25baa503d8b773634`.

The W44 projection is not learner acceptance or published main. Before authoring,
use the parent's accepted W44 head and final titles on a real W44-containing
base; before adoption, use actual merged main.

The accepted first successor reaches the 100-gain ceiling. The second ranked
cohort needs the three-path 縄 closure and reaches 103 paths; removing its 霜
unit gives a tied 100-gain alternative with no extra restoration. The measured
restoration-first alternative uses 100 paths for 62 gains, restoring 40 optional
link values and 20 exclusion values. The accepted cohort restores none of the
three historical omission kinds; the choice preserves gains and predecessor
order rather than counting already-current inbound work as new gains.

The checker reuses established W36/W38/W40 projections and ledger behavior.
Wave-specific constants, wrapper coordinates and proof bindings stay in W46
files. Do not edit historical wave checkers.

## Exact authoring surface

| Class | Count | Permitted change |
|---|---:|---|
| New N1 kanji lessons | 34 | Complete Russian translation, with documented presence-neutral adaptations. |
| Raw stroke assets | 34 | Exact copies of the fixed-source Git blobs. |
| Existing word owners | 32 | One frozen link wrapper each; every other accepted byte unchanged. |

New `kanji/<ID>.md`, with matching `strokes/<ID>.json`:

乏 亜 沖 炎 狭 症 癖 盾 睡 碁 磁 礎 秀 稼 穀 穏 穫 紀 紫 紺 絹 継 綱 縄 縛 縦 織 翻 翼 耗 胡 腐 臨 臭

Existing `words/<ID>.md`:

世紀 優秀 収穫 基礎 沖 消耗 炎 狭い 症状 癖 睡眠 矛盾 碁 磁石 稼ぐ 穀物 穏やか 紫 紺 組織 絹 継続 綱 縄 縛る 縦 翻訳 翼 胡椒 腐る 臨時 臭い

Read each whole new source lesson and, for every word owner, the whole accepted
English source, target English source and exact Russian base. The word-source
metadata and unwrapped bodies are unchanged; only the registered kanji wrappers
are new. Read cited evidence for any new or unresolved factual claim; unchanged
verified Japanese facts retain their documented provenance. Do not adopt later
English changes or silently repair Japanese facts.

The author owns only these 100 runtime paths plus
`w46-author-decisions.json`, `w46-reconciliation.md`, and, if needed,
`w46-author-reading-provenance-001.json` in this directory. Tooling, tracking,
progress, manifest, reviewer artifacts and publication receipts belong to the
controller. Keep English-source concerns and private read packs outside Git.

`word_replay(path, base, sites)` in the [checker](w46-closure-check.py) defines
the only permitted word edits. Each site binds the original line, one-based
Unicode column, character and complete line. Existing Markdown links, images
and code spans are protected. For example, 紀 in 世紀 is at line 25, column 56;
礎 in 基礎 at line 23, column 29; 縄 in 縄 at line 30, column 13; and 胡 in 胡椒
at line 25, column 26. The intake contains all 32 exact contexts.

There is **no word prose or title change** and no existing Russian absence
sentence requiring removal. The inspected `kanji/蚊.md:34` medical-article
disclaimer remains valid and out of scope.

### Raw-hash domains

`words/縄.md` is LF in the initial Git tree:
raw SHA-256 `e498d97e9b8b2dba55b8310cd3034582827a1c5df50c12d3815a883c6c42c01b`,
also its ledger `ruSha256`. Historical `ruRawSha256` is
`f77c404b9f2144c92bdc3ffb051d274c41cdf590de8b717ad1da7c821df9b761`, exactly the
hash of replaying every LF in those bytes as CRLF. This proves a newline-domain
relation, not the provenance of an unobserved historical working file.
`base_binding_errors` accepts only this exact registered qualification when
there is no `ruGitRawSha256`; an explicit Git-raw field must match.
Bind the wrapper to the actual LF Git bytes. Do not rewrite old receipts.
Adoption follows the existing ledger convention: update current bindings,
retain prior adaptation/evidence entries, and append W46 evidence explaining
the raw-domain qualification.

Copy **all 34 strokes raw**. `strokes/乏.json` has CRLF:
raw SHA-256 `d73dc9f37e61cc91e6a8319b9d26dc84583ef2294084912cddc0594076e7bdab`,
LF SHA-256 `f0bf467e0597d575f5f08b936e37e840d4b342beb1e450403e8f91fee712829e`.
Do not normalize it. Source prose 乏, 紫, 絹 and 耗 also has CRLF; translate
that prose into LF Russian while retaining both source hash domains.

## Omissions and preservation

Keep complete source reading lists, Japanese facts, required distractors and
nonlocalized metadata. Omit only the frozen absent-target source values,
preserving the remaining values' order:

| Omission | Values / owners | Treatment |
|---|---|---|
| Optional links | 51 / 26 | Flatten 59 link occurrences; retain their teaching distinctions. |
| Quiz exclusions | 42 / 23 | Omit absent targets under the W8 rule, retaining comparisons in prose. |
| Selected readings | 3 / 2 | Keep full dictionary readings and supporting examples. |

Selected-reading omissions are `乏: quizOnyomi ボウ, quizKunyomi とぼ.しい`
and `亜: quizOnyomi ア`, because 貧乏, 乏しい and 亜熱帯 remain absent.
Both `quizOnyomi` and `quizKunyomi` stay explicitly `[]` on both cards.
In 炎, エン is already outside the source selected list; absent 肺炎 creates
no additional selected-reading omission. Do not import supporting words to
avoid the frozen omission.

No earlier optional-link, exclusion or selected-reading omission is restored.
All exact owner-relative omission values, link occurrence counts, raw source
identities and source-hunk ranges are in the intake.

Preserve the three Russian-only link occurrences:
`狭い→小さい`, `狭い→広い`, `胡椒→塩`.
Preserve these 23 Russian-only word-guard values:

- 優秀 → 上手, 上手い, 立派, いい, 良い, 結構, できる, 強い.
- 狭い → 小さい, 小さな; 睡眠 → 眠る, 夢; 稼ぐ → 働く; 穀物 → 米.
- 穏やか → 静か, 安心, 柔らかい, ソフト; 組織 → 会社, 組.
- 綱 → 縄; 縦 → 上下, 長短.

Every out-of-scope link, word guard and accepted title remains untouched,
including W42 and W44 preservation sets. Check the whole delta against the
actual publication base, not only new lesson files.

## Presence prose and title decisions

Adapt these fixed-source availability passages without deleting their
Japanese teaching point:

| Source | Lines | Required adaptation |
|---|---|---|
| 乏 | 39–41 | Do not promise selected ボウ/とぼ.しい practice or a linked adjective article. Retain the qualified ともしい alternative. |
| 亜 | 31 | Do not claim 亜熱帯 establishes an active selected reading in RU. |
| 炎 | 41, 46 | Retain 肺炎 and the non-selection of エン without claiming its article is linked. |
| 癖 | 43 | Retain けっぺき without promising an absent 潔 backlink. |

Also neutralize source guard-availability wording at:
亜:43,45–49; 炎:58; 狭:58; 癖:54; 盾:48; 礎:46; 秀:47; 稼:53;
穏:49; 継:48; 綱:53; 縛:47; 縦:53; 織:58; 翻:44–49;
耗:67–70,77–82,99–103; 胡:47,49–54; 腐:49; 臨:45,47–51; 臭:52.
These are pointers for complete reading, not a substitute for reviewing
all claims of availability. English-source concerns remain private.

Before learner review, the author checks **every new title** against all
existing RU kanji titles, including W44's final accepted titles, and against
the other 33 new titles. The intake screened 1,232 projected existing titles;
record the actual final pool revision and concrete choices, not merely a
claim that strings differ. In particular, examine:
乏–欠/貧/少; 睡–夢; 沖–挙/揚/登; 礎–由/始/序; 秀–勝; 穏–軟.
The 34 intake screens are pointers, not findings or approved guards.

Choose precise, distinguishing Russian labels without changing Japanese
senses. Residual exact owner/value guard proposals go to the parent **after
learner review**, not before. `GUARD_AMENDMENTS` starts empty. Any approved
addition must bind its exact append position, existing target, independent
evidence path and raw hash, with rejecting mutation controls. No transitive
guard closure is authorized. Android treats exclusions symmetrically; the
direction stored in a card is still an exact approved owner/value.

### Exact post-review amendment

After independent finding F1 at `0bc0c6a4d81f776d0f20b95f570275ca3d0489a3`,
the parent approved only `kanji/秀.md: quiz_exclusions` → `勝`, appended at
zero-based index 8 after `優, 傑, 英, 凌, 超, 越, 才, 最`. The original eight
values remain ordered; `kanji/勝.md` remains untouched. Neither member is
a fixed distractor of the other.

The registry binds [the original independent result](w46-learner-result-001.json)
with raw SHA-256
`c148c1828c6f218c4f3d41683f531c6c2699ab47b903c8d89e228d2e71e74ee6`.
The direct taught `秀でる` / `勝る` surpass-superior overlap supports conservative
Russian answer protection; the adjective/verb distinction limits confidence.
This is not Japanese equivalence or an observed runtime collision. Ordinary
quiz incidence remains unverified. No other proposed guards were approved.
The same author applies the metadata and disposition change, and the same
learner reviewer rechecks only changed or still-unverified material before
issuing acceptance.

## Bounded implementation plan and lane gates

1. Prepare the immutable intake, checker, mutation tests and this contract;
   send the parent an LF issue body with its bytes and raw SHA-256. Do not
   create the issue in this controller.
2. **Only after the parent signals W44 learner acceptance**, reconcile the
   accepted W44 runtime/title pool and start one author. The parent checks
   W47's emerging scope against these 100 paths before authoring.
3. **Only after W44's technical reviewer is done**, start one W46 learner
   reviewer. Use the same author for corrections and the same reviewer for
   changed or unverified bytes. Preserve accepted unchanged work by exact
   bindings; do not expand review merely because evidence records changed.
4. After W44 merges and W46 learner acceptance is bound, adopt on actual
   main, reconcile unrelated lanes, regenerate records, run technical
   closure, obtain one technical review and final-delta clearance, then
   request serialized parent publication.

The checker's `ARTIFACTS` inventory bounds non-runtime W46 paths explicitly.
Technical finding W46-T1 showed that the former prefix exception admitted
unregistered JSON and Python files; the reviewed tree contained neither.
The inventory preserves the existing artifacts and the author's optional
reading-provenance path. For this correction it reserves only
`w46-technical-resolution-001.json`, `w46-technical-recheck-002.md` and
`w46-technical-recheck-002-evidence.json` as additional artifacts.
Other W46-prefixed names, backup suffixes and review numbers are not admitted.
An allowed path is not acceptance, publication or release authority.

`w46-author-decisions.json` has `batch: "W46"`, initial `base`
`8ded5ad6697db2f3cc88976502a644bb5448be63`, fixed `source`, and `cards`
covering exactly the 66 lesson paths. Every entry has a nonempty
`disposition` and the intake's ordered `sourceHunks`, each with its nonempty
`reason`. Ranges are zero-based and half-open. Each new lesson also has
`presenceDisposition` and `titleSelfCheck`; `adaptations` may explain choices,
not override expected source or runtime bytes.

After the author is idle, the controller corroborates full reads from actual
canonical `events.jsonl` `tool.execution_complete` returns. Requested ranges,
filenames, hashes and the author's own checklist do not prove complete returns.
Record actual readable coverage and limits, without publishing local paths.

Before integrating each author/reviewer commit, scan every added blob for
unredacted absolute or identifying local paths. Reject or obtain a redacted
copy **before** it becomes a publishable ancestor. A later cleanup does not
remove a leak from history. Before publication, scan every introduced blob
in every commit in the actual main-to-head range; require zero introduced
flags and report inherited baseline flags separately. The approved
`[local temporary path]` redaction is not a flag.

The learner reviewer covers all 34 new lessons and all 32 wrapper placements
in full owner context; unaffected verified word prose is not a fresh audit.
Raw-identical strokes are mechanical checks. Acceptance binds the actual
accepted revision, decisions revision, reviewer identity, all 66 lesson
paths, all 34 asset hashes, facet verdicts, finding dispositions and limits.

## Verification and adoption

Preparation:

```powershell
python -X utf8 -B -m unittest discover -s tools -p test_w46_closure.py
python -X utf8 -B docs\translation-batches\w46-intake.py --output docs\translation-batches\w46-intake.json
```

After the authored runtime and decisions are committed:

```powershell
python -X utf8 -B tools\validate.py
python -X utf8 -B docs\translation-batches\w46-closure-check.py --revision <full-candidate> --decisions-revision <full-decisions> --base <full-W44-containing-base>
```

Adoption uses `w46-reviewed-source.json` and the independently pinned learner
acceptance/report/coverage/evidence. The checker cannot grant adoption while
`REVIEW_REPORT_COMMIT` is unset. Keep original independent artifact blobs.
The receipt cites itself and all independent artifacts, binds the actual
published baseline, accepted runtime and decisions hashes, and carries
nonempty W46 adaptation notes for all 100 objects. Update 32 tracking records
and append 68, preserving unrelated records and prior evidence/adaptations.
Checkpoint/device/media/release/ordinary-activation authority remains unset
or false.

Run closure with `--ledger`, validator, repository tests, deterministic
progress/manifest generation and archive budget **after the final manifest**.
Remeasure again if another lane publishes first. Intersections with W44's
100 paths, W43's four and W45's seven are empty; shared generated records are
not disjoint and must be reconciled on the actual landing tree.

The initial post-W43 + projected W44 base is
7539 adopted / 6989 reviewed-current / 550 source-changed / 3510 pending /
2 blocked. W46 adds 68 pending objects and reconciles 32 changed words:
**7607 / 7089 / 518 / 3442 / 2** after W43+W44+W46.
Including W45's measured four-object gain gives
**7611 / 7093 / 518 / 3438 / 2**.
Optional/exclusion/reading omissions change from 976/588, 160/85, 11/10
to **1027/614, 202/108, 14/12** (values/owners); W45 adds 9/2 optional
values/owners. These are conditional projections, not completion claims.

After technical clearance, provide the parent exact-head publication inputs
and, after confirmed merge, an LF #7 closeout with receipt-equivalent facts.
No assessment blocks, next-wave intake or archiving are part of W46.
Structural passes are not semantic, native-speaker, learner-effectiveness,
device, activation or release verdicts.
