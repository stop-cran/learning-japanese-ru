# W24 independent recheck 003 — 2026-12-09 UTC

**Snapshot:** records commit `9afdbe9e946eb00e2e68ecd3c4b524d96f435dca`. Its parent is the learner revision
`af8b53d7e8f6a987fe9ce57e58093203bf644378`, which resolves reviews 001 and 002 on the reviewed snapshot
`b0c2c9022ff88cc2cdad0a40fffc9ce104b5e555`. Base `3a3d151eadcd1e59e06877a29e774dbd1b3a6c6a`; English target
`d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. Both commits were pushed before the request.

The same read-only native reviewer session that wrote [review record 001](w24-independent-review-001.md) and
[review record 002](w24-independent-review-002.md) (“W24 independent review”) did this recheck in Auto mode; no model
or model family is attributed. The request was sent after `9afdbe9e` was pushed (commit time 2026-12-09T01:45:13Z), and the report returned at
about 01:55Z. Its scope is the seven revised lessons (稿, 原稿, 垣, 塊, 墨, 卑, 荘), the [resolution](w24-review-resolution-001.md),
the [reconciliation](w24-mixed-reconciliation.md) changes, both review records with their embedded report bodies,
candidate outputs 001 and [002](w24-closure-candidate-002.json), the unchanged historical records and the manifest.
The rest of the prior 60-card and 31-card-closure review carries forward; it was not read again. Correctness,
coverage and Russian comprehensibility are CLEAN; records needed one fix (F4). F2, F3 and the records finding of
review 002 are resolved; F1, O2 and O3 were applied, and O1, O4 and O5 keep their dispositions. A [superseding message](#superseding-message)
from the same reviewer keeps these verdicts and adds its reproduction evidence.

## Author disposition

**F2, F3, the review 002 records finding, F1, O2, O3, O4 and O5: resolved or kept as the report states; no further
action.**

**F4 (resolution table row split across two lines): fixed in the resolution.** In
[the resolution](w24-review-resolution-001.md), the “Records” row now stays on one physical line: “links this” and
“record.” are joined by a space, and no other byte of that row changes. Both available renderers reproduced the defect
before the fix and show the intended table after it: `markdown-it-py` 4.2.0 with tables enabled and Python-Markdown 3.11
with the `tables` extension each gave 11 table rows before and 10 after (header plus nine findings), every row
with four non-empty cells. GitHub's renderer was not checked.

**Optional O1 evidence: applied.** The O1 evidence cell in the resolution now gives report 1's three grounds: a gloss
that differs from a title abbreviates it (低 at 侵 line 50), 創 line 56 glosses the radical 刀 rather than the separate
word 刀, and the remaining neighbours (墓, 旧, 寮, 鏡, 豆, 琴) have no Russian card. The no-change disposition stands.

Both changes, and a closing paragraph in the resolution that now links this record, touch only the resolution
record. No learner byte, front matter, checker, test or generated file changes, so the checker output on the new head
equals candidate 002 apart from its revision.

**After this recheck.** The commit with this record and the two resolution fixes, the acceptance commit (ledger
records, the reviewed-source record and the progress report) and the commit with closure-final, author validation 002
and the reconciliation's acceptance text add only records and generated data on top of `9afdbe9e`; no learner byte
changes. They are checked by the W24 checker with `--ledger`, the tests, the validator and the final self-review, not
by a further independent recheck.

**Limits.** As the report says:

- Not rerun by the reviewer: the full 360-test suite, mutation campaign 001, the W8–W23 historical replays and the
  archive budget.
- The table layout was reproduced with local renderers, not in GitHub's interface.
- The four Russian-only conservative guards (皇子 [息子], 冠 [国王], 上旬 [開始], 初旬 [開始]) remain UNVERIFIED as to
  necessity; the earlier source, device, reader, native-speaker and learning-effectiveness limits remain.
- Ledger acceptance and closure-final were not yet supplied and were not checked by the reviewer.

## Verbatim report

The report follows as received, in a fenced text block whose fence lines are not part of the text. It contains no
local filesystem path other than the reviewer's own `[local temporary path]` placeholder, so nothing is replaced. The
text is 7,521 UTF-8 bytes with LF line ends, including one final LF that the message itself did not carry,
SHA-256 `db0d8d68d0f77915bd07c3c4121d22e000571c35ae12cb2efe0da43cda5197c1`. The message itself is 7,520 bytes, SHA-256 `956d5db23d80c7bef9a4d3124580264cef4e0ac3d1157513e0dd9bb9e2b473b2`.

````text
Snapshot: RU 9afdbe9e946eb00e2e68ecd3c4b524d96f435dca; previously reviewed b0c2c9022ff88cc2cdad0a40fffc9ce104b5e555; program base 3a3d151eadcd1e59e06877a29e774dbd1b3a6c6a; fixed EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f. No uncommitted content inputs. Revised learner commit: af8b53d7e8f6a987fe9ce57e58093203bf644378.

Scope: Read the complete seven-card learner diff, the full revised 稿 and 原稿 cards, all changed quoting lines with context, the reconciliation changes, the complete resolution record and both review-record summaries. Compared all three embedded report bodies with the actual outgoing message arguments in this session's execution records, not merely with a saved draft or the author's supplied hashes. Checked both candidate outputs, preserved historical records, metadata/link invariants and manifest. This is a bounded recheck: the unchanged portions of the prior 60-card/31-card-closure review and its source evidence carry forward; I did not reread the entire corpus.

Verdicts: correctness CLEAN in the revised scope; coverage CLEAN; Russian comprehensibility CLEAN; records NEEDS FIX for F4, a low-severity table-layout defect only. The substantive F2 record correction is resolved. No remaining substantive learner-content defect was identified in this recheck.

Findings and dispositions:
- F2 — resolved. kanji/稿.md:48 no longer assigns the duplicate meaning «копия» to 稿/原稿. It separates the publishing meanings of English “copy” and “contribution” from copying/donating and identifies the unchanged 写/献 exclusions as conservative, not proven Russian synonyms. Line 23 remains consistent with «текст для набора». This resolves the reported defect without requiring a quiz-field change; it does not establish that these conservative exclusions are necessary.
- F3 — resolved. kanji/稿.md:34 now separates the “usually written using kana alone” label from the dictionary's kanji spelling 藁. The source-only わら disposition and the qualification «здесь не подтверждено» remain, without an assertion that the word can never exist. This matches the previously read complete JMdict 1562710 entry.
- F1 — optional, applied. words/原稿.md:31 drops the unnecessary «вклад или пожертвование» contrast and describes a text sent or commissioned for publication. No meaning regression found.
- O2 — optional, applied. words/原稿.md:27 explicitly limits コピー to its «копия; копировать» sense instead of ruling out its other dictionary senses.
- O3 — optional, applied and extended. Only ASCII quotation marks were added at 稿:23, 垣:23, 塊:23, 墨:23, 卑:23/48 and 荘:49/50/52/54. Removing those added marks reproduces the old lines exactly, including their Russian translations: no semantic change.
- O1 — no change needed remains the correct disposition. O4 and O5 may remain kept: 王冠:15 already explains the bottle cap, and the target also leaves 謙虚な unlinked in 威張る:29.
- The reconciliation's new revision paragraph and revised “Explanations adapted for Russian” section accurately distinguish the original candidate from the fixes and acknowledge the English-only comparison reported in F2. Its substantive record finding is resolved.

F4; low; records/rendering; docs/translation-batches/w24-review-resolution-001.md:28–29; unresolved; high confidence.
The “Records” disposition is split across a physical newline inside a Markdown table row. The existing Markdown renderer, with table parsing enabled, produces one “Records” row with an empty Evidence cell, then a spurious row beginning “record. A new 稿 row…”, whose Status cell contains the evidence citation. The committed table has 11 rendered rows including its header; joining “links this” and “record.” in memory produces the intended 10 rows and restores the Evidence cell. Fix: keep that table row on one physical line (or use an explicit HTML break inside its cell). This is a documentation-layout issue, not a new learner-content defect or a reason to redo semantic review.

Records and provenance:
- Candidate 002 differs from candidate 001 at exactly eight JSON paths: /revision and /records/<path>/ruRaw for kanji/卑.md, 垣.md, 塊.md, 墨.md, 稿.md, 荘.md and words/原稿.md. Its revision is af8b53d7e8f6a987fe9ce57e58093203bf644378; every recorded ruRaw agrees with 9afdbe9e, whose learner bytes are identical.
- A fresh checker run on 9afdbe9e reproduces candidate 002 except for /revision. All seven front matters are byte-unchanged; exact link multisets are unchanged (稿's explanatory list reorders links). Titles, examples and quiz fields do not change. The prior title-scan counts therefore carry forward; no new semantic scan is claimed.
- The checker, its tests, status register, candidate 001, intake, mutation sites and author validation 001 are byte-identical to b0c2c902. The ledger is also unchanged. Their historical scope is explicitly retained in the resolution.
- All three embedded texts match what I actually sent after LF normalization and exactly one terminal LF. The supplied lengths and SHA-256 values are correct:
  Report 1: 8,351 bytes; b1f6bd0717c07d449b838d1c5e6839213bad6b677b1e3c6295f5af49c4233fa7.
  Correction: 366 bytes; 61143e9ee813195531f3905b6f3fce06c37a9896963b30569488a4609401f130.
  Report 2: 10,650 bytes; db1b8841c47f19a3a211ae9e9ed7971e183b4f948313f4417ef3498d9b2b7b67.
  These are normalized message-body hashes, not wrapper, network or Markdown-file hashes. The first report's earlier scratch draft differs from its actual send; the committed verbatim body correctly matches the send. Decoding the displayed entities has not changed the sent content.

Reproduced on a temporary tree confirmed equal to 9afdbe9e before and after the checks:
- `python -X utf8 -B -m unittest tools.test_w24_closure`: 25 tests, OK, exit 0.
- `python -X utf8 -B docs\translation-batches\w24-closure-check.py --revision 9afdbe9e --output [local temporary path]`: errors [], exit 0; defer 6, author 60, wrap 28, restore 3, copy-strokes 30; verifiedLedger false.
- `python -X utf8 -B tools\validate.py`: `0 error(s)`, exit 0.
- `python -X utf8 -B tools\build_manifest.py`: regenerated manifest byte-identical to the committed file; content version b43f61455d96f216; SHA-256 723f9549248852cb4ca9896030bd30d3b3d7ec1dd60249a583c25c80c071d446.

Optional: For precision, the O1 evidence in resolution line 33 should retain the three distinct grounds from report 1: abbreviated glosses, a radical gloss versus a separate word, and absent kanji cards. “The reviewer found no title to match” alone overgeneralizes the last ground; 低 does have a title. The no-change disposition itself is unaffected.

Limits: The prior review's source, device, reader, native-speaker and learning-effectiveness limits remain. The four RU-only conservative guards' necessity remains UNVERIFIED; neither this recheck nor the unchanged quiz projection upgrades it. I did not rerun the full 360-test suite, mutation campaign, historical replay or archive budget. Markdown-table behavior was reproduced locally, not in the GitHub UI. Ledger acceptance and closure-final records have not yet been supplied or checked. No tracked edits, commits, pushes, branch switches, GitHub posts or new reviewers; the reviewer worktree remains clean at the program base.

Model: Auto mode, with dynamic selection; no underlying-model attribution made.
````

## Superseding message

The same reviewer later sent a second message that supersedes the first one (received at about 02:05Z, after the
commit that added this record). It keeps every verdict and disposition above, calls the table defect R1 instead of F4,
and adds the reviewer's own reproduction on trees built from the Git objects: the W24 tests (25, OK), the validator
(0 errors), the checker without `--ledger` on `af8b53d7` and `9afdbe9e` (no errors; output on `af8b53d7` identical to
candidate 002), the manifest (byte-identical, content version b43f61455d96f216) and the archive budget (6,979 entries,
21,354,592 retained bytes). It also checks the seven candidate 002 hash changes one by one.

**R1 (= F4):** already fixed in the resolution, as recorded above.

**Optional O1 evidence:** already applied, as recorded above.

**New optional polish, not applied:** at [原稿](../../words/原稿.md) line 27, the reviewer suggests «в значении
«копия» — это дубликат…» instead of «в значении «копия; копировать» — это дубликат…», because the definition fits the
noun sense rather than the verb sense. The reviewer marks it optional, and the current line names both dictionary
senses of コピー and is understandable as it stands. Applying it would change learner bytes after this recheck and
reopen candidate 002, the ledger records and the reviewed-source record for a wording preference, so it stays a noted
option.

The text below is as received in this session, in a fenced text block whose fence lines are not part of the text. It
contains no local filesystem path other than the reviewer's `[local temporary path]` placeholder. The text is
8,421 UTF-8 bytes with LF line ends, including one final LF, SHA-256 `c3ab7476ad63d09ae43e91e96c8941a15b021f16b2a6605383be875ac01ae1a8`. This hash covers the text as
transcribed here, not the transport wrapper or network bytes.

````text
W24 recheck at 9afdbe9e. This message supersedes my earlier recheck message (7,521 B, sent 01:55:45). Its conclusions stand; this version adds the reproduction evidence below.

Snapshot: RU 9afdbe9e946eb00e2e68ecd3c4b524d96f435dca. Learner fixes are in af8b53d7e8f6a987fe9ce57e58093203bf644378; 9afdbe9e changes records only. Previously reviewed: b0c2c902. Base: 3a3d151e. EN target: d63eadfa. No uncommitted inputs.

Scope:
- Learner changes:
  - `git diff b0c2c902 af8b53d7` and `--word-diff`: 7 files, +14/-14 (kanji/卑 垣 塊 墨 稿 荘, words/原稿).
  - I read 稿 and 原稿 in full, and every changed line with its context.
  - A programmatic check found front matter byte-equal and link-target multisets equal on all 7 files. Every file is LF with a terminal LF.
- Records: the 9afdbe9e diff of the reconciliation (l14-17, the "Explanations adapted for Russian" section with its 稿/原稿 rows), review-resolution-001 in full, review-001 and -002, and the manifest.
- Candidate 001 vs 002: a recursive JSON diff.
- Embedded report texts: compared with the send_session_message payloads in this session's execution log, not with saved drafts.
- Reproduced in temporary trees made from the Git objects (file counts equal the tracked counts) — the results follow.
- Unchanged parts of the b0c2c902 review carry forward; I did not reread the whole cohort.

Reproduction:
- `python -X utf8 -B -m unittest tools.test_w24_closure` on 9afdbe9e: Ran 25 tests, OK, exit 0.
- `python -X utf8 -B tools\validate.py`: `0 error(s)`, exit 0.
- `python -X utf8 -B docs\translation-batches\w24-closure-check.py --revision <sha> --output [local temporary path]`:
  - on af8b53d7 and on 9afdbe9e: exit 0, errors [], decisions defer 6 / author 60 / wrap 28 / restore 3 / copy-strokes 30, verifiedLedger false;
  - the af8b53d7 output is identical to committed candidate 002.
- `python -X utf8 -B tools\build_manifest.py`: version b43f61455d96f216. The regenerated manifest is byte-identical to the committed one (SHA-256 723f9549…c071d446).
- `python -X utf8 -B tools\check_content_budget.py`: exit 0; 6,979 entries, 21,354,592 retained bytes.
- The checker and tools/test_w24_closure.py have the same blobs as at b0c2c902.

Verdicts: correctness CLEAN (within the revised scope; F2/F3 resolved); coverage CLEAN; Russian comprehensibility CLEAN; records NEEDS FIX (low, layout only: R1).

Dispositions, with my check of each item:
1. F2 is resolved. kanji/稿.md:48 no longer gives 稿/原稿 the sense «копия».
   - The overlap list names 案 文 書 筆 著 記: «черновик», «текст», «текст для набора», «материал для публикации», «версия».
   - 写/献 are now tied only to the English "copy"/"contribution" in the JMdict gloss (typeset text; material submitted for publication), «а не копию или вклад». They are kept only as a precaution.
   - quiz_exclusions is unchanged: [案 写 文 書 筆 著 記 献].
   - Necessity of the two cautionary members remains UNVERIFIED (not upgraded).
2. F3 is resolved. 稿:34 now keeps the kana-only label separate from the kanji spelling 藁 (JMdict 1562710, previously read). The source-only わら disposition and «здесь не подтверждено» remain; there is no claim that the word cannot exist.
3. Quote-only edits are confirmed: 稿:23, 垣:23, 塊:23, 墨:23, 卑:23/48 and 荘:49/50/52/54.
   - Only ASCII double quotes were added around the English glosses. Removing them reproduces the b0c2c902 lines exactly, and the Russian renderings are unchanged. No semantic change.
   - "Marked as the dictionary's gloss" in the request means quotation marks only; that is accurate.
4. words/原稿.md:
   - l31 (F1) now reads «присланный или заказанный для публикации текст». No regression.
   - l27 (O2) limits コピー to «в значении «копия; копировать»». See the optional polish.
5. Reconciliation:
   - l14-17 accurately describes af8b53d7, candidate 002 and the resolution, with counts unchanged.
   - The adapted section now says such comparisons were meant not to be carried over, and names review 002 F2 as the one exception.
   - "Line numbers stay the same" holds: the edits are line-for-line.
   - No stale hash of the 7 cards appears in the reconciliation or the resolution.
6. review-resolution-001 dispositions:
   - F1-F3, O2, O3, O4 (王冠:15 already explains the bottle cap) and O5 (謙虚な stays unlinked, as in the target) are accurate.
   - O1 "no change needed" is the right disposition; see the optional item on its evidence wording.
7. Candidate 002 vs 001: exactly 8 JSON pointers differ.
   - /revision: ad0e15f7… → af8b53d7…
   - /records/<path>/ruRaw:
     - kanji/卑 e4fcf58e→90db3f4a
     - 垣 f6cfcea0→9acc7a40
     - 塊 638f1e6f→1bfcfe26
     - 墨 efeefb34→195bb0b3
     - 稿 d1b90b07→61971840
     - 荘 b48c3dc3→d06e51a7
     - words/原稿 a5a22438→83091e90
   - The new values equal the SHA-256 of the af8b53d7 bytes; the old values equal ad0e15f7.
   - Candidate 001 is byte-unchanged since b0c2c902.
   - Note: candidate 001's revision field is ad0e15f7 (the learner commit), not b0c2c902; this is consistent with 002 naming af8b53d7.
   - The manifest diff is contentVersion 422b35f49a585be0 → b43f61455d96f216 plus the 7 file hashes, which equal the af8b53d7 bytes.
8. Embedded verbatim texts: I compared them after LF normalization with one terminal LF. All three match the payloads I actually sent:
   - Report 1 (sent 00:59:58): 8,351 B, b1f6bd0717c07d449b838d1c5e6839213bad6b677b1e3c6295f5af49c4233fa7. The sent body includes the cover line "W24 independent review of b0c2c902. Reply in this session and I will recheck fixes." and the embedded block reproduces it. An earlier local draft without the cover line differs; the committed text correctly follows the send.
   - Correction (sent 01:02:15): 366 B, 61143e9ee813195531f3905b6f3fce06c37a9896963b30569488a4609401f130.
   - Report 2 (sent 01:27:47): 10,650 B, db1b8841c47f19a3a211ae9e9ed7971e183b4f948313f4417ef3498d9b2b7b67.
   - These are hashes of the normalized message bodies, not of the Markdown files, the transport wrapper or the network bytes. Decoding &amp; changed nothing.

Findings:
- R1; low; records/rendering; docs/translation-batches/w24-review-resolution-001.md:28-29.
  - Defect: the "Records" table row is broken by a physical newline after "links this". GFM renders row 3 with an empty Evidence cell. Line 29 ("record. A new 稿 row records… | Reconciliation, section … |") renders as an extra, malformed row, and its evidence citation lands in the Status column.
  - Fix: join l28 and l29 into one physical line, or use <br> inside the cell.
  - Evidence: the raw bytes at 9afdbe9e. Rendering was reasoned from the GFM table rules and reproduced locally, not in the GitHub UI.
  - Confidence: high.
  - It is not a learner-content defect and needs no semantic re-review.

Optional:
- words/原稿.md:27: «копия; копировать» — «это дубликат» attaches a noun definition to a verb sense. «в значении «копия» — это дубликат…» would be tighter.
- resolution l33 (O1 evidence): "The reviewer found no title to match" overgeneralizes. Report 1 gave three grounds:
  - abbreviations: 侵 l50 低 «низкий» vs its title «низкий; низко расположенный»;
  - a radical gloss vs a separate word: 創 l56 刀;
  - name kanji with no RU card: 墓 旧 寮 鏡 豆 琴.
  低 does have a title. The disposition itself is unaffected.

Limits:
- The four UNVERIFIED RU-only guards and the 写/献 caution keep their status.
- I did not rerun the full 360-test suite, the mutation campaign, a historical replay or an independent title scan. That is acceptable here: titles and front matter are unchanged.
- The Markdown rendering is not checked in the GitHub UI.
- No device, reader, archive-download, native-speaker, proficiency or learning-effectiveness claims.
- The ledger acceptance and closure-final records are not yet supplied or checked.
- Read-only throughout: no tracked edits, commits, pushes, branch switches or GitHub posts. The reviewer worktree is clean at 3a3d151e.

Model: Auto mode selects the model dynamically; I cannot establish the underlying model.
````
