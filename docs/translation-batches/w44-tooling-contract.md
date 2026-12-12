# W44 card lane: 34 N1 kanji and exact inbound closure

Tracker: [W44 #229](https://github.com/stop-cran/learning-japanese-ru/issues/229).
Program: [RU #7](https://github.com/stop-cran/learning-japanese-ru/issues/7).
The controller's execution handoff freezes 100 runtime paths and 100 prospective
reviewed-current gains under
[the cohort ruling](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7651748470).
There are 34 prose-bearing new lessons, not 100 newly translated lessons.

The [intake](w44-intake.json) binds EN
`d63eadfadc0f2615c8266870c5c8a3d61ddf273f` permanently. Its initial RU base is
`0c9efd28ecf60d8d57073b4d973fa5d33bf8357a` plus exactly the 100 W42 runtime blobs
from `b37102f7a9549d494a70852d9e3126d4eb955078`. This is a structural projection,
not a commit, publication or acceptance of W42's subsequently corrected titles.
The freeze's raw SHA-256 is
`6a45c68db02f896d189d233d70b65a006462af46b9be4779bc85edbcb62781d7`.
The [generator](w44-intake.py) measures immutable Git objects; no historical
checker is edited.

## Frozen authoring surface

| Class | Count | Permitted operation |
|---|---:|---|
| New N1 kanji | 34 | Translate complete source lessons, including titles, headings, examples, reading explanations, qualifications and evidence. |
| Stroke assets | 34 | Copy source Git blobs raw; compare both blob identity and raw SHA-256. |
| Existing words | 32 | Preserve accepted Russian bytes except for 33 frozen navigation wrappers. |

New kanji, with matching `strokes/<ID>.json`:

丹 惑 慎 憲 懸 挿 描 揮 揺 撲 操 既 旦 朗 条 析 柄 栓 歓 殻 汁 汽 泡 浸 淡 渇 源 滝 漫 漬 漸 濁 瀬 狂

Existing `words/<ID>.md`:

やや 一旦 一生懸命 分析 慎重 憲法 挿す 描く 揺れる 操作 既に 朗らか 条件 柄 栓 歓迎 殻 汁 汽車 泡
淡水 渇く 滝 漫画 漬ける 濁る 瀬戸物 狂う 発揮 相撲 資源 迷惑

All 32 accepted English word sources bind to
`6af98cb717755690a9ca793e5454a96ebd7a8f9f`. Read each whole target, prior English
and exact Russian base, and all 34 whole new source lessons. Read the cited source
evidence for any new or unresolved factual claim; unchanged verified Japanese
facts retain their documented provenance. Do not silently correct Japanese
facts or infer new etymology from the wrapper placements.

The author owns only these 100 runtime paths and
`w44-author-decisions.json`, `w44-reconciliation.md`, and, if needed,
`w44-author-reading-provenance-001.json` in this directory. Do not edit tooling,
tracking, progress, manifest, reviewer artifacts or publication receipts.
Private read packs, English-source concerns, local paths and authenticated URLs
remain outside the repository.

Before integrating any author or reviewer commit, scan every added blob for
unredacted absolute or identifying paths. Reject it or obtain a redacted copy
before it becomes an ancestor of any publishable branch; a later cleanup commit
does not remove a leak from history. Authors and reviewers must never write local
paths or OS user names into repository artifacts. Before publication, scan every
blob in every commit in the actual main-to-head range and record the exact
command and exit status. The approved `[local temporary path]` redaction is
not an unredacted path.

The parent's confirmed baseline disposition records, but does not block on,
inherited byte-identical blobs already in the merge base. The blocking criterion
is **zero flagged introduced blobs** in the actual main-to-head range, plus
the pre-integration scan of each child commit. Preserve the original exit-1
whole-tree scan and its baseline qualification; do not rewrite old receipts
or call that scan clean. Report both inherited and introduced counts in the
publication request.

`word_replay(path, base, sites)` in the [checker](w44-closure-check.py) defines
the exact permitted word bytes. Every site binds the original line, one-based
Unicode column and full line text; multiple sites replay in reverse order.
Existing links, images and code are protected. In particular:

- `words/漬ける.md:28` wraps 浸 in the alternative spelling 浸ける; line 33 wraps 漬.
- `words/瀬戸物.md:28` wraps 瀬 in the place name 瀬戸, without changing its explanation.
- `words/相撲.md:24` wraps the first explanatory 撲, not the later rejected reading decomposition.

The legacy example-pair extractor receives a layout-only projection for
column-one parenthesized readings and the accepted `  - Чтение: ` layout in
漬ける. The actual word bytes, reading text and raw/normalized hashes are
unchanged except for the frozen wrappers. A changed reading still fails.

There is no word presence-prose edit. Preserve all accepted prose, including
`朗らか:25`, `泡:24`, `滝:25` and `憲法:39`; these explain word structure or a
meaning contrast, not missing cards.

## Omissions, guards and preservation

Keep all nonlocalized source metadata, full reading lists and required
distractors. Remove only the exact source `quiz_exclusions` entries whose
targets remain absent, preserving the other values' order:
41 values on 20 owners under the W8 rule. The only Russian-only guards are the
25 approved values below; there are no restored historical omissions in W44.

### Approved direct Russian-answer guards

After [learner review 001](w44-learner-review-001.md), the coordinator approved
exactly these 25 values, owned by the new cards. Positions are zero-based, after
the presence-filtered source prefix.

| Owner | Appended values in order | Positions |
|---|---|---|
| 懸 | 掲 | 6 |
| 挿 | 閉 | 5 |
| 揺 | 迷 | 3 |
| 揮 | 呈, 司 | 7–8 |
| 操 | 御, 治, 局, 政 | 3–6 |
| 旦 | 明 | 2 |
| 条 | 枝, 画 | 11–12 |
| 渇 | 願 | 7 |
| 源 | 始, 序 | 12–13 |
| 瀬 | 所, 場, 機, 能, 際 | 6–10 |
| 憲 | 司 | 36 |
| 浸 | 沈 | 2 |
| 丹 | 真 | 3 |
| 淡 | 明 | 8 |
| 狂 | 凝 | 8 |

Each value has its own `GUARD_AMENDMENTS` entry and required-value,
target-presence and distractor-conflict mutations; the registry test also
requires exactly 25 values. Exclusions are symmetric in the validator and app,
so 旦→明 is declared on 旦 and `kanji/明.md` stays unchanged. No reverse pair or
transitive expansion is authorized. Existing source order and omission totals
remain unchanged. Entries bind the reviewer's assessments in
[result 001](w44-learner-result-001.json), raw SHA-256
`5fb5a89a33e4bcf5133b455ce4f1f0829fe4aecb83b7479982dfdecc7395a102`.
These are Russian-answer protections, not Japanese equivalences. 揮→司, 渇→願,
瀬→能, 憲→司 and 浸→沈 are qualified; frequency for 操→局, 操→政, 丹→真, 淡→明
and 狂→凝 remains UNVERIFIED. Declined and kept as qualified residuals:
瀬→席, 丹–情, 既–了, 条–事, 条–理, 柄–権 and 柄–題. The same author applies the
metadata; the same reviewer checks changed bytes and metadata before acceptance.

Five unsupported selected-reading values are omitted:

| Owner | Field and omitted values | Missing supporting words |
|---|---|---|
| 丹 | `quizOnyomi: タン` | 丹念 |
| 撲 | `quizOnyomi: ボク` | 打撲 |
| 浸 | `quizKunyomi: ひた.す, ひた.る` | 浸す, 浸る |
| 漸 | `quizOnyomi: ゼン` | 漸次 |

Both `quizOnyomi` and `quizKunyomi` remain explicitly `[]` on all four.
Do not remove the full dictionary readings. 相撲's whole-word すもう does not
establish ボク; やや does not establish ゼン; 浸ける does not establish ひたす or
ひたる. Empty selected lists have the established validator/app precedent;
this is not a new runtime behavior.

Flatten exactly 58 unavailable optional-link values on 25 owners, keeping
Japanese spellings, readings, meanings and context. Do not invent Russian
card-absence prose. Exact owner-relative values and link occurrence counts
are in the intake; availability does not license deleting the teaching point.

Preserve W44's RU-only link `words/栓.md → words/渋滞.md` and these 16 word
guard values: やや→少々; 一生懸命→ねっしん/まじめ; 分析→検査;
慎重→注意/用心; 揺れる→動く; 朗らか→さわやか/楽しい; 栓→渋滞;
歓迎→受付; 汽車→電車; 漬ける→入れる; 発揮→現れ; 迷惑→不便/厄介.

Both previously identified external preservation sets remain outside W44:
the residual hub's five RU-only links and 23 word-guard values, and W42's
five RU-only links and 23 word-guard values. No owner in either set may be
edited by W44. The residual links are 索→系, 修正→直す, 素→基本/基礎,
酸性→酸っぱい; W42's are 廊下→部屋/階段 and 弾く→ギター/吹く/遊ぶ.
Compare the whole final delta with the actual publication base, not only
the new card files.

## Presence-neutral explanations and Russian titles

Retain the underlying Japanese distinctions while adapting these source
presence/selection passages, using line numbers at the fixed EN revision:

丹:31,43–47; 慎:41,52; 懸:59; 揮:49–50; 揺:62; 操:58;
浸:34; 漸:32,43.

Also adapt all 12 source guard-availability paragraphs:
惑:50; 憲:66–102; 操:57–58; 既:48; 朗:53; 柄:55; 歓:46;
淡:57; 渇:54; 源:54; 漫:58; 漬:53.
Do not promise active guards or available navigation when the target is absent.
Explain the Japanese contrasts without depending on English polysemy in
慎:51–52, 憲:86–122 and 栓:57–59. Source observations remain private;
the Russian lesson needs only the supported teaching point.

Before review, self-check **every** new title against all existing Russian kanji
titles, including W42's final accepted titles, and against the other W44 titles.
Record the exact pool revision and the outcome in the author artifact.
Choose precise, distinguishing Russian labels rather than relying on different
English words or exact-string inequality. The intake pointers are not findings
or guard approvals. In particular, examine:
揺–迷; 操/揮–営/治/御; 条–線/筋/規/則; 源–本/泉; 渇–乾;
漬/浸–湿/沈/浴; 慎–警; 懸–掛/垂; 殻–皮/膚; 描–画/写.

Any residual proposed Russian-only guard requires the parent's exact owner,
value and direction approval, an explicit registry and a mutation control
before implementation. Do not turn the bounded title/adjacency review into a
new corpus-wide shared-token audit.

`kanji/滝.md` is CRLF source prose: translate it into LF Russian and bind both
source raw and normalized hashes. None of W44's strokes is CRLF, but all
34 are nevertheless copied raw. Do not touch W42's CRLF `strokes/企.json`.

## Author decisions, lane gates and independent review

`w44-author-decisions.json` uses `batch: "W44"`, the initial `base`
`0c9efd28ecf60d8d57073b4d973fa5d33bf8357a`, fixed `source`, and `cards`
containing exactly the 66 lesson paths. Each entry has a nonempty `disposition`
and the intake's ordered `sourceHunks`, each with a nonempty `reason`.
Ranges are zero-based and half-open. Each new lesson additionally needs
`presenceDisposition` and `titleSelfCheck`; optional `adaptations` explain
choices but cannot override structural expectations.

Start the one W44 author only after the parent signals W42 learner acceptance
and releases its author. Start the one W44 learner reviewer only after the
parent separately releases W42's learner reviewer. Re-screen using the accepted
W42 titles and remeasure on a **real W42-containing base** before authoring.
Neither the intake overlay nor a guessed W42 title pool substitutes for that base.

After the author is idle, the controller corroborates full-read claims from
canonical `events.jsonl` `tool.execution_complete` returns. Requested ranges,
filenames, file hashes or an author's own reading checklist alone do not prove
that the complete text was returned. Preserve actual readable ranges and limits;
never put local transcript paths in public artifacts.

The learner reviewer covers all 34 new lessons in full and all 33 placements on
the 32 existing words in complete context. Do not re-audit unaffected already
verified prose. Strokes are raw-identity checks. Return corrections to the same
author and changed/unverified material to the same reviewer, preserving
original findings and qualifications. Acceptance binds the exact accepted
revision, decisions revision, reviewer identity, 66 reviewed lesson paths,
34 verified assets, facet verdicts, finding dispositions and limits.

Run after the runtime candidate and decisions are committed:

```powershell
python -X utf8 -B tools\validate.py
python -X utf8 -B docs\translation-batches\w44-closure-check.py --revision <full-candidate> --decisions-revision <full-decisions> --base <full-W42-containing-base>
```

## Adoption, accounting and publication

The runtime intersections with [W42](https://github.com/stop-cran/learning-japanese-ru/issues/226)
and [W43](https://github.com/stop-cran/learning-japanese-ru/issues/227) are both empty.
W43 owns exactly `grammar/productive-descriptions.json`,
`grammar/descriptive-contexts.json`, `articles/ease-methods-and-descriptive-forms.md`
and `articles/japanese-adjective-foundations.md`; those bytes remain untouched.

Remeasure after integrating actual merged `main`, including W42 and W43 if
they land first:

```powershell
python -X utf8 -B docs\translation-batches\w44-intake.py --base <full-merged-main>
```

The initial projection's optional ledger is 913/562 → 971/587,
exclusion ledger 119/65 → 160/85 and selected-reading ledger 6/6 → 11/10
(values/owners). W44 adds 68 pending objects and reconciles 32 changed words:
7536 adopted / 6986 reviewed-current / 550 source-changed / 3513 pending /
2 runtime-blocked after W42+W44. Including W43 gives 7539 / 6989 / 550 /
3510 / 2 and optional omissions 976/588. These are projections, not completion
claims; use actual main's unrelated records at adoption.

The controller pins the actual independent report commit in the checker only
after acceptance. `w44-reviewed-source.json` cites itself and the independent
acceptance/report/coverage/evidence, and binds the actual published baseline,
decisions revision, accepted runtime hashes and nonempty W44 adaptation notes.
Keep the original independent artifact blobs. Tracking preserves unrelated
records, history and ordering; update 32 records and append 68.
Checkpoint/device/media/release/ordinary-activation authority stays false/unset.

Run closure with `--ledger` against actual main, validator, repository tests,
deterministic progress/manifest regeneration and archive budget **after** the
final manifest. Reconcile again if another lane publishes first. One technical
reviewer and final-delta clearance precede serialized parent publication.
The parent files the issue and publishes; provide LF issue/PR/receipt/closeout
bodies with exact byte hashes. No assessment blocks, next-wave intake or
archiving are part of W44.

The checker is a bounded structural proof, not a semantic, native-speaker,
device, release or ordinary-RU-activation verdict.

## Final independent acceptance binding

The retained learner reviewer's qualified acceptance
([recheck 002](w44-learner-recheck-002.md)) binds candidate and decisions
`df283031a4066723bd87c1a1de5106afe60dba75`. Its exact LF artifacts are pinned
at `86d46b5a6c6aa6b8e0952508c453c0ca218dea80`, the reviewer's own signed commit
directly above the accepted revision, integrated by fast-forward without
rewriting its bytes. The reviewer reports its model as Auto mode with no
identified concrete model; no model family is credited. The actual adoption
baseline is `8ded5ad6697db2f3cc88976502a644bb5448be63`, which contains W42 and
W43; the initial intake and author-decision anchor remain
`0c9efd28ecf60d8d57073b4d973fa5d33bf8357a`.

Recheck 002 supplies the final dispositions: F1–F8 and O1, O3–O7 resolved,
O2 optional, with the seven declined pairs kept as qualified residuals.
Review 001's NEEDS FIX result and pending-review author wording remain
historical evidence, not current status. Its fresh reading covered only the
regenerated bytes, the 25 guard values, the 汁 title rescreen and the 24 wrapper
lines not observed verbatim in review 001, per the owner's rule. The controller's
[learner read provenance](w44-controller-learner-read-provenance-001.json)
binds those returns. Frequency and ordinary quiz necessity of the qualified
guards and residuals remain UNVERIFIED. All retained qualifications and the
no-device/no-activation/no-release boundary continue to apply.
