# W42: 30 N1 lessons, raw strokes and 40 word owners

Tracker: [W42](https://github.com/stop-cran/learning-japanese-ru/issues/226).

The [frozen intake](w42-intake.json) binds exactly 100 runtime paths to English
`d63eadfadc0f2615c8266870c5c8a3d61ddf273f` and published Russian baseline
`de78cd6a7a8e0515dd30f58ca49d7fea9f07b30f` (W40 merged in #225).
The [generator](w42-intake.py) remeasures immutable Git objects. W40's 100 paths
and W41's seven paths have empty intersections with W42. Historical checkers
are unchanged.

## Authoring boundary

One author owns the 30 new `kanji` lessons, their 30 raw stroke copies, the
40 existing word cards, `w42-author-decisions.json`, `w42-reconciliation.md`
and an optional `w42-author-reading-provenance-001.json`. The author does not
write tracking, progress, manifest, acceptance, reviewer or publication records.
Private read packs and English-source concerns stay outside the repository.

New IDs: **企 伯 健 傑 傘 僕 博 哲 垂 堀 奏 契 姿 宗 嵐 巣 康 廊 弾 微 志 悠 批 泣 滞 誕 酔 隠 飽 驚**.
The exact 40 word paths and 41 one-based wrapper sites are in the intake.
健康 gets both 健 and 康. 傘 uses the meaningful occurrence on base line 31;
do not add prose solely to obtain a different anchor.

Read every new English lesson in full, including source notes, tables,
qualifications and examples. For each existing word, read the full target EN,
its actual accepted EN and the current RU base before applying the wrapper.
Preserve every existing word byte except the approved wrapper. In particular,
嵐/巣/飽きる explain why the word is not divided into components, and 博士
mentions a dictionary entry: these are not obsolete card-absence sentences.

The actual historical source of `words/微笑む.md` is
`5f460b85b391404e7da01be0a0cded78243b7538`; the other 39 word records use
`6af98cb717755690a9ca793e5454a96ebd7a8f9f`. 微笑む has identical bytes at those
two commits, but that does not change its accepted revision. Earlier intake
shorthand describing one common historical source is qualified by this exact
record. The new fixed target is unchanged.

The old `ruRawSha256` for 傘/廊下/弾く describes a CRLF worktree, whereas their
Git blobs are LF. Both domains are recorded. Do not rewrite historical receipts
or compare a worktree raw hash as though it named a Git blob.

## Metadata, links and readings

All new metadata is source-identical except the Russian `title`, the exact
presence-filtered source exclusions, four selected-reading omissions and the
eighteen individually approved Russian-only guards below.
Keep source order, full `onyomi`/`kunyomi`, tags, radicals, stroke counts and
distractors. All required distractors are present in the post-W42 tree,
including 泣 for 酔.

| Owner | Omitted selection | Runtime `quizOnyomi` | Runtime `quizKunyomi` |
|---|---|---|---|
| 企 | `くわだ.てる` | `[キ]` | `[]` |
| 伯 | `ハク` | `[]` | `[]` |
| 姿 | `シ` | `[]` | `[すがた]` |
| 弾 | `ダン` | `[]` | `[ひ.く, たま]` |

Explicit empty lists are retained, not deleted or replaced by full readings.
The [compatibility observation](w42-reading-compatibility-001.md) records the
existing validator test and the app parser/storage/quiz path; it is not a
device or Android execution claim. 伯母さん does not establish ハク support.
The full Japanese teaching remains present even when a selected reading has
no available linked example.

Keep 413 available outgoing occurrences in new lessons and restore 41 word
wrappers. Preserve five RU-only links (廊下 to 部屋/階段; 弾く to ギター/吹く/遊ぶ)
and all 23 RU-only word exclusions. The 67 unavailable source link occurrences
become 51 deduplicated omission values on 24 owners. Keep the Japanese content
as plain text. Exactly 21 absent source exclusion values on 13 owners are
deferred under W8; no earlier omitted exclusion is restored by W42.

Choose each Russian title against the actual answer pool and source adjacency;
the [30-card pre-screen](w42-title-prescreen.json) gives pointers, not decisions.
Pay special attention to 姿/вид (景, 様, 種, 類), 康/благополучие (福),
弾/奏 and bare «играть», 飽/«полный», 滞/«стоять; оставаться».
These are pointers, not findings or prescribed titles. Prefer precise title
wording to new guards. The initial no-new-guard boundary was amended only after
the same reviewer's final recheck 002. Further additions still require the
coordinator's explicit exact-value approval, source-based reason and a negative
fixture. Do not pre-adjudicate reviewer residuals.

### Approved direct Russian-answer guards

The coordinator approved exactly these eighteen values, owned by the new cards.
Positions are zero-based, after the presence-filtered source prefix.

| Owner | Appended values in order | Positions |
|---|---|---|
| 姿 | 景, 装, 服, 衣, 様, 種, 類 | 8–14 |
| 驚 | 唇 | 2 |
| 博 | 度, 程 | 4–5 |
| 奏 | 執, 履 | 7–8 |
| 宗 | 校, 理 | 5–6 |
| 企 | 計, 図, 想 | 0–2; new field |
| 志 | 断 | 8 |

Each value has its own `GUARD_AMENDMENTS` entry and required-value, target-presence
and distractor-conflict mutations. No reverse pair or transitive expansion is
authorized. Existing source order and omission totals remain unchanged.
The entries preserve the exact reasons, confidence and qualifications from
[recheck 002](w42-learner-recheck-002-result.json), bound to raw SHA-256
`359eb6da33b45b916b7bb1d881347c8f971c1df85fb8b108313c99592ffc4d44`.
These are Russian-answer protections, not Japanese equivalences. 驚–唇 retains
the inherited-attribution/fresh-Jitsu gap; 種/類, subtype protections and 志–断
remain explicitly conservative. The same author applies the metadata; the same
reviewer checks changed bytes before acceptance.

The [publication note](w42-recheck-002-publication-note.json) binds the original
private report hashes and redacted line numbers. The unredacted commits remain
private, outside publication ancestry. Check every newly reachable blob version
before integrating a child commit and before publication, not only the final tree;
preexisting main records and approved neutral placeholders are outside this
identifying-path check.

## Presence-neutral learner prose

Do not add Russian statements that a card, lesson or quiz is unavailable.
Preserve the substantive comparison but not a false claim about active
navigation, a published reverse exclusion, or the number of active guards:

- Selected-practice claims: 企 source lines 38–42, 姿 38, 弾 54.
- Absent comparison partners: 傑 50 (卓), 僕 50 (我), 姿 49 (影),
  弾 67 (劾), 志 58 (標), 泣 48 (哀), 滞 57 (渋).
  滑 is a comparison, not a source exclusion.
- Guard-count claims: 酔 47 has only 毒 present; 隠 49 has 被 and 偵;
  飽 47 lacks 充. Do not promise the full EN guard list is active in RU.
- 微 64 must not promise a reverse guard on absent 妙; 宗 56 must teach
  its point without promising the absent ways-arts-and-teachings article.
- Translate the Japanese distinction behind 微 68–71 (*minute*), 廊 58–63
  (*hall*) and 誕 71–74 (*lie*), not a supposed matching Russian homonym.

These source-line references are at the fixed EN target. Preserve other
qualifications and comparisons; no blanket prose deletion is authorized.

## Exact assets and author dispositions

Copy stroke blobs without decoding/re-encoding. Compare both Git blob ID and
raw SHA-256; `strokes/企.json` must retain its source CRLF. The existing
`strokes/*.json -text` attribute prevents Git from normalizing it.

`w42-author-decisions.json` has `batch: "W42"`, `base` equal to the initial
published baseline above, `source` equal to the fixed EN target, and `cards`
with exactly 70 lesson paths. Every card has a nonempty `disposition` and
ordered `sourceHunks` matching the intake (`op`, `acceptedRange`, `targetRange`,
zero-based half-open), each with a nonempty `reason`. Every new kanji also has
`presenceDisposition`; optional `adaptations` explain choices but never override
structure. Corroborate read coverage using returned readable ranges, not just
requested ranges or file hashes.

After the author's commit:

```powershell
python -X utf8 -B tools\validate.py
python -X utf8 -B docs\translation-batches\w42-closure-check.py --revision <full-head> --decisions-revision <full-decisions-head>
```

One independent learner reviewer covers all 30 new lessons and titles and all
41 wrapper placements in complete context. Existing verified prose outside
those deltas is not re-audited. Strokes are checked mechanically. Corrections
go to the same author; the same reviewer rechecks changed/unverified content.
Preserve initial findings, final dispositions and qualifications.

Final learner acceptance binds `acceptedRevision`, `decisionsRevision`,
`reviewerSessionId`, all 70 `reviewedPaths`, all 30 `verifiedAssets` (path to raw
hash), `verdict`, `verdicts`, `findingDispositions`, `qualifications`, and the
relative `report`, `coverage` and `evidence` filenames. The controller pins the
independent report commit before allowing `--ledger`; an unset pin is a failure.

## Adoption and publication

Adopt on actual main containing W40 and W41 if it has landed. Recompute against
that full main SHA; preserve all unrelated runtime bytes and tracking history.
The projected gain is 60 new records plus 40 reconciled records. After W40+W42:
7465 adopted / 6883 current / 582 source-changed / 3584 pending / 2 blocked;
including W41: 7468 / 6886 / 582 / 3581 / 2.

Optional omissions become 910/561 (values/owners), or 913/562 including W41;
exclusion omissions become 119/65. Regenerate the manifest before progress:
the progress reader rejects a stale manifest. Verify
closure with `--ledger`, validator, full tests and budget after the final manifest.
One technical review and final-delta clearance precede serialized publication
by the program coordinator. No assessment block, checkpoint/device/media/release
or ordinary-activation authority is created. W43 is outside this assignment.

## Final independent acceptance binding

The retained reviewer's qualified acceptance binds candidate and decisions
`67b4c96c8c3555eadc218578fb2d6939106226ab`. Its exact independently prepared
LF artifacts are pinned at `8026bfa4d11f3497fc89fcd4d2a84e51809fd03c`.
That is the controller's publication commit of unchanged reviewer bytes, not a
reviewer-authored commit or a merge of the preserved private reviewer branch.
The actual adoption baseline is `0c9efd28ecf60d8d57073b4d973fa5d33bf8357a`;
the initial intake and author-decision anchor remain `de78cd6a7a8e0515dd30f58ca49d7fea9f07b30f`.
Recheck 003 supplies the final dispositions. Earlier NEEDS FIX results and
pending-review author wording remain historical evidence, not current status.
All retained qualifications and the no-device/no-activation/no-release boundary
continue to apply.
