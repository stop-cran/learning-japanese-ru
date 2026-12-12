# W42 explicit-empty selected-reading compatibility

**Decision:** retain 伯 in W42 with `quizOnyomi: []` and `quizKunyomi: []`.
Its full `onyomi: [ハク]` remains. The source's linked ハク examples are absent
from this RU cohort; 伯母さん has a whole-word reading and is not a substitute.

## RU validator observation

At initial published RU base `de78cd6a7a8e0515dd30f58ca49d7fea9f07b30f`,
`tools/validate.py:440–447` checks selected values but does not reject an empty
list. The existing regression `test_curated_readings_allow_empty_or_linked_exact_subsets`
in `tools/test_validate.py:129–138` explicitly validates **both lists empty**
while preserving the full dictionary readings.

Executed:

```text
python -X utf8 -B -m unittest discover -s tools -p test_validate.py -k curated_readings_allow_empty_or_linked_exact_subsets -v
Ran 1 test in 0.053s
OK
```

Exit code: **0**. W42's separate negative fixtures reject removing an explicit
empty declaration, restoring an unsupported selected reading, dropping a
supported reading, changing the full readings, or failing to restore selection
when its supporting article becomes available.

## App code inspection

Read-only inspection used immutable app commit
[`2919dd402cf61c8c5639754a998b5493dfc6a4a2`](https://github.com/stop-cran/kanji-cards-android/tree/2919dd402cf61c8c5639754a998b5493dfc6a4a2).
No app checkout or app change is part of W42.

- [`ContentParser.kt:706–719`](https://github.com/stop-cran/kanji-cards-android/blob/2919dd402cf61c8c5639754a998b5493dfc6a4a2/core/src/main/kotlin/io/github/stopcran/kanji/core/content/ContentParser.kt#L706-L719):
  `parseKanji` obtains each selection through `FrontMatter.Parsed.quizReadings`.
  A missing declaration returns `null`; an explicit parsed empty list is not
  missing and passes the per-element validation.
- [`KanjiQuizReadingsTest.kt`](https://github.com/stop-cran/kanji-cards-android/blob/2919dd402cf61c8c5639754a998b5493dfc6a4a2/core/src/test/kotlin/io/github/stopcran/kanji/core/KanjiQuizReadingsTest.kt):
  `optionalQuizReadingsPreserveFullMetadataAndDistinguishAbsentFromEmpty`
  distinguishes absent `null` from empty selection and preserves full readings.
- [`ContentSync.kt:138–141`](https://github.com/stop-cran/kanji-cards-android/blob/2919dd402cf61c8c5639754a998b5493dfc6a4a2/app/src/main/java/io/github/stopcran/kanji/data/ContentSync.kt#L138-L141):
  import serializes selections with `c.quizOnyomi?.joinSep()` and
  `c.quizKunyomi?.joinSep()`, retaining non-null empty strings.
- [`Database.kt:20–42`](https://github.com/stop-cran/kanji-cards-android/blob/2919dd402cf61c8c5639754a998b5493dfc6a4a2/app/src/main/java/io/github/stopcran/kanji/data/Database.kt#L20-L42):
  selection columns are nullable strings; `String.splitSep()` maps the empty
  string to `emptyList()`.
- [`ReadingData.kt:14–18`](https://github.com/stop-cran/kanji-cards-android/blob/2919dd402cf61c8c5639754a998b5493dfc6a4a2/app/src/main/java/io/github/stopcran/kanji/data/ReadingData.kt#L14-L18):
  `KanjiEntity.toReadingCard()` uses `(quizOnyomi ?: onyomi).splitSep()` and
  its kunyomi counterpart. The fallback is for **null**, not for an empty string.
- [`KanjiReadings.kt`](https://github.com/stop-cran/kanji-cards-android/blob/2919dd402cf61c8c5639754a998b5493dfc6a4a2/core/src/main/kotlin/io/github/stopcran/kanji/core/reading/KanjiReadings.kt):
  `ReadingCard.quizReadings` filters the selected list; `quizKeys` is empty for
  an empty selection. `KanjiReadingQueue.eligible` returns no started or next
  item for that list. `KanjiReadingQuiz.question` returns `null` when there is
  no selected reading to ask.
- [`KanjiReadingViewModel.kt:145–148`](https://github.com/stop-cran/kanji-cards-android/blob/2919dd402cf61c8c5639754a998b5493dfc6a4a2/app/src/main/java/io/github/stopcran/kanji/ui/KanjiReadingViewModel.kt#L145-L148):
  extra-practice padding also requires membership in `quizKeys`; it does not
  turn the full dictionary readings back into questions.

**Limit:** the app conclusions are source-code inspection, not an executed
Android test, import on a device, UI acceptance or release approval. The app
test file was read, not run. The RU validator regression was actually run.
