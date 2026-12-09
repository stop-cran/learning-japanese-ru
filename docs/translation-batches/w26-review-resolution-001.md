# W26 review 001 findings: author dispositions

2026-12-09 · The reviewed snapshot is `eb2f14a9bf50c83d72583f251db4a2dcefe50617`; its learner bytes are those of
`39fde235`. The revised learner candidate is `a6ed69b6d6df1cf54ac27bce0c45c185b39d20e1`. It changes one line on each
of eight cohort lessons and `manifest.json`:

- kanji: 磨 l46, 爆 l41 and 燃 l41;
- words: 容積 l23 and l31, 夕立 l31, 家主 l37, 大学院 l33 and 実る l16.

No existing card, ledger, tracking record, stroke file, register, checker or test changes. No Japanese text, reading,
title, metadata field, distractor, exclusion or link changes. The [W26 checker](w26-closure-check.py) (SHA-256
`cdfc702c…`) and [its tests](../../tools/test_w26_closure.py) (SHA-256 `df82abab…`) are unchanged, and so is
[mutation record 001](w26-mutation-sites-001.json). The [intake](w26-mixed-intake.json) and
[candidate output 001](w26-closure-candidate-001.json) describe the `39fde235` bytes and are left unchanged; for the
eight edited lessons their Russian hashes are superseded. Where they conflict with this record,
[candidate output 002](w26-closure-candidate-002.json) on `a6ed69b6` and the final closure output apply. The
reviewer's report is reproduced in the [review record](w26-independent-review-001.md).

| Finding | Status | Change in the revised candidate | Evidence |
|---|---|---|---|
| F1: 磨 l46 is Russian-only substitution prose | resolved | l46 now reads «У [原](原.md) («исходный; поле; равнина») сверху слева навес 厂, как у 歴, а у [座](座.md) («сидеть; место для сидения») — навес 广, как у 磨 и 床. Это разные кандзи.» It compares the two adapted options by shape, as the other six adapted lessons do, and no longer mentions the options the learner does not see. The [reconciliation](w26-mixed-reconciliation.md) now says each replacement is compared in the lesson, records the 磨 rows and scopes "Added: none" to the 13 ticket phrases. | candidate 002; substitution scan in the reconciliation |
| O1: 爆 l41 compares 暮 with 替, which the learner never sees | adopted | 暮 is compared with 暴, the right part of 爆: both have 日 and a dense mass of strokes, but 日 is on top in 暴 and below 莫 in 暮. 替 is no longer mentioned. | 爆 l41 |
| O2: 容積 l31 contrasts 能力 through the English "capacity" | adopted | The sentence keeps the contrast and states the Russian bridge: «хотя вместимость можно описать по-русски как «способность вмещать»». | 容積 l31; ru.wiktionary «вместимость», as cited by the reviewer |
| O3: 容積 l23 «мера протяжённости» for 積 reads as length | adopted | «величина площади или объёма», which fits 面積, 体積 and 容積. | 容積 l23 |
| O4: 夕立 l31 «не погодное явление» is absolute | adopted | «[シャワー] обычно означает душ, а не погодное явление». | 夕立 l31 |
| O5: 激 l57 «Варианты 敷 и 洗» omits 滴 | not adopted | l57 is a registered pre-ruled line on an existing card. Its after-text is recorded in the [register](w26-status-edits.json) and pinned by the checker, so changing it needs a coordinator ruling. The line is not false: l54 already covers 滴's form, as the reviewer noted. | register; review 001 per-facet note 5 |
| O6: 家主 l37 «живёт в этой семье» | adopted | «…просто потому, что он член семьи.» | 家主 l37 |
| O7: 燃 l41 «Горит само то, что 燃える» is awkward | adopted | «При 燃える горит сам предмет, а при 燃やす и 燃す кто-то сжигает что-либо.» The transitivity is unchanged. | 燃 l41 |
| O8: 大学院 l16 and l29 «программы магистра и доктора» may suggest докторантура | not adopted; UNVERIFIED | The target names master's and doctoral programmes. Any Russian rewording would need its own equivalence claim for 博士課程 against аспирантура and докторантура, and no source for that claim was checked in this wave. The reviewer's note is kept as an open limit. | review 001 Optional |
| O9: 大学院 l18 and l19 «в магистратуру или аспирантуру» reads heavily | not adopted | The phrase is accurate, and shortening it would drop one of the two programmes the target names. | 大学院 l18–l19 |
| O10: 大学院 l33 «последипломного» | adopted | «послевузовского». | 大学院 l33 |
| O11: 綿 l40 is dense | not adopted | Preference only; the reviewer found no error in it. | review 001 Optional |
| O12: 実る l16 word order | adopted | «В переносном смысле 実る говорят об усилиях или планах, которые приносят плоды, то есть дают хороший результат.» | 実る l16 |
| Limits: 14 UNVERIFIED Russian-only guards; word overlap scan and 133 O pairs not rerun; sources not checked; 8 of 148 mutants reproduced | already recorded | No change. The guards stay UNVERIFIED in the reconciliation; the other limits are the reviewer's. | reconciliation, Russian-only exclusions |

## Checks on `a6ed69b6`

- `tools/validate.py`: 0 errors. The manifest was rebuilt: `contentVersion` `c06c51bf33187796`. The budget check
  reports 7,071 files, 7,080 entries, 21,822,384 retained and 21,840,548 inflated bytes, a 10,527,734-byte local
  archive and no listening media.
- `w26-closure-check.py --revision a6ed69b6`: exit 0, `errors: []`. Against candidate 001, only the revision and the
  `ruRaw` hashes of the eight edited lessons differ.
- `python -X utf8 -B -m unittest tools.test_w26_closure`: 27 tests OK.
- The author's uncommitted mechanical script, rerun from `fb4d5721` to `a6ed69b6`: no problem; 91 modified learner
  files (66 wrapper-only, 25 restore), 80 cohort wrappers.
- Absence scan, 13 ticket phrases: 404 lines in 350 files, as at `eb2f14a9`; nothing added or removed between the two.
- Substitution scan (заменён, заменен, вместо него, вместо нее, вместо неё): 12 lines at `fb4d5721` and `eb2f14a9`,
  11 at `a6ed69b6`. 催 was removed by its pre-ruling and 磨 by F1. Nothing was added.

The statuses above are the author's. The reviewer's statuses for the same findings will be in recheck 002.
