# W35 independent learner/source review 001

Reviewer: Copilot app native session 23d4ac45-d275-4af5-b649-bb4a93f6a82c (project session fc015d22-933e-4b94-9aed-007f8ba57377). Auto model selection; model family not established. No native-speaker claim.

## Snapshot
`c995a8e8cc14e341564b10e942fd2b2109c16922`, tree `5f277f993192baffea86cbb3520f06656b6c13b3`; RU base `6c2e392c…`; fixed EN `d63eadfa…` (immutable local Git objects, no remote archive). Learner bytes read only via `git cat-file blob` extraction; no uncommitted changes included. Bindings verified: article 23886 B `3164208963f6…cffca`; set 178103 B `b795b699abaf…505b6`; connected-text set 561255 B `12603086df38…8328889`; owner article 39977 B `1920f305bd04…37cd5`; author decisions 357834 B `6faabb8dbcb1…08ffff`; EN article blob `8429f9b6` (16488 B `3a816173…`), EN set blob `144e7fea` (150230 B `8ab6aac8…`). Author source/base hashes for both owner files also matched.

## Scope actually read
- New article: all 246 RU lines beside all 246 EN lines (11 headings, table, every example and translation, register/meaning claims, related list, 14 sources). Mechanical: Japanese runs equal in order (4 wrap-only shifts), reading lines identical, 46 hard breaks at identical lines, 14 Bunpro URLs identical/in order, 2 kept relative links, omitted occurrences 77/222/224/226/227 are presence-neutral.
- New set: all 43 N3 exercises — prompt, cue, evidence, explanation, all 102 ordinary and 11 extra-correct rationales, all 301 glosses each beside its EN gloss; 13 construction, 6 relationship, 6 group and all facet labels; 8 internal next reasons. Mechanical: 0 non-translated-field differences from EN; only the 3 registered external next entries omitted; no `word`; prompt hashes/offsets valid; canonical UTF-8/indent 2/final LF.
- Inbound: base→target diffs confined to 3 next insertions (EN order/importance/groupIds exact, reasons read) and 2 link wraps at 178/333 (EN links at the same lines). Unrelated W33 prose/exercises not re-audited.
- Author decisions: every top-level decision/ruling/limit and all 43 per-context narratives read; repeated learner data compared mechanically (0 mismatches), not re-read linguistically. Private author notes read and assessed independently.
- Every context judged with options hidden and shown, single and combined hints, all extra-correct paths, authored order and article priming. Unglossed remainders were classified.

## Verdicts
- correctness: **NEEDS FIX** (F1); source-inherited acceptance of すなわち in casual つまり contexts **UNVERIFIED** (L1).
- coverage: **CLEAN** — every scoped object, field, span, branch, next entry and link disposition is present and matches the controls.
- Russian comprehensibility: **NEEDS FIX** (F1, F2).

## Findings
**F1 — minor; correctness + Russian comprehensibility; `grammar/result-topic-connectives.json:1966`, `result-topic-connectives-sate-letter-business`, span この度 (このたび).**
Gloss «по этому случаю; на этот раз (формально)». Russian «по случаю (чего)» as a preposition means «по поводу, в связи с», so «по этому случаю» reads as «в связи с этим». This is a cause/occasion link, not "this time; now". This set itself uses «в связи с этим» as the Russian label for そこで. Consequence: a wrong word meaning in a pre-answer hint. In an item contrasting さて/ところで (greeting → main news) with では («опирается на сказанное»), it frames the news as motivated by the greeting, which is a small misdirection risk. Fix: change only the gloss text, e.g. «на этот раз; теперь (формально)» or «в этот раз; ныне (формально)». No span, ID, Japanese or registry change, and no #195 exception is needed. Evidence: JMdict 此の度 via jisho API = "this occasion; at this time; now"; ru.wiktionary «по случаю» sense 2 = «по поводу, в связи с» (page not editor-checked; the sense is standard). Confidence: high.

**F2 — minor; Russian comprehensibility; `grammar/result-topic-connectives.json:2184`, `result-topic-connectives-sate-old-woman-river`, span していると.**
The contextual note «делать; здесь — когда делал» is masculine. The printed subject is おばあさん, and the explanation says «когда старуха стирала». The gloss contradicts its own «здесь» and the author's stated gender-neutral hint convention. It is the only such mismatch: the masculine «прибыл» in tokoroga-popular-shop belongs to the unnamed speaker under the W31 convention. Fix: «делать; здесь — когда (она) делала». The note has no disclosure effect. Confidence: high.

## Assessment notes (no defect)
- Keys and foils: every ordinary rationale and all 11 extra-correct paths stay true for all accepted strings, including the six では spellings and the kanji/kana variants. Rejections are contextual, not "differs from the model".
- Hints: no gloss supplies the missing connective, its Russian role or an ordinal, and options add no Russian label. Combined hints heavily scaffold content in sunawachi-pass-mark (numbers), sunawachi-cousin (kinship) and the five 前者/後者 items. That is comprehension support, not answer selection. The source cue defines both 前者 and 後者 symmetrically, so those items train referent-to-mention-order mapping rather than recall of the words. This is a learning-boundary limit, not a disclosure.
- Unglossed remainders: particles, punctuation, the blank and closed-class/basic words (この/その, もう, まだ, また, こうして, それから, ここまで, ほとんど, ただ, どちらか, どういうこと, ええ/うん, ことにした, ばかり, かもしれない, …). None is answer-bearing, so no missing-lexical exception is needed. This follows accepted inventory precedent (もう/もっと/この/うん as function).
- Cues: six partitions 9/6/9/9/5/5, each with ≥2 primary keys; 4 literal templates plus the source 前者/後者 definitions; candidates, readings and suffixes in source order.
- The extra-correct ところで in the letter item is supported by an actual letter guide (たしなみ帳, «起こし言葉で本題に切り替える»: 『さて』『ところで』『このたびは』).
- Priming and order: 20 completed/near article passages and 1 accepted-owner example; key blocks in authored order. The set is not 43 independent transfer tests.

## Optional (not required)
- O1 `articles/result-and-topic-connectives.md:118` «Отдельно さて…» → «Само по себе さて…» (EN "Alone"; «Отдельно» reads as "additionally").
- O2 article:112 and the sate-letter-business explanation: «я собираюсь переехать» understates ことになりました and diverges from the «так решено» gloss → «Итак, я переезжаю в Осаку».
- O3 tokorode-email-meeting, ところが rationale (shared template): «собеседник» for an email writer → «автор письма». EN is equally loose.
- O4 article:77 bridge sentence is vague; article:149 «два выражения одного и того же» → «два обозначения одного и того же».
- O5 article:220-227: the plain related-topic bullets are presence-neutral; «Связанные темы» would fit them better. Editorial taste only.

## Limits
- L1 UNVERIFIED: the source accepts すなわち in tsumari-part-time-party, tsumari-family-time and tsumari-manual-meaning, and article:152-153 says neither word is wrong in the other's contexts. The cited Bunpro 即ち page contrasts formal 即ち (correspondence) with casual つまり (summarisation). No source I read establishes すなわち、どういうこと？ or summary use as natural. Answer classes are immutable here, and the RU rationales faithfully keep the formality qualification. This is not an RU correction; an owner note is kept privately.
- One further source-precision observation is kept in private owner notes; it is not an RU defect.
- Reader, app and device behaviour was not exercised: pre-answer visibility of evidence and target/facet labels, and paired navigation. Evidence and explanation are treated as post-answer per the format contract.
- Of the Bunpro URLs, only the 即ち page was fetched; the rest are checked for presence only. Validators, closure, unittest and the vocabulary CLI were not run; they are not learner acceptance and are controller-owned.
- Commands: one PowerShell process-creation crash (0xC0000005, no output) was replaced by script files. One script run exited 1 because extraction ran outside the repository, and its rerun passed. One self-inflicted 1-based index assumption was corrected (0 real mismatches). Every other check exited 0. Full list is in the coverage file.
- **No vocabulary proposal is delivered**: the target is not accepted, and F1/F2 change the final gloss bytes. This same session will recheck the exact corrected head and then supply the 43-context proposal.
