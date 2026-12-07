# W18 independent recheck 003, 2026-12-07

**Snapshot:** records commit `e759a6f56a359fa915843c7f5b0d2277e5d7cc32`, parent `411a3f48801e79655eb6bc45157e6b55f8db1d15`; learner bytes those of `b7a05e3f0ca4ebeb65a6bf561c577e4aff493507`. Base `964f534b7c58b40ba9887f8f2062d915f9234d55`; English target `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

The same read-only native reviewer session that wrote the [initial review](w18-kanji-independent-review-001.md) and [recheck 002](w18-kanji-independent-recheck-002.md) did this final recheck in Auto mode; no model or model family is attributed. Its scope is the records-only delta from `411a3f48` to `e759a6f5`: the [reconciliation](w18-kanji-reconciliation.md), [resolution 001](w18-kanji-review-resolution-001.md), the recheck 002 record and [resolution 002](w18-kanji-review-resolution-002.md). It found the records CLEAN for that delta: the F3 provenance and F6 wording are resolved, the optional quotation fix is verified, and no finding remains. It also confirmed that the recheck 002 record embeds the report it sent byte for byte.

## Author disposition

No finding is open, so nothing changes. The note on pre-existing unresolved links in unchanged reconciliation quotations is not a finding; those quotations are unchanged since the reviewed candidate and are not learner text.

The report below is the text the reviewer sent, as received. It sits in a fenced text block, so GitHub shows it as sent instead of rendering it as Markdown; the fence lines are not part of the text. It contains no local path and nothing is replaced. It is 3,325 UTF-8 bytes with LF line ends and no final newline (SHA-256 `f54e5a4a06c6c20b8c332716dcc8871935976d1ddd115ca117d8ff82c1405b96`).

````text
Snapshot: W18 independent recheck 003 (records only), 2026-12-07. RU e759a6f56a359fa915843c7f5b0d2277e5d7cc32, parent 411a3f48801e79655eb6bc45157e6b55f8db1d15; learner b7a05e3f0ca4ebeb65a6bf561c577e4aff493507; EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f. Same read-only reviewer; model unknown (Auto). Fetched, detached, clean; no uncommitted material included.

Scope: The four changed Markdown records, their rendered links, the original recheck-002 message accepted for delivery, the cited immutable EN ranges, and the base/candidate lines of kanji/製.md. Compared full Git trees (file modes and object IDs), not just the named exclusions.

Verdicts: Records CLEAN for the requested delta. F3 provenance and F6 wording are resolved; the optional quotation fix is verified. No outstanding finding in this final round.

Findings:
1. F3 — resolved. At d63eadfa the EN citations match: docs/n2-batch-sources/batch-19.json:649–651,692–702 gives 頭（あたま）, JMdict 1582310 sense 3 “mind; brains; intellect”, restricted to あたま; batch-20.json:5203–5205,5220–5233 gives 装い（よそおい）, 1855190 sense 1 “dress; outfit”; batch-12.json:1015–1017,1031–1052 gives 永い（ながい）, 1429750 sense 2 “long (time)”, with no sense-level spelling restriction and both 長い and 永い listed. This is pinned JSON, not original XML. The colour citations also match: batch-14.json:2428–2436 (濃い, 1469890.1) and docs/n2-vocabulary-batch-sources/batch-35.json:14473–14483 (深い, 1362640.8) concern dark/deep colour, not depth generally.
2. F6 — resolved. Relative to 964f534b, 製:27 adds one 衣 link and leaves its second 衣 plain; 製:49 adds one 衣 link and one 袋 link. Three in total. 製:50 is byte-unchanged. The reconciliation and both disposition records now describe these lines correctly.
3. Report integrity and attribution — verified. Compared the fenced payload directly with the actual prior send_session_message argument, not only a saved draft or the author's hash. Exact match: 7,340 UTF-8 bytes, 19 LF characters, no CR or trailing newline; SHA-256 c60b47eb46e4641710287ce8f2d4de74b75b05ab037fcd6ab989b694f973ca58. The fences and their separator newline are not payload. The surrounding text correctly preserves round 002's scoped learner verdicts, checker verdict for F7, and two then-open records findings; later dispositions are labelled as the author's. No model family or broader approval is attributed.
4. Markdown and change boundary — verified. Resolution 001's F1, F2 and O1 quotations render as code spans, not links to 薄い, 背, 腹, 服 or 春 from the records directory. All 16 new link occurrences resolve to eight distinct tracked targets. The full diff is four Markdown files, 80 insertions and 13 deletions; no learner, stroke, checker, test, candidate, status register, ledger or manifest byte changed.

Limits: Rendered locally with CommonMark plus tables and resolved new destinations against the exact Git tree; not a GitHub UI run or a repository-wide link certification. Pre-existing unresolved links in unchanged reconciliation quotations were not treated as new findings. No learner audit or runtime tests were repeated for this records-only commit; no tracked edits, public comments, ledger acceptance or release action.
````
