# W26 independent acceptance recheck 003, 2026-12-09

The same read-only native nested reviewer, session `93f87474-ed0c-4b31-a250-1072bb34be40`,
checked the final acceptance snapshot `6e04153f7c850f1060dd7729a662a3d6e2bfd9f3`.
This is the delivered report, preserved verbatim as an LF transcript. Its hash covers the text inside
the fence, including its final newline, not transport bytes or the reviewer's local file.
The reviewer used Auto; the underlying model is not established.

The LF transcript is 7,362 bytes, SHA-256
`377bde3bd894febdd3cdc6bf6287336c01ad0c7b1d52f8f10db398478262be64`.

The two optional record observations need no correction to the accepted data. The final snapshot resolves
the intermediate acceptance commit's forward reference. `baseReviewedRawSha256` intentionally preserves the
old ledger field, not a newly computed base-blob hash: it is null for 100 new records and a CRLF working-copy
hash for six existing records (曇る, 磨く, 緑, 足跡, 軽い, 雑誌). Current RU/source bindings use the stated
Git-blob hash domain. This note preserves that distinction without rewriting the signed source receipt.

This report and its reconciliation reference are a transcript-and-record-only closeout change. They were
not independently rereviewed. The review below covers `6e04153f`, not the later commit that preserves it;
learner, manifest, tracking, progress and source-receipt bytes remain unchanged.

## Report (verbatim)

```text
W26 acceptance recheck 003 (read-only), final

Snapshot: RU 6e04153f7c850f1060dd7729a662a3d6e2bfd9f3, signed G 9D94B9D311BD26A7. Its sole parent is 4a6834aa5fd5756e30285487e73eb4842d46900d (G, same key), whose sole parent is fc7112a0. It is now PR #194's head (draft). No uncommitted inputs; everything was read as Git objects.

Scope (my own reruns, in a separate [local temporary path] tree materialized with a temporary index via read-tree and checkout-index):
- Diffs. fc7112a0..4a6834aa changes 6 docs files; 4a6834aa..6e04153f adds w26-closure-final.json and w26-author-validation-001.json and changes only the reconciliation. Learner bytes and manifest.json equal a6ed69b6. Tracking, progress, reviewed-source and manifest are identical at 4a6834aa and 6e04153f.
- Recheck-002 record. The second delivery is 7,690 B LF, sha256 2f4dbac2…, and equals my sent text. The first delivery's hash, e6bd547c…, also matches. The sole difference is the punctuation of the first Scope bullet, as recorded. Sending twice was my error: after a context compaction I wrongly believed the first send had not gone out.
- Resolution 002, read whole: accurate. My three 002 notes are dispositioned correctly. The «no Japanese text» claim is narrowed. The 催-out/磨-in sequence is now stated in the reconciliation (l367–370). The 爆 l41 wording stays optional.
- Final checker, 4a6834aa with --ledger, run twice. Exit 0; errors []; verifiedLedger true; decisions restore 25, author 60, wrap 66, copy-strokes 40; 191 rows. Both runs are byte-identical to the committed w26-closure-final.json (59,875 B, sha256 5e9e681d…). On 6e04153f only the revision field differs.
- Negative control, fc7112a0 with --ledger. Exit 1; 557 errors; verifiedLedger false. My output's sha256 equals the recorded c814801e….
- Ledger (docs/translation-tracking.json, sha256 7e49158b…).
  - Records go from 6,962 to 7,062. 100 are new (40 kanji, 40 strokes, 20 words) and 91 are updated (63 words, 28 kanji). None removed, no duplicates, order kept.
  - The touched set equals the 191 checker rows; no other record changed, and no source-changed record was edited.
  - Every touched record has sourceCommit d63eadfa, status accepted, coverage complete, a W26 note and W26 evidence. Its RU and source hashes equal the blobs. Prior evidence and adaptations are kept as a prefix.
  - Every evidence path exists at 6e04153f.
- Omission values. Quiz exclusions go from 65 on 24 records to 60 on 23. Quiz readings stay 2 on 2 (ホウ, コウ). Optional links go from 658 on 420 to 631 on 407. All 32 changed records match the reconciliation table and ledgerOmissionChanges.
- w26-reviewed-source.json (sha256 eb61806f…).
  - All 191 bindings match the RU blobs at fc7112a0 and 4a6834aa and the d63eadfa source blobs; the decisions match the checker.
  - baseReviewedRawSha256 is null for the 100 new records and equals the fb4d5721 blob for 85.
  - For the other 6 (曇る 磨く 緑 足跡 軽い 雑誌) it equals the old ledger's CRLF working-copy value; I confirmed this by recomputing over CRLF.
  - The authority and limits fields are accurate.
- Ledger-wide hash form at 4a6834aa: 6,347 records hold blob-raw hashes and 715 hold CRLF working-copy hashes. All 715 have no wave note, and every W2–W26 record uses blob hashes. W26 follows that practice.
- Progress (translation_progress.py report, both inventories, snapshot ledger), run twice. Exit 0. Both outputs are byte-identical to each other and to the committed file (10,480,480 B, sha256 470293b5…). Counts: reviewed-current 6,194; source-changed 868; pending 3,987; draft-reviewed-runtime-blocked 2. checkpointReady false, checkpointAuthority null. All 191 W26 paths are reviewed-current.
- validate.py: 0 errors, exit 0.
- build_manifest.py, run twice: «7062 files … version c06c51bf33187796». manifest.json stays 633,898 B, sha256 9ce03d7e…, both times.
- check_content_budget.py after the manifest: exit 0. Files 7,071; entries 7,080; retained 21,822,384; inflated 21,840,548; local zip 10,527,734; listening media 0. Equal to the receipt.
- Full test suite: `python -X utf8 -B -m unittest discover -s tools -p test_*.py`, with no GIT_DIR override so that fixture repositories stay in their own temporary directories. Ran 408 tests, OK, exit 0.
- Live spot checks at 4a6834aa, without --ledger:
  - W25 checker: 204 errors; W24 checker: 190. Both equal the receipt.
  - W25 at base fb4d5721 has 0 errors. Head minus base: 204 added, 0 removed. Every added error names one of the 207 paths changed from fb4d5721 to 4a6834aa, matching the receipt.
- w26-author-validation-001.json (18,183 B), read whole: its hashes, budget figures, test count and the two live counts above match my reruns. The reconciliation's acceptance-verification paragraph (l492–512) matches the receipts.
- No learner line was reread: learner bytes are unchanged since a6ed69b6 (recheck 002).

Verdicts: correctness CLEAN (learner bytes unchanged since my 002 CLEAN); coverage CLEAN; Russian comprehensibility CLEAN (carried from 002); records CLEAN; acceptance accounting CLEAN.

Findings: no defect.
- F1 and O1–O4, O6, O7, O10 and O12 stay resolved.
- O5, O8, O9 and O11 stay optional. I accept the not-adopted reasons; O8 also remains an open limit.
- 002 precision notes: the 爆 l41 wording is optional; the other two are resolved by resolution 002.

Optional (no action needed):
- Ledger evidence on 4a6834aa, and resolution 002, cite w26-closure-final.json, which exists only from 6e04153f on. It resolves at the final snapshot, but 4a6834aa alone has a forward reference.
- baseReviewedRawSha256 records the old ledger's value: a CRLF working-copy hash on 6 records and null on new ones, not always the fb4d5721 blob hash. A one-line note in the limits field would make this explicit. It is consistent as recorded.

Author-run results I did not repeat:
- the 281 closure-test count by wave (I ran the full 408 as one suite);
- the W8–W25 accepted-tree replays and the W24 merge replay at d7fd49e2;
- the live counts for W8–W23 and the attribution for any checker except W25;
- the uncommitted mechanical script;
- the mutation campaign, which was not rerun at acceptance either.

Limits:
- Review 001's limits stand:
  - the 14 Russian-only guards are UNVERIFIED as to necessity, because no Russian usage corpus was available: 軽 楽; 焼 燃, 揚; 貿 換; 録 籍; 革 皮, 肌, 改; 胸 感, 情, 心; 巨 大; 枝 支; 大して なにも;
  - the 献 [独] absence claim is UNVERIFIED;
  - Ozhegov «вместимость» and Daijirin シャワー were not checked;
  - I did not rerun the word title-overlap scan or the 133 O pairs, and reproduced 8 of the 148 mutants;
  - O8 (博士課程 against аспирантура or докторантура) has no checked source.
- No native-speaker, device, app, release or learning-effectiveness judgment.
- Preservation:
  - My unique work is review 001 (already recorded verbatim, hash verified), recheck 002 (both deliveries documented) and this report. Please record this report verbatim with its hash.
  - My session's helper scripts and temporary trees are not needed: every result above can be reproduced from the committed tools. After that, nothing unique remains. I will not archive myself.
- Model: Auto mode; the underlying model cannot be established.
```
