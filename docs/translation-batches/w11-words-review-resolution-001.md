# W11 initial findings: author dispositions

2026-12-06 · Initial learner candidate `b547963f25ec10e8b355fa523d6684655837a57c`; revised learner candidate `7989cc37308f1ec48281bc35279f1a32eb0d35fb`. The [initial review](w11-words-independent-review-001.md) and [initial intake](w11-words-intake.json) describe the earlier bytes.

| Finding | Change in the revised candidate | Evidence |
|---|---|---|
| F1: 各自 and 一人一人 are both defensible answers | Added 一人一人 to `words/各自.md`’s `quiz_exclusions`; retained both meanings and the explicit comparison. No change to 一人一人 or any other pair. | The two actual Russian titles are «каждый в отдельности» and «каждый человек; каждый по отдельности». The pinned batch-14 JMdict records 1205010 and 1612530 both include the individual-person sense. This is the **second** new Russian-only exclusion, alongside もしかしたら–もしかすると. |
| F2: the reading いな.む was listed but unexplained | Added a reading-table row for 辞む（いなむ） and a source note. Kept all reading and quiz metadata unchanged. | EN `docs/n1-sources/batch-068-kanjidic2.xml` lists いな.む under 辞. The author opened the [full JMdict 1482910 entry on Jisho](https://jisho.org/word/否む): it lists 辞む【いなむ】 as another written form, gives «refuse; decline» in sense 1, and marks **the writing 辞む** as rarely used. Jisho's JSON API lists the form and senses but omits that spelling-specific note. No claim about frequency of the spoken word or the reading itself. |

Both changes were checked by the author; independent verification belongs to the focused recheck, not this record. The two new declarations of direct quiz exclusions require no `omittedQuizExclusions` entry: both destinations exist.

**Optional:** no extra wrappers were added for ゴム, 定期券, ついで or 趣味. They were not target-required restorations at those locations; the relevant text stays understandable without adding links. The ledger already distinguishes the two genuinely unavailable targets, 吟味 and 製.

**Limits retained:** the initial review did not certify the identity behind the preserved 1319000 citation, independently re-read every secondary dictionary page or establish unrestricted quiz safety. No new acceptance, release or device authority follows from these two fixes.
