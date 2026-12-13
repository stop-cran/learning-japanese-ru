# W54 author reconciliation

## Status and authority

The complete frozen authoring cohort is drafted. The bounded learner correction
below applies **exactly 20 coordinator-approved direct guards**, following
learner review-001 F1/F2. It is an author correction awaiting the same learner's
recheck, not independent acceptance of the corrected bytes, an adopted-tree
proof, a publication receipt or an activation decision.

No other W54 Russian-only guard is added. Weaker UNVERIFIED candidates remain
unapproved; a structural pass does not settle them. No reviewer was launched
by the author.

## Bound inputs

- Fixed English source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Initial actual Russian base: `1e036f0c95f55d5ebec6dffeece0ee0459e23f30`.
- Accepted-qualified W52 runtime projection:
  `15dc63b13bda1ff2c88301e60072b92314755ce4`, exactly the W52 runtime set.
- Unchanged original W54 freeze SHA-256:
  `42971a5de628b11fcdc6e249e3a2792a42e4e7de5a18958868396c8ffe06d82c`.
- Original author decision file SHA-256:
  `8457335d2237a7922cd6f9a8b00ee37863bf43379c64f27819db3491a2047674`.
- Immutable pre-correction author candidate:
  `55eb375e5b7ddd28d0c52e3a5084c621a609da42`, tree
  `0c00570f7ea91884ba62201b4edbab069237de9b`.
- Corrected author decision file SHA-256:
  `c7b311150f78e72a069b56648c3559165cc4a022c8a269401e03ba9a8785137d`.

The original freeze still names its historical initial W52 projection. It has
not been rewritten. The controller's T1 reconciliation found all 100 W54
record expectations unchanged. Authoring uses T1 presence and titles, not
the historical candidate or the locally incomplete W52 inventory.

## Delivered surface

| Surface | Count | Author treatment |
|---|---:|---|
| New kanji lessons | 21 | Complete Russian drafts of the fixed-source lessons. |
| New word lessons | 21 | Complete Russian drafts; no guessed word JLPT levels. |
| New stroke assets | 21 | Raw copies, with exact fixed-source byte equality. |
| Source-prose owners | 18 | Seventeen scoped edits; 周囲 remains byte-identical. |
| Link-only rebinds | 12 | Byte-identical; source/omission dispositions recorded. |
| Already-current inbound owners | 7 | Exact frozen wrappers and the one ordered 釈 restoration. |

This is **100 accounting objects, 87 changed runtime paths and 13
byte-preserving rebinds**. The contract's 60 conservative substantive objects
and 93 prospective reviewed-current gains are accounting limits, not claims
of 60 independently accepted lessons or 93 already adopted gains.

The decision artifact covers exactly **79 lessons and 86 ordered source
hunks**. Every hunk has a reason. All 17 changed source-prose owners have
their exact zero-based, half-open Russian delta ranges; 周囲 is recorded as
a preservation disposition, not a new Russian prose edit.

## Learner correction, round 1

The correction baseline is the immutable author candidate above, not a moving
HEAD or a newly materialized W52 tree. Only these values are appended:

| Lesson | Approved value and zero-based final position |
|---|---|
| `kanji/併.md` | 組 @10 |
| `kanji/侍.md` | 奉 @5; 奴 @6 |
| `kanji/俗.md` | 慣 @1 |
| `kanji/嘱.md` | 願 @5 |
| `kanji/岐.md` | 支 @2 |
| `kanji/廃.md` | 停 @3 |
| `kanji/爽.md` | 冴 @8 |
| `kanji/訳.md` | 意 @0; 説 @1; 因 @2; 由 @3 |
| `kanji/竜.md` | 蛇 @1 |
| `kanji/寡.md` | 乏 @1 |
| `kanji/沼.md` | 泥 @2 |
| `words/委嘱.md` | 頼む @2 |
| `words/指摘.md` | 指定 @2; 注意 @3 |
| `words/摘む.md` | 採る @3 |
| `words/分岐.md` | 相違 @2 |

These are **15 lessons: 11 kanji and 4 words**. Relative to the candidate,
the ten existing kanji guard lines replace `[13,14)` with `[13,14)`, the four
word guard lines replace `[7,8)` with `[7,8)`, and 訳 inserts `[11,12)` at
base range `[11,11)`. These are zero-based, half-open line ranges, separate
from the unchanged English-source hunk accounting.

The reasons in the 15 affected `titleSelfCheck` and `presenceDisposition`
entries now record the approved disposition. The exclusions concern overlapping
displayed Russian answers, not full Japanese synonymy. In particular, 竜/蛇
protects the Russian dragon sense of **змей**, and 分岐/相違 protects the broad
Russian **расхождение** in the Russian-to-Japanese direction.

No lesson prose needed correction: none of the existing exclusion explanations
claims that its examples exhaust every protected pair. Titles, lesson bodies,
Japanese facts, link occurrences, inherited guard order and other metadata are
not edited. All original `disposition`, `sourceHunks` and `ruHunks` decisions
are retained. No absent destination, formal reservation or prior omission is
reclassified.

The focused approved-position regression first reported **0/20 present,
20 failures (exit 1)**, then **20/20 present, 0 failures (exit 0)** after the
edits. The private fix report binds the final raw hashes and exact command
for the broader append-only/unchanged-runtime check. The controller's amended
closure regressions, projected proof and learner recheck remain separate;
the old phase-bound projected runner was not rerun for this correction.

## Protected cases

- `words/周囲.md` is byte-identical, including the correct 周り/回り contrast
  and the Russian-only 回り/環境 links.
- All 12 link-only owners remain byte-identical.
- The seven 訳 owners match exact frozen mechanical replay. In 釈, 訳
  appears between 説 and 放; the neutral **Сопоставления значений** heading
  and every other byte are retained.
- `words/訳.md` retains its four Russian-only guards and its presence-neutral
  formal-grammar comparison. The two exact formal-article omissions remain.
- さわやか and なぐる keep their kana-primary identities. Their accepted
  primary-spelling paragraphs remain untouched; separate sentences carry
  the new 爽/さわ and 殴/なぐ explanations.
- 聞 and 聞く incorporate the fixed source's attentive-listening,
  everyday-questioning, legal/official-questioning and 訊く qualifications.
- All six scoped Russian-only excess link occurrences and all 19 scoped
  Russian-only word-guard values are preserved. No transitive guards are
  inferred.

The exact projected owner link delta is **24 added relative-link occurrences
on 23 owners, with no removed occurrence**. The six absent owner examples
remain Japanese text without unavailable links. The omission expectations
remain those of the freeze; the author has not edited the actual ledger.

## Title self-check boundary

The self-check used the fresh base+T1 pool of **1,355 kanji and 5,048 word
titles**, T1's qualified 購 title and all 13 newly accepted W52 guard values,
plus the final W54 proposals. It did not substitute the local tree's missing
W52 files for the projection.

The controller-provided whole-token source-sense screen was read as
candidate pointers. Final word labels were also searched against all
projected word labels with focused Russian queries; incidental substring
matches were not treated as semantic evidence. Exact-title checking used
the existing normalized comparison, separately from these lexical searches.

The requested 爽 versus 冴/昭/透/鮮 and 訳 versus 意/説/釈 comparisons were
read in context. Existing direct protection, the newly restored source
protection and unguarded questions were distinguished. Different strings,
dictionary-neighborhood similarity and guards through a third card do not
prove safe answer alternatives.

All 42 new lessons have concrete `titleSelfCheck` and `presenceDisposition`
entries. The original private handback remains unchanged. The correction
above distinguishes the 20 approved guards from the learner's weaker
UNVERIFIED candidates; it does not promote those candidates to new guards
or certify the complete answer pool as disjoint.

## Initial authoring checks (historical)

The controller-supplied projected runner uses the existing W54 per-card
functions, frozen owner/source bindings and base+accepted-W52 presence.
After the original authoring edits and decision artifact, before the learner
correction above, it returned:

- exit code **0**;
- **100** objects read;
- **87** runtime-byte changes;
- decisions checked: **true**;
- errors: **0**.

A separate byte/boundary check returned exit code **0**:

- all **21** stroke files equal the fixed-source raw blobs;
- all **13** designated no-change owners equal their Russian base bytes;
- no CR bytes in any of the **79** Russian lesson files;
- all **274** manifest-listed read-pack copies match both recorded raw and
  LF hash domains;
- the five prepared tooling/contract/freeze/test files equal their prepared
  tree and index bytes;
- HEAD and branch remain unchanged; the only index difference from the
  prepared tooling tree is the controller-owned launch record.

These are read/structure/byte results. They do not establish Japanese
naturalness, semantic title separation, independent reading coverage,
native-speaker review, learning effectiveness, device behavior or release
readiness.

## Read coverage and remaining gates

The author read the new fixed-source lessons and scoped owner context during
drafting. The private handback distinguishes the pre-compaction coverage
declaration from the exact bounded ranges returned during the final
reconciliation. No copied-file hash or requested range is represented as
proof that a complete text was returned. The controller's later execution
record inspection remains separate.

W52 is not materialized or merged by this author. Accordingly, the full
immutable adopted-tree closure, corrected-byte learner recheck, actual-base
reconciliation, tracking/progress/manifest generation and final archive
budget are **deferred to the controller's gated adoption**, not waived or
claimed to have passed.

The author did not stage, commit, push, publish, alter refs or signing,
modify tooling or generated accounting, touch another wave, or start a
successor cohort.
