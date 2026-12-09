# W25 independent learner-content recheck 002, 2026-12-09

This is the second report of the same single read-only native nested reviewer as [review 001](w25-independent-review-001.md): the app session named “W25 content review” (Copilot session `7617a471-e400-43d9-9455-f342518a8daf`). Snapshot: RU `1641ce5747dc38a9d4843bca105c87a23919e431`, the candidate that [resolution 001](w25-review-resolution-001.md) describes; its sole parent is `ffc0e30cb9092f92fd3fb2040ad9157bb1340683`. Base `d7fd49e2ea52c40aa5226d7ad041789a4ef10450`; EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The author asked for the recheck right after announcing it on the pull request at 2026-12-09T07:11:43Z. The author's response to the new finding F3 is in [resolution 002](w25-review-resolution-002.md).

The session ran with no model override, so it used the author's Auto selection. The report says “model unknown (Auto mode)”, so this record does not attribute it to a model or family.

Its vocabulary proposal stayed untracked in the reviewer's worktree: `w25-review-proposal-002.json`, 36 entries, 61,499 bytes, SHA-256 `59a61f45a1867b8cfe7bf5e44d0994208de8010213a5758c75251a5e60d258a9`. It records the snapshot, and no learner byte has changed since then, so the commit that adds this record applies it to `docs/grammar-vocabulary-review.json` with `tools/grammar_vocabulary.py apply`.

The report below is byte-identical to the reviewer's untracked `w25-recheck-report-002.md` (8,493 bytes, SHA-256 `5a0ac5ab88512c9fc7df7646e0ff4e5fae33a058b120000301bb3845eb02293f`). Its line numbers are at the snapshot. Its local path was already written as `[local temporary path]` by the reviewer.

## Report (verbatim)

```text
Snapshot: 1641ce5747dc38a9d4843bca105c87a23919e431, read through Git objects; its sole parent is ffc0e30cb9092f92fd3fb2040ad9157bb1340683. No uncommitted changes included. English reference: d63eadfadc0f2615c8266870c5c8a3d61ddf273f. RU card baseline: d7fd49e2ea52c40aa5226d7ad041789a4ef10450.

Scope:
- Full successor diff: five files. In grammar/listing-and-examples.json exactly six explanation strings and one vocabulary gloss changed; every other JSON value, list order and Japanese invariant is unchanged.
- Reread exercises #4, #5, #6, #17, #29, #30 and #34 in authored order with choices hidden, then shown: instructions, prompts, glosses, all ordinary and additional correct options, accepted answers, rationales, evidence and explanations. Compared the changed explanations with EN. The other 29 exercises were verified unchanged, not freshly reread.
- Read the scope-record changes, the complete author resolution and the new review-record wrapper. Checked the article's terminology at line 499. The article, restored n5 entry, vocabulary tool and existing inventory are byte-identical to review 001.
- All word links and cards retain review-001 bytes. Reread the complete linked words/空く.md at the RU baseline for the changed すいた gloss; the other linked-card judgments carry forward from review 001.
- Verified the successor manifest's listing-set hash against the actual grammar bytes. This was not a new whole-corpus, app or release audit.

Verdicts: correctness CLEAN for the reviewed learner delta; coverage CLEAN within this recheck; Russian comprehensibility CLEAN with O3 still optional; disclosure CLEAN for new regressions only, preserving review-001 limitations; word links CLEAN on the unchanged-card basis above; vocabulary CLEAN. Record accuracy NEEDS FIX for F3 below.

Findings and dispositions:
- F1 — resolved. docs/translation-batches/w25-grammar-scope.json:105 now identifies the set's article field as the reference to the article, not the reverse. No nonexistent article front matter is claimed. This describes learner-content navigation; developer review records themselves naturally name the set.
- F2 — resolved. Scope line 237 now says «оценки» occurs in an explanation, matching grammar/listing-and-examples.json:1590.
- O1 — resolved. Grammar line 1590 correctly specifies the て-form of いい built from よい, yielding よくて/良くて, rather than suggesting that いい itself is formed there. The article uses «て-форма» at line 499, as the updated glossary note says. The explanation still allows co-present properties without forcing sequence or a single causal reading.
- O2 — resolved. Grammar lines 689, 761, 832, 2543 and 2630 use «само по себе か». The first three retain the single-example frame; the last two retain the offered-example invitation, not «тоже». Both accepted single-example forms and all three invitation forms remain accepted. These changes are post-answer wording, not new pre-answer cues.
- O3 — optional, not adopted. The unchanged instructions at lines 1269, 1350 and 1432 preserve the EN restriction to plain, short し-linking. No new defect was introduced. The author accurately records that the intended range of “expanded copular ending” remains UNVERIFIED. I do not convert this optional clarity suggestion into a required content change.
- O4 — resolved. Grammar line 3053 now reads «пустеть; здесь — прошедшее время; お腹がすく: проголодаться». The dictionary-form collocation no longer presents お腹がすいた as though it were the exact prompt fragment. The past-form note is accurate for すいた and consistent with the other six past-form vocabulary occurrences. The linked 空く card supports すく and hunger at lines 19–27; it does not model the tested し relation. The gloss gives neither 理由 nor a causal connector, alone or with the other glosses.
- F3 — low; record accuracy; docs/translation-batches/w25-independent-review-001.md:5. The introduction says the corrections “change the context hashes of seven exercises”. Only six contextSha256 values change: zero-based indices 3, 4, 5, 16, 28 and 29. Index 33 (#34) changes vocabularySha256 only. Evidence: tools/grammar_vocabulary.py:20–21 excludes vocabulary from context_hash; the actual before/after comparison confirms this split. Consequence: misleading review-provenance guidance; merely updating six context hashes in proposal 001 would leave its old #34 gloss available to overwrite the corrected one. Fix the new introduction to “six context hashes and one vocabulary hash across seven exercises”; do not edit the embedded historical report. Confidence: high.

Resolution-record check:
- The six explanation changes, one gloss change, unchanged Japanese fields, preserved historical validation records and plannedAdaptations indices [21]–[24] are accurately described. F1/F2 and O1/O2/O4 dispositions match the files.
- Its line 11 phrase “vocabulary context of seven exercises” correctly identifies seven affected review records, but should not be read as seven changed contextSha256 fields; F3 identifies the explicit incorrect hash claim in the separate review-record introduction.
- The O3 assertion that an illustrative excluded ending would reveal the accepted form is the author's rationale, not an independently established necessity from this text-only recheck. The underlying optional suggestion remains open without blocking the current learner delta.

Embedded report identity:
- The fenced report body in docs/translation-batches/w25-independent-review-001.md:12–84 is byte-identical to w25-review-report-001.md, including the final newline: 8,784 bytes; SHA-256 6787b190abfe98ec07653181e7bbf1de3b76fbbb7c73a1edfb60897f07cd08a4.
- The whole wrapper file is intentionally different: 10,772 bytes. Its introduction and Markdown fence are not part of the verbatim report.

Optional: O3 only; no new learner-facing polish request.

Limits:
- Inherited disclosure limitations are not repaired by these edits. In particular, #29 still explains でも/など/とか before #30, and the original repeated examples, label definitions, shared nouns and earlier し forms remain as recorded in review 001. CLEAN here means no new confirmed regression, not independent assessment free from prior-item cues.
- No app, device or offline-reader rendering; no new external dictionary lookup. Japanese support comes from the fixed EN set, accepted article and RU cards. The fuller endings intended by the EN O3 instruction remain UNVERIFIED. The other 29 exercises and unchanged cards rely on review 001 plus exact identity checks.

Vocabulary proposal:
- File: w25-review-proposal-002.json; 36 entries; 61,499 bytes; SHA-256 59a61f45a1867b8cfe7bf5e44d0994208de8010213a5758c75251a5e60d258a9.
- Reviewer: "Copilot session 7617a471-e400-43d9-9455-f342518a8daf (independent W25 learner-content review)".
- Seven records have successor-specific notes; the other 29 records exactly equal proposal 001. There are 36 distinct per-exercise notes. Six context hashes were refreshed; #34 keeps its unchanged context hash and carries the corrected gloss in its lexical segment.
- All 36 context hashes match the successor; segments reproduce every Japanese prompt and every snapshot vocabulary span exactly. All exclusion segments and prompt hashes match EN d63eadf.
- Verified on a disposable full copy of all 9,829 tracked files at 1641ce57, materialized from raw Git blobs at [local temporary path], with no export-ignore omission:
  - `python tools\grammar_vocabulary.py apply --proposal w25-review-proposal-002.json` exited 0.
  - `python tools\grammar_vocabulary.py check --require-complete` exited 0.
  - Both printed: `Vocabulary coverage: 227/227 reviewed prompts; stage=pilot`.
  - Grammar SHA-256 before and after apply: 557a63e778d0804673f9a9f77f113e48488255f1d0b81657843e44dccb95a57f. Exact byte equality also passed.
  - The 191 existing inventory records were unchanged. Only docs/grammar-vocabulary-review.json changed in the temporary tree.
  - The temporary copy was deleted; tracked worktree files and both review-001 artifacts remained unchanged.
- This proposal records the exact 1641ce57 learner snapshot, not an unchecked later revision. It does not repair F3; that finding concerns the new developer introduction, not the approved vocabulary bytes.

Model: model unknown (Auto mode).
```
