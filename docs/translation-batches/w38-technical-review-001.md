# W38 independent completed-head technical review 001

Snapshot: `189360b894a2237d611d6c6e5854603886f31ee1`, clean on entry. Net comparison: RU base `badac2b66e87a56af0e934e75b61eedb5a7c759c`; fixed EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; accepted EN `6af98cb717755690a9ca793e5454a96ebd7a8f9f`. Learner-accepted runtime and decisions `1bdc3b45f77a4a25b2ac43e254a95435d4ef5db4`; recheck report `83c2787b66dfe3063d14830f1bc92d843c5be9cf`; adoption `b5eef94fb740d5d2133c078ad8f37883d5184746`. No live EN main, no re-pin.

Reviewer: independent native technical-review session `3e56523f-33e3-4e29-a19e-bd763751b185`. The model was selected in Auto mode and is not established here; no model family is credited. Report-only: no delegation, reviewed-file edits, push or publication. Tracker [#219](https://github.com/stop-cran/learning-japanese-ru/issues/219).

Scope: the 78-file net diff; W38 intake, checker and tests with the reused W36/W34/W13/W10 functions they invoke; contract, decisions, reconciliation, receipt, acceptance, review, provenance, chronology and controller records; tracking, progress and manifest deltas. Compared programmatically, not as a new semantic audit. Details: `w38-technical-review-001-evidence.json`.

Verdicts: **runtime bytes, bindings and accounting: technical correctness CLEAN; scoped technical coverage CLEAN; evidence/control records NEEDS FIX (two Low, non-blocking items: T1, T3)**. T2 is an erratum recorded here. Japanese and Russian semantics were not re-audited: the learner acceptance at `1bdc3b45` stays **accepted-qualified** with its seven qualifications; nothing is upgraded.

## Findings

**T1 — Low; evidence-chain completeness; `docs/translation-batches/w38-reviewed-source.json:1201-1212`.** The receipt `reviewEvidence` (11 paths) omits `w38-review-provenance-002.json` (recheck provenance) and `w38-native-review-chronology.json`, both added in adoption `b5eef94f`. The contract requires only self-citation, which is met. But W34 cited both provenance files and its chronology, and W36 its provenance and chronology. Cohort records append the receipt list, so no tracking record or progress entry cites these files; only `w38-controller-checks-001.json` mentions -002. Runtime bytes and acceptance identity are unaffected. Remedy: add both paths (intake and contract optional), regenerate tracking and progress, and rerun closure `--ledger`, validator, generators, budget and suite; or record why they are excluded.

**T2 — Low; documentation; `docs/translation-batches/w38-tooling-contract.md:31`.** "Their 44 omissions" attributes 44 to the 21 pointers. Recomputed: the pointer lines carry 42 article-link values (`japanese-onomatopoeia.md` 21; the four `onomatopoeia-*` articles 7/5/3/6). The 21 pointer cards hold 43 values absent in the accepted EN version (adding はらはら → `どきどき.md`). 44 is the total over all 52 reconciled cards (adding 気付く → `../articles/koto-wake-and-formal-nouns.md`). None was in the base ledger. At head the pointer cards carry 70 values (42 article, 28 word). No checker uses 44; no bytes are affected. Remedy: this erratum; the historical contract stays.

**T3 — Low; control-evidence precision; `tools/test_w38_closure.py:89-127`, `docs/translation-batches/w38-controller-controls-001.json:64`.** I disabled 23 checker controls one at a time and restored the file byte-exactly after each. The W38 unit tests caught 13 and missed 10:
- per-path receipt hashes, despite the test name `…_and_hashes` and the controls-001 claim;
- the verdict, self-citation, receipt source/base and scope, and stroke `verifiedAssets`;
- the W38 note prefix, `reviewEvidence` history, new-card guard targets and the intake pin.

CI runs only the unit suite, validator, budget and manifest check, so these 10 lack CI regression protection. The checker still enforces all 10 on real objects (M23/M25/M26/M28/M30/M31/M35–M37 rejected; K12 rejects the real head), so W38 bytes are unaffected. Remedy: add the negative assertions to the existing tests (test-only, allowlisted), or qualify the claim in a new controller record.

Optional, non-blocking:
- **O1:** the presence regex at `w38-closure-check.py:53` misses forms such as "cards", "article(s)", «карточек», «статей» and «статьёй». A wider scan of all changed/added lines in the 53 cards, including the new card, found 0 hits.
- **O2:** the closure does not read acceptance qualifications, receipt limits, the manifest or progress (B01–B04 exit 0). For W38 they are covered otherwise: the acceptance blob last changed in reviewer commit `83c2787b`, receipt limits = the seven qualifications verbatim plus four controller limits, and both generators reproduce committed bytes.
- **O3:** for the absent base, the receipt's `kanji/騒.md` `baseRawSha256` is the SHA-256 of empty input (`e3b0c442…`), not carried into tracking.
- **O4:** the controls-001 "7 tests" stages are pre-commit; committed revisions have 8 (`c2a995c9`, 598 total) and 9 (`70fe8969`, 599) W38 tests.

## Independent checks

- **History and bindings:** all 15 commits from base are signed `G 9D94B9D311BD26A7`. The 54 runtime blobs and decisions are identical at `1bdc3b45`, `b5eef94f` and head. Merges `c825e09a`/`1bdc3b45` match author commits `ce5c45d7`/`9d185324` on all 56 runtime and author paths. Each receipt record is the closure row plus `ruGitRawSha256` (= `ruRawSha256`) and two W38 notes. The receipt and acceptance agree on revision, reviewer, 53 paths, stroke hash and verdict. The historical "recheck pending" text (decisions L23/L480, reconciliation L135/L139) is answered by recheck-002 L38, not rewritten.
- **Boundary:** the 78 paths are 54 runtime files (52 modified plus `kanji/騒.md` and `strokes/騒.json`), tracking, progress, manifest, the W38 test and 20 `w38-*` docs. None is outside the allowlist, nothing is deleted, and no helper or historical record changed. The intake regenerates byte-identically and equals the pin: A10/B7/C6/D7/E23; 47 content, 5 link-only, 1 new.
- **Tracking:** the envelope and the order of the 7352 base paths are preserved. The 52 cohort updates touch only updatable fields and keep history prefixes; 2 records are appended; 0 out-of-cohort records changed. All six hashes of the 54 records equal recomputation from Git bytes.
- **Omissions, links and runs:** 104 absent occurrences (A12/B10/C8/D1/E73; 24 A–C article links = D1) give 103 values on 47 records, because `kanji/安.md` links `安らぎ.md` twice. The ledger moves from 714/471 to 814/516. The cohort's previous 3 values are exactly the D7 drops, and there are no quiz omissions. All 6 restorations point to `kanji/騒.md`. These are kept: 12 RU-only excess links (0 count mismatches), 74 RU-only exclusions on 27 cards, all titles and all 71 incoming runs. The new card has the target metadata except the title «шуметь; переполох». The 21 pointers (all tier E) are byte-identical. The 物騒 sentence is removed and its qualification kept.
- **CRLF and stroke:** 20 EN targets have CRLF (matching the intake). No RU card or changed file contains CR. The stroke blob `451c5df9…` is identical in EN and RU (raw SHA-256 `e5265052…`); `.gitattributes` keeps `strokes/*.json -text`.
- **Progress and manifest:** exactly 54 progress entries changed (52 source-changed and 2 pending, now reviewed-current). Adopted entries go from 7352 to 7354, statuses from 6626/726/3697/2 to 6680/674/3695/2, and the version to `3d58516fb45cb19d`. The manifest has 52 changed and 2 added files; otherwise only `contentVersion` changed.
- **Native provenance:** local native session logs match review-provenance-002 (4/4 returns), -001 (25/25 packets, plus one uncredited attempt), the author records (23/23 packets, 52/52 source returns) and the chronology (15/15 rows). Serialization holds: each idle event precedes the next dispatch, and the learner was idle before adoption. Integration `c825e09a` precedes the author's idle event by ~1.6 s; no author commit followed before the F1/F2 correction. The learner used no delegation tools (`task`, `create_session`).

## Commands and observed results

Run at `189360b8` before this report (Python 3.13.14); private outputs redacted.

```text
python -X utf8 -B -m unittest discover -s tools -p "test_*.py"  -> exit 0; 599 tests OK
python -X utf8 -B -m unittest -v tools.test_w38_closure tools.test_w36_closure tools.test_w34_closure  -> exit 0; 22 OK
python -X utf8 -B docs\translation-batches\w38-intake.py --output <private>  -> exit 0; errors []; committed bytes
python -X utf8 -B docs\translation-batches\w38-closure-check.py --revision b5eef94fb740d5d2133c078ad8f37883d5184746 --decisions-revision 1bdc3b45f77a4a25b2ac43e254a95435d4ef5db4 --ledger --output <private>
  -> exit 0; 54 objects; verifiedLedger true; errors []; = w38-final-closure-001.json bytes
  (same, --revision 189360b894a2237d611d6c6e5854603886f31ee1)  -> exit 0; 54; true; []
python -X utf8 -B tools\validate.py  -> exit 0; 0 error(s)
python -X utf8 -B tools\build_manifest.py; git diff --exit-code -- manifest.json  -> exit 0/0; 3d58516fb45cb19d
python -X utf8 -B tools\translation_progress.py report --before docs\translation-batches\w1-en-6af98cb-inventory.json --after docs\translation-batches\w1-en-d63eadf-inventory.json --ledger docs\translation-tracking.json --russian-root . --output <private>
  -> exit 0; committed bytes
python -X utf8 -B tools\check_content_budget.py  -> exit 0; 7363 files; 7372 entries; 24748544/24766708/11267403; media 0
git diff --check badac2b66e87a56af0e934e75b61eedb5a7c759c 189360b894a2237d611d6c6e5854603886f31ee1  -> exit 0
private verifier, provenance and mutation scripts  -> exit 0; 0 problems; M01-M37 rejected with targeted
  error (36 unsigned unreferenced commits + abbreviated-revision M34), head exit 0; checker 13 caught/10 missed
```

Unsuccessful probes, not counted: my verifier first crashed on the absent base `kanji/騒.md`, then exited 1 on the receipt's extra `ruGitRawSha256` key (now asserted equal to `ruRawSha256`; exit 0); the first mutation pass scored 35/39 because the checker prints ASCII-escaped JSON (parsed-error matching confirmed M02, M06, M23, M25); session-store queries returned no payloads (native logs used); one recount probe used a wrong intake key (exit 1).

## Limits

CLEAN means no confirmed actionable technical defect in this scope, not absolute correctness; the presence and run checks are mechanical aids. Not re-audited: semantics, inherited provenance and qualifications. Not run: CI's Python 3.12, hosted download, reader rendering, media, device or native-app checks, activation and release; no W39 work. The native-log comparison shows hash and order identity on this machine, not OS-wide process accounting. This clearance covers only `189360b8` plus this report-only commit, not a future integration or publication head, and pre-approves no bytes; final-delta clearance is separate.
