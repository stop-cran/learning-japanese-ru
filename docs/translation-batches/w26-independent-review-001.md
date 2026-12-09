# W26 independent learner-content review 001, 2026-12-09

This is the single read-only native nested reviewer's initial review. Snapshot: RU `eb2f14a9bf50c83d72583f251db4a2dcefe50617`, the head of [PR #194](https://github.com/stop-cran/learning-japanese-ru/pull/194) at the time. Its learner bytes are those of commit `39fde235`; the later commit `eb2f14a9` adds only records. Base: `fb4d57217edb1d4230da142f326e36dc75efa01f`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes every correction. The author's response is in the [resolution](w26-review-resolution-001.md).

The reviewer was a native nested app session named “W26 content review” (Copilot session `93f87474-ed0c-4b31-a250-1072bb34be40`, created 2026-12-09T16:47:15Z). It read the snapshot, the base and the target as Git objects in its own temporary trees. It was created without a model override, so it used this author session's Auto selection. The report says that the underlying model cannot be established, so this record does not attribute it to a model or family.

**Kickoff mistake, disclosed.** The author created the session with the literal kickoff prompt “PLACEHOLDER”, and the session started working on it. At about 16:48Z the author interrupted it and delivered the real kickoff as its next turn: a one-paragraph correction header followed by the prepared kickoff. The prepared kickoff is 9,497 bytes, SHA-256 `450393f452076741cf72a670f6fce786d1e3ee2e96ab8f0915d78d0663d1f30f`. The delivered message is 9,664 bytes, SHA-256 `d6a5a2be6d273e8a3fa67c6282cbc04b4c3c34472ce130f180cdc61bbfd83bd1`. Neither is committed. [PR comment 7558822216](https://github.com/stop-cran/learning-japanese-ru/pull/194#issuecomment-7558822216), posted at 16:49:00Z, announced the start and disclosed the mistake. The report below cites only the real kickoff's scope.

The report arrived at about 18:00Z as a cross-session message. The author saved its text at once: 8,269 bytes with CRLF line ends, SHA-256 `927b64c7e3a56cc8d14c474bdf804d908edca9ec5bfcc6098aa61299f0fabffb`. The block below is that text with LF line ends: 8,194 bytes, SHA-256 `d84bc2bb038ef02110c9c2b7057e5409cea58ff7de2fb871a616957113e32c10`. Its one local path was already written as `[local temporary path]` by the reviewer. Its line numbers are at the snapshot.

## Report (verbatim)

```text
W26 independent review (read-only)

Snapshot: RU eb2f14a9bf50c83d72583f251db4a2dcefe50617 (PR #194 head); no uncommitted inputs. Base RU fb4d5721; EN target d63eadfa, read only as immutable Git objects.

Scope:
- Read: all 60 new cards (40 kanji, 20 words), every line, each against its d63eadfa counterpart; the 40 stroke blobs; every hunk on the 91 modified cards (28 kanji, 63 words) and manifest.json; w26-mixed-reconciliation.md, w26-mixed-intake.json, w26-closure-candidate-001.json, w26-mutation-sites-001.json, w26-status-edits.json, w26-closure-check.py, tools/test_w26_closure.py; the ticket #193 body; the #7 ruling (comment 7461897763).
- Reproduced in [local temporary path] trees of eb2f14a9, fb4d5721 and d63eadfa:
  - unittest tools.test_w26_closure: 27 tests OK.
  - w26-closure-check.py --revision eb2f14a9: exit 0, 0 errors. The output equals candidate-001 apart from the revision field.
  - tools/validate.py: "0 error(s)".
  - The 40 stroke files are byte-equal to the target blobs.
  - The 80 added links on 78 cards are wrapper-only: stripping them gives the base bytes, except for the 25 restored front-matter lines and the 11 registered lines. Each registered line equals its recorded before/after text and the target. Inbound links to cohort cards across the 5,953 existing files equal the target's.
  - Kanji title-overlap scan: the same 14 guarded pairs.
  - Record hashes and counts recomputed. 8 of the 148 recorded mutants reproduced as recorded.
  - Absence scan with the 13 ticket phrases: base 405 lines in 351 files, snapshot 404 in 350. Only 催 l45 was removed and nothing was added. I also grepped separately for substitution prose (заменён, вместо него).
- Sources: the JMdict entries the cards cite (including 1523940, 1350610, 1415150, 1585310, 1412970, 1188490 and 1584820); Kotobank Daijisen and Nikkoku for シャワー; Weblio; ru.wiktionary for «вместимость».

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility NEEDS FIX (one minor line, F1); records CLEAN (update them with the F1 fix).

Findings:
F1; minor; absence/process prose (Russian learner text); kanji/磨.md:46, and reconciliation l133, l140-141 and l354.
- Defect: l46 «В вариантах ответа 歴 заменён на [原]…, а 庫 — на [座]…» is Russian-only process prose. It tells the learner about options they never see and about a substitution. It is the same kind of line as the base 催 l45 sentence that this wave deletes, and it is the only such line among the 7 adapted lessons; the other 6 are neutral shape comparisons that end by saying the kanji are different («…разные кандзи»). It goes stale when 歴 or 庫 gets a lesson and the target options are restored. The phrase scan cannot catch it because it has no absence word, so "Added: none" at l354 is true only for that phrase list.
- Fix: replace it with a neutral comparison, for example «- У [原](原.md) («исходный; поле; равнина») сверху слева навес 厂, как у 歴, а у [座](座.md) («сидеть; место для сидения») — навес 广, как у 磨 и 床. Это разные кандзи.» Record the disposition at l354 and in the notes at l140-141, and reword l133 from "explained" to "compared".
- Evidence:
  - The target 磨 has no substitution line; its Notes end with the 歴/庫/[床] comparison (RU l45).
  - The #7 ruling covers "Russian-only absence or deferral prose that the translation adds".
  - Ticket #193 l63 asks only to replace each distractor and record the adaptation.
  - The shape facts in l46 are correct.
- Confidence: high that the line is Russian-only substitution prose; medium that the ruling's "deferral prose" covers it (the coordinator's call).

No other defect found.

Per-facet notes (no finding):
1. Japanese: on all 60 cards, readings, quiz readings, meanings, examples and their translations, JLPT, kanji lists, radicals, stroke counts and sources match the target. The Russian additions agree with JMdict.
2. All the requested clusters were read: meaning and shape neighbours, the two-sense kanji, word senses and false friends. Voice, transitivity, subject/object and the direction of each comparison are correct. No comparison rests only on a shared English gloss:
   - 夕立/シャワー has Japanese support: Daijisen and Nikkoku give no rain sense for シャワー.
   - 容積/能力 has a Russian bridge (see Optional).
3. The six Russian-side claims (大工 l25, 大学院 l16/l29, 孝行 l15, 実習 l31, 大して l21, 姪 l32) are accurate and none contradicts the target.
4. Quiz safety:
   - The 14 kanji pairs were reproduced, and the ticket pairs are adjudicated soundly.
   - I read all 31 Russian-only exclusions. 焼 [揚], 胸 [感, 情, 心] and 大して [なにも] are reasonable conservative guards.
   - The 8 adapted distractors exist as cards, are plausible by shape and are not correct answers.
   - The 22 restored positions and 4 restored exclusion lists equal the target.
5. Closure is as reproduced above. 激 l57 (漢 removed) and the other 10 registered lines match their records. No line became stale: the base 激 l57 mention of 漢 is gone, and 径 l58 is still true.
6. Absence prose: only F1.
7. Records agree with the objects; for l354 see F1.
8. Routed questions:
   - 陸 «материк» is supported by JMdict 1415150 (大陸). 焼ける «сгорать; печься» is supported by JMdict 1350610.
   - 階 l46 is the exact registered after-text, and the target has no 陸 link. Linking 陸 is optional.
   - 献 [独]: W26 adds no such guard and leaves 献 unchanged, so there is nothing to verify in this wave.
   - Each restored or adapted distractor reads as a wrong answer in its own lesson's prose, apart from 磨 (F1) and the thin 爆 l41 (see Optional).
   - 大工 l25 is fine: «большой рабочий» appears only inside the denial.

Optional:
- 爆 l41 compares 暮 with 替, which neither the target body nor the Russian options show. Compare 暮 with 爆 instead (日, dense top).
- 容積 l31: the 能力 contrast comes from the English "capacity". A Russian bridge exists («вместимость» = «способность вмещать», ru.wiktionary). State that bridge or drop the sentence.
- 容積 l23: «мера протяжённости» for 積 reads as length; «величина (площадь, объём)» fits 面積/体積/容積 better.
- 夕立 l31: «не погодное явление» is absolute, but ja.wiktionary lists a rare にわか雨 sense; «обычно — душ» would be safer.
- 激 l57: «Варианты 敷 и 洗» omits 滴, the third option (l54 covers its form).
- 家主 l37: «живёт в этой семье» could be «член семьи» or «живёт в доме».
- 燃 l41: «Горит само то, что 燃える» is awkward.
- 大学院: at l16 and l29, «программы магистра и доктора» may suggest докторантура. At l18 and l19, «в магистратуру или аспирантуру» reads heavily. At l33, «последипломного» could be «послевузовского».
- 綿 l40 is dense. 実る l16 has an awkward word order: «В переносном смысле 実る усилия…».

Limits:
- The 14 UNVERIFIED Russian-only guards stay UNVERIFIED because no Russian usage corpus was available: 軽 楽; 焼 燃, 揚; 貿 換; 録 籍; 革 皮, 肌, 改; 胸 感, 情, 心; 巨 大; 枝 支; 大して なにも.
- I did not rerun the word overlap scan (85 pairs, 23 guarded), and I did not adjudicate the 133 O pairs myself.
- I did not check Daijirin for シャワー or Ozhegov for «вместимость».
- Beyond the 8 adapted lines, distractor body prose was spot-checked. Only 8 of the 148 mutants were reproduced.
- The absence phrase list was taken from the ticket.
- No native-speaker, app, device or learning-effectiveness judgment.

Model: Auto mode selects the model, so the underlying model cannot be established.

I stay available in this session to recheck fixes.
```
