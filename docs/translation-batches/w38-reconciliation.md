# W38 whole-object author reconciliation

Tracker: [#219](https://github.com/stop-cran/learning-japanese-ru/issues/219).
This is the author's disposition record, **not independent learner acceptance, ledger adoption or target rebinding**.
Per-hunk reasons are in [`w38-author-decisions.json`](w38-author-decisions.json).

## Snapshot and boundary

- Accepted English: `6af98cb717755690a9ca793e5454a96ebd7a8f9f`.
- Fixed target English: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f` (not repinned to English `main`).
- Published Russian base: `badac2b66e87a56af0e934e75b61eedb5a7c759c`.
- Author worktree stacked on controller tooling commit `c2a995c969a41c4f48a4517cc6a8f8f7397c8948`.
- Exact scope: the 53 cards of [`w38-intake.json`](w38-intake.json) (A10/B7/C6/D7/E23), that is,
  52 previously adopted cards plus the new `kanji/騒.md`, and the raw copy of `strokes/騒.json`.
  No tier cut, no other runtime path, no articles (D5), and no 崩/砕 extensions (D6).

Source objects were obtained only through immutable Git object reads at the three pinned commits.
The initial author record at `bd33e83648bdfaa30d05047c491dc718579e3c7f` treated the target plus
accepted-to-target hunks as a substitute for reading the full accepted English. That did not
satisfy the whole-object reading requirement.

In the corrective author pass, all 52 full accepted-English blobs were read directly
with `git cat-file blob` at the pinned accepted revision (91,600 raw bytes; 1,897 lines).
The full 52 Russian baseline cards and all 53 target-English cards were also reread, using
private read packs whose complete card sections were checked against the pinned Git blobs.
The new `kanji/騒.md` has neither an accepted-English object nor a Russian baseline object;
its complete target and Russian translation were read instead. Raw blob IDs and SHA-256 hashes
were checked separately from LF-normalized display text.

All 59 accepted-to-target hunks were recomputed from the complete source texts and matched
the intake and the decisions' ordered ranges, including wrapper-only changes.
The author compared those sources with every candidate-card diff and retained the runtime bytes
from `bd33e83648bdfaa30d05047c491dc718579e3c7f`: the full reading required no additional content change.
The correction changes only author records: this reading account, the distinction between source
substance and navigation in hunk reasons, the description of the six word links from 騒,
and omission-count units. It is not an independent review or a new dictionary capture.

The substance for dropped article pointers
was taken from the fixed-target articles `ki-expressions-attention-and-feelings`,
`nouns-from-verbs-and-adjectives`, `compound-sound-changes` and `ways-arts-and-teachings`.
None of those articles exists in the Russian tree, and no Russian article is claimed.

Twenty target cards are CRLF in English; their comparison was normalized and every candidate Russian file is LF.
The stroke is a raw byte copy: 4277 bytes, sha256 `e52650523ffcbdafba1db9f1d4b467e1deac5ae45c0d08ec2d99c538fd1050fa`.
This author task does not change manifest, tracking, progress or controller tooling; ledger cleanup (D7) belongs to the controller.

## Approved dispositions applied

- **D1.** Every article-navigation clause in A–C is dropped. Its substantive term or comparison is
  kept as plain Russian prose with the incoming Japanese runs, readings and short glosses.
  The 21 accepted two-line «См. японскую ономатопею…» pointers in Tier E are byte-unchanged.
- **D2.** Absent comparison partners in Tier E become plain Japanese text. A plain partner is not
  a claim that a card exists. Existing Russian links, quiz exclusions and guard arrays stay as they were.
- **D3.** `kanji/騒.md` is a full Russian translation with the title «шуметь; переполох».
  All other metadata and guard arrays equal the target byte for byte. The six inbound
  `[騒](../kanji/騒.md)` wrappers are restored in 物騒, 騒ぐ, 騒音, 騒ぎ, 騒がしい and 騒々しい.
  In 物騒 only «Карточки для 騒 пока нет.» is removed; its non-derivation qualification is kept.
- **D4.** In `words/ひんやり.md` the source's "its card focuses" statement about ひやひや is not translated.
  The Russian says ひやひや has both the dictionary skin-cold sense and the apprehension sense,
  and that the anxious use needs no physical cold.
- **D5–D7.** No article, no 崩/砕 extension or reverse guard, and no ledger change are made here.

## Whole-object dispositions

All 53 candidate cards differ from the Russian base. Existing titles, examples and readings,
qualifications, links, guards and the 74 Russian-only exclusions are unchanged
unless the row names a change. The 12 Russian-only excess links are also kept.

### Tier A — 気 expressions

| Path | Disposition |
|---|---|
| `kanji/気.md` | One plain note: common 気 phrases and compounds concern attention, concern, liking and feelings; learn each whole word or expression. Particles and the verb help set meaning within phrases, not within every compound (F1). |
| `words/気.md` | The three-line whole-phrase note before the source line; unchanged by F1. |
| `words/元気.md` | Plain comparison with やる気（やるき）, 本気（ほんき）and 平気（へいき）, plus the contrast that one can feel 元気 yet not want to start a task. |
| `words/天気.md` | Closing note: 天気, 空気（くうき）, 元気 and other 気 compounds are learned as separate words. |
| `words/平気.md` | Plain comparison with 元気, やる気 and 本気; 平気 is about not being troubled, not about energy. |
| `words/空気.md` | Plain comparison with 雰囲気 and 天気（てんき）; the whole word sets the meaning. |
| `words/気に入る.md` | Contrast with 気になる（きになる）and 気にする（きにする）. |
| `words/気を付ける.md` | Contrast with 気づく and 気がする; caution versus having already noticed. |
| `words/気付く.md` | Contrast with 気を付ける and 気がする; 気がする reports an impression, not confirmed noticing. |
| `words/雰囲気.md` | The 雰 wrapper hunk needs no byte change because kanji 雰 is absent and the Russian already shows plain 雰. Adds the whole-word note with 空気. |

### Tier B — nouns from verbs and adjectives

| Path | Disposition |
|---|---|
| `kanji/安.md` | Adds a やす row with 安らぐ and 安らぎ. Common words gain 安らぎ and 安泰 (plain; word cards absent). Notes cover the 安らか/安らぐ/安らぎ family: 安らぐ → 安らぎます → 安らぎ, 安 writes only やす, and there is no general ～らか → ～らぎ rule. Adds the three Kotobank word sources and the JMdict continuation line. The Russian-only sentence saying the table has no やす example became false and is removed. |
| `words/休み.md` | 休み matches the stem of 休む before ます（休みます）; not every verb stem is a standalone noun. |
| `words/帰り.md` | Other established ます-stem nouns exist, e.g. 休み from 休む; their meanings are fixed by usage. |
| `words/広さ.md` | Adjective + さ broadly names a quality or degree; ～み forms nouns only from some adjectives and is learned as vocabulary. |
| `words/泳ぎ.md` | 先生の泳ぎ as how the teacher swims; in 泳ぐのが好きです, の turns the action into what is liked. |
| `words/考え.md` | The two-line explanation is replaced with the target's: 考え is the part of 考えます before ます. In いい考え it names the idea, while 考えるの names the act. The verb is 考える, not 考えする. |
| `words/読み.md` | Distinguishes the established noun 読み from other uses of the ます-stem, illustrated with 読み方, where 方 adds its own meaning. |

### Tier C — compound sound changes and ways/arts

| Path | Disposition |
|---|---|
| `words/失敗.md` | «получается» becomes «соответствует» as in the target. Adds that /p/ is not rendaku: it is voiceless and lengthened by small っ. |
| `words/学校.md` | Before コウ, ガク corresponds to がっ; small っ marks a longer /k/. |
| `words/花火.md` | Rendaku ひ → び is stated for this compound; (рэндаку) remains plain. |
| `kanji/流.md` | Adds the style/school sense with 自己流 (じこりゅう). 流 appears in school and style names, but 自己流 need not imply a formal school. Adds 漂流 and 潮流 (plain; word cards absent) and the two JMdict continuation entries. |
| `kanji/術.md` | In names 術 typically stresses skilled technique; 道 can present a way of practice and 教 a body of teachings. These are clues, not strict categories. |
| `words/医学.md` | Adds 医術（いじゅつ）, medical art or skill. The difference is one of emphasis, not a rigid practice/theory split. |

### Tier D — 騒

| Path | Disposition |
|---|---|
| `kanji/騒.md` | New full translation (D3). Target 潮 link is plain because kanji 潮 is absent. KANJIDIC2 English meaning labels are quoted with Russian glosses. The target's "this card's quiz options" and "linked word articles" are rendered without card or article wording. |
| `words/物騒.md` | Wrapper restored and absent-card sentence removed; qualification kept. |
| `words/騒ぐ.md`, `words/騒音.md`, `words/騒ぎ.md`, `words/騒がしい.md`, `words/騒々しい.md` | Wrapper-only restoration; prose unchanged. |

The 騒 title was compared with Russian titles of its distractors 験 «испытание; проверка»,
駐 «размещаться; стоянка» and 掃 «подметать; сметать», which are distinct. The overlapping 乱, 叫, 音, 鳴 and 激
are already target quiz exclusions.

### Tier E — onomatopoeia

| Path | Disposition |
|---|---|
| 20 cards: ぎっしり, ぎゅうぎゅう, ぐしゃぐしゃ, ぐずぐず, ぐったり, くよくよ, ころころ, しっかり, すいすい, ちらちら, にやにや, びしょびしょ, ぴったり, ひょいと, ぶかぶか, ぷにぷに, ふらふら, ふわふわ, べたべた, ぼろぼろ | Each gains one closing line «Для сравнения: …» with the target's comparison partners as plain Japanese (D2); see the decisions file for each list. |
| `words/ねばねば.md` | New section «Как сочетаются кандзи»: kana is usual; 粘々 and 粘粘 are dictionary-listed recognition spellings; 粘 writes ねば and 々 repeats it. Adds 粘る（ねばる）: sticky, and figuratively persisting. 粘 and 粘る stay plain. |
| `words/はらはら.md` | ひやひや comparison: shared apprehension; the difference is emphasis, not an observer/participant boundary; ひやひや has no falling sense. |
| `words/ひんやり.md` | ひやひや comparison handled by D4. |

## Learner findings F1/F2 — author correction

[Learner review 001](https://github.com/stop-cran/learning-japanese-ru/blob/72021106903535da86f96dd88dd92ce85c0d179c/docs/translation-batches/w38-learner-review-001.md)
assessed the earlier learner bytes at `c825e09abdaa354c53bd2d24d43e80dd457180b0`
(runtime-identical to `bd33e83648bdfaa30d05047c491dc718579e3c7f`), with decisions at
`ce5c45d7f2a6c2c3df7fc015bc8bd822266766a7`. Its report and earlier receipts are unchanged.

- **F1 — resolved by the author; same-reviewer recheck pending.** In `kanji/気.md`, the whole
  word or expression sets the meaning; particles and the verb are relevant within phrases.
  Source context remains the fixed-target article introduction (lines 3–5) and its separate
  nouns/compounds section (lines 183–212). No new source or article is added.
- **F2 — resolved by the author; same-reviewer recheck pending.** In `kanji/騒.md`, both the
  うれい table row and the explanatory paragraph now limit «только KANJIDIC2» to the sources
  checked here. They do not assert absence from all other references. The existing source set,
  no-example qualification, metadata and quiz readings are unchanged; this is not a new capture.

Only those two learner files and the directly related author decisions and reconciliation notes
change in this correction. All three optional style suggestions remain untouched. The earlier
accepted-qualified verdict does not by itself accept the corrected bytes.

## Omitted optional links

The cohort's `omittedOptionalLinks` total is 103 distinct per-card omission values across 47 cards,
covering 104 absent-link occurrences, matching the intake.
`omittedQuizExclusions` and `omittedQuizReadings` are empty for every card.
The six 騒 word cards have no omissions. The absent targets are:

- 24 omission values on the 23 Tier A–C cards: one of `../articles/ki-expressions-attention-and-feelings.md`,
  `../articles/nouns-from-verbs-and-adjectives.md`, `../articles/compound-sound-changes.md` or
  `../articles/ways-arts-and-teachings.md` on each card, plus `../articles/koto-wake-and-formal-nouns.md` on 気付く.
- 42 omission values on 21 Tier-E cards: `../articles/japanese-onomatopoeia.md` and one onomatopoeia sub-article each.
- 37 word or kanji omission values on 27 cards (38 occurrences; 安らぎ appears twice in 安):
  kanji 雰 (雰囲気); 安らぎ and 安泰 (安); 漂流 and 潮流 (流);
  kanji 潮 (騒); kanji 粘 and 粘る (ねばねば); どきどき and ひやひや (はらはら); ひやひや (ひんやり);
  and the 26 comparison partners on the 20 «Для сравнения» cards, listed in the decisions file.

## Evidence and limits

- Rechecked this session on Jisho (JMdict): やる気, 本気, 気がする, 気にする, 気になる, 気づく, 安泰, 安らぐ,
  安らぎ, 安らか, 漂流, 潮流, 医術, 自己流, 騒動, 騒然, 狂騒, 喧騒, 騒人, 潮騒, ひやひや, ねばねば (粘々/粘粘) and 粘る.
  Also rechecked: the Digital Daijisen character entry for 騒, with three senses, 騒体, and 潮騒 among
  hard-to-read words, without the reading うれい.
- The rest is inherited target provenance carried with the sources it names, not a new dictionary capture.
  This covers the Joyo PDF page, the KANJIDIC2 snapshot and meanings, the JMdict search for うれい,
  the JMdict entry IDs and the Kotobank URLs.
- The new Russian text was checked by the author against the source substance. Learner review 001
  covers the earlier snapshot identified above; the F1/F2 corrections await the same reviewer's recheck.
- Structural author pre-checks used the W38 per-card closure logic on working bytes.
  The required repository validator and immutable closure check are run on the committed author head;
  their commands and exit codes go to the controller handoff and are not predicted here.
- No device, app, activation, media-generation or release claim is made.
