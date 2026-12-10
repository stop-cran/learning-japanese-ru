# W29 review 001 findings: author dispositions

2026-12-10 · The reviewed snapshot is `4875b2b1e3c26cc59b7cf35e79cf5df3ca06b669`; its learner bytes are those of `575c093a`. The revised candidate is the commit that adds this record. It changes:

- `grammar/basis-field-viewpoint.json`:
  - the explanation of season-goods-awasete, l1711 (F1);
  - the rationale of option `yotte` in weather-depends-yoru, l1113 (O1);
  - the explanation of ceremony-hall-nioite, l2675 (O3).
  It changes no `vocabulary` block, and no line is added or removed.
- `articles/basis-field-and-viewpoint.md`: l117 (O2).
- `manifest.json`.
- this record and the [review record](w29-independent-review-001.md).

No card, ledger or tracking record changes, and neither inbound article (`articles/about-targets-and-perspectives.md`, `articles/comparison-and-role-relations.md`) changes. The [scope record](w29-grammar-scope.json) is unchanged: none of its entries quotes the changed texts. No Japanese prompt, cue, key, accepted form, ID, option label, evidence, span offset, reading, headword, gloss or `word` changes. The [W29 checker](w29-closure-check.py) and its [tests](../../tools/test_w29_closure.py) are unchanged.

[Mutation record 001](w29-mutation-sites-001.json) binds the checker and test bytes it hashes; both are unchanged, so it still applies. [Author validation 001](w29-author-validation-001.json) and [candidate output 001](w29-closure-candidate-001.json) describe earlier bytes and are left unchanged. Where they conflict with this record, this record, the final closure output and author validation 002 apply.

The three changed exercise texts are inside the vocabulary context hash, so three context hashes of proposal 001 no longer match:

| Exercise (index) | Context SHA-256 at the revised candidate |
|---|---|
| weather-depends-yoru (13) | `3ca213b767d43b76b2c1399ec21e8ba4fdeb0c0f14cbe2c4b399b96fd40ae244` |
| season-goods-awasete (22) | `cbd95193f69140b6559d9bdefb12182a2714a13dfcafd99e68eef7493e26a9d9` |
| ceremony-hall-nioite (35) | `56d6c1a213859ac287d50d2a39ffffd1c5215578433ce72742111d1519b9928d` |

The other 71 exercises have the same context hash at the snapshot and at the revised candidate. A successor proposal for all 74 exercises at the revised candidate is needed. It should carry the segments and notes of proposal 001 unless the reviewer changes them: 359 spans and zero `word` links.

| Finding | Status | Change in the revised candidate | Evidence |
|---|---|---|---|
| F1: the post-answer translation of a に合わせて key, «…мы меняем в зависимости от сезона», uses the set's rendering of the によって ‘case’ sense | resolved | The explanation reads «Перевод: «Товары, которые мы выставляем в магазине, мы меняем, подстраивая под сезон».». It now agrees with the item's rationale («подстраивая их под сезон») and evidence, with the other に合わせて items («под …») and with the glossary term «подстройка». | set exercise season-goods-awasete; EN same item “to suit the season”; scope `glossary` |
| O1: weather-depends-yoru, rationale of `yotte`: «перед けど части предложения нужна форма сказуемого» | adopted | «…перед けど нужна форма сказуемого…» | set exercise weather-depends-yoru |
| O2: article l117 «Если одним словом, поездка была весёлая.» | adopted | «> Одним словом, поездка была весёлой.» | EN l117 “In a word, it was a fun trip.” |
| O3: ceremony-hall-nioite explanation reuses «способ», the label word of the 方法 sense in slice 1 | adopted | «において — официальное обозначение места; в обычной речи используют で.» | set exercise ceremony-hall-nioite |
| O4: glosses of 変えています (season-goods-awasete) and 作っています (sister-travel-aru), «здесь — процесс продолжается», describe a habitual or occupational ている | not adopted; UNVERIFIED | No change. The glosses render the target's “change (ongoing)” and “make (ongoing)”, and the same wording is in the accepted W27 set (`grammar/comparison-role-relations.json` l3468, l3965). The reviewer ranked O4 lowest priority. No learner error caused by the gloss was shown, so the narrower wording is not proven necessary. | EN set at `d63eadf`, same spans |
| The kickoff said “9 relationships”; the set, EN and scope record have 12 | acknowledged | No change: an error in the review request, not in the content. | set `relationships`; EN set at `d63eadf` |
| Limits: static order, no device, native-speaker, learner or external-page checks | already recorded | No change. | scope `plannedAdaptations` |

The statuses above are the author's. The reviewer's statuses for the same findings will be in recheck 002.
