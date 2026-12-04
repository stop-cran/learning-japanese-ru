# B257 (words batch 96) — W2 independent review 001

Date: 2026-12-04. Wave W2 of [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7), ticket [#145](https://github.com/stop-cran/learning-japanese-ru/issues/145).
Reviewer: one native nested read-only app session ("B257 W2 independent review"); the underlying model was selected by Auto mode and is not identified.
This is a new execution. It supersedes the unavailable `257-words-batch-96-review-execution-003.json` as acceptance evidence and does not relabel any earlier B257 record.
The report below is reproduced as returned; dispositions follow it.

## Report

Snapshot: RU ec8403d7a823c5ebe7d70e4dc40bf16a12216479 (signed G; parent 87a41df2 = origin/main), no uncommitted changes. EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f; also EN 6af98cb7 for the deltas on 明/下旬/日陰/普及/書道/汗. Reviewer model: unavailable (Auto mode).

Scope: all 36 assigned learner files, read in full RU against EN d63eadf: 30 new words (下旬 光線 写る 工夫 捩る 捻る 日の出 日差し 日帰り 日当たり 日時 日用品 日程 日課 日陰 早口 明け方 映す 映る 昼寝 普及 曖昧 曲げる 曲線 更ける 書籍 書道 月末 月給 有料); the 汗 correction diff; navigation-only diff lines in kanji/方, kanji/明, words/写す, words/直線, words/カーブ. Also checked EN 6af98cb->d63eadf diffs for 明, 下旬, 日陰, 普及, 書道, 汗. Read reconciliation-001.md and intake.json for the declared deferrals. Did not read any other 257-* review files.
Mechanical checks: python -X utf8 -B tools/validate.py on a full scratch checkout of ec8403d7 gave "0 error(s)", exit 0. Compared EN and RU link sets per file. Compared front matter field by field. Built an index of 4363 RU word titles to check every new title and quiz_exclusions entry for collisions. Spot-checked JMdict senses through the jisho API (捩る, 捻る) and the Russian «рассвет» on gramota.ru.

Verdicts: correctness CLEAN; coverage CLEAN; Russian comprehensibility NEEDS FIX (one minor quiz-safety pair; text otherwise clear and natural).

Findings:
1. Minor; quiz safety / Russian; words/日の出.md:9 (quiz_exclusions: [昇る]), title on line 4 «восход солнца; время восхода солнца».
   Defect: there is no direct pair between 日の出 and 夜明け («рассвет; утренняя заря», words/夜明け.md, no exclusions) or 明け方 («время около рассвета»). Russian «рассвет» covers the moment the sun appears. Большой универсальный словарь (gramota.ru) defines it as «время суток, когда ночная тьма сменяется утренним светом… перед появлением солнца и при его появлении» and gives «закат» as its antonym. A Russian learner can therefore reasonably pick «рассвет; утренняя заря» for 日の出, and «восход солнца» for 夜明け/明け方.
   EN has no pair here because there "sunrise; time of sunrise" and "dawn; daybreak" are lexically separate, so the risk is RU-specific. The author already added the analogous RU-only pair 明け方–夜明け, and RU 日の出:32 itself presents 夜明け/明け方 as the broader «рассвет».
   Fix: add 夜明け and 明け方 to the 日の出 quiz_exclusions. These are direct symmetric pairs, so editing one side is enough. Alternative: narrow the titles. Both targets exist in RU.
   Confidence: medium. The Russian lexical overlap is sourced, but the app's quiz distractor selection was not run.

Coverage notes (no defect):
- Every EN link missing from RU points to a target absent from the RU tree: kanji 線, 旬, 陰, 及, 普, 籍, 課, 汗; words ねじ, 日の入り, 明瞭; article ways-arts-and-teachings. This matches the declared deferrals, plus a few more absent kanji that are likewise left as plain text.
- One exception: 光線 drops links to words/桁 and words/軽い, which exist in RU. They sat in a paragraph about English homonyms of "beam"/"light", which is irrelevant to a Russian learner, so dropping it is justified.
- 書道: the d63eadf pointer to ways-arts-and-teachings is omitted (target absent). Deferral consistent.
- 明: the d63eadf additions (明瞭 line and JMdict 1532620 metadata line) are deferred as declared. The diff only adds the 明け方 link, which is correct.
- 汗 matches the d63eadf correction: 汗をかく is the first example and 汗を拭く the second, and the explanation follows that order.
- Navigation diffs all resolve and are correct: 方→明け方; 明→明け方; 写す→写る, 映す; 直線→曲線; カーブ→曲線.
- Front matter matches EN in word, reading, jlpt, type, kanji, tags and the EN quiz_exclusions, except for the localized titles and these RU-only additions: 工夫 +発想, 仕方; 捻る +思い付く; 日の出 +昇る; 明け方 +夜明け, 朝; 昼寝 +夢. Each target exists, and each is justified by an RU title overlap, e.g. «сон» in 夢 «сон; мечта», or «восходить (о солнце)». 有料 has no exclusions, as in EN. 料金 «плата (за услугу)» differs in part of speech; no collision.
- Title collision sweep for the remaining new titles found no unguarded overlap. Examples: 曲げる–傾く, 曲線–カーブ, 書道–習字, 書籍–本/書物/図書, 月末–下旬, 月給–給料, 更ける–深夜/遅い, 曖昧–ぼんやり, 有料–無料. 書籍 «книжное издание» against 雑誌 «журнал; периодическое издание» is distinguishable by the modifier.

Japanese correctness notes (no defect): readings, transitivity and particles are kept faithfully. Examples: 写る が/に; 曲げる を and the 曲がる pair; 更ける as intransitive ichidan with 夜が; 有料の rather than *有料な; 月末 ゲツ+マツ without っ against 月給 げっきゅう. Rare or alternate forms are flagged as in EN: 枉げる, 深ける, しょじゃく, つきずえ, and the 有料道路 abbreviation. Kanji explanations are marked as meaning aids, not etymology (e.g. 曖昧). Senses are bounded as in EN, e.g. 捻る senses 1–7 match JMdict via jisho.

Optional:
- 下旬:35 «не означает последнюю треть года» is a carry-over of EN "last third" (EN title "last third of a month"). Next to the RU title «последняя декада» it reads slightly odd. Possible rewording: «не означает конец года или последние десять дней произвольного периода».
- 写る:17 «а сама фотография — に» is firmer than EN "can take に". Possible wording: «место на снимке может отмечаться に».
- 映す: the gloss «Я отразил своё лицо в зеркале» is understandable but stiff. «Я посмотрелся в зеркало (увидел своё лицо в зеркале)» would be more natural.
- 早口 omits EN's caveat that the word does not imply persuasive or dishonest speech. That caveat targets the English "fast talker" connotation, and RU already says «описывает только скорость речи». The omission is fine.
- kanji/明: 夜明け stays plain text although words/夜明け.md exists in RU. This is pre-existing and outside the reviewed diff lines.
- Out of scope but present in ec8403d7: tools/__pycache__/build_manifest.cpython-313.pyc and tools/__pycache__/content_language.cpython-313.pyc are committed. These look like accidental bytecode; consider removing them.

Limits:
- JMdict entry numbers were not independently re-verified except the senses for 捩る and 捻る.
- Bunka-chō 異字同訓 PDF and Digital Daijisen pages were not refetched; the RU text was checked against EN claims only.
- The app or device quiz algorithm was not run. The finding is based on the title index.
- No native-speaker check.
- The navigation files (方, 明, 写す, 直線, カーブ) were reviewed only on their diff lines, not as whole files.
- manifest.json and the B257 docs were not reviewed beyond the validator pass.

## Author dispositions (commit `a41c5e30`)

- Finding 1: fixed. `words/日の出.md` quiz_exclusions became `[昇る, 夜明け, 明け方]`.
- Optional 下旬: accepted, as «не означает конец года или последние десять дней любого произвольного периода».
- Optional 写る: accepted, as «а сама фотография может отмечаться に», matching EN "can take に".
- Optional 映す: accepted, as «Я посмотрелся в зеркало (букв. «отразил своё лицо в зеркале»)».
- Optional 早口: no change, as the reviewer concluded.
- Optional kanji/明 夜明け link: declined. It is pre-existing text outside this cohort's diff.
- Bytecode: removed in `00c198ef`.

The recheck of these changes by the same reviewer is recorded in `257-words-batch-96-w2-independent-recheck-001.md`.
