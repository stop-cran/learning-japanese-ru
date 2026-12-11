W32 learner recheck: independent reviewer, read-only

Snapshots: S1 = b6410d2bfd554e9671f3b9ded8bfd6d258511bc1, the six-card successor of my reviewed 105c7eddf9a8c66693125cb428b3890a7697e55a. S2 = f5fdbf25d5049f16562f846aca2513ab454b6658, the final learner revision; decisions revision is S1. EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f; W31 base 9513d7bb3c899e52a024ce29d9e59552a577d76f. Record commit 2112b18c8c0f8c572369f7ac5c4938206c8179bd descends from S2 and adds only the record; its kanji/, words/, strokes/ and manifest match S2. I used immutable Git objects only. The worktree stayed clean and nothing was edited or published.

Extent read: the complete 105c7ed→S1 card diff; 隊:49-56, 料亭:13-39, 漠:41-48, 冶:1-53, 贈呈:1-36, 懐:1-16 and 57-74; 冴 metadata, readings and notes; the dated adjudication (82 lines) and w32-guard-amendment-002.json in full; all 7 cited EN locators, decoded; KANJIDIC2 懐 and 冴. For S2: the full diff from S1; 羊, 鉛 and 冴 lines 26-39 and their frontmatter; the absence-wording record in full. Bytes unchanged since my 105c7ed review were not re-read.

PROVENANCE
- 038932d8 and 105c7ed: kanji/ and words/ are identical (git diff --quiet exits 0). They differ in 47 strokes/*.json files, absent at 038932d8, and in manifest.json. The amendment's snapshotClarification is accurate. Adjudication:3, which calls 038932d8 the starting reviewed snapshot, holds only for cards; it does not carry stroke or manifest claims.
- All commits from S1 to S2 and the record commit have valid signatures (G, key 9D94B9D311BD26A7). S1 is an ancestor of S2.

MECHANICAL EVIDENCE
- Checker on S1 with decisions S1: exit 0, errors [], verifiedLedger false; author 59, defer 7, wrap 66, restore 10, copy-strokes 47. I ran the successor's own w10/w13/w32 scripts, byte-identical to their blobs, from a temporary copy with GIT_DIR set.
- Checker on S2 with decisions S1: the same result (exit 0, errors []).
- Caution: the pre-amendment checker from 105c7ed reports exactly two metadata errors on S1, for 冶 and 贈呈. That is expected; use the successor's script.
- Title screen, rerun independently on S1 (titles are unchanged in S2): 1,143 kanji and 5,013 words; 52,593 + 60,078 pairs; 44 hits (27 kanji + 17 words); no identical titles.
  - Kanji: 20 guarded, 7 unguarded (乃/及, 印/寅, 印/巳, 寅/符, 巳/符, 畝/程, 荒/鴻).
  - Words: 9 guarded, 8 unguarded.
  - New-card RU-only exclusions: 21 values on 17 cards, which is 20 on 16 kanji plus 冴える→はっきり in final position.
- The amendment's originalDecisionsSha256 (fb562c8d...) equals the hash of w32-existing-edits.json at both 105c7ed and S1.
- Locators: each of the 7 decoded line ranges is exactly one complete entry with the cited ent_seq.
- Hashes all match:
  - gzip, raw 4b481a09... and decoded 51c23dc5...;
  - 処 62b31246..., 処理 d2cca469... and w32-reconciliation.md 9a5c96fa..., unchanged at 105c7ed, 038932d8 and S1;
  - the six corrected card hashes against the record;
  - the S2 manifest entries against the three new blobs.

FINDING STATUSES (S1 bytes, unchanged in S2)
- F1, 隊:51-53: resolved.
  - :51 now contrasts 社 explicitly. «рота» matches JMdict 1956610 sense 2 "company (of troops)".
  - :52 is supported by 1499430 "force; unit; corps; squad; troops; party" for 部隊.
  - :53 presents 体, 身 and 秒 as contrasts and says the 18-value list at :14 (unchanged) is an option-selection rule, not equivalence.
  - Limit: the 勢 and 協 statements concern their RU labels only. I did not check 勢 for a military-force sense; I read no pinned capture for it.
- F2, 料亭:20 and :24: resolved. The wording is natural, and :24 is marked as an explanation of meaning, not etymology.
- F3, 漠:44: resolved.
- U1, 冶:14 and :51: resolved as a qualified conservative guard.
  - The 処 title «обрабатывать; разбираться с чем-либо» does not restrict its first segment.
  - JMdict 1342510 gives "processing; dealing with; treatment; disposition; disposal" and does not name materials. As recorded, the materials reading rests on RU 処理:16.
  - The card claims no equivalence with smelting.
- U2, 贈呈:8 and :32: resolved.
  - The list now equals EN d63eadf exactly, 9 values in source order.
  - :32 matches 1403570 "presentation (of a gift, prize, etc.)" against 1351910 "prize; award".
- 懐:64: resolved.
  - KANJIDIC2 gives 懐 "become attached to" = «привязываться».
  - 1150410 sense 1 is "love; affection; care". Sense 2, "attachment; craving; desire", is marked as a Buddhism field and is expressly not used as the basis.
  - The 愛 title is «любовь; привязанность». The guard is kept; whether it is needed remains UNVERIFIED, as recorded.
- Old-record qualifications (adjudication:29-35): accepted as withdrawals. They make no new claim that a guard is needed.

S2: THE THREE CHANGES ARE CLEAN
- 羊:32 «Здесь дано для узнавания; для практики выбрано ヨウ.» matches quizOnyomi [ヨウ] and quizKunyomi [] (same as EN).
- 鉛:32 «здесь дано для узнавания, а для практики выбрано エン.» matches [エン] and [] (same as EN).
- 冴:29 «...выбрано только さ.える; остальные чтения приведены для справки и узнавания.» matches [] and [さ.える] (same as EN). It agrees with rows :33-37: ゴ is for recognition; コ, こお.る and ひ.える are reference only.
- All three are positive and grammatical (neuter «дано» agrees with «чтение»).
- No Japanese reading, example or quiz fact was lost. The removed sentences stated course-resource availability; words/羊.md and words/鉛.md are in fact absent.
- As the record says, its phrase screen is not exhaustive. I did not rescan all 59 lessons.

REMAINING ISSUES: non-blocking guard-necessity questions, not unsupported teaching
R1, P3: cold-meaning options for 冴 are not excluded.
- The overlap has direct support. KANJIDIC2 lists "cold" among 冴's meanings. JMdict 1297050 sense 6 is "to become frigid; to become intensely cold", marked as the original, now somewhat old-fashioned meaning. 冴:23 and :33 (冴寒 «сильный холод») teach it.
- Fallback option selection (content-format-reference.md:91-96) may show 冷 «холодный; охлаждать» or 寒 «холод; холодная погода» as a wrong option for 冴. Neither card excludes the other, and EN is equally unguarded.
- Adjudication:33 discusses only 晴.
- Remedy: add conservative direct exclusions 冴-冷 and 冴-寒, or record these pairs as UNVERIFIED in necessity. 凍 is weaker, since こお.る is reference-only.
- Confidence: high that the overlap is sourced; necessity UNVERIFIED.

R2, P3: the broader-category exclusion criterion is applied inconsistently.
- Several W32 cards say a broader category is not an unambiguously wrong answer and exclude it: 蚊:47 and 蛍:48 (虫), 鶏:45 and 隼:47 (鳥), 椎:48 (骨). EN word cards do the same (the 獣, 柳 and 桃 words exclude species words and 木).
- These kanji pairs are still not excluded:
  - 木 «дерево; древесина» with 松, 柳, 桃, 椎 (кастанопсис) and 梅;
  - 獣 «зверь; животное» with the new 鹿, 豚, 羊 and 鯨, and with existing 犬, 牛, 馬, 猫 and 象;
  - 畜 «скот; домашние животные» with 豚, 羊 and 馬;
  - 果 «плод; итог» with 桃 and 梅;
  - 肉 «мясо; плоть» with 豚 «свинья; свинина».
- Adjudication:34 leaves these pairs UNVERIFIED without mentioning the batch's own criterion.
- Remedy: either state what distinguishes the 鳥, 虫 and 骨 cases, or add direct exclusions for the analogous new-card pairs.
- Why this does not block: the target's own specific label is always among the options, and no card teaches a false meaning. The list above is a spot check, not exhaustive.
- Separate UNVERIFIED item, not a finding: 冴/晴, «ясный» against «ясная погода». This is a word-form-level overlap that the exact-match title screen cannot catch.

VERDICTS (scope: the rechecked bytes on S1 and S2)
- Correctness: CLEAN. The changed bytes contain no confirmed teaching or Japanese defect; whether R1 and R2 need guards is UNVERIFIED.
- Coverage: CLEAN for the assigned recheck scope.
- Russian comprehensibility: CLEAN.
- Final verdict on S2 (f5fdbf25): nothing consequential blocks qualified source acceptance, provided R1 and R2 are either addressed or carried forward as explicit UNVERIFIED guard-necessity qualifications.
- My 105c7ed report stays valid only for bytes unchanged since 105c7ed. This is not PR, platform, device or release approval.

LIMITS
- No client, device or reader run, and no learner data.
- I did not reproduce validate.py with materialized strokes, because it would write files.
- I did not check 勢, 晴, 寒 or 冷 against a pinned KANJIDIC2 or JMdict capture.
- The title screen matches literal tokens only; it cannot see word-form or broader-category overlaps.
- The checker's result is mechanical evidence, not linguistic approval.
- For 12 new kanji, the exclusion lists do not start with the EN list because of recorded substitutions. They are unchanged since 105c7ed and were not re-reviewed.
