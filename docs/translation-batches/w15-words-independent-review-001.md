# W15 independent learner review, 2026-12-06

Public summary of the single read-only nested reviewer's initial review. Snapshot: RU `8d862c17f78126a95221395c0262d58fca618692`, which contains the [initial learner candidate](w15-words-reconciliation.md) `e4e4d2757889a992cfe647e7b75c4a2720d4c489`. Base: `4f9ce57a1ce9c4a602dd734df7ce3a813afe78cb`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; preceding EN: `6af98cb717755690a9ca793e5454a96ebd7a8f9f`. The review precedes every correction. The author's response is in the [resolution](w15-words-review-resolution-001.md).

The reviewer, a native nested app session, returned **one report** on this snapshot. It says the app's Auto model selection chose the model and that the actual underlying model cannot be determined, so this record does not attribute the report to a model or family. The reviewer read only immutable Git objects, included no uncommitted content, made no repository or GitHub writes and delegated nothing.

## Scope actually read

- **55 new words:** each read whole, including metadata, every example and translation, comparison, nuance and citation, against its complete EN target card: こらえる たえる つまずく どうぞよろしく どっと どなる のこぎり はしご はじめまして ばつ ばね ひとまず ひとりでに ふざける ぶらさげる ほどく ぼろ まあまあ まごまご またぐ まぶしい まぶた まもなく まれ むく めっきり 且つ 享受 儲かる 儲ける 全般 凌ぐ 凌駕 凝らす 凝る 凝固 凹む 出張 力強い 励ます 励む 勧告 北極 南極 取り入れる 取り出す 吊る 吊るす 呼び出す 呼び掛ける 嗅ぐ 塞がる 塞ぐ 激励 的.
- **5 whole reconciliations:** whole RU and EN cards, complete RU base-to-learner diffs and complete previous-to-target EN diffs of kanji/受, 告, 固 and words/学問, 慰める.
- **18 other existing cards:** complete diffs of the restored-reading kanji 勧 凌 励 且 享 凝 凹 堪 的 耐 and of the wrapper-only kanji/張 極 激 般 and words/におい 引き出す 応援 採る. The 14 registered edits were compared with their exact EN lines and the ticket and #7 rulings.
- **Records and tooling:** the complete reconciliation, status register, author-validation receipt, W15 checker and its 391-line test file, tracing the imported W10 and W13 functions. Intake: all 78 adaptation and scope claims read; all payload hashes, Git IDs, metadata and link projections, dictionary hashes and proposed omission fields compared programmatically. Candidate output: every field compared with a fresh checker result, apart from its deliberately earlier revision.
- **Dictionary evidence:** the 55 cited dictionary entries (all forms, readings, restrictions and senses) in the 33 pinned EN evidence files, not every unrelated entry in those files; the comparison entries for ぱらぱら and 利用, the five Russian-only guard rationales and the relevant complete existing comparison cards; the Japanese and Russian dictionary passages cited below and in those rationales.
- **Titles:** all 4,762 RU word titles scanned and the 35 exact-segment pairs checked. This is not a full semantic reread of 4,762 cards.

## Verdicts

| Facet | Verdict |
|---|---|
| Japanese correctness | NEEDS FIX (quiz-answer safety, F1–F4) |
| Declared coverage | NEEDS FIX (exit-status regression coverage, F5) |
| Russian comprehensibility | CLEAN within the read learner text |

CLEAN is not a native-speaker or learning-effectiveness certification.

## Findings

All five are Medium with high confidence. For F1–F4 the reviewer places the defect in the declared content and pair contract, not in a reproduced Android grading incident.

| ID | Facet | Location | Finding | Proposed fix |
|---|---|---|---|---|
| F1 | correctness, quiz | `words/まもなく.md:4,9` | The new label «скоро; вскоре» is a valid answer to bare もう, but neither card excludes the pair. `words/もう.md:23–27` teaches もう meaning «скоро» without すぐ; its short title «уже; больше не» does not limit that question. | Add the direct まもなく→もう guard with evidence, without building a transitive time-word group. Cited: [Progressive Japanese-English, もう ❷](https://kotobank.jp/jeword/%E3%82%82%E3%81%86); pinned JMdict 1215290 sense 1. |
| F2 | correctness, quiz | `words/凹む.md:4,9`; `words/塞ぐ.md:4,9` | «падать духом» and «унывать» overlap in the explicitly taught emotional senses, with no direct 凹む–塞ぐ exclusion. Both cards exclude 沈む and しょんぼり; those edges do not protect this pair. | One direct guard, keeping the distinct physical senses and transitivity explanations; not a claim that the verbs are interchangeable. Cited: pinned JMdict 1179200 sense 3 (batch-76) and 1602590 sense 5 (batch-74); Digital Daijisen [へこむ](https://www.weblio.jp/content/へこむ) sense 2 and [ふさぐ](https://www.weblio.jp/content/ふさぐ) sense 6. |
| F3 | correctness, quiz; record rationale | `words/ばね.md:4,9`; `w15-words-reconciliation.md:85–87` | Writing «движущую силу» rather than «стимул» in the example does not make the 刺激 label «стимул; раздражитель» wrong for figurative ばね. Both Japanese entries support a prompting cause, not merely a shared English gloss. | Add ばね→刺激 and correct the "worded to avoid an overlap" rationale; keep the distinction from physical irritation. Cited: Digital Daijisen [ばね](https://www.weblio.jp/content/ばね) sense 3 and [刺激](https://www.weblio.jp/content/刺激) senses 1–2; pinned JMdict 1099490 sense 3; `words/刺激.md:15–23`. |
| F4 | correctness, quiz; record rationale | `words/ぶらさげる.md:4,9`; `w15-words-reconciliation.md:88` | The manner qualifier in «нести в руке» does not invalidate the broader 運ぶ answer «нести; перевозить»: ぶらさげる includes carrying an object hanging from one's hand, and neither card excludes the pair. | Add ぶらさげる→運ぶ and narrow the rationale. This protects the carrying use, not every stationary holding use; do not add 担ぐ or 背負う automatically. Cited: Digital Daijisen [ぶら下げる](https://www.weblio.jp/content/ぶら下げる) sense 2 and [運ぶ](https://www.weblio.jp/content/運ぶ) sense 1; pinned JMdict 1011250; `words/運ぶ.md:52–54`. |
| F5 | coverage, tooling | `tools/test_w15_closure.py:336–341, 355–387`; `w15-closure-check.py:217` | The tests check the integer `main()` returns, not its propagation to the process. With `raise SystemExit(main())` replaced by `main()`, all 14 tests still passed. Against this candidate with `--ledger`, both versions reported 192 errors (expected: the ledger is not updated yet), but only the original exited 1. This does not mean the unmodified checker exits incorrectly. | Add a test of the real `__main__` path with a structured audit failure, not an exception, asserting a nonzero process status, for example through a mocked Git read returning a mismatched register. It must fail when line 217 loses `SystemExit`. |

The reviewer asked to keep the existing five evidence-backed Russian-only guards and to reconcile the checker's allowed extra guards and the derived receipts with any accepted corrections. The recorded 92-mutant campaign is explicitly non-exhaustive; the F5 counterexample does not disprove its reported outcomes.

## Optional point

- The author-validation receipt's 68 "inboundWrappers" (lines 47–53) would be clearer as new link occurrences: the reconciliation correctly distinguishes 65 wrappers around existing text from 3 links in inserted lines. The count is reproducible; this is terminology, not a count failure.

## Checked without a defect

- Fresh immutable checker run: exit 0; 78 rows (55 author, 10 restore, 8 wrap, 5 whole); no errors; `verifiedLedger` false. All 14 fixture tests passed. Separate mutations of all 24 `expect` conditions and all 10 `errors.append` sites each failed a test; only the process-exit mutation survived (F5).
- Recomputed: 55 new and 23 existing runtime deltas; 42 at JLPT N2 and 13 unset; 114 example fragments; 351 EN exclusion occurrences; 40 distinct source URLs; 227 outbound cohort link occurrences with no missing destination; 16 newly restored reading values. All 35 exact-segment overlaps have direct guards, and no new title collides exactly. No intake comparison errors.
- The candidate output agrees with the fresh result except for the revision. The recorded checker, test, register, candidate-output and manifest hashes agree. Manifest: 55 added, 23 modified, none removed.
- Proposed omissions: optional links 648 on 431 records → 627 on 426; exclusions stay 32 on 16; selected-reading omissions 18 on 11 → 2 on 2. The actual ledger is unchanged. 耐 タイ, 倣 ホウ, the specified missing exclusions, 固→塊 and 慰める→慰 stay deferred, and 凝's `[凍, 固]` survives. No existing-card byte change outside the rulings was found. The absence sentences in つまずく, 塞がる and 塞ぐ are allowed by the [cited ruling](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7461897763) and true in both trees.

## EN observation

At `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`, `words/凹む.md:4,9` and `words/塞ぐ.md:4,9` both include "feel down" but lack their direct pair. The F2 evidence supports an EN-side follow-up. The reviewer made no EN change and no external post; the author passes the observation to the coordinator.

## Limits stated by the reviewer

- No device or native-reader run, corpus-frequency study, media verification or release approval.
- Not repeated independently: the author's full 196-test suite, the historical W8–W14 replays, all 92 historical mutations, the manifest double generation and the archive-budget run. Their reported outcomes remain author evidence.
- Existing restored and wrapper cards were reviewed as complete diffs, not recertified wholesale.
- Kanji facts were compared with the pinned EN and its evidence, without a fresh KANJIDIC2 extraction.
- No exhaustive semantic clearance of every possible pool pair is claimed.
- All five findings were unresolved on the pinned snapshot; the reviewer made no corrections.
