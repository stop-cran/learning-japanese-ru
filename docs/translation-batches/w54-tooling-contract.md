# W54 card lane: 42 new lessons and the nine-object 訳 closure

Program: [RU #7](https://github.com/stop-cran/learning-japanese-ru/issues/7).
The coordinator approved the intake's trimmed first-ranked cohort plus the
mandatory 訳 precursor: **100 accounting objects / 93 prospective
reviewed-current gains / 60 conservative substantive objects**, within
[ruling 7651748470](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7651748470).
There are 63 pending objects, 30 source-changed owners and seven already-current
owners. Those seven zero-gain owners make 93 the gain ceiling at 100 objects.
This contract is not learner acceptance or publication authority.

The coordinator alone files the issue, pushes and publishes. No paid media,
device, release, checkpoint, ordinary-RU activation or later-cohort work is
authorized by W54.

## Immutable inputs

- English source, never repinned:
  `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Initial actual Russian main, after the W50 merge:
  `1e036f0c95f55d5ebec6dffeece0ee0459e23f30`.
- Initial W52 structural projection:
  `18364626f3c1dd669f4425513ddbb6dd647a798c`, exactly its 100 runtime paths,
  not its entire tree. Its intake SHA-256 is
  `0aa9f371996a92cc4ec76849a6d583554a1f44bf887791149914439456a80282`.
  These are initially unaccepted bytes; reconcile the eventual accepted
  W52 runtime and title pool before authoring.
- Accepted English owner pins: `kanji/人.md` at
  `3196c3a273b9db8375bb79bede01ab8db5bce0d0`; `kanji/釈.md` and
  `words/翻訳.md` at the fixed d63 source; all other owners at
  `6af98cb717755690a9ca793e5454a96ebd7a8f9f`.
- The [generator](w54-intake.py) binds raw Git-blob and LF-normalized identities,
  ordered source hunks, omission values and exact relative-link occurrences
  in [the freeze](w54-intake.json). The [checker](w54-closure-check.py) pins
  that generated artifact before accepting any candidate.

W50 is already on main and is not counted twice. A later base must contain
actual W52 runtime and preserve all 37 frozen W54 owner blobs. Recompute the
closure on that base; changed expectations require an explicit amendment,
not a silent replacement of the original freeze.

While signing is blocked, an immutable tree from `git write-tree` may bind
staged work. A tree is not a signed commit and has no ancestry proof. The
checker records its object type and tree, checks its complete base-to-tree
scope, and still requires a main first-parent commit as an adoption baseline.
When signing returns, create a signed commit with exactly the bound tree and
record equality. Do not create unsigned commits or disable signing.

### Exact historical-binding qualification

The coordinator verified and approved one qualification for `words/周り.md`:
its explicit `ruGitRawSha256` still names the B076 blob at
`24700e0fc49a06a64ac9aab9cbb5709d666f0812`,
`fc16e4c59fc61ba811db3f60818dc118541e4387228dc8d30170d6af37fc69dc`.
The B155 commit `19f33adb89ee28a85a4ed47393759cc5e3ed994c` only wrapped
`周` as `[周](../kanji/周.md)` on line 27. Its resulting raw hash is
`0bd2af42afb93afc4d4eb64ac0a489e2e41904d0ae3c67a8ef65efff81212753`,
unchanged on the initial main pin and already matched by `ruRawSha256`
and `ruSha256`. The independent
[B155 review](155-n2-batch-04-semantic-review-001.md) covers this wrapper delta.

Only that exact path and stale/current pair qualify. Mutation tests reject
another path, either mismatched hash and a non-link delta. Correct current
Git-raw bindings continue to use the normal exact-hash check. This is not
a CRLF exception, permission to disregard other mismatches, or a change to
historical receipts. Normal W54 adoption binds the field to the final
verified bytes.

**Intake-check limit:** the original sealed intake checked the current raw
and LF fields, but not the conflicting extra `ruGitRawSha256` field.
Keep that intake unchanged; this explicit qualification records its limit.

## Exact author surface

| Class | Objects | Required treatment |
|---|---:|---|
| New kanji lessons | 21 | Complete Russian translation of the fixed source. |
| New word lessons | 21 | Complete Russian translation of the fixed source. |
| Raw strokes | 21 | Byte-for-byte copies of fixed-source Git blobs. |
| Source-prose owners | 18 | Translate only the changed source material; 周囲 is already correct. |
| Link-only rebinds | 12 | No runtime-byte edit; update source/omission bindings after review. |
| Already-current inbound owners | 7 | Exact 訳 wrappers and one ordered exclusion restoration only. |

New `kanji/<ID>.md`, with matching `strokes/<ID>.json`:

併 侍 侮 俗 升 却 厘 嘆 嘱 囚 寡 岐 廃 摘 某 殴 沼 爽 竜 聴 訳

New `words/<ID>.md`:

併用 侍 侮る 俗語 分岐 升 厘 嘆く 囚人 委嘱 寡婦 廃止 恐竜 指摘 摘む 某 沼 爽快 竜巻 聴覚 返却

Prose owners: kanji 人 分 婦 巻 快 恐 指 止 用 聞 覚 語 返; words さわやか
なぐる 周り 周囲 聞く.

Byte-identical link-only rebinds: words 信仰 修正 修理 傷 先端 典型 刀 利益 劣る
厄介 厳しい 反抗. With 周囲, these are 13 no-runtime-edit objects. The other
87 runtime paths are expected to change.

Inbound owners: kanji 釈; words 申し訳 申し訳ない 翻訳 訳 訳す 通訳.
Together with new `kanji/訳.md` and `strokes/訳.json`, they are the mandatory
nine-object precursor: two gains and one new substantive lesson.

The author owns only these 100 runtime paths and
`w54-author-decisions.json`, `w54-reconciliation.md`, and, if needed,
`w54-author-reading-provenance-001.json` in this directory. The controller
owns tooling, generated files, tracking, acceptance bindings and technical
adoption. Reviewer artifacts remain independent. Keep private read packs
and English-source concerns out of Git and public bodies.

Read each new target lesson in full. For existing owners, read the accepted
English source, target English source and current Russian context needed
for each delta. Preserve verified Japanese facts and their provenance;
separately substantiate any new Russian implication or proposed Japanese
correction. Unchanged, previously fixed and reviewer-verified prose is not
reopened for an additional general review.

## Source-delta author decisions

- The 13 kanji owners incorporate their complete fixed-source additions and
  evidence. Retain absent examples as unlinked Japanese text: 人→虞美人草,
  分→分泌, 婦→妊婦, 恐→恐れ, 指→指紋 and 用→濫用.
- Preserve kana-primary identity in さわやか and なぐる. Add the source's
  explanation of 爽 writing さわ and 殴 writing なぐ with ending る.
  Their existing mentions of a card identify the primary spelling; they
  are not false absence assertions.
- 周り adds 周りの目が気になる and distinguishes the speaker's concern from
  evidence that other people actually observe the speaker.
- 聞 and 聞く incorporate attentive listening versus everyday questioning,
  the official/legal-questioning qualification for 聴く, and the fixed
  source's 訊く evidence. Do not preserve the old blanket restriction as
  though the new source made no change.
- **Single-path preservation exception:** `words/周囲.md` remains byte-identical,
  including lines 34–36 and both 周り/回り links. Its accepted Russian text
  already states the corrected distinction. The generic link helper's
  proposed deletion of 回り is overridden only for the exact accepted,
  target and Russian-base hashes of this path. No general override surface
  is granted to the author.
- Retain 釈's neutral **Сопоставления значений** heading and every existing
  comparison. Do not reintroduce the source's live-card count while 允 and
  緩 remain absent.
- The 嘆 and 嘱 reading-practice qualifications remain true because 嘆く and
  委嘱 land. 升's のぼ.る remains outside its KANJIDIC/selected-reading
  metadata; preserve the source qualification.
- New 訳 flattens the absent formal-article link presence-neutrally. Do not
  announce a disabled, absent or deferred card. `words/訳.md` keeps its
  existing presence-neutral comparison and all four Russian-only guards.

## Links and the exact 訳 restoration

Add **24 relative-link occurrences on 23 existing owners** and remove none:

| Owner | Added destination and occurrences |
|---|---|
| kanji 人 | words 囚人 ×2 |
| kanji 分 婦 巻 快 恐 指 止 用 | words 分岐 寡婦 竜巻 爽快 恐竜 指摘 廃止 併用, respectively, ×1 |
| kanji 聞 | kanji 聴 ×1 |
| kanji 覚 語 返 | words 聴覚 俗語 返却, respectively, ×1 |
| words さわやか なぐる 聞く | kanji 爽 殴 聴, respectively, ×1 |
| kanji 釈; words 申し訳 申し訳ない 翻訳 訳 訳す 通訳 | kanji 訳, each ×1 |

The seven inbound wrappers are replayed from frozen full line text and
Unicode columns: 釈 line 52, 申し訳 line 25, 申し訳ない line 25, 翻訳 line 30,
訳 line 49, 訳す line 25 and 通訳 line 28. Existing links, images and code
are protected. Restore 釈's `訳` exclusion between `説` and `放`;
all other metadata and prose of these seven owners remain byte-identical.

Preserve six Russian-only excess link occurrences:
恐→words 怖い; 語→kanji 話; 修正→words 直す; 周囲→words 回り/環境;
聞く→words 聞こえる.

Preserve all 19 scoped Russian-only word-guard values:
修正→直す; 典型→型; 劣る→負ける/譲る; 厄介→苦労/手間/世話;
厳しい→難しい/大変; 周り→近く/近所/辺/側; 申し訳→謝る;
申し訳ない→詫びる; 訳→場合/焼く/都合/説明.

All existing guards outside the cohort remain unchanged, including W50's
弐→二, 嗣→紹, 煩→悔, 趣→品/要, 坪→畝, 叙情→現れ and 壇→スタンド.
No new W54 Russian-only guards were preapproved at the intake freeze.
The subsequent coordinator ruling `toolu_01UqwPvYHDcuyKkpj1GKQBjP` approves
exactly 20 append-only values on 15 new W54 lessons, based on independent
learner review-001 F1 (14 pointers) and F2 (6 additional findings):

- Kanji: 併→組; 侍→奉/奴; 俗→慣; 嘱→願; 寡→乏; 岐→支; 廃→停;
  沼→泥; 爽→冴; 竜→蛇; 訳→意/説/因/由.
- Words: 分岐→相違; 委嘱→頼む; 指摘→指定/注意; 摘む→採る.

The checker binds each single value, append position, independent evidence
row and confidence to the unchanged [review evidence](w54-learner-result-001.json).
The [compact report](w54-learner-review-001.md) and
[actual-return corroboration](w54-controller-learner-read-provenance-001.json)
retain the original scope and limits. These are Russian displayed-answer
protections, not Japanese-synonymy claims; 竜→蛇 rests on Russian «змей».
Weaker UNVERIFIED candidates are not approved. Titles and inherited
exclusions stay unchanged. The same learner must recheck corrected bytes;
this ruling alone is not acceptance.

Every further proposal still needs coordinator exact-value approval,
independent evidence, a single-value registry entry, a rejecting mutation
test and the same reviewer's recheck. Recheck no-self, live-target,
drawing-distractor and exact-title constraints on actual W52 main
`d63d88111ac12a029980c243d4ed2ace71508ee2` before adoption. Exclusions
are symmetric in the app, not transitive equivalence classes.

## Omission ledger

Restore recorded optional links 釈→訳 and 翻訳→訳, recorded exclusion 釈→訳,
and five unrecorded accepted-source wrappers from 申し訳, 申し訳ない, 訳, 訳す
and 通訳. Remove two stale 人 optional rows, `休.md` and `入.md`, whose
Russian links already exist. This is not two additional runtime restorations.

New optional omissions (24 values):
人→虞美人草; 侮→侮辱; 分→分泌; 婦→妊婦; 廃→廃棄; 恐→恐れ;
指→指紋; 用→濫用; 聴→視聴; 返→`articles/kaeru-change-replace-and-return.md`;
信仰→kanji 仰; 修正/修理→kanji 修; 傷→kanji 傷; 先端→kanji 端;
典型→kanji 典; 刀→kanji 刀; 利益→kanji 益; 劣る→kanji 劣;
厄介→kanji 厄; 厳しい→kanji 厳; 反抗→kanji 抗; plus these two exact
formal-article omissions:

- `kanji/訳.md` → `../articles/koto-wake-and-formal-nouns.md`, source line 47.
- `words/訳.md` → `../articles/koto-wake-and-formal-nouns.md`, source line 52.

New omitted exclusions (9 values):
侍→士, 俗→凡, 升→寸, 厘→寸, 嘆→哀, 嘱→請, 某→我, 殴→撃, 沼→沢.
Retain full dictionary reading metadata and exactly the source's supported
selected readings. **No selected reading is added to, removed from or
restored out of the omission ledger by W54.**

| Ledger field | Before W54 values/owners | After W54 values/owners |
|---|---:|---:|
| Optional links | 1134 / 673 | 1154 / 695 |
| Quiz exclusions | 269 / 144 | 277 / 153 |
| Selected readings | 27 / 21 | 27 / 21 |

These totals use the initial W52 projection; recompute on the real merged
baseline without overwriting another lane's records. Count individual
omitted readings, not category keys: 浸's one `quizKunyomi` key contains
two values.

## Raw bytes and title checks

The four fixed-source CRLF text targets are 人, 聞, 語 and 聞く. Preserve their
raw and LF source hashes as separate domains. Russian text stays LF.
No W54 stroke contains CRLF, but all 21 strokes must be copied raw, not
decoded and serialized through a text round-trip.

Before learner review and again before adoption, screen every proposed new
kanji title against actual main plus accepted W52 and all other W54 titles.
Bind the pool revision and concrete title decisions. Initial intake pointers
are not approvals; in particular inspect 爽 against 冴/昭/透/鮮 and 訳 against
意/説/釈. W52's revised titles and approved guards belong to W52's eventual
accepted snapshot, not to its initial candidate.

Exact kanji-title duplicates are rejected even with a guard: drawing uses
the title as its prompt (app `2919dd40`, `DrawScreen.kt:130`). Exact
word-title duplicates remain reviewer pointers because word quizzes keep
same-title options apart (`Words.kt:190–201`). Different strings do not
prove semantic disjointness.

## Serialized lanes and handback

Runtime intersections with W50, W52, W55, W57 and the remaining formal-19
reservation are empty. The reservation contains kanji 事/程 and words
おかげ かぎり くらい こと ころ ため だけ つもり はず ばかり ほか まま 場合 望む
気付く 証明 重要. `words/訳.md` is the only temporary release.

W52's 昭 is required by 沼/爽; its 仕/計 and other existing owners are
read-only dependencies. Do not mutate W52 cards to fit W54.

After W54 merges, return exclusive ownership of `words/訳.md` to the formal
wave with the actual merged commit, raw/LF hashes, review receipt and current
omission rows. The formal wave starts from those bytes, preserves the W54
wrapper/guards and restores both formal-article links when the article lands.
It must reacquire `kanji/訳.md` for that inbound restoration. No concurrent
edit, guessed future hash or stale-copy overwrite is allowed.

## Execution gates and evidence

1. Prepare and test tooling, freeze and contract; give the coordinator a
   local-path-free LF issue body with its size and SHA-256. The coordinator
   files it.
2. Start one author only after the coordinator signals W52 learner acceptance.
   Reconcile its accepted runtime and title pool first.
3. Start one learner reviewer only after the coordinator signals W52 technical
   clearance. Review all 42 new lessons and regenerated or unverified owner
   deltas/rebinds in context; verify 21 assets mechanically. Do not reopen
   fixed, already reviewer-verified prose. The same reviewer checks corrections.
4. After W52 merges and W54 learner acceptance, adopt on actual main.
   Reconcile bindings, closures and generated files from real bytes.
5. Obtain the technical review and any required final-delta clearance. Then
   send the coordinator an LF PR body containing `Closes #<issue>`, with no
   assessment block. Only the coordinator publishes.

`w54-author-decisions.json` has `batch: "W54"`, the initial `base`, fixed
`source`, and exactly 79 `cards`. Each card has a nonempty `disposition`
and the freeze's ordered `sourceHunks`, each with a reason; ranges are
zero-based and half-open. New lessons also have `presenceDisposition` and
`titleSelfCheck`. Changed source-prose owners record exact `ruHunks`
(`op`, `baseRange`, `candidateRange`, `reason`). 周囲 is a byte-preserving
rebind, not a new Russian prose delta. The two kana-primary owners also
explain their presence disposition. `adaptations` cannot override checks.

Bind actual returned read ranges and limits after the author/reviewer is
idle; requested paths, hashes or read checklists alone do not prove a full
returned read. Keep provenance public records free of local filesystem paths.
Scan introduced blobs before any adoption; a later cleanup does not erase a
path leak from already introduced history.

The independent acceptance binds all 79 lesson paths and 21 raw assets,
accepted runtime and decisions snapshots, reviewer identity, facet verdicts,
finding dispositions and limits. The receipt cites itself and the unchanged
independent acceptance/report/coverage/evidence. Append W54 adaptation notes,
update 37 existing records, append 63 records, and preserve unrelated history,
evidence and order.

```powershell
python -X utf8 -B -m unittest discover -s tools -p test_w54_closure.py
python -X utf8 -B docs\translation-batches\w54-intake.py --output docs\translation-batches\w54-intake.json
python -X utf8 -B docs\translation-batches\w54-intake.py --base <actual-W52-containing-base>
python -X utf8 -B docs\translation-batches\w54-closure-check.py --revision <immutable-candidate> --decisions-revision <immutable-decisions> --base <actual-W52-containing-base>
```

Before publication, run the repository validator, applicable tests, closure
with independent ledger acceptance, deterministic progress/manifest generation
and archive budget after the final manifest. A structural pass is not a
Japanese correctness, native-speaker, learning-effectiveness, Android/device,
release or ordinary-activation verdict.

Projected accounting, adopted / reviewed-current / source-changed / pending /
runtime-blocked: initial main **7772 / 7308 / 464 / 3277 / 2**; after W52
**7839 / 7408 / 431 / 3210 / 2**; after W54 **7902 / 7501 / 401 / 3147 / 2**;
with W55 and W57 **7906 / 7505 / 401 / 3143 / 2**. These are projections,
not claims that any gated work has passed.

## Recorded adoption, before technical review

The same learner's [recheck-002](w54-learner-recheck-002.md) accepted the
20 approved corrections with explicit qualifications. Its exact report,
coverage, evidence and [acceptance](w54-learner-acceptance.json) are captured
at signed `f08759589f95bff3c6087f954e16da32fa6cacf7`; the original proposal
filename is also retained without changing its bytes. The controller signed
that capture, not the independent reviewer.

Signed adoption `b18796144566a45b2fef73ee3e4b6a6c7fd2f63b` merges actual
main `fad4d1efc5d69afa273d812aef3333a795110a91`, including W52 and W55.
All 100 runtime objects and the author decisions remain raw-equal to the
accepted `5015b05ae531c6f006b368cf307ab88ab89253f4`. The
[receipt](w54-reviewed-source.json) preserves the independent scope and
qualifications; [adoption evidence](w54-adoption-verification-001.json)
records command results, hashes and exact omission-value deltas.

This branch snapshot measures **7904 / 7503 / 401 / 3145 / 2** in the order
above. Optional omissions are **1159 values / 696 owners**, exclusions
**277 / 153**, and selected readings **27 / 21**. The extra W55 omissions
explain the difference from the intake projection; W54 does not change them.
Generate the manifest before the progress report, which checks manifest
freshness. Measure the archive budget after generation finishes.

The [serial formal handback](w54-formal-handoff.json) contains accepted
raw/LF hashes, receipt bindings and both article-omission rows. It is not a
release of ownership: the coordinator must bind the actual W54 merge SHA
in issue 7 first. Technical review and serialized publication remain
separate gates, and no formal or successor wave is started by these records.
