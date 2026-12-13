# W52 card lane: 42 new lessons, 33 owners and exact inbound closure

Program: [RU #7](https://github.com/stop-cran/learning-japanese-ru/issues/7).
Tracker: [W52 #247](https://github.com/stop-cran/learning-japanese-ru/issues/247).
The parent's execution handoff freezes **100 runtime paths / 100 prospective
reviewed-current gains**, of which **60 objects carry substantive new or
changed learner prose**: 42 new lessons, 17 prose owners and 1 presence edit.
This stays within [the cohort ruling](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7651748470).
The parent files the issue and controls publication. This contract grants no
further intake, device, paid-media, checkpoint, ordinary-RU-activation or
release authority.

## Immutable inputs and approach

The [intake](w52-intake.json) and [generator](w52-intake.py) bind:

- Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Initial Russian main: `89d2d3992c8d819f88fc499d391eee00b786cff3`
  (the W51 merge). Its card trees equal those of the W48 merge `fe6e9ec9`,
  on which the cohort was measured; all 100 records are identical on both.
- Initial W50 projection: its 100 runtime blobs at the W50 author candidate
  `0009f4b56a4501d63e51def3d323e96c39d40acc`, bound to the W50 freeze with raw
  SHA-256 `f809180597bc63d779f2be34fc3ee66c58b65dacc9fa340674f2ccdb8cbe15b5`.
  The later W50 controller head `1f247bb3d` changes no W50 runtime byte.
- Accepted English source for the existing owners:
  `6af98cb717755690a9ca793e5454a96ebd7a8f9f`. The ledger records
  `words/人口.md` against `3196c3a273b9db8375bb79bede01ab8db5bce0d0`; its bytes
  equal the `6af98cb7` bytes, and the generator requires that equality.
- Frozen intake raw SHA-256:
  `0aa9f371996a92cc4ec76849a6d583554a1f44bf887791149914439456a80282`.

The projection is not acceptance or publication of W50. Reconcile W50's final
accepted runtime and titles before W52 authoring; adopt W52 only on actual
main after W50 merges. Do not repin the English source: 魔 and every other
W52 object stay bound to `d63eadfa` bytes, whatever later English drafts do.
`build(rev)` on any later base requires every W50 runtime addition and
unchanged W52 owner bytes.

Selection: the W50 intake's first ranked successor and a word-tail
alternative both reach 100 objects / 100 gains. The parent accepted the
lower-debt tie-break: this cohort creates 50 omission values on 22 owners and
restores no earlier ledger entry. These are structural measurements, not
accepted Russian.

`kanji/訳.md` and `strokes/訳.json` are deferred to the formal-noun wave: their
inbound closure (釈, 申し訳, 申し訳ない, 翻訳, 訳す, 通訳) edits the reserved
`words/訳.md`. The checker rejects every path of that closure.

The checker reuses published W36/W38/W40 helpers. W52-specific constants,
wrapper sites, raw-domain qualifications and acceptance bindings stay in W52
files; historical checkers are not modified.

## Exact authoring surface

| Class | Count | Permitted change |
|---|---:|---|
| New kanji lessons | 25 | Complete Russian translation, with documented presence-neutral adaptations. |
| New word lessons | 17 | Complete Russian translation, with documented presence-neutral adaptations. |
| Raw stroke assets | 25 | Exact copies of the fixed-source Git blobs. |
| Prose owners | 17 | Complete translation of the accepted-to-fixed source delta; unchanged accepted Russian stays byte-identical. |
| Presence-edit owner | 1 | One wrapper and removal of one false presence sentence. |
| Link-only owners | 15 | Six frozen wrappers on five owners; ten owners keep every byte. |

New `kanji/<ID>.md`, with matching `strokes/<ID>.json`:

吉 唱 圏 壱 奉 如 妄 姻 尼 尾 庶 搭 昭 朕 江 渉 渓 渦 溝 盲 累 藤 購 透 魔

New `words/<ID>.md`:

交渉 圏内 奉仕 妄想 婚姻 尾 庶民 搭乗 昭和 欠如 江戸 盲導犬 盲点 累積 累計 藤 購入

Existing owners: kanji 乗 交 仕 入 内 和 婚 導 想 戸 欠 民 点 犬 積 計 and the
word 一 (prose); 透明 (presence edit); しっぽ 悪魔 東京 渡る 透き通る
(wrappers); お弁当 お風呂 一応 主義 事故 人口 休憩 休暇 価値 価格 (rebind
without a Russian byte change).

Read each whole new source lesson. For every existing owner, read the whole
accepted English source, target English source and exact Russian base.
Retain the documented provenance of unchanged verified Japanese facts; read
the cited evidence for new or unresolved claims. Do not silently repair
Japanese facts or import later English changes.

The author owns only these 100 runtime paths plus `w52-author-decisions.json`,
`w52-reconciliation.md` and, if needed, `w52-author-reading-provenance-001.json`
in this directory. Tooling, tracking, progress, manifest, reviewer artifacts
and publication receipts belong to the controller. Keep English-source
concerns and private read packs outside Git.

### Prose owners

Each prose owner translates only its frozen source hunks. Russian text whose
source is unchanged keeps its accepted bytes; the checker binds the exact
Russian line delta in `ruHunks`.

- 乗, 交, 仕, 和, 婚, 導, 想, 欠, 民, 点, 犬, 積 and 計 each add the fixed-source
  example line linking 搭乗, 交渉, 奉仕, 昭和, 婚姻, 盲導犬, 妄想, 欠如, 庶民,
  盲点, 盲導犬, 累積 and 累計, plus the source's dictionary line (導 and 想
  replace theirs).
- `入` adds 購入. Its source also rewrites three reading-table rows; the
  Russian base already carries the accepted 入り口／入る（いる） correction.
  Keep that correction and the Russian-only links to 入る, 入学 and 入院.
  入口 keeps two links and 入る two.
- `内` links 圏内 twice: in the ナイ table row and as a list line.
- `戸` adds 江戸 linked and 網戸 unlinked, and extends the dictionary line.
- `一` adds the source's 壱 sentences after `一:22`; see the presence rule below.
- `透明:28` wraps 透; remove `透明:30`.

### Link-only wrappers

`replay(path, base, sites)` in the [checker](w52-closure-check.py) defines the
only permitted bytes of the link-only owners. Each site binds the original
line, one-based Unicode column, text, destination and complete line text.
Existing links, images and code are protected.

| Owner | Line:column | Wrapper |
|---|---|---|
| しっぽ | 28:68 | `[尾](../kanji/尾.md)` (the second 尾 on the line) |
| しっぽ | 36:1 | `[尾](尾.md)` |
| 悪魔 | 30:54 | `[魔](../kanji/魔.md)` |
| 東京 | 30:21 | `[江戸](江戸.md)` |
| 渡る | 33:53 | `[渉](../kanji/渉.md)` |
| 透き通る | 27:1 | `[透](../kanji/透.md)` |

The other ten rebind without a Russian byte change. Their source wrappers
still point to absent cards (弁, 呂, 応, 義, 故, 過疎, 憩, 暇 and 価 twice) and
are recorded as optional-link omissions.

### Raw-hash domains

The fixed-source lessons `kanji/入.md`, `kanji/内.md` and `words/人口.md` contain
CRLF. Bind their raw and LF hashes separately; Russian lessons use LF. The 25
strokes contain no CRLF; copy them byte for byte from the fixed-source blobs
and never normalize them.

`kanji/入.md` and `words/人口.md` are LF in the initial Git tree, raw SHA-256
`ae2b423bfd0f42f3b29d5316ebde0738dd4e5d67455a5ddbd06861162606b1b7` and
`d8ea2d8de81f75012050eeb34c9bc35cab5f65d6fd4df88c31be7e71bd307c9e`. Their
historical ledger `ruRawSha256` values
`159132c4024e948edd7bd337bdf8fd90203ace5b20da1ba64f966209c3d53d60` and
`3c9709a0df33ed21aef58c46613d393a6115c4183e32d6237794cff560a502a0` are exactly
the hashes of replaying those bytes as CRLF, and neither record has
`ruGitRawSha256`. This is a verified newline-domain relation, not evidence of an
unobserved historical working file. The checker accepts only these exact
qualifications; an explicit Git-raw field must match. Eight other owners
already record a matching `ruGitRawSha256`.

## Omissions, guards and preservation

Keep full dictionary reading lists, required distractors and nonlocalized
metadata. Omit only exact absent-target source values, preserving the order of
all retained values:

| Omission | New values / owners | Values |
|---|---|---|
| Optional links | 29 / 22 | 交 kaeru article; 吉 不吉; 唱 合唱; 尼 尼, 僧; 尾 端; 戸 網戸; 朕 朕, 我; 渓 渓谷; 渦 渦, 渦中; 溝 海溝, 溝; 透 徹; 魔 凶, 妖, 怪, 魅; お弁当 弁; お風呂 呂; 一応 応; 主義 義; 事故 故; 人口 過疎; 休憩 憩; 休暇 暇; 価値 価; 価格 価 |
| Quiz exclusions | 12 / 6 | 唱 吟, 謡, 喚, 喝; 尼 僧; 尾 端; 朕 我; 透 徹; 魔 妖, 魅, 怪, 凶 |
| Selected readings | 9 / 7 | 吉 キツ; 唱 ショウ; 尼 あま; 朕 チン; 渓 ケイ; 渦 カ, うず; 溝 コウ, みぞ |

吉, 唱, 尼, 朕, 渓, 渦 and 溝 end with empty selected-reading lists, which the
parent tolerates. Regeneration drops three stale
optional-link values whose targets Russian already links: お弁当→当,
お風呂→風, 渡る→渡. No ledger-recorded earlier link, exclusion or reading
targets a W52 card. Totals after W50+W52: optional links 1134/673,
exclusions 269/144, selected readings 27/21.

Preserve the eight occurrences of seven Russian-only links (入→入る, 入学, 入院;
和→味; 戸→words/戸; 犬→子犬; 計→計画 twice) and the fourteen Russian-only
word-guard values: お風呂 バス; 一 一つ; 一応 万一; 主義 思想; 事故 怪我, 原因,
理由, 訳, 都合, 場合; 休憩 昼休み; 休暇 夏休み; 価格 値; 悪魔 鬼. 事故 and
一応 keep values that name reserved formal-noun words; W52 changes neither file.

Four references depend on W50: 累→煩 (exclusion and link) needs W50's new 煩;
民→母 (distractor) and 一応→およそ (exclusion) name W50 owners already present
on main. Adopt only on actual main after the W50 merge.

`GUARD_AMENDMENTS` starts empty. Any new Russian-only guard requires learner
review evidence, the parent's explicit approval of the exact owner/value list,
an evidence-bound single-value registry entry, a rejecting mutation test and a
same-reviewer recheck. Exclusions are symmetric in the app (`QuizBuilder.kt:26`
at app `2919dd40`). A screen pointer or author suggestion is not approval.

## Presence-neutral prose and title self-check

One existing sentence becomes false and must go without an absence
announcement: `透明:30`, «Отдельной карточки 透 в этой коллекции нет.» Keep
`悪魔:20`; it is not a presence claim.

Adapt the source's live-practice assertions without deleting their Japanese
facts: `唱:39` says the reading quiz uses ショウ from the absent 合唱, and
`渓:41` says ケイ is selected through the absent 渓谷. Both readings are
selected-reading omissions. Translate `藤:34` (葛 has no card) and `魔:42`
(practice selects マ; 悪魔 exists) truthfully; both stay true. The sources of
吉 and 透 say "this card"; translate it as a reference to the lesson itself,
not as an availability claim. Do not invent deferral sentences for absent
words.

The owner check rejects any changed or added Russian line that contains
«карточк…», «коллекци…» or another presence pattern, or «стать…» without an
external link on the same line. Several unchanged owner lines already contain
such words (`一:22`, `和:36`, `戸:24`, `戸:44` and the multi-line dictionary
notes of 交, 和, 婚, 想, 欠 and 計). Keep them byte-identical:

- In `一`, put the 壱 sentences on a new line directly after line 22, without a
  blank line, so they stay in the same paragraph.
- Put a new dictionary reference on its own line, with its link on that line,
  as W50 did for 費.

Before learner review, self-check every new title against the full pool of the
real authoring base, including W50's final accepted titles and the other W52
titles. Record the pool revision and concrete choices. The checker rejects an
exact repeat of a kanji title even behind a guard: drawing shows that title as
its prompt (`DrawScreen.kt:130`). Word meaning quizzes keep exact title
duplicates apart (`Words.kt:190–201`), so an exact word repeat is reported as
a reviewer pointer. Exact-string uniqueness is not semantic disjointness.

The intake's pointers are nonbinding aids. Especially inspect 吉–好;
圏–丸/円/帯/包/括; 壱–片/隻; 奉–呈/幣; 姻–族; 尾–辺/際; 庶–多/族/輩/仲;
搭–荷/貨/行; 昭–晴/冴 and the W50 title 鮮; 朕–僕/皇; 江–岸/源/瀬;
渉–参/越/廊; 溝–破; 累–群; 購–得; 透–過. Within W52 inspect 江–渓, 溝–渓,
昭–透 and 渉–累. Preserve supported Japanese senses; choose natural, precise
Russian labels.

## Bounded implementation plan and gates

1. Prepare the intake generator, checker, mutation tests and contract on the
   initial main plus the W50 projection. Send the parent an LF issue body with
   its byte count and raw SHA-256; the parent files it.
2. Start one author only after the parent signals W50 learner acceptance.
   Reconcile W50's accepted runtime and title pool on a real containing base.
3. Start one learner reviewer only after W50's technical reviewer is done.
   The reviewer reads all 42 new lessons in full, every changed region of the
   23 changed owners in complete context and the ten unchanged rebinds.
   Strokes receive raw-identity checks. Unaffected, previously verified prose
   is not a new audit. The same author handles corrections; the same reviewer
   rechecks only regenerated or unverified material.
4. After the actual W50 merge and W52 learner acceptance, adopt on actual main,
   preserve other lanes' accounting, regenerate progress and manifest, and run
   closure, validator, repository tests and final-manifest archive budget.
5. Obtain one technical review and final-delta clearance. Request serialized
   parent publication; supply an LF #7 closeout after merge. No assessment
   blocks, further intake or archiving.

Interfaces: `build(rev=BASE)` returns the immutable expectations;
`replay(path, base, sites)` returns exact link-only bytes;
`audit(revision, decisions_revision, base=BASE, ledger=False)` verifies the
bounded runtime and, only with `ledger=True`, independent acceptance and the
exact history-preserving tracking mutation. `audit` refuses the intake overlay
as a candidate base: proof needs a real W50-containing baseline.

`w52-author-decisions.json` uses `batch: "W52"`, the initial `base`, the fixed
`source` and `cards` with exactly the 75 lesson paths. Every entry needs a
nonempty `disposition` and the intake's ordered `sourceHunks`, each with a
nonempty `reason`; ranges are zero-based and half-open. New lessons add
`presenceDisposition` and `titleSelfCheck`; 透明 adds `presenceDisposition`.
Prose and presence-edit owners add `ruHunks`: the exact ordered line opcodes
from Russian base to candidate (`op`, `baseRange`, `candidateRange`), each with
a `reason`. `adaptations` explain choices but do not override structural
expectations.

After the author is idle, corroborate full reads from canonical `events.jsonl`
`tool.execution_complete` returns. Requested ranges, paths, hashes and
checklists alone do not prove complete returned text. Record actual coverage
and limits without publishing local paths.

`REVIEW_PIN` binds the independent report commit, reviewer session, accepted
revision and reviewed tree. The checker derives the reviewer and the tree of
the accepted revision and compares them with the exact pin; a missing or
different value fails.

Before integrating author or reviewer commits, scan their introduced blobs for
unredacted absolute or identifying paths; a later cleanup does not remove a
leak from history. The approved `[local temporary path]` placeholder is
permitted. Before publication, every introduced blob in the main-to-head range
must have **zero introduced flags**.

## Tests, adoption and accounting

The mutation tests exercise text and link wrappers, stale, overlapping and
protected sites, byte-exact rebinds, absent-target omissions, Russian-only
links, guards and titles, false and new presence wording, the 網戸 Japanese run,
exact `ruHunks` and dispositions, new-word guard filtering, dropped selected
readings, kanji title repeats, the narrow 入 and 人口 qualifications and the
人口 accepted-commit binding, unapproved guards, the W49-T1 pin derivation,
other-lane ledger preservation, the exact artifact inventory and independent
acceptance bindings.

```powershell
python -X utf8 -B -m unittest discover -s tools -p test_w52_closure.py
python -X utf8 -B docs\translation-batches\w52-intake.py --output docs\translation-batches\w52-intake.json
python -X utf8 -B docs\translation-batches\w52-intake.py --base <actual-W50-containing-base>
python -X utf8 -B tools\validate.py
python -X utf8 -B docs\translation-batches\w52-closure-check.py --revision <candidate> --decisions-revision <decisions> --base <actual-W50-containing-base>
```

All W52 runtime intersections with W50, W51, W53 (including its read-only
volition article), the 20-card formal-noun reservation and the deferred 訳
closure are empty. Shared generated accounting is reconciled, not claimed
disjoint.

Projected accounting (adopted / reviewed-current / source-changed / pending /
runtime-blocked): initial main 7691 / 7205 / 486 / 3358 / 2; after W50
7769 / 7305 / 464 / 3280 / 2; after W50+W52 7836 / 7405 / 431 / 3213 / 2;
after all of W50–W53 7839 / 7408 / 431 / 3210 / 2. W52 adds 67 pending and 33
source-changed objects. These are projections, not completion claims.

Pin the independent report commit only after acceptance. The receipt
`w52-reviewed-source.json` cites itself and the independent acceptance,
report, coverage and evidence. It binds the real published baseline, decisions
revision, accepted runtime hashes, reviewer identity, facet verdicts, finding
dispositions and qualifications. Each runtime record needs nonempty W52
adaptation notes. Keep the original independent artifact blobs. Update the 33
existing tracking records, append 67 new records, and preserve unrelated
records, order, prior adaptations and evidence.

Closure with `--ledger` is allowed only against an actual main first-parent
baseline with pinned independent acceptance. Regenerate deterministically,
measure budget after the final manifest, and reconcile again if another lane
publishes first. Structural proof is not a semantic, native-speaker,
learning-effectiveness, device, release or ordinary-RU-activation verdict.
