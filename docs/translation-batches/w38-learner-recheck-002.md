# W38 same-reviewer learner recheck 002

Reviewer: native session `2d4a6a2c-45df-4ed5-8c54-6a4534afb860`, the same reviewer as [review 001](w38-learner-review-001.md). Auto-mode AI agent; the concrete model is not established and no model family is claimed. This is a bounded correction recheck, not a second independent review, a new full audit or a native-speaker assessment.

## Snapshot and scope

Head `1bdc3b45f77a4a25b2ac43e254a95435d4ef5db4` (tree `271ea5fc8be276d8c25a26ab6ec323195c73f034`; parents `9562829f2bb8c11bef4ec13b3176b108b78fdf3d` and author correction `9d1853241705235c2ca8bab23a2c90f22c030b06`). Decisions are read at the same head. Previously reviewed: `c825e09abdaa354c53bd2d24d43e80dd457180b0` with decisions `ce5c45d7f2a6c2c3df7fc015bc8bd822266766a7`. Fixed EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; RU base `badac2b66e87a56af0e934e75b61eedb5a7c759c`. The reviewer worktree was advanced ff-only from the 001 report commit `72021106903535da86f96dd88dd92ce85c0d179c`; clean, with no uncommitted changes included.

Returned reads in this recheck:
- the complete runtime diff `c825e09`→`1bdc3b45`;
- current `kanji/気.md:50-52` and `kanji/騒.md:33-40`;
- the complete `ce5c45d7`→`9d185324` diffs of `w38-author-decisions.json` and `w38-reconciliation.md`;
- for regression context, fixed-target `articles/ki-expressions-attention-and-feelings.md` lines 1-6, 183-186 and 210-212, and the unchanged `words/気.md:57-59`.

Byte-identical objects were verified by hash and not semantically re-reviewed. Review 001 remains the basis for them. Details: [coverage](w38-learner-recheck-002-coverage.json).

## Findings

**F1 — resolved; Russian comprehensibility/precision; `kanji/気.md:52`.** Now: «Учите каждое из них целиком: значение задаёт всё выражение или слово целиком (в выражениях — также частицы и глагол), а не один знак 気.» The whole word or expression is the unit of meaning. Particles and the verb are tied to expressions only, so 元気/人気/本気 (line 50) are no longer described as particle-and-verb phrases. This matches the article's introduction (lines 3-5) and its separate section "Nouns and compounds: use the other kanji as a clue" (lines 183-212). No new Japanese claim. The unchanged `words/気.md:57-59` says only «учите каждое из них целиком», so it needs no parallel fix. Optional, no action required: «целиком» now appears twice in the sentence; this repetition comes from the 001 suggested wording. Confidence: high.

**F2 — resolved; Japanese correctness (source-bounded wording); `kanji/騒.md:36` and `kanji/騒.md:40`.** Erratum to 001: it cited only line 36, the うれい table row, but quoted the paragraph at line 40; both carried the unbounded «только». Now:
- row 36: «среди проверенных здесь источников чтение указано только в KANJIDIC2; без слова-примера; для вопросов здесь не выбрано»;
- paragraph 40: «Из проверенных здесь источников чтение うれい приводит только KANJIDIC2: …».

The bound points to the sources named in the paragraph: the Joyo table, the Daijisen character entry and the JMdict search. Neither line asserts absence from other references. No source, example, metadata or quiz reading changed: `kunyomi` keeps うれい, while `quizKunyomi` stays [さわ.ぐ, さわ.がしい]. Confidence: high.

Optional 001 style items (`kanji/騒.md:21`, `words/気付く.md:76`, `words/雰囲気.md:46`) are untouched, remain optional and were not reassessed.

## Regressions and author records

The runtime change is exactly three lines: `気.md:52` and `騒.md:36` and `:40`. Line counts are unchanged (54 and 62). No link, heading, Japanese example, frontmatter or quiz field changed; neither file has CR.

The author records match the bytes:
- `w38-author-decisions.json` updates the 気 disposition and adds an F1 adaptation;
- it updates the 騒 hunk reason ("うれい attributed to KANJIDIC2 within the checked source set") and adds an F2 adaptation;
- `w38-reconciliation.md` updates the 気 and words/気 rows and adds an F1/F2 section and a review-status line.

The cited article lines 3-5 and 183-212 were verified. The records claim no new source, capture or article. Their "same-reviewer recheck pending" status is answered by this report, not by any reviewer edit of those records.

## Exact-byte evidence

All 54 objects (53 cards and `strokes/騒.json`) were compared by Git blob between `c825e09` and `1bdc3b45`:
- 52 are identical (51 cards and the stroke);
- `kanji/気.md` raw SHA-256 changed from `d9510d35ac834044dd11f837837ffb09eea0aad03050b0e6799c0fc97d8c8576` to `dbcae374056a10716a2dc22ebcdbc55a93024b5348934aca7c8535a28560f31b`;
- `kanji/騒.md` changed from `1e27b9dda028e21e960349338479f113b8bb6ce9afdcf3e3d243b61ad9b7c89f` to `a4bf5b31843a25db1e5f637256d6f9f6d70a9bea3f81336c32b6712b3d92f57d`;
- `strokes/騒.json` is 4277 bytes, raw `e52650523ffcbdafba1db9f1d4b467e1deac5ae45c0d08ec2d99c538fd1050fa`, unchanged.

All 54 objects at the head equal the author correction commit, and none contains CR. Outside `docs/`, the only paths changed since `c825e09` are these two cards.

## Commands

- `python -X utf8 -B docs/translation-batches/w38-closure-check.py --revision 1bdc3b45f77a4a25b2ac43e254a95435d4ef5db4 --decisions-revision 1bdc3b45f77a4a25b2ac43e254a95435d4ef5db4 --output <private>`: exit 0, `errors: []`, objects 54, `verifiedLedger: false`.
- `python -X utf8 -B tools/validate.py` on the clean head: exit 0, `0 error(s)`.

## Verdicts

Correctness **CLEAN**; scoped coverage/dependencies **CLEAN**; Russian comprehensibility **CLEAN**, all within the W38 delta boundary. Verdict: **accepted-qualified** for exact runtime and decisions `1bdc3b45f77a4a25b2ac43e254a95435d4ef5db4`. The canonical [acceptance](w38-learner-acceptance.json) supersedes the initial [acceptance 001](w38-learner-acceptance-001.json), which is preserved byte-for-byte. Review 001 and its coverage are unchanged.

## Scope correction

Review 001 (Limits) called reverse quiz guards controller ledger work. Corrected: reverse quiz guards are entirely **out of W38**. They are neither reviewed here nor W38 controller work. D7 cleanup of stale or malformed cohort-ledger omissions remains controller work.

## Limits (retained)

- CLEAN means no confirmed fixable defect within this boundary. It is not absolute correctness, full-corpus parity, native-speaker approval or learning effectiveness.
- No qualified or UNVERIFIED claim is upgraded. These inherited card qualifications remain as written:
  - the non-etymological 騒 mnemonic;
  - the 物騒 non-derivation sentence;
  - the editorial JLPT label;
  - the source-bounded うれい attribution.
- Inherited provenance was not re-captured: the JMdict entry IDs, the KANJIDIC2 snapshot 2026-11-02 and the continuation snapshot 2026-12-01. The card's Joyo PDF and JMdict うれい search also remain inherited. The 001 dictionary lookups were not repeated in this recheck.
- The D1 articles were used only as fixed-source context; their RU publication is not assessed (D5).
- The stroke data was checked for raw identity only. There is no media, reader-rendering, device, package, activation or release approval.
