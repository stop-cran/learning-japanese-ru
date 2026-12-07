# W16 independent recheck 003 — 2026-12-07 UTC

**Snapshot:** records commit `a95970cbf8ac82e59d02b668be4da7ad9db0c47e`, compared with `398a434523adabab6d654903688d70893093d476`. Learner commit `c8b70c9c652fee94435c04fa213608f2770ae50b`; base `e050b0a70668a03d048521506613af7f7b25ed3f`; English target `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

The same read-only native reviewer session that wrote [review 001](w16-kanji-independent-review-001.md) and [recheck 002](w16-kanji-independent-recheck-002.md) did this recheck in Auto mode; no model or model family is attributed. It read the commit from the worktree's shared object store before it was pushed. Its scope is the records-only delta from `398a4345` to `a95970cb`: the F6 correction, the 毒 title quotation, the class-scan and global-search counts, and the accuracy of the recheck 002 record. All four verdicts are CLEAN, and it has no finding, so there is no further review round.

## Author disposition

**Optional wording on 索: applied after the recheck.** [Reconciliation](w16-kanji-reconciliation.md) lines 114–115 now say that the target card names every current exclusion and that on 索 the sentence names only 査 and 究, with the other exclusions linked elsewhere on the card. This is wording in the record only; no learner line changes.

**The "Reviewer:" line.** The author's request mentioned dropping a "Reviewer: …" line. That line was a note in the author's local copy, not part of the report the reviewer sent, so the recheck 002 record omits nothing of the report.

**Limits.** The reviewer did not rerun the checker, the tests or the validator at `a95970cb`. The author ran `tools/validate.py` (0 errors) and the 19 W16 closure tests (OK) on that tree before the request, and the acceptance runs cover the final head.

The report follows verbatim. It has no Markdown headings, so none are demoted.

Snapshot: local signed commit `a95970cbf8ac82e59d02b668be4da7ad9db0c47e` (`%G?` = G, key 9D94B9D311BD26A7; not pushed, read from the shared object store); delta from `398a434523adabab6d654903688d70893093d476`; learner `c8b70c9c652fee94435c04fa213608f2770ae50b`; base `e050b0a70668a03d048521506613af7f7b25ed3f`; EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. One commit. `git diff --stat 398a4345 a95970cb` lists 3 files: `w16-kanji-reconciliation.md` (36 lines), `w16-kanji-independent-review-001.md` (11), new `w16-kanji-independent-recheck-002.md` (63 lines). No learner, checker, test or manifest bytes changed (name-only diff checked). No uncommitted changes were included.

Scope: the full diff of both changed records and the full new record; every line reference cited in the disposition, checked at a95970cb (reconciliation 107, 126, 134, 209; review-001 40, 85–92); every count and hit reproduced from immutable blobs (`git ls-tree`/`git cat-file --batch`, CRLF→LF, my own Python, not the author's script); EN d63eadf 張/括/製/索 compared with the "names every current exclusion" claim; review-001 compared with my two earlier reports; the recheck-002 body compared with my saved report and with my own session's sent-message log; time of #7 comment 7474455727 (read-only `gh api`). No temporary worktree was needed; none was created.

Verdicts: correctness CLEAN (no learner change in the delta); coverage CLEAN (the whole delta was read); Russian comprehensibility CLEAN — not applicable to learner text, which is unchanged; records CLEAN.

Findings:
- F6 (minor; records) — resolved.
  (a) Reconciliation 107–115 now says that review 001 first reported F1 and that the replacement report withdrew it. It says the coordinator approved the four edits and pre-ruled a class, that the four lines are not in that class, and that they are kept "as a separately approved synchronization with the target, which names every current exclusion". The wording "made false" is gone. The timing is true: comment 7474455727 was created at 2026-12-07T06:58:55Z, and my withdrawal was sent at 07:13:16Z. The target claim holds. EN 張:61 names all five exclusions. EN 括:44–45 name 結/束/包/囲. EN 製:50 names all seven RU exclusions, plus 創, which is absent in RU. For 索, the EN card links all 13 RU exclusions; see Optional.
  (b) Review-001 line 40 is now "Limits stated in the first report". Lines 85–92 separate the limits correctly:
    - Replacement-report limits: titles not reviewed pairwise exhaustively; old capture not confirmed for the ten kanji; mutation runs and replays not rerun; no app, device or stroke-animation review.
    - First-report limits replaced: the 32→10 live-only readings; whole words now read in full; strokes now checked independently.
    - First-report limits still standing: wrap-card prose checked only as base bytes plus links; quiz-pool behaviour inferred, not run.
  All five first-report limits are accounted for. "Added to those above" is gone.
- Limit "44 lines" (recheck 002) — resolved and withdrawn as recorded. I reproduced reconciliation 126–131 exactly with the stated filter (body lines after front matter, case-insensitive, the six listed substrings, 22 restore cards).
  - 24 lines at c8b70c9c and 28 at base. Case-sensitive: 22 and 26. Whole-file counts are the same.
  - The 28→24 drop is exactly the four pre-ruled distractor lines (per card: 挙 7→6, 揚 6→5, 稚 5→4, 童 2→1). 贈 still matches because its line still says that 層 is absent.
  - 27 body lines name each card's own restored kanji. Counting the front matter as well gives 49, so the stated body boundary matters, and the record gives it.
- Limit "global search filter undocumented" — resolved. Reconciliation 134–140 reproduced exactly: 5,647 files (885 `kanji/`, 4,762 `words/`). The filter is a cohort character plus, case-insensitively, «отсутств», «пока нет» or «нет в этом».
  - The 8 hits are exactly those listed: 献 49, 筋 50, 納 40, 贈 42, 不幸 19, 休日 32, 祝日 31, 結論 21.
  - The 5 extra «вместо» lines without an absence word are exactly those listed: 十 50, 疲 47, 基準 23, 竹 23, 自身 33.
  - Each explanation is true:
    - 筒, 層 and `words/納税` are absent in RU.
    - 献 49 matches only through 身 inside 献身的; its absence wording is about readings.
    - 不幸, 休日, 祝日 and 結論 use the matched words in their ordinary sense.
    - 十 50 has plain 干, as EN 十:45 does; it is byte-unchanged from base, and 干 now exists in RU.
    - 疲, 基準, 竹 and 自身 use «вместо» in its ordinary sense.
  - "The earlier version named only three hits and did not record its filter" — true.
- Optional 毒 quotation — resolved. Reconciliation 209 quotes 毒 «яд; отрава», which equals `title: яд; отрава` in the tree.
- recheck-002 record — accurate; no finding.
  - The disposition (F6 accepted and fixed; title quotation applied; 44 withdrawn; global filter recorded; O4/O5 optional; no learner line changed) matches the diff. Every cited line number matches a95970cb.
  - The body from "Snapshot: RU head" to the end equals my saved report byte for byte after CRLF→LF, including the final newline.
  - About "dropped only the first metadata line 'Reviewer: …'" (author's message only): my session log shows that the message I sent began with "Snapshot: RU head". It had no "Reviewer:" line, so nothing of mine was omitted. The record itself says only "The report follows verbatim", which is true.
  - Line 5 (same native session, Auto mode, no model attributed) is accurate.
- Regressions: none in the changed lines.

Optional:
- Reconciliation 114, "the target, which names every current exclusion", is true of each EN card as a whole. For 索 it is not true of the single target line: EN 索:47 names only 査 and 究, and the other RU exclusions are linked elsewhere on the EN card. EN also links 偵, which RU lacks. RU 索:47 correctly names only 査/究. A wording such as "whose card names…" would be more precise; no action is required.

Limits:
- The delta is documentation only. I did not rerun the checker, the unittest suite or `tools/validate.py` at a95970cb. The recheck-002 runs at 398a4345 cover unchanged learner, checker, test and manifest bytes, but not this commit as a whole.
- The counts come from my own Python over Git objects. They are not an independent proof that no other filter is intended.
- The commit is local and unpushed. GitHub signature verification was not checked; local `%G?` = G.
- Areas outside the delta keep the verdicts and limits of review 001 and recheck 002. No app, device, native or media checks.

English observations: no new ones. The earlier observation stands, not filed: EN d63eadf `kanji/毒.md` and `kanji/害.md` overlap on "harm" with no exclusion on either side.

Model: Auto mode selected the model; I cannot determine which underlying model produced this report.
