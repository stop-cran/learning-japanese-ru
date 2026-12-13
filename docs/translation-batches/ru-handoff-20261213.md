# Russian translation handoff, 2026-12-13

This record lets another machine, person or session continue the Russian completion
program without the original coordinator's local session history. It does not replace
the execution tracker [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7),
the wave issues or the per-wave records in this directory, which remain authoritative.
The [2026-11-25 handoff](ru-handoff-20261125.md) is historical context: its snapshot and
work in flight predate the current program on English `d63eadf`.

## Roles

- **Owner**: decides scope, approvals and anything gated (media, devices, release).
- **Coordinator**: runs the program with write access as `stop-cran`. It alone files wave
  issues, rules on guards and exceptions, pushes and fast-forwards branches, publishes PRs
  and posts #7 closeouts.
- **Wave controller**: one per wave. It runs intake, tooling, author and reviewer
  dispatch, adoption and evidence, and sends the coordinator requests (issue bodies,
  rulings, publication). Wave records call the coordinator "the parent".
- **Author and reviewers**: one author and at most one reviewer at a time per lane. They
  never push.

## Snapshot

Written 2026-12-13 at about 13:00Z, while the last three waves of this run were still in
progress; check #7 and the wave issues for anything later.

- Russian `main`: `d63d88111ac12a029980c243d4ed2ace71508ee2` (W52, PR #255). All waves
  through W53, plus W55, are merged. W54, W57 and W59 are in flight (below). W56 and W58
  were never started; so far card waves have even numbers and grammar waves odd ones.
- English source: fixed at `d63eadfadc0f2615c8266870c5c8a3d61ddf273f` (11,051 runtime
  objects per `docs/translation-progress.json`). English `main` has moved on; that drift
  is post-target follow-up work.
- `docs/translation-progress.json` at that main (content version `ef8710fe9c231be5`):
  7,841 adopted objects = 7,410 reviewed-current + 431 source-changed; 3,208 pending;
  2 reviewed drafts runtime-blocked (Pilot B listening).
- Grammar/articles in Russian: 32 of 119 sets, 1,085 of 3,539 exercises, 24 of 84
  articles.

| Family | Reviewed-current | Source-changed | Pending | Blocked |
|---|---:|---:|---:|---:|
| words | 4,765 | 283 | 656 | 0 |
| kanji | 1,207 | 148 | 613 | 0 |
| strokes | 1,355 | 0 | 613 | 0 |
| grammar sets | 32 | 0 | 87 | 0 |
| articles | 24 | 0 | 60 | 0 |
| counters | 22 | 0 | 118 | 0 |
| scenes | 2 | 0 | 305 | 0 |
| images | 3 | 0 | 503 | 0 |
| listening / listening tasks | 0 | 0 | 35 / 39 | 1 / 1 |
| audio / task audio / task images | 0 | 0 | 36 / 128 / 11 | 0 |
| reading / curriculum | 0 | 0 | 3 / 1 | 0 |

The Android app is unchanged by this run; ordinary Russian entry stays disabled until
the release gate. Separate open RU issue
[#207](https://github.com/stop-cran/learning-japanese-ru/issues/207) (writing-system
series) is post-target follow-up outside these counts.

## Where the durable records are

| Record | What it holds |
|---|---|
| [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7) | Execution tracker: rulings and every wave's closeout comment. |
| [#4](https://github.com/stop-cran/learning-japanese-ru/issues/4) | Roadmap and dependencies. |
| One issue per wave | Scope and acceptance criteria; closed by the wave's PR (`Closes #N`). |
| `docs/translation-batches/w<N>-*` | Per-wave scope/freeze records, author notes, learner reviews and rechecks, technical reviews, adoption verification, receipts. |
| `docs/translation-batches/w<N>-closure-check.py` | Per-wave frozen closure checker (tests in `tools/test_w<N>_closure.py`). Never edit an earlier wave's checker; add a new one per wave. |
| `docs/translation-progress.json`, `docs/translation-tracking.json`, `docs/translation-ledger.json` | Generated accounting (`tools/translation_progress.py`), source/RU bindings and the omission/exclusion/reading ledger. |
| [`en-source-review-candidates.md`](en-source-review-candidates.md) | Unadjudicated English-source observations collected by the waves, for the owner's review after translation. |

The original coordinator also kept private evidence (tool-return bindings, intake
measurement JSON, scratch scripts) on its own machine. None of it is needed to continue:
accepted decisions and published bytes are in the repository, #7 and the wave issues,
and intake measurements must be recomputed on the then-current `main` anyway.

## Owner decisions and coordinator rulings in force

Follow the links for the exact wording.

- **Owner**, [#7 7417096606](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7417096606),
  2026-12-04:
  - The completion target is the immutable English commit `d63eadf`; later English
    changes are tracked separately.
  - Work happens in separate app-managed worktrees through native app sessions, not
    spawned CLI processes.
  - PRs may be opened and merged after required checks and reviews.
  - Paid media, personal-device actions and ordinary Russian release/default activation
    need separate approval.
  - English-content concerns are notes for owner review after translation; do not file
    new English work items now. This program does not edit English content.
- **Owner**, [#7 7651748470](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7651748470),
  2026-12-12:
  - Paired grammar waves of up to about 60–65 exercises (whole sets only).
  - Mechanical card cohorts of up to about 80–100 objects; prose-heavy cohorts stay at
    about 50–60.
  - Two concurrent lanes (card, grammar/article), each with one author and at most one
    reviewer, and disjoint runtime paths.
  - Serialized publication: the later lane re-adopts on actual `main`, regenerates the
    shared accounting and gets technical clearance of that head.
  - Learner acceptance carries forward only through exact learner-byte bindings.
  - That ruling also kept English notes private. They were published on 2026-12-13 under
    the owner's wrap-up instruction (see the notes file).
- **Coordinator**, [#195 7570718913](https://github.com/stop-cran/learning-japanese-ru/issues/195#issuecomment-7570718913)
  (W27, 2026-12-10; applied to later units):
  - An answer-bearing hint span may be removed, or a missing lexical span added, only as
    a recorded, checker-enforced span-membership deviation backed by an independent
    finding.
  - Prompts, keys, options, accepted answers, labels and IDs never change.
- **Coordinator**, [#7 7467321932](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7467321932)
  (W15) and [#7 7474455727](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7474455727)
  (W16):
  - Conservative Russian-only quiz guards for reviewer-named overlaps.
  - Minimal, true, source-faithful edits for exclusion statements made stale by
    restorations.
- **Owner-directed, scoped to W30**,
  [#7 7616485772](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7616485772)
  (2026-12-11): after a review-round stop, extra review covered only regenerated or
  still-unverified material. Cite it only as precedent.

## Wave process as practised (W38–W59)

1. **Intake** (read-only):
   - Pick one unit within the size bounds, disjoint from the other lane's paths and from
     reservations.
   - Measure the conditional accounting, the owners (existing cards/articles whose
     links or presence prose change), omissions and restorations.
   - The coordinator verifies the selection from actual bytes and files the wave issue
     (LF body).
2. **Author** (one per lane, own worktree and branch):
   - Freeze the scope in a new `w<N>` record and closure checker, then author the
     Russian bytes.
   - Japanese text, readings, IDs, keys, options and licences stay as in the pinned
     source unless a separately evidenced and approved correction is recorded.
3. **Independent learner review**:
   - One retained read-only reviewer, in serial slices for large units.
   - The author fixes findings, and the same reviewer rechecks the changed bytes.
   - The coordinator rules on every proposed exception or guard, with exact values only.
4. **Adoption on actual main**: merge current `main`, regenerate progress, tracking and
   manifest, and run the closure checker in ledger mode on the real adoption merge.
5. **One technical review** of the adoption tree, then a final-delta clearance for any
   later record-only commits.
6. **Publication** by the coordinator (see below): signed commits, pre-push checks, a PR
   with `Closes #N`, green CI, merge with `--match-head-commit`, post-merge verification.
7. **Closeout comment** on #7 (LF, read back byte-equal).

Gates between lanes:
- A successor's author starts after its predecessor's learner acceptance.
- Its learner review starts after the predecessor's technical clearance.
- Its adoption starts after the predecessor merges.
- Publication is strictly serial.

## Standing content rules learned in the waves

- Strokes are byte copies of the pinned English stroke files (raw-equal check).
- A Russian-only `quiz_exclusions` guard needs four things:
  - an exact-value coordinator approval;
  - a single-value registry entry in the wave checker;
  - a mutation test that fails without it;
  - a same-reviewer recheck.

  Guards protect Russian labels; they do not claim Japanese synonymy. The app treats
  exclusions symmetrically.
- Exact repeats of a kanji card title are not allowed.
- Links to targets that are not yet present are flattened to plain text and recorded as
  omissions in the ledger; the wave that adds the target restores them. Presence prose
  ("see the lesson …") is neutralized while the target is absent.
- Grammar vocabulary: never run `tools/grammar_vocabulary.py init` on adapted sets. Use
  `apply --proposal <reviewed proposal> --require-complete`, then
  `check --require-complete`.
- Fixed authored exercise order and article worked examples are recorded as limitations,
  not silently "fixed". Answer-bearing hints follow the #195 rule.
- The app strips `#fragment` from links and the validator skips bare fragments. Waves
  that keep fragments enforce them with their own slug check (repository navigation
  integrity only).
- Public bodies and records: UTF-8, LF, no BOM, no local filesystem paths, no assessment
  block.

## In-flight state at this handoff

Each in-flight wave has a signed backup branch and a WIP comment on its issue. The branch
is a ref, not a PR, and is fast-forwarded as checkpoints land. Backup branches are
fast-forward only: never force-push, amend or rewrite pushed commits. Until a wave
merges, nobody else edits its runtime paths.

Heads at writing: W54 `8607e11e`, W57 `749dd233`, W59 `f3d55d38`.

| Wave | Issue | Branch | Stage at writing | Remaining steps |
|---|---|---|---|---|
| W54 card lane: 21 N1 kanji incl. 訳, 21 strokes, 21 words, 37 owners (100 objects) | [#252](https://github.com/stop-cran/learning-japanese-ru/issues/252) | `romanko-microsoft-w54-card-lane-intake` | Author candidate reviewed; the learner asked for 20 Russian-only quiz guards, all approved with exact values (listed on #252) | apply guards, same-reviewer recheck, adopt on actual main, technical review, publish, closeout, `words/訳.md` handback |
| W57 grammar lane: hearsay, naming and topic frames (61 exercises, one article, one owner wrapper) | [#251](https://github.com/stop-cran/learning-japanese-ru/issues/251) | `romanko-microsoft-w57-grammar-lane-intake` | Learner slice 1 corrected; slice 2 findings being corrected; the hanami-meaning question was adjudicated (key kept) | recheck, slice 3, seal, adopt, technical review, publish, closeout |
| W59 grammar lane: degree/polarity, means/scope, ずつ (64 exercises), the whole quantity article, and five wrapper restorations in two owner articles | [#254](https://github.com/stop-cran/learning-japanese-ru/issues/254) | `romanko-microsoft-w59-grammar-lane-intake` | Scope freeze and tooling committed; no Russian runtime bytes yet | author after W57 learner acceptance; learner review after W57 technical clearance; adopt after W57 merges; technical review; publish; closeout |

Entry points, each on its own branch:
- W54: `docs/translation-batches/w54-controller-preflight-001.json`,
  `w54-tooling-contract.md` and `w54-reconciliation.md`.
- W57: `w57-execution-checkpoint.md`.
- W59: `w59-handoff.md`.

**Taking over an in-flight wave.**
- Check that its latest issue comment releases it to a new coordinator; if none does, ask
  on #7.
- Then post a claim comment on the wave issue and continue from the branch's actual
  remote head.
- The retained author and reviewer sessions cannot be resumed on another machine. A
  substitute author or reviewer needs an explicit coordinator decision, recorded on the
  wave issue, before review continues; never substitute one silently.

## Reservations and handbacks

- **Formal-noun reservation** (for the grammar unit below): `kanji/事.md`, `kanji/程.md`,
  `words/訳.md`, and these `words/` files (`.md`): おかげ かぎり くらい こと ころ ため
  だけ つもり はず ばかり ほか まま 場合 望む 気付く 証明 重要. No other wave may edit
  these paths, except W54's temporary ownership of `words/訳.md`.
- **訳 handback**:
  - W54 adds `kanji/訳.md` and `strokes/訳.json` and temporarily owns `words/訳.md` as
    the 訳 card-closure precursor.
  - After W54 merges, its #7 closeout and committed records give the merge commit and
    the exact `words/訳.md` bytes.
  - The formal wave starts from those bytes. It treats `kanji/訳.md` as an owner too,
    and restores the two recorded omissions to `articles/koto-wake-and-formal-nouns.md`
    (from `kanji/訳.md` and `words/訳.md`).

## Next work queue

Further waves need the owner's go-ahead: W59 is the last wave of this run. Recompute
every cohort on the then-current `main` before execution; the lists below are measured
recommendations, not frozen scopes or accepted Russian bytes.

### Card lane

After W54, 2,220 card objects remain: 727 kanji lessons, 901 word lessons and 592
strokes. The W54 intake estimates 31–38 further card waves. Cohorts of about 100 objects
include already-current owners, so each wave retires fewer than 100 frontier objects; #7
also gives a prose-object floor of about 29.

The next three measured cohorts each have about 100 objects and no lane or reservation
intersections:

1. Kanji 匠 唄 岳 峡 惨 措 敏 暫 核 浄 矢 矯 祉 禅 肢 藻 該 逐 隔 (+ strokes); words 四肢
   子守唄 山岳 師匠 座禅 措置 敏感 核 浄化 海峡 海藻 矯正 禅 福祉 藻 該当 逐一; 45
   existing owners.
2. Kanji 伎 佳 侯 后 呉 嚇 堕 嫡 屯 崇 廷 憾 戒 枢 款 殖 没 洞 津 洪 浜 涯 炉 班 疾 痴
   租 秩 箇 胴 託 賄 賓 賜 迅 (+ strokes); words 主賓 収賄 崇拝 歌舞伎 法廷 生涯 胴 胴体
   警戒 賄う 迅速 音痴; 18 owners.
3. Kanji 仁 仙 佐 偽 勲 即 坑 墳 壮 妃 妊 娠 宰 己 帥 庸 彩 忠 恭 憤 抹 拷 摂 擬 朴 棟
   泰 爵 窃 繊 罷 聖 肺 舶 菌 藩 軌 軸 辱 (+ strokes); words 年賀状 恭しい 摂る 摂取 棟
   病棟 神聖 窃盗 聖書 舶来 船舶; 11 owners.

The tail is word-heavy, so keep measuring word-led alternatives. Source-changed cards
(English changed between the old and the pinned source) are reconciled as whole cards.

### Grammar/article lane

After W55, W57 and W59, 83 sets (2,329 exercises) and 58 articles remain. Next units, in
this order:

1. **Formal nouns** (causes, time, conditions): 63 exercises and the whole 1,750-line
   `articles/koto-wake-and-formal-nouns.md`, only after the W54 訳 precursor has merged.
   - The precursor route is decided and implemented by W54.
   - The rest is the W55 intake's recommended shape and still needs a coordinator ruling
     at handoff:
     - one author;
     - one retained reviewer working seven serial slices (article lines 1–294, 295–544,
       545–839, 840–1117, 1118–1383, 1384–1678, 1679–1750) plus a whole-unit seal;
     - one whole acceptance.
   - The 20 source exercises without a `vocabulary` key need either an explicit,
     checker-enforced absent→empty projection for exactly those IDs, or a separately
     approved tool decision. Eight of them are the time set's `tabi-*`/`occasion-*`
     items.
2. **Quantity scope**: 52 exercises. It reuses the whole quantity article accepted in
   W59 and restores only now-true presence prose. Do not pad it to 60.
3. **Feelings/manner**: 64 exercises, a 253-line article, 23 card links and seven
   extra-correct branches.

### Other families and closure

- Counters, scenes and images, reading units and the curriculum have no intake yet.
- Listening passages, tasks and their audio stay out of runtime until an exact-package
  publication approval exists. Two reviewed drafts are runtime-blocked; see
  [PILOT-B](../PILOT-B.md).
- After the content families: a closure wave for stale optional links and remaining
  restorations, then a whole-target completion verification against the criteria in the
  roadmap.

### Integration and release (owner-gated)

- Android:
  - [#28](https://github.com/stop-cran/kanji-cards-android/issues/28) localization;
  - [#127](https://github.com/stop-cran/kanji-cards-android/issues/127) language/source
    selection;
  - [#147](https://github.com/stop-cran/kanji-cards-android/issues/147) fonts: CI is
    red, and the owner has yet to choose between extending the font subset and revising
    card content. The English N1 coordinator treats it as deferred until the English
    content is final.
- English:
  - [#61](https://github.com/stop-cran/learning-japanese/issues/61) source contract;
  - [#62](https://github.com/stop-cran/learning-japanese/issues/62) inherited
    corrections.
- Paid media, device acceptance and ordinary Russian activation need explicit owner
  approval.

## Resuming on another machine

1. Install Git, Python 3.12, the GitHub CLI and GnuPG. Clone this repository and, for
   reading only, the English source at `d63eadf`. Run `pip install -r requirements.txt`.
2. Run the baseline checks (the CI job):

   ```text
   python -m unittest discover -s tools -p "test_*.py"
   python tools/validate.py
   python tools/check_content_budget.py
   python tools/build_manifest.py
   git diff --exit-code manifest.json
   ```

3. **Account and signing.** Publication, issues and comments are done as `stop-cran`:
   - Run `gh auth login`. With several accounts, use `gh auth switch --user stop-cran`,
     or pass `gh auth token --user stop-cran` into `GH_TOKEN` for a single command
     without printing it.
   - Program commits use a repository-local identity: `git config user.name stop-cran`
     plus that account's commit e-mail.
   - Every commit in a published PR must be signed so that GitHub shows it as verified.
     This needs the owner: either the owner supplies the existing key (fingerprint ending
     `9D94B9D311BD26A7`), or a new public key is added to `stop-cran`. Then set
     `user.signingkey`.
   - Without `stop-cran` access, a taker can prepare signed branches but cannot publish.
   - Sessions signed in with an account that lacks write access here cannot push or
     write issues; the coordinator does those writes.
4. **Isolation.** Other sessions, including English N1 authoring, work on these
   repositories at the same time.
   - Use a fresh worktree and branch per wave: an app-managed worktree session where
     available, as the 2026-12-04 decision prefers.
   - Never reset or reuse another session's checkout.
   - Fetch `main` immediately before adoption and again before merging.
5. **Pre-push checklist:**
   - `main` is unchanged and is an ancestor of the head;
   - every commit in `main..head` is signed;
   - runtime paths are blob-equal to the learner-accepted revision;
   - strokes are raw-equal to English `d63eadf`;
   - blobs introduced by the PR contain no local paths. Scan only the introduced blobs,
     because some historical batch records predate this rule. Investigate each hit:
     a scan report that merely names a pattern it searched for is not a path.
   - the PR body is LF with `Closes #N`.

   After merging, verify the tree and parents, that the issue is closed and that `main`
   CI is green, then post the #7 closeout.
6. **Starting the next wave**, once the owner authorizes further waves on #7:
   - Re-read this file, #7's latest closeouts and the latest wave records in this
     directory.
   - Run a read-only intake for the next unit above and file its issue.
   - Follow the wave process.

## Not done and unverified

- W54, W57 and W59 were unfinished when this was written (see above).
- Program-level qualifications stand: `checkpointReady: false` and
  `targetChangedDuringBatch: true` in the progress report, plus the unreconciled
  guidance entries noted in recent closeouts.
- Reviews are bounded learner and technical acceptances. There is no device,
  native-speaker, actual-reader, media, learning-effectiveness or release acceptance.
- English-source observations are unadjudicated candidates only.
- Cohort lists and wave-count estimates are intake measurements, not commitments;
  recompute them before use.
