# W17 independent recheck 003 — 2026-12-07 UTC

**Snapshot:** records commit `0ef014d21d231a07f4b8f1bc64ac8e30dfe07a04`, learner commit `f7aa756804d02a7053b5fd8bfb4e3e43444f850c`, compared with `8afefeb1df952a473f535d4248631a471c8f1355`. Base `c53399a1f20d292737f01e397f47ac5fce537ac4`; English target `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

The same read-only native reviewer session that wrote [review 001](w17-words-independent-review-001.md) and [recheck 002](w17-words-independent-recheck-002.md) did this recheck in Auto mode; no model or model family is attributed. It read the commits from the worktree's shared object store before they were pushed. Its scope is the delta from `8afefeb1` to `0ef014d2`: the ダブル title and regenerated manifest in `f7aa7568`, [resolution 002](w17-words-review-resolution-002.md), the recheck 002 record, and the record edits for R1 and R2. It reran the checker, the tests, the validator, the budget check, the manifest build and the title-overlap scan. Correctness, coverage and Russian comprehensibility are CLEAN. Records NEEDS FIX for one minor finding, R3, which concerns provenance only.

## Author disposition

**R3 (minor; records): accepted and fixed.** The author's private copy of the recheck 002 report was a condensed rendering, and the record embedded that copy while calling it verbatim. The [recheck 002 record](w17-words-independent-recheck-002.md) now carries the text as received, with one local path replaced. Its header gives the size, 7,930 UTF-8 bytes before the replacement, and says what was corrected. The report below was likewise copied from the message as received, not reconstructed.

**Optional: add «ней», «нём» and «них» to the class O stop list: not adopted.** It would change only counts: the ダブル/下宿 row would leave class O, and the reviewer agrees that the row needs no guard. The [reconciliation](w17-words-reconciliation.md#russian-title-overlap-scan) keeps the stop list the scan used, so its figures stay reproducible.

**Optional: note that the intake payloads describe `bd72827b`: already stated.** The [reconciliation](w17-words-reconciliation.md) says that the intake and candidate output 001 keep the hashes of the first revision. [Resolution 002](w17-words-review-resolution-002.md) says that the intake's ダブル title and Russian hashes are those of `bd72827b`, and that this resolution applies where they conflict.

**B/R split (the reviewer's limit).** The record's figures come from the declared scan script. On the final titles it gives, as guarded and unguarded rows, B 26 and 133 and R 18 and 52, with 81 of the 575 rows guarded. The reviewer's own implementation gives B 25 and 131, R 20 and 53, and 82 guarded. Both give 229 rows in B and R together, the same counts in every other class and the same one-row delta. The split changes no conclusion: the reviewer found no unguarded pair that is a plausible answer, in review 001 and in both rechecks.

**Limits.** As the report says, the reviewer compared the record with its own log only. It fetched no dictionary, because no Japanese changed. It did not reread the other 59 new cards, whose bytes the checker shows unchanged since `0966d09c`, and it did not rerun the mutation campaign or check push state, CI, the reader or a device.

The report follows as received. It sits in a fenced text block, so GitHub shows it as sent instead of rendering it as Markdown; the fence lines are not part of the text. The only change is that one local path, in the Scope section's description of the temporary worktree, is replaced by `[local temporary path]`. The placeholder in R3 is the reviewer's own quotation of the recheck 002 header and is original. Before that replacement the text is 7,880 UTF-8 bytes with LF line ends and no final newline. [Recheck 004](w17-words-independent-recheck-004.md) compared it byte for byte with the reviewer's session log.

````text
W17 recheck 003 report (read-only reviewer):

Snapshot: 0ef014d21d231a07f4b8f1bc64ac8e30dfe07a04 (records head; local, not pushed; branch romanko-microsoft-ru-w17-words-175). Learner bytes = f7aa756804d02a7053b5fd8bfb4e3e43444f850c. Previous recheck 8afefeb1. EN target d63eadf (Git objects only). No uncommitted content included.

Scope:
- Learner delta: git diff --stat 8afefeb1 0ef014d2 = 8 files. Learner: only words/ダブル.md lines 4 and 12 plus manifest.json (4 lines; contentVersion 05f8b67ed543dd8b at f7aa7568 and 0ef014d2). The other 6 files are records. The ダブル blob: bd72827b ff0db824…, 0966d09c 781aff6b…, f7aa7568 d28c8caa…. I read ダブル.md in full against the EN words/ダブル.md (title "double; double bed or room"; RU body line 23).
- Records: w17-words-independent-recheck-002.md (55 lines, read in full); w17-words-review-resolution-002.md (47 lines, read in full); candidate-003 (diffed against 002); the diffs to resolution-001, review-001 and the reconciliation; a grep of docs/translation-batches and words for the old and new ダブル titles.
- Scripts, run in a temporary detached worktree [local temporary path] at 0ef014d2 (removed with --force and pruned):
  - w17-closure-check.py --revision f7aa7568 --output <temp>: exit 0; wrap 16, restore 3, author 60, errors []. Output byte-identical to the committed candidate-003 (SHA-256 614756BC…49B7E2).
  - unittest tools.test_w17_closure: 17 OK, exit 0. unittest discover: 234 OK, exit 0.
  - validate.py: 0 errors, exit 0.
  - check_content_budget: exit 0. Files 6631, entries 6640, retained 19,601,090 B (8 B less than at 8afefeb1, which is right: «в отеле»→«с ней» = −4 B ×2), inflated 19,619,254 B, local zip 9,753,141 B.
  - build_manifest: 6622 files, version 05f8b67ed543dd8b; no diff.
  - The checker and test-file hashes are unchanged (FEF7F4D6…, 6463507B…).
- Overlap rescan: my own implementation of the declared rule, over 4,822 word titles at 0966d09c and f7aa7568.
- Provenance: I compared the report embedded in recheck-002.md with the send_session_message arguments recorded in my own session log.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN; records NEEDS FIX (minor, R3 only).

Findings:
- R3; minor; records; w17-words-independent-recheck-002.md (header claim and embedded report)
  - Defect: the header says my report "follows verbatim", with one path replaced by "[local temporary path]". The block is instead a condensed re-rendering of what my session sent.
  - Examples. Sent «local, not pushed»; the record has "local, unpushed". The sent Scope is bulleted ("- Diffs:\n  - 8aed8823..0966d09c changes only 7 words/ files (9 insertions, 9 deletions)…"); the record has "(9+/9-)". The record also has "Total 2A+1R+6O", "!=", "vs", "16,25" for "16 and 25", "..." for "…", and paragraphs instead of bullets.
  - Size: the sent text is 7,930 UTF-8 bytes; the block is 7,224 bytes. The header's "7,884 bytes" does not describe the block.
  - Content check: every «» quote, hash, number, finding, status, verdict, optional point and limit is equivalent. Nothing is added, dropped or misattributed.
  - Consequence: only the provenance claim ("verbatim") is false.
  - Fix: either replace the block with the sent text (path redacted) and recompute its size, or label it "condensed rendering, content-equivalent" and correct the byte figure.
  - Evidence: my session log of the send. The condensed phrasings do not occur in it before I read the record.
  - Confidence: high against what my session sent. I cannot see the bytes the author session received.

Status of previous findings:
- F1 (めまい:16), F2 (列島:18), F3 (テーマ:27): resolved; unchanged since recheck 002. The learner delta touches only ダブル.
- O1, O2, O3, O5: resolved; unchanged.
- O4: resolved.
  - ダブル:4/12 now read «двойной; двуспальная кровать или номер с ней». This matches EN "double; double bed or room" and body line 23 «…двуспальной кровати или номера с ней».
  - «ней» refers to «кровать» inside the same ;-segment, so the label is grammatical and self-contained.
  - Line 35 is unchanged; that optional part was not adopted, which is acceptable.
- O6, O7: optional (not adopted; reasons in resolution-001).
- O8: withdrawn.
- R1: resolved. Resolution-001 links w17-words-reconciliation.md#russian-title-overlap-scan; the heading "### Russian-title overlap scan" is at reconciliation:74.
- R2: resolved. Resolution-001 states that 544093d29f75ebd7 is committed in 8afefeb1 and that 0966d09c keeps ac7be2dbde03ab8d. f7aa7568 commits its own regenerated manifest, 05f8b67ed543dd8b, which build_manifest reproduces with no diff.
- Optional points from recheck 002, all adopted and verified:
  - The ダブル title is adopted (see O4).
  - The review-001 O1–O4 wordings now match my initial report verbatim: O1 «а не собирайте его из онных чтений кандзи»; O2 «к говорящему или к его людям/кругу»; O3 «защитная штора (часто рольставня)»; O4 «номер с двуспальной кроватью» plus the optional line-35 note.
  - The caveat «CLEAN is not a native-speaker certification…» is faithful.
  - The O3 credit is added.
  - The class O stop list is recorded verbatim at reconciliation:90–92.

Overlap and the new O row:
- My rescan: 574 → 575 pairs, 0 conflicts. S 11, SA 5, SE 2, A 8 guarded / 5 unguarded, and O 11 / 303 → 304 all match the record.
- The only delta is the added row ダブル/下宿: class O, unguarded, no distractor. No row was removed or changed.
- The only titles containing «ней» are ダブル and 下宿 («съёмная комната; проживание в ней»). A rented room or lodging is not a correct answer for a double bed or room, and the reverse is also false. The class O classing is correct, and no guard is needed.
- These reconciliation statements are accurate: 575/81/494, the O row 11/304, and the note at reconciliation:176–177 (that 303 is the count before).
- Resolution-002 claims verified:
  - lines 8–15: the learner change is only ダブル 4/12 plus the manifest, and candidate-003 differs from 002 only in revision and the ダブル ruRaw (781aff6b… → d28c8caa…);
  - the R1, R2 and O4 rows;
  - overlap lines 29–35 (S/SA/SE/A/B/R unchanged);
  - validation lines 39–45;
  - line 47 (the reviewer's recheck will be recorded separately).
- The dispositions in recheck-002.md are accurate.

Optional:
- Adding «ней» (and «нём», «них») to the class O stop list would keep pronoun-only shares out of class O. This only affects the counts.
- w17-words-intake.json:2466 still holds the bd72827b ダブル title «…или номер» and ruSha256 ff0db824…. That is consistent if it is a historical intake payload, and candidate-003 holds the current d28c8caa…. A one-line note that intake payloads describe the bd72827b authoring could prevent misreading. I did not check whether any record calls the intake current.

Limits:
- My B/R split differs from the record's (mine: B 25/131, R 20/53, guarded 82; record: B 26/133, R 18/52, guarded 81). This comes from my reading of the B/R details. The class totals listed above and the one-row delta match.
- R3 compares against my own log only.
- No dictionary fetch in this round, because no Japanese changed. The other 59 new cards were not reread: the checker shows their ruRaw unchanged since 0966d09c.
- I did not rerun the test mutation campaign; the checker and tests are byte-identical.
- I did not check push state, CI, or the reader or device.
- I make no native-speaker or learning-effectiveness claim.

Model: cannot be determined; Auto mode selects the model.
````
