# W22 independent recheck 002 — 2026-12-08 UTC

**Snapshot:** records commit `22518035f97fe2d6be3d282497b64ab562fdbc18`. Its parent is the learner revision
`9ef73d707c165afa0074d697f224714c1a683bd7` (the 望む correction), whose parent
`aa770e14b8f6ce1a977a97bbc38f4bbc7aded0e5` resolves review 001 on the reviewed snapshot
`7333fc43a3285b852c81651fe3cda5b1f3b118ba`. Base `79aa4e57e4b8949d90ecd7089d60c59a847964b1`; English target
`d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. All three commits were pushed before the request.

The same read-only native reviewer session that did the [initial review](w22-words-independent-review-001.md)
(“W22 independent review”) did this recheck in Auto mode; no model or model family is attributed. The request was
sent at about 2026-12-08T13:31Z (status [comment](https://github.com/stop-cran/learning-japanese-ru/pull/186#issuecomment-7518554358))
and the report returned at about 13:38Z. Its scope is the 11 paths changed from `7333fc43` to `22518035`: the three
revised lessons (増やす, 偶数, 命ずる) with the linked 望む and 順序 lessons, the checker, the test module with its
new test and fixture, candidate output 002, mutation sites 002, the review record, the [resolution](w22-words-review-resolution-001.md),
the [reconciliation](w22-words-reconciliation.md) and the manifest. The other 57 lessons were verified unchanged, not
read again. All four verdicts are CLEAN; F1–F4 and the author-found 望む correction are resolved, and O1 and O2 were
applied.

## Author disposition

**F1–F4, O1, O2 and the 望む correction: resolved; no further action.**

**Class O count in the resolution: corrected here.** The resolution's “Title overlap after review” section gives
class O only as “236 unguarded”. The rerun's output has 18 guarded class O pairs as well, which the reviewer's
tally “O 18/236” reproduces. The complete tally is: A 11 guarded and 8 unguarded, B 17 and 45, O 18 and 236, R 32
and 71, S 18 guarded, S+A 6 guarded, S+E 2 guarded. Its totals are 104 guarded and 360 unguarded, as the resolution
says. The resolution is left unchanged.

**Optional O3: adopted by this note.** The [review 001 record](w22-words-independent-review-001.md)'s “with line
endings normalized to LF” means: the sent message body with one terminal LF added. The message itself was 6,775
UTF-8 bytes, SHA-256 `e89bedfae208e16a63483460eda838e1bae340463ceeaf3074ad9d3ca7a057f4`; the embedded body is
6,776 bytes with that LF, SHA-256 `ece51ee4fc95aa5e246ba5a8c1e990a81065db95ec18407b7eae15f2cfc9c47f`, as that
record states. No other byte differs. Neither hash covers a network envelope. The review 001 record is not
rewritten.

**After this recheck.** The acceptance commit (ledger records, the reviewed-source record, closure-final, validation
002 and the regenerated manifest) adds only records and generated data on top of `22518035`; no learner byte
changes. It is checked by the W22 checker with `--ledger`, the tests, the validator and the final self-review, not
by a further independent recheck.

**Limits.** As the report says:

- Not rerun by the reviewer: the full 317-test suite, mutation campaign 002 (only its records' consistency was
  checked), the W8–W21 historical replays, a live dictionary sweep, a public archive and any app or device check.
- The author's orchestration and save timestamps and full-suite execution history were not replayed.
- The conservative-guard and class O scope limits of the reconciliation remain. No native-speaker certification.

## Verbatim report

The report follows as received, in a fenced text block whose fence lines are not part of the text. It contains no
local filesystem path, so nothing is replaced. The text is 5,654 UTF-8 bytes with LF line ends, including one final
LF that the message itself did not carry, SHA-256 `5fbf95e0e78bae570106f1899fb97901ff334c3b0221b0ce396d4d2ce6e41149`.

````text
Snapshot: RU 22518035f97fe2d6be3d282497b64ab562fdbc18; rechecked against review 001 at 7333fc43a3285b852c81651fe3cda5b1f3b118ba. Base remains 79aa4e57e4b8949d90ecd7089d60c59a847964b1; EN remains d63eadfadc0f2615c8266870c5c8a3d61ddf273f. No uncommitted changes included.

Scope: All changes across the 11 intervening paths; revised learner passages and their linked 望む/順序 lessons against pinned English; the complete revised checker, changed test with its fixture, reconciliation changes, both new Markdown records, candidate 002, manifest and mutation-record consistency. The other 57 lessons and historical intake/candidate/validation/mutation records were verified unchanged; their substantive review is review 001, not a second full reading. Reproduced the title scan, current closure, targeted tests, manifest and budget. No repository edits, publication or delegation.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility CLEAN; records CLEAN within this recheck, with the exact report-byte qualification below. All F1–F4 are resolved; no new consequential defect established.

Findings/statuses:
- F1 resolved. W22-local FRAGMENT at w22-closure-check.py:31-36 includes closing quotation marks. In the actual audit of this head, swapping the two 何々 examples and replacing the second separator with a tab each produce exactly the example/reading mismatch error; both count two fragments. The new test at tools/test_w22_closure.py:189-204 fails with the inherited pattern (1 failure, 0 errors) and passes with the revised pattern. Source and RU each contain 121 matched fragments. Candidate 002 fully equals a fresh rerun at its declared 9ef73d70 revision. Earlier records remain byte-identical and are explicitly historical, so no old run was relabelled as covering 121.
- F2 resolved. words/増やす.md:9 appends 広める while retaining 寄せる and every source exclusion. The checker and revised records agree: 225 source values + 14 Russian-only values = 239 total, on 10 cards with additions. The direct B pair is guarded, without transitive expansion.
- F3 resolved. words/偶数.md:31 removes the unrelated flat/equal/calm senses and retains the mathematical の explanation. words/命ずる.md:41-44 now explains actual Japanese meanings in Russian: 順序 is sequence, 望む expresses a desire, and 命ずる issues an authoritative instruction. The linked lessons and pinned English support those contrasts; no knowledge of English polysemy is required. Source links/Japanese mentions remain intact without weakening their checks.
- Author-found 望む correction resolved. «чьё-то желание» no longer identifies the wisher with the speaker; it correctly leaves that role to the subject of 望む. In the selected desire sense, its contrast with an instruction to another person is accurate and natural Russian. No regression found in the changed passage.
- F4 resolved. Reconciliation:274 correctly says class O for 便所/トイレ; its target exclusion remains.
- O1 resolved (optional applied). Reconciliation:152 gives the full 判子 title «личная печать; штамп».
- O2 resolved (optional applied). Reconciliation:126 separates 原始's whole-word beginning/origin sense from the 始 component explanation.

Evidence: The 18 W22 tests, closure and tools/validate.py all exit 0. Two manifest generations leave the committed file unchanged, with contentVersion 26651b37906610ab. The subsequent budget run confirms files=6877, entries=6886, retainedBytes=20766901, inflatedBytes=20785065, localZipBytes=10167167, listeningTaskMediaBytes=0. The independent title scan reproduces 464 pairs, 104 guarded/360 unguarded, no curated-distractor conflict: B 17/45, R 32/71, O 18/236. Its delta is exactly the four removed 偶数 R pairs, 順 replaced by 順序 for 命ずる, and the newly guarded 増やす/広める pair. All 93 mutation entries and two supplementary entries have consistent anchors, line numbers, named tests and result counts; hashes match the checker/tests, identical at aa770e14, 9ef73d70 and this head. This validates the record's consistency, not independent execution of that entire campaign.

Report-byte qualification: The embedded review 001 text has no content changes. It is the exact sent message plus one terminal LF: the message argument was 6775 UTF-8 bytes, SHA-256 e89bedfae208e16a63483460eda838e1bae340463ceeaf3074ad9d3ca7a057f4; the fenced LF-terminated body is 6776 bytes, SHA-256 ece51ee4fc95aa5e246ba5a8c1e990a81065db95ec18407b7eae15f2cfc9c47f, exactly as the record reports. Therefore literal message-byte equality is false, while text fidelity and the recorded embedded-body hash are correct. Neither hash is a network-envelope hash.

Optional: O3 optional — at w22-words-independent-review-001.md:85-86, say explicitly “message body with one terminal LF added” rather than only “line endings normalized to LF”. This clarifies the byte domain without changing the report or its correct embedded-body hash. No further learner change requested.

Limits: No new full-corpus linguistic review, independent full 317-test run, entire mutation-campaign rerun, historical replay, live dictionary sweep, public archive or app/device check. The author-recorded orchestration/save timestamps and full-suite execution history are not independently replayed. Prior conservative-guard and class-O scope limits remain. The disposable worktree was clean and removed; the reviewer remains at the base with no tracked, untracked or ignored changes. The app's Auto mode selected the model; no independently verified model family is claimed.
````
