# W21 independent recheck 003, 2026-12-08

**Snapshot:** learner and records commit `327699bff41ed50d96d5f6f47915bbb84547783a`, compared with the previously rechecked `fce1390d8fcd33b11757b24c8757b59ed5a919f0`. Base `5e043d0bb79ddc01fb85cff6660abe284e3167b2`; English target `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

The same reviewer session (`c1188a8f-de0a-42a2-9834-0216804e74ed`) did this recheck; no model or model family is attributed. Its scope is fix round 003:

- every changed learner string in the 13 changed exercises and the one changed recommendation, with the surrounding prompts, options, feedback, glosses and authored group order;
- the revised entries of the [scope record](w21-grammar-scope.json), the W19 terminology, the relevant word-card examples and the checker's exceptions.

It compared all 64 Japanese prompts, answer keys, accepted spellings and option labels with recheck 002 and with EN and found them unchanged. The article, the inbound files and the cards had no delta from recheck 002.

It gave correctness NEEDS FIX for one pre-answer cue, coverage NEEDS FIX for one count in the scope prose, and Russian comprehensibility CLEAN for the revised strings. It reported F3, F5, F6 and F8 resolved and F2 partially resolved: F2a is resolved, while F2b now fixes the interpretation but still cues the label. It added one new finding, F9. It also reports that the closure checker returned no errors at the snapshot without ledger mode.

Its proposal 003 is a new untracked file with 64 entries (59,223 bytes, SHA-256 `4d69c8356bb3145b71de529682aa23a3524c148f414f9fc88c9d7b18eec58f71`). The report states that all 64 hashes match (13 changed since 002), that each prompt reconstructs with one isolated blank, and that all 159 spans match. It was not applied; proposal 004 superseded it.

## Author disposition

Both open points were fixed in `43a1d11e11482f2dc34ea98f89285c8f8039f6cd` (fix round 004); [resolution 002](w21-review-resolution-002.md) gives the details.

- **F2b:** both role tasks now cue a conversation instead of the answer definition. basic-topic-book-object says «Друг показывает вам книгу, и вы отвечаете этой фразой.»; basic-included-fish-object says «Друг спрашивает вас: «У тебя на обед был только суп?» — и вы отвечаете этой фразой.» The «(книги или рыбы)» parenthesis is removed, and the three labels have generic definitions. The book task had the same shortcut and was fixed for the same root cause, not as a separate finding.
- **F9:** the scope record now says “ten field exceptions covering twelve dropped Japanese-run occurrences”. The checker and the learner data did not change for F9.

## Request and report

The recheck request the author sent was 4,576 UTF-8 bytes with LF line ends and no final newline (SHA-256 `657ae7fd8564e3d9db514c7d16b323cb5d8b01d33ca49fee5e2b96d5a06316d2`); it contains no local path.

The report below is the text the reviewer sent, as received. It sits in a fenced text block, so GitHub shows it as sent instead of rendering it as Markdown; the fence lines are not part of the text. It contains no local path and nothing is replaced. It is 5,464 UTF-8 bytes with LF line ends and no final newline (SHA-256 `f6bf7b8659a4d33784bdee4867c71054a8fdeb4f808834fa381f20aea6839333`). This is a hash of the author's saved copy, not of the bytes the reviewer session returned over the app channel.

````text
Snapshot: W21 recheck 003, RU 327699bff41ed50d96d5f6f47915bbb84547783a, direct parent fce1390d8fcd33b11757b24c8757b59ed5a919f0; EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f. Reviewer: Copilot session c1188a8f-de0a-42a2-9834-0216804e74ed; model unknown. No tracked changes.

Scope: G = grammar/basic-particles.json; S = docs/translation-batches/w21-grammar-scope.json. Read every changed learner string in the 13 changed exercises and the one changed recommendation, including the surrounding prompts, options, feedback, glosses and authored group order. Checked the revised S entries, W19 terminology, the relevant word-card examples and the checker exceptions. The article, three inbound files and cards have no delta from 002. Compared all 64 Japanese prompts, answer keys, accepted spellings and option labels with 002 and EN: unchanged. No new absence prose or reversed particle role found.

Verdicts: correctness NEEDS FIX (one pre-answer cue, not a Japanese key); coverage NEEDS FIX (one count in the scope prose, not a missing exercise or span); Russian comprehensibility CLEAN for the revised strings. F3, F5, F6 and F8 are resolved. F2a is resolved; F2b now fixes the interpretation but still cues the label.

Vocabulary proposal: w21-review-proposal-003.json, 64 entries, SHA-256 4d69c8356bb3145b71de529682aa23a3524c148f414f9fc88c9d7b18eec58f71. I reopened every context hash and span from the written proposal against the pinned Git object. All 64 hashes match (13 changed since 002); segmentation reproduces each complete prompt with one isolated blank. All 159 spans match, including 99 retained links, 51 omissions and nine spans never linked in EN. The proposal describes this snapshot and was not applied.

Findings:
F2 — partially resolved; medium, answer disclosure. G:3213–3215,3268–3270,3323–3325,3378–3380: the two head and two modifier tasks now ask only for the operation; the four phrase translations are after the answer. The local glosses no longer combine with a Russian phrase to select the result. The two unchanged scope tasks ask for the whole group, not the head or modifier. G:4044–4047: the speaker is now the eater, so «рыба тоже поела» is no longer the natural response. But with the Japanese sentence and answer buttons hidden, the instruction still asks the learner to match «что ели на обед» with «対象 … то, что читают или едят». It even supplies the candidate nouns in Russian («книги или рыбы»). The learner can select or type 対象 without interpreting 魚も食べました. Keep the speaker and the lunch context, but cue the conversation rather than the answer definition: e.g. «За обедом друг спрашивает вас: „Ты взял только суп?“ Вы отвечаете: …». Ask for the role of «отмеченного существительного» without the book/fish parenthesis. Keep the full translation after the answer. High confidence in the textual match; no learner-performance claim.
F3 — resolved; high confidence. G:3816–3827,3858–3869,3900–3911,3942–3953: the four evidence/rationale pairs name only 三時, 九時, 三時間 or 二時間 respectively. The first two explanations teach the contrast using 五時/五時間, not a later time-type prompt; the duration explanations refer to the current or earlier 三時間, not the upcoming 二時間. S:1483 accurately distinguishes the adjacent siblings, the nonadjacent book/notebook pair and the interleaved route/work pairs. The immutable reciprocal prompts remain worked comparisons, not evidence of independent retrieval. No device-order claim.
F5 — resolved; high confidence. S:57 and S:793–794 now agree with G: 99 of 150 EN card links kept, 51 omitted. Every omission matches by exercise, span index, text and word; none of the seven precautionary omissions was reclassified as a proven reveal.
F6 — resolved; high confidence. G:2870,2934 now explain that が would mark a case role, not join the nouns; G:294 explains that one particle marks the entire two-noun group. The recommendation matches S:543 exactly. S:786,1481 correctly limit the terminology decision to the exercises: the listing article can still describe a と list as a «перечень». No conflict with the W19 terminology found.
F8 — resolved; high confidence. In G:837,1005 the instrumental «окончанием» now completes «Дополните …», and the separate imperative «не используйте» governs «объяснительную форму». The plain/polite past distinction is intact; neither cue prints its accepted ending.
F9 — new, unresolved; low, scope-record accuracy; high confidence. S:1484 says “ten Japanese-run drops”. The checker registers ten changed field paths, but twelve dropped run occurrences: eight evidence/rationale fields lose one each; each of the two explanation fields loses both 三時 and 三時間 (w21-closure-check.py:60–69). The actual exceptions match the source differences. Change the prose to “ten field exceptions covering twelve dropped Japanese-run occurrences”; no checker or learner-data change is needed for F9.

Optional: none. Limits: content and data review, not a native-speaker, device or learner-outcome test. The snapshot closure checker returned no errors without ledger mode. No inventory application, acceptance, publication or PR action.
````
