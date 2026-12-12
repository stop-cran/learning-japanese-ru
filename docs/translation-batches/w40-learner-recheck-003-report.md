# W40 targeted recheck 003

Snapshot: `461c6129ad50d4c35315c298819c7b0b11658d98`.
Decisions revision: `c00f127e1ceccb5583479b9aacddcdfdcb0ce4ff`.
Reviewer session: `9053a4c0-3703-4c91-89ba-426ea957ac1f` (continuation of the same review).
Fixed comparison source: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
RU base for the four word edits: `189360b894a2237d611d6c6e5854603886f31ee1`.

**Verdict: NEEDS FIX; no final acceptance.** The saved 002 `accepted-qualified` disposition is withdrawn, not silently overwritten. Its downgrade of the residual F1 to optional was not justified by the remaining answer-label ambiguity. Reports and artifacts from 001 and 002 remain intact.

Facets: Japanese correctness CLEAN for the requested repairs; coverage CLEAN within the precise combined scope below; Russian answer-label comprehensibility NEEDS FIX (F1). This is not a new general review.

## Finding dispositions

**F1 — partially resolved; Moderate; still blocking; confidence high on the static ambiguity.** `kanji/煮.md:3,14,17` now says «варить в жидкости; тушить продукты». This removes the cooking/fire ambiguity when that label is used against a 消 prompt. However, for a **煮 prompt**, `kanji/消.md:3` still offers «тушить; стирать». Its first alternative can mean cooking, which the 煮 lesson itself teaches at line 23. 煮 excludes only 沸 and 炊; 消 declares no exclusions. Both cards exist, so no W8 absence rule removes this pair.

The more specific correct option does not make the competing label semantically wrong. Nor does the second alternative «стирать» remove the ordinary cooking meaning of the first. My 001 recommendation that merely retitling 煮 would suffice was incomplete; the 002 qualification did not resolve it.

Recommendation: a separately authorized, evidenced direct 煮–消 guard, or a change that disambiguates the competing label too. 消 is not a 煮 distractor, and 煮 is not a 消 distractor. Do not infer a guard transitively. This is a content-level finding; no live quiz draw, observed grading error or draw frequency is claimed.

**F2 — resolved; confidence high.** `kanji/展.md:23` replaces «сворачивать в рулон» with «разворачивать то, что было свёрнуто» and separately «катиться», illustrated by 展転（てんてん）. Digital Daijisen's 展 senses 3–5 and the 展転 reading/first sense directly support those distinctions. The reference to «катящимся движением» at line 44 remains consistent. No frequency claim is added.

**F3 — resolved in the assigned comparison scope; confidence high.** `kanji/眺.md:3,17,34` uses «панорама» instead of bare «вид». The changed title no longer has the bare shared label that triggered the 様/種/類 finding. The whole label, lesson meaning and 眺め's current title «открывающийся вид; панорама» were compared, not merely their string uniqueness. The relevant remaining overlaps are guarded: 眺→景 and 覧→眺; the latter is one-sided but effective under the documented symmetric contract. No transitive guard is assumed.

**F4 — resolved as a correction of the unsupported rendering; confidence high.** `kanji/煮.md:37` now illustrates に.やす with 業を煮やす（ごうをにやす） and explicitly assigns «потерять терпение» to the whole expression, consistent with line 41 and the dictionary idiom. The cooking glosses at lines 34 and 47 remain compatible with the linked word labels. Qualification: the row no longer supplies a standalone literal gloss for 煮やす; this is contextual illustration, not proof of an exhaustive standalone definition.

**F5 — resolved; confidence high.** `kanji/敵.md:23` retains «угроза, опасность» without attributing a figurative-use tag to JMdict. The fixed-source passage and the actual てき entry's second sense support the remaining wording; its sense tags are empty.

O1–O7 were not reopened. No new optional-polish assignment is added.

## Actual returns closing the requested gaps

These are newly executed, numbered immutable text returns, with an explicit ending marker for each excerpt and packet. The stored transcript files contain the same generated LF text that was printed; their hashes describe that text, not the tool wrapper or network bytes.

- `w40-recheck-003-headers-01.txt` through `-06.txt`: **45 excerpts / 683 numbered lines**. EN target and repaired RU lines 1–15 for 22 lessons (1–17 for 煮 and 眺), plus EN 駄 1–15. This includes 展 1–13. 井 and candidate 駄 were already corroborated in 001 and were not redundantly reread.
- `w40-recheck-003-words-01.txt` and `-02.txt`: **12 excerpts / 66 numbered lines**. Each contains the whole affected explanatory section through the following heading, in the EN target, RU base and repaired RU.
- `w40-recheck-003-affected-01.txt` through `-04.txt`: all repaired wording with its fixed-source counterpart and nearby meaning/reading context; headers above also show both changed titles and headings.

Four-word ranges (one-based, inclusive; following heading included):

| Word | EN target | RU base | Repaired RU |
|---|---|---|---|
| 崩す | 25–29 | 28–32 | 28–32 |
| 崩れる | 25–29 | 27–32 | 27–32 |
| 砕く | 25–29 | 28–33 | 28–33 |
| 砕ける | 25–29 | 27–32 | 27–32 |

The four sections retain their teaching content: くず/す; the 崩れる–崩す relationship; くだ/く and the rare 摧く spelling; and the limit on connecting physical meanings in 砕ける. Only the obsolete absence sentence is removed and the explanatory character linked. No positive availability claim is introduced.

Combined review scope is **24 whole new lessons**, **4 contextual content edits**, **48 contextual wrapper-only edits**, and **24 mechanically checked stroke assets**. The whole-lesson coverage combines the corroborated 001 bodies with the returned headers and repairs here. The word review does not become a whole-file audit: in particular 崩れる and 砕く must not be described as whole-file reads. Unaffected previously accepted word prose is outside scope.

## Fresh identity and metadata checks

`w40-recheck-003-mechanical.json` records individual raw SHA-256 and Git blob IDs, not just a count. Its executed stdout is saved in `w40-recheck-003-mechanical.txt`.

- The whole-tree repair has exactly four changed card paths and ten changed final lines.
- All **72 other cards** are byte-identical to 001.
- All **24 assets** are byte-identical among 001, the repair and the fixed target source; their exact SHA-256 values also match 001.
- Decisions are byte-identical: blob `fbab4ba398536a092e0af086e11b9633faf759d9`; raw SHA-256 `436d2e5d2b969f07cb45ec6ddf6b76a78269364bc300bb1acdbec49c2d4054cb`.
- The 24 headers match the fixed source except localized titles and exactly 29 ordered omissions of absent exclusion targets across 18 cards. This is structural evidence, not semantic acceptance.
- `w40-recheck-003-labels.txt` returns the current relevant labels/guards, related word labels, and complete matching inbound-reference lines. The 1168-title lexical scan is only an adjunct to the semantic comparison, not a whole-corpus quiz audit.

## Sources and limits

Live checks in this continuation: [Digital Daijisen 展](https://www.weblio.jp/content/展), [展転](https://www.weblio.jp/content/展転), [JMdict idiom via Jisho](https://jisho.org/api/v1/search/words?keyword=%E6%A5%AD%E3%82%92%E7%85%AE%E3%82%84%E3%81%99), and the exact [敵（てき） entry](https://jisho.org/api/v1/search/words?keyword=%E6%95%B5). These supplement the immutable comparisons; they are not new recaptures of the entire source corpus.

No requested return gap remains. Header packet 05 initially failed to launch a Git subprocess with WinError 31 and returned no content; it was rerun successfully and is not counted twice. The successful packets were returned in full with ending markers.

Unchanged semantics carry forward only within 001's recorded scope. No stroke geometry/order inspection, runtime/device test, human-native review, signature/publication verification, release permission or learning-effectiveness claim is made. Repository files were not changed.
