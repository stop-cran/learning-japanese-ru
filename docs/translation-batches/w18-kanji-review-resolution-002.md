# W18 recheck 002 findings: author dispositions

2026-12-07 · The rechecked snapshot is the records commit `411a3f48801e79655eb6bc45157e6b55f8db1d15`; its learner
bytes are those of `b7a05e3f0ca4ebeb65a6bf561c577e4aff493507`. The reviewer's report is the
[recheck 002 record](w18-kanji-independent-recheck-002.md). It found the learner fixes CLEAN for Japanese correctness,
the requested quiz coverage and Russian comprehensibility, the checker CLEAN for F7, and two medium defects in the
records, both without a learner change. It also made one optional presentation point.

The final learner revision stays `b7a05e3f0ca4ebeb65a6bf561c577e4aff493507`. This resolution changes only records:
the [reconciliation](w18-kanji-reconciliation.md) and [resolution 001](w18-kanji-review-resolution-001.md), and adds
this record and the recheck record. No lesson, existing card, stroke file, the [status register](w18-status-edits.json),
the [checker](w18-closure-check.py), the tests, [candidate output 002](w18-closure-candidate-002.json) or
`manifest.json` changes.

| Finding | Status | Change | Evidence |
|---|---|---|---|
| F3 provenance: the reconciliation's second guard table and resolution 001 say that no pinned English extract exists for 頭, 装い and 長い | resolved | The 脳–頭 row cites 頭（あたま）, JMdict 1582310 sense 3 "mind; brains; intellect", reading restricted to あたま. The 衣–装 row cites 装い（よそおい）, JMdict 1855190 sense 1 "dress; outfit". The 永–長 row cites 永い（ながい）, JMdict 1429750 sense 2 "long (time)", with entry spellings 長い and 永い and no sense-level spelling restriction; it calls this pinned JSON, not the original XML. Resolution 001's F3 evidence now names these extracts and no longer says that none was found. | At `d63eadfa`: `docs/n2-batch-sources/batch-19.json` l649–651, l692–702; `batch-20.json` l5203–5205, l5220–5233; `batch-12.json` l1015–1017, l1031–1052. The author read each range in the immutable blob. All three support the existing guards; no quiz change follows. |
| 濃–深 citations (raised with F1) | adopted | The 濃–深 row now says the guard is for a dark colour only, not depth generally, and cites both colour senses. | 濃い, JMdict 1469890 sense 1 "deep (colour); dark": `docs/n2-batch-sources/batch-14.json` l2428–2436. 深い, JMdict 1362640 sense 8 "deep (color); dark": `docs/n2-vocabulary-batch-sources/batch-35.json` l14473–14483. Both at `d63eadfa`. |
| F6 remainder: the reconciliation gives 製:27 two 衣 wrappers | resolved | The reconciliation and resolution 001 now say 製:27 (衣 once; the second 衣 on that line stays plain) and 製:49 (衣 and 袋). The total of three wrappers on 製 is unchanged. | Line comparison of `kanji/製.md` at `964f534b` and `b7a05e3f`: l27 gains one `[衣](衣.md)`, l49 gains `[衣](衣.md)` and `[袋](袋.md)`, l50 is byte-unchanged. |
| Optional: quoted card Markdown in resolution 001 renders as broken links | adopted | The F1, F2 and O1 rows quote the before and after lines in code spans, so the links to 薄い, 背, 腹, 服 and 春 are no longer rendered from the records folder. | Learner links are unaffected; the quoted text is unchanged inside the spans. |

## Validation

These records change no learner byte, so the checker result at `b7a05e3f` (exit 0, no errors) and candidate output 002
still apply. On the records commit, `tools/build_manifest.py` leaves `manifest.json` byte-unchanged (content version
`601a5deda0dea3d4`) and `tools/validate.py` reports 0 errors. The records-only
[recheck 003](w18-kanji-independent-recheck-003.md) verified both corrections and the code spans and found no open
finding.
