# W17 independent recheck 004 — 2026-12-07 UTC

**Snapshot:** records commit `88f9ebb83b58abf70dbadd2e247d07175b11130f`, parent `0ef014d21d231a07f4b8f1bc64ac8e30dfe07a04`; learner commit `f7aa756804d02a7053b5fd8bfb4e3e43444f850c`, unchanged. Base `c53399a1f20d292737f01e397f47ac5fce537ac4`; English target `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

The same read-only native reviewer session did this recheck in Auto mode; no model or model family is attributed. Its scope is the records-only delta from `0ef014d2` to `88f9ebb8`: the R3 fix in the [recheck 002 record](w17-words-independent-recheck-002.md), the new [recheck 003 record](w17-words-independent-recheck-003.md) and the last line of [resolution 002](w17-words-review-resolution-002.md). It compared both embedded reports byte for byte with the arguments its session sent, as its session log records them. All four verdicts are CLEAN, and R3 is resolved.

## Author disposition

**R3: resolved; no further action.** The reviewer also notes that the "7,884 bytes" in the first line of its recheck 002 report is its own figure; the recheck 002 record already says so and keeps it as sent.

**Optional: show each embedded report in a fenced block: adopted after this recheck.** The reports in the recheck 002 and 003 records and the one below now sit in a fenced block opened with four backticks and `text`, so that GitHub no longer drops `<temp>` from recheck 003's Scope or renders the text as Markdown. The bytes inside each fence are unchanged. A script checked that each fence holds exactly the received text, with the one path replaced in the 002 and 003 records and nothing replaced here. The headers that said the reports have no headings to demote now say why the fence is there, and each links this record. The reviewer saw the unfenced form; the fence change was checked by script and by the final self-review, not by a further recheck. The reviewer's description of where a block ends ("to the end of the file, minus one final LF") applies to the unfenced form it read.

**B/R split: unchanged.** The difference stands as [recheck 003](w17-words-independent-recheck-003.md)'s disposition describes it; it changes no conclusion.

**Limits.** As the report says, the reviewer compared the records with its own session log only, reran nothing because no input changed, and did not check push state, CI, the reader or a device.

The report follows as received, in a fenced text block whose fence lines are not part of the text. Nothing is replaced: the report names the two temporary worktree paths that the recheck 002 and 003 records replace, because its findings describe those replacements. They are short scratch directories, since removed, and hold no personal data. The text is 5,834 UTF-8 bytes with LF line ends and no final newline.

````text
W17 recheck 004 report (read-only reviewer):

Snapshot: 88f9ebb83b58abf70dbadd2e247d07175b11130f, a local records-only commit that is not pushed; parent 0ef014d21d231a07f4b8f1bc64ac8e30dfe07a04. Learner bytes are unchanged from f7aa7568. The manifest blob d7e2c85dc… is identical at 0ef014d2 and 88f9ebb8. Base c53399a1; EN target d63eadf (not needed; no Japanese changed). No uncommitted content is included.

Scope:
- Delta: git diff --stat 0ef014d2 88f9ebb8 shows 3 files, 166 insertions and 28 deletions: recheck-002.md (M), recheck-003.md (A) and resolution-002.md (M, 1 line). No learner, manifest, checker or test file changed.
- Read in full at 88f9ebb8: recheck-002.md (99 lines) and recheck-003.md (94 lines).
- Read: the resolution-002 diff, and the intake/candidate statements in the reconciliation (lines 18–23) and in resolution-002 (lines 12–15).
- Byte comparison against my own session log (events.jsonl):
  - My send_session_message arguments are four identical copies each: 7,930 bytes for recheck 002 and 7,880 bytes for recheck 003. Each is UTF-8 with LF line ends and no CR or final newline.
  - The embedded block runs from the report's first line to the end of the file, minus one final LF.
  - I compared that block with sent.replace(path, "[local temporary path]").
- One gh api markdown render of a 3-line test snippet (not record content) was run, to check how GFM shows the embedded text.
- No scripts were rerun: the checker, the tests and validate.py have no input change. No worktree was created. The temporary copies of the sent texts under C:\t were deleted.

Verdicts: correctness CLEAN (no learner delta); coverage CLEAN; Russian comprehensibility CLEAN (no learner delta); records CLEAN.

Findings:
- R3 resolved (records; recheck-002.md:25-99).
  - The block after the header is byte-identical to my sent recheck-002 text, with C:\t\w17s replaced by [local temporary path].
    - The sent text contains that path once and no other local path.
    - Block: 7,943 bytes; SHA-256 of block and of the expected text are both 5598badad0a50f5a….
  - Header claims are true: 7,930 UTF-8 bytes before the replacement, LF line ends, no final newline. Recheck 003 gives this size for the sent text.
  - "7,884 bytes" in the block's first line is my own figure and is kept as sent.
    - Disclosure: my first line itself is 45 bytes, and the text after it is 7,885 bytes. So my R3 sentence ("The header's '7,884 bytes' does not describe the block") was true of the old condensed block, but the figure had come from my own message.
    - The new header handles this correctly.
  - Only the provenance paragraph and the block changed. The Snapshot, scope, R1/R2 dispositions, optional points and Resolution 002 paragraph are byte-unchanged from 0ef014d2.
- Recheck-003.md embedded report: accurate (records; recheck-003.md:21-94).
  - The block is byte-identical to my sent recheck-003 text, with only the Scope worktree path C:\t\w17t replaced.
    - The sent text has that path once.
    - The other placeholder (the R3 quotation) is in my original.
    - Block: 7,893 bytes; SHA-256 79f52d67bd01a1bf… for both.
  - Header claim (7,880 bytes, LF, no final newline) is true.
- Recheck-003.md dispositions: accurate.
  - Snapshot, same-session note and the absence of model attribution, scope and verdicts (CLEAN ×3; records NEEDS FIX for R3) match my report.
  - R3 "accepted and fixed": confirmed above.
  - Stop-list pronouns «ней/нём/них» not adopted, so that the recorded figures stay reproducible: acceptable for an optional point.
  - Intake note "already stated": true.
    - reconciliation:22-23: "the intake and candidate output 001 keep the hashes of the first revision".
    - resolution-002:13-15: the intake and candidate outputs 001/002 describe earlier bytes; the intake's ダブル title and Russian hashes are those of bd72827b; this record applies where they conflict.
  - B/R split: the record's B 26/133 and R 18/52 (81 of 575 guarded) versus my B 25/131, R 20/53 (82 guarded).
    - "Both give 229 rows in B and R together": 26+133+18+52 = 25+131+20+53 = 229. True.
    - "Same counts in every other class, same one-row delta" and "no unguarded pair that is a plausible answer in review 001 and both rechecks" both match my reports.
  - Limits paragraph: matches my report.
- Resolution-002: only the last line changed. "…will be recorded separately." became a link to recheck 003, which is accurate.
- Statuses of earlier findings:
  - F1, F2, F3 resolved; O1, O2, O3, O4, O5 resolved; R1, R2, R3 resolved.
  - O6, O7 optional (not adopted); O8 withdrawn.
  - Recheck-003 optional points: stop-list pronouns optional (declined with reason); intake note resolved (already stated).

Optional:
- Both blocks are embedded as raw Markdown, outside a code fence. Their bytes are exact, but GitHub's rendered view differs.
  - In recheck-003, Scope says "--output <temp>". The GFM sanitizer drops the unknown tag, so the rendered line reads "--output : exit 0". This was checked with gh api markdown on a test snippet.
  - In recheck-002, "*Thema*" renders as italics, which is harmless.
  - Line joins and list nesting also follow Markdown rules.
  - Wrapping each block in a fenced block (```text … ```) would show the received text as is without changing a byte inside the fence. The "as received" claim concerns bytes and stays true either way.

Limits:
- I compared the records with my own session log. I cannot see the bytes as delivered to the author session.
- No learner, checker or test rerun: there are no input changes, and the manifest blob is identical.
- Push state, CI, the reader and the device were not checked.
- The B/R difference is unchanged and not resolved; it was not re-derived here.

Model: cannot be determined; Auto mode selects the model.
````
