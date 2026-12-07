# W17 review 001 findings: author dispositions

2026-12-07 · The reviewed snapshot is `8aed88235b0320c8ae25f15e6951e40a2b55a260`; its learner bytes are those of
`bd72827b8c7fb4ac7f2a8cd4c21650d1bcfe3d03`. The revised learner candidate is
`0966d09c5d064f5a9d5a94e0627f518e0591efba`. It changes one or two lines in each of seven new word lessons:
めまい, 列島, テーマ, よこす, シャッター, 代名詞 and ダブル. No existing card, the [status register](w17-status-edits.json),
the [checker](w17-closure-check.py) or the tests change. [Candidate output 002](w17-closure-candidate-002.json) is the
checker result on that revision: 0 errors, and decisions author 60, wrap 16, restore 3. Its records differ from
[candidate output 001](w17-closure-candidate-001.json) only in the `ruRaw` hashes of those seven lessons. Candidate
output 001, [author validation 001](w17-author-validation-001.json) and the [intake](w17-words-intake.json) describe the
earlier bytes and are left unchanged; for the seven lessons the intake's Russian hashes, and for ダブル its Russian
title, are those of `bd72827b`. Where they conflict with this record, this record applies. The reviewer's report is
summarised in the [review record](w17-words-independent-review-001.md).

| Finding | Status | Change in the revised candidate | Evidence |
|---|---|---|---|
| F1: めまい line 16 ungrammatical | resolved | «ощущение, что всё кружится, качается или становится лёгким в голове.» → «ощущение вращения, покачивания или лёгкости в голове.» | Target `words/めまい.md` "a sensation of spinning, swaying, or becoming light-headed"; the reviewer's suggestion, adopted verbatim. |
| F2: 列島 line 18 double «на» | resolved | «— Я посмотрел на карте на Японский архипелаг.» → «— Я посмотрел на Японский архипелаг на карте.» | Target "I looked at the Japanese archipelago on a map"; the reviewer's suggestion. |
| F3: テーマ line 27 «катаканой пришло» | resolved | «Это слово катаканой пришло из немецкого *Thema*.» → «Это заимствование из немецкого *Thema*, записывается катаканой.» | The reviewer's suggestion; the rest of the line is unchanged. |
| O1: めまい line 25 awkward | adopted | «Запоминайте чтение целиком, а не составляйте выдуманное регулярное онное сочетание.» → «Запоминайте чтение целиком и не придумывайте для него регулярное сочетание онных чтений.» | Target lines 27–28 "Learn the whole reading rather than inventing a regular on-reading combination"; the meaning is unchanged. |
| O2: よこす line 16 repeats «сторон» | adopted | «в сторону говорящего или его стороны.» → «в сторону говорящего или его круга.» | Target "toward the speaker or the speaker's side"; «круг» keeps the group sense without the repetition. |
| O3: シャッター line 16 «рольставня» narrower than "security shutter" | adopted | «и рольставня — защитная штора, закрывающая…» → «и защитная штора (часто рольставня), закрывающая витрину магазина, дверь или окно.» The title «затвор фотоаппарата; рольставня» is kept. | Target title "camera or security shutter" and line 16 "a shutter that closes a shopfront, door, or window"; body line 33 already says the shutter is often a rolling one. The title stays as the common Russian name of the shop shutter. The adopted body wording is the reviewer's suggestion, verbatim. |
| O4: ダブル title «номер» ambiguous; line 35 vague | partly adopted | Title and heading «двойной; двуспальная кровать или номер» → «…двуспальная кровать или номер в отеле». Line 35 unchanged. | A bare «номер» also reads as "number" (ナンバー «опознавательный номер; номерной знак», 番号 «номер (для обозначения)»). Target title "double; double bed or room". Line 35 follows the target (lines 46–47), which is equally general: "The rare identity-label sense is outside this article's practical teaching." |
| O5: 代名詞 line 21 «синонимом» against line 35 | adopted | «Его имя стало синонимом успеха.» → «Его имя стало олицетворением успеха.» | Matches the title «местоимение; олицетворение (чего-либо)» and line 35's caution that the sense is not a literal synonym. |
| O6: 結わえる title «перевязывать» | not adopted | none | «перевязывать» is the ordinary Russian for tying up a parcel or bundle, which fits JMdict 結わえる "to bind; to fasten; to tie up"; the Russian-only 包帯 exclusion already guards the wound-dressing reading. |
| O7: kanji/結 glosses of 結う and 結わえる | not adopted in W17 | none | Pre-existing lines 34, 35, 40 and 41 outside the ruled class; a non-wrapper edit there needs a new coordinator ruling. The glosses stay true; harmonising them is a later item. |
| O8: よこす against あげる | not adopted | none | The reviewer's hypothesis, with no change requested; the direction qualifiers in both titles distinguish the answers, as in the target. |

## Title overlap after O4

The overlap scan declared in the [reconciliation](w17-words-reconciliation.md#russian-title-overlap-scan) (its section
"Russian-title overlap scan") was rerun on the
revised titles with the same rule. It gives the same 574 pairs and the same classes: S 11, SA 5, SE 2, A guarded 8,
A unguarded 5, no conflict. Only the title text of the nine rows with ダブル changes; no pair enters or leaves a class.

## Validation of the revised candidate

- Checker on `0966d09c`: exit 0, no errors. The checker (SHA-256 `fef7f4d6…`) and `tools/test_w17_closure.py`
  (`6463507b…`) are byte-identical to the revision that mutation campaign 001 ran on, so that campaign still applies.
- All 234 tests, including the 17 W17 closure tests: OK.
- `tools/validate.py`: 0 errors. `tools/build_manifest.py` twice: identical output, content version
  `544093d29f75ebd7`. That regenerated manifest was committed in the records commit
  `8afefeb1df952a473f535d4248631a471c8f1355`, not in `0966d09c`, which still carries the manifest of `8aed8823`
  (content version `ac7be2dbde03ab8d`). `tools/check_content_budget.py`: 6,631 files, 6,640 entries, 19,601,098 retained bytes, within
  every limit.
- The absence-marker scan over the 79 learner files, rerun on `0966d09c`: one marker line, `words/ストッキング.md` line 25,
  unchanged and not an absence claim; no added line contains a marker.

The reviewer's [recheck of this revision](w17-words-independent-recheck-002.md) and the author's
[resolution 002](w17-words-review-resolution-002.md) follow.
