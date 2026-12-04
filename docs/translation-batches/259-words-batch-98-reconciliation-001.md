# B259 (words batch 98) — W4 recovery and reconciliation to d63eadf

Date: 2026-12-04. Wave W4 of program [#7](https://github.com/stop-cran/learning-japanese-ru/issues/7), ticket [#149](https://github.com/stop-cran/learning-japanese-ru/issues/149).
No earlier B259 review exists. This record documents a new, dated W4 authoring and review execution; it does not reconstruct or relabel any earlier session.

## What was recovered

- The only remote copy of B259 is the unreviewed lane draft commit `11a743919599938867a9585fe82d7cef7d975bca` ("B259 lane drafts on B258 scratch + B249 sync", parent `b5e26e17cda027154258b6e5d46a395f12e84859`) on `scratch/b253fix-b263-lane-chain-do-not-merge` (tip `2b1878132bd19a174f2f5c77e9b24ade0970e5a9`). The [handoff](ru-handoff-20261125.md) marks scratch branches as backups, not merge candidates, with no CI or review. The draft was read only through Git objects; the branch was not moved, rebased, merged or pushed.
- The draft commit contains exactly three kinds of change: 30 new word cards, link-only insertions in 12 existing files (16 insertions), and a stale `manifest.json`. Its commit message does not explain "B249 sync"; the full diff against its parent shows nothing beyond those three kinds of change, so the phrase is read as the navigation insertions and the manifest refresh, not as a hidden content change.
- The 30 cards were used only as a seed. All 30 were re-authored against EN `d63eadf`; none of the 30 candidate files equals its draft bytes. For each of the 12 navigation files the draft parent's blob equals current `main`'s blob, and a word diff shows only link insertions with visible wording unchanged, so the draft bytes were applied as they are; all 12 candidate files equal the draft bytes.
- The draft's `manifest.json` was stale and was not copied. `manifest.json` was regenerated: content version `0063d93a9c399f49` → `8dec55cae909468b` at the first candidate (`4d219847`) → `1781e913352fd676` after the review fixes; manifest files 5854 → 5884.
- The private B258–B270 session drafts and replay receipts are not on this host; they confer nothing and none is claimed.

The [intake](259-words-batch-98-intake.json) records every payload's EN source, draft and candidate Git blobs and SHA-256, the link-parity check, draft-to-final title and exclusion changes, the navigation insertions and the serial candidate validation runs.

## Deviations from the draft

- **No historical review.** The draft carries no review, CI or validation evidence. Acceptance rests only on the W4 [independent review](259-words-batch-98-w4-independent-review-001.md) and its [recheck](259-words-batch-98-w4-independent-recheck-001.md), both listed in the [reviewed-source record](259-words-batch-98-reviewed-source.json).
- **Example layout restored.** The draft rendered example items with full-width brackets before the dash. Each final card keeps the EN example sentences and readings byte-identical with the EN layout (` (reading) — `, or the full-width `（reading） — ` that EN itself uses in 撮影); prose readings keep full-width brackets.
- **Draft-only links removed.** Four draft links have no EN counterpart and were removed for link parity: 五十音 → 漢字, 仮名 → 平仮名, 動作 → 行儀, 捜す → 見つける.
- **Titles revised.** Six draft titles changed: 五十音, 振り仮名, 捕える, 採る, 揚げる and 擦る (listed with the old and new wording in the intake's `authorControls.draftReconciliation`). For example, the draft's 採る title «брать на вооружение (идею); срывать (плоды); брать на анализ (кровь)» became «принимать (метод, предложение); собирать (плоды, грибы)», closer to EN *adopt; pick; collect*. After review 001 the 揚げる title changed again (see [Independent review fixes](#independent-review-fixes)).
- **Exclusions revised.** The draft's 乾く pair on 乾かす and 干す was dropped: EN has no such pair, and «сохнуть; высыхать» against «сушить; высушивать» or «вывешивать сушиться» is the intransitive/transitive contrast the cards teach, not a shared answer. Russian-only exclusions beyond the EN prefix are 挟む+挿す (shared «вставлять»), 捕る+捕まえる (shared «ловить»), 採る+応ずる and 採る+承る (shared «принимать»), 揚げる+焼く («жарить») and 揚げる+立てる («поднимать»); review 001 led to adding 揚げる+飛ばす, 擦る+掻く and 問答+話 and removing the first candidate's 損得+利益 (see [Independent review fixes](#independent-review-fixes)). EN already pairs 採る with 集める and 拾う, and 揚げる with 上げる and 挙げる, which covers the other shared answer words. Each is a direct pair on the new card only, not a transitive group.
- **Stale ledger omissions corrected.** The W3 advisory said the 教える and 習う ledger records still listed `教わる.md` in `omittedOptionalLinks` after B258 linked it. A recheck found that every entry in both lists is now linked (`../kanji/教.md`, `教わる.md`; `../kanji/習.md`, `学ぶ.md`, `教わる.md`), and that `kanji/捜.md` lists `../words/捜す.md`, which this batch links. The acceptance ledger update removes all now-linked entries and drops an emptied list; the first candidate `4d219847` did not yet contain ledger changes.
- **Source revision.** The draft was written against EN `6af98cb`; the candidate is reconciled to the program target `d63eadf`.

## Independent review fixes

W4 [independent review 001](259-words-batch-98-w4-independent-review-001.md) read the first candidate `4d219847` and found no Japanese defect. Its first transmission listed four minor findings in the coverage facet. The corrected transmission, which supersedes the first, kept three findings and downgraded the fourth (問答–話) to an optional candidate. The fixes below, together with the optional items the author accepted, form the post-review candidate `f4d07d27`. The [recheck](259-words-batch-98-w4-independent-recheck-001.md) records the status of each finding and optional item.

- **Receipt wording.** This record and the intake had described ledger edits as already made, but `4d219847` changed no ledger file. The wording now says that the acceptance commit makes them.
- **揚げる+飛ばす.** The 揚げる card teaches launching a kite (公園で凧を揚げました — «В парке я запускал воздушного змея»), and the 飛ばす label «запускать (в воздух); пропускать» would look correct for a bare 揚げる prompt. A direct pair was added. Following the reviewer's polish note, the title «поднимать (флаг, змея)» became «поднимать (флаг, воздушного змея)», because a bare «змея» first reads as the reptile.
- **擦る+掻く.** Russian «скрести» also has a colloquial «чесать» sense ([ru.wiktionary «скрести»](https://ru.wiktionary.org/wiki/скрести), скрести I, sense 3), and 掻く «чесать; потеть» teaches scratching an itch. A direct pair was added. «скрести» stays in the title as the faithful rendering of EN *scrape*.
- **問答+話 (accepted optional item).** The 問答 label includes «диалог», and ru.wiktionary lists «разговор» first among the synonyms of «диалог» in its first sense ([«диалог»](https://ru.wiktionary.org/wiki/диалог)). The 話 label «разговор; рассказ» could therefore look correct for a bare 問答 prompt. This is a direct pair based on those two labels. It is not inferred from the existing 問答–会話 or 話–会話 pairs.
- **損得+利益 removed (accepted optional item).** «Выгода и убыток; плюсы и минусы» is one coupled meaning, not separate «выгода» and «убыток» answers, so 利益 «прибыль; выгода; польза» is not a correct answer to 損得. A shared substring alone does not justify a pair, so 損 needs none either. EN's 損得+長短 pair is kept.
- **Example counts (accepted optional item).** The intake's `unchangedExamplePairCounts` had counted only bullet examples, which gave 0 for 撮影. 撮影's two unchanged examples are paragraph lines in the `（reading） — ` layout EN uses. The checker now counts both layouts; 撮影 shows 2, and no other count changed.

## Reconciliation to the fixed English target

The program target is `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. EN was read only from immutable Git objects. Eleven of the 42 cohort paths differ between EN `6af98cb` and `d63eadf`; in every one the only change is a link to a kanji card that does not exist in RU. RU hashes below are SHA-256 prefixes of the candidate bytes.

| Path | Kind | EN 6af98cb→d63eadf | Decision | RU SHA-256 |
|---|---|---|---|---|
| `kanji/乾.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `d55f4f500263e8a6` |
| `kanji/捜.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `e75c1d8c1e85a981` |
| `words/乾かす.md` | new | identical | keep: EN unchanged; bind to d63eadf | `47ca57c86357c193` |
| `words/乾く.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `13fbe8f78ca7f8b1` |
| `words/乾燥.md` | new | identical | keep: EN unchanged; bind to d63eadf | `dac407944bdf9bc4` |
| `words/五十音.md` | new | identical | keep: EN unchanged; bind to d63eadf | `89c6a7be047a024c` |
| `words/仮名.md` | new | changed | keep: d63eadf only links 仮; `kanji/仮.md` absent in RU, left plain; bind to d63eadf | `93b7ea6265b9bc9c` |
| `words/動作.md` | new | identical | keep: EN unchanged; bind to d63eadf | `b04821bd1e16f0d8` |
| `words/問答.md` | new | identical | keep: EN unchanged; bind to d63eadf | `5f6ccf4bf28294ab` |
| `words/干す.md` | new | identical | keep: EN unchanged; bind to d63eadf | `5b68358ca4f49175` |
| `words/平仮名.md` | new | changed | keep: d63eadf only links 仮; `kanji/仮.md` absent in RU, left plain; bind to d63eadf | `fd1141749ea3c828` |
| `words/感想.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `4464842f9a0f1ba8` |
| `words/持参.md` | new | identical | keep: EN unchanged; bind to d63eadf | `f04f1f051cac1753` |
| `words/挙げる.md` | navigation-only | changed | keep: d63eadf only links 挙; `kanji/挙.md` absent in RU, left plain; rebind to d63eadf | `9d7da97eb34af40a` |
| `words/挟まる.md` | new | identical | keep: EN unchanged; bind to d63eadf | `ad4a9581570b92c4` |
| `words/挟む.md` | new | identical | keep: EN unchanged; bind to d63eadf | `39e855b20f02a97f` |
| `words/振り仮名.md` | new | changed | keep: d63eadf only links 仮, 振; `kanji/仮.md`, `kanji/振.md` absent in RU, left plain; bind to d63eadf | `5824e90fe87b884a` |
| `words/振舞う.md` | new | changed | keep: d63eadf only links 振; `kanji/振.md` absent in RU, left plain; bind to d63eadf | `1488b85bce8e53bf` |
| `words/捕える.md` | new | identical | keep: EN unchanged; bind to d63eadf | `8706aa9ddf8bc8ed` |
| `words/捕る.md` | new | identical | keep: EN unchanged; bind to d63eadf | `5f9fb04974cbec12` |
| `words/捜す.md` | new | identical | keep: EN unchanged; bind to d63eadf | `d9ff641f47bed0dc` |
| `words/掃く.md` | new | identical | keep: EN unchanged; bind to d63eadf | `b012b960ad7410c8` |
| `words/掘る.md` | new | identical | keep: EN unchanged; bind to d63eadf | `8d4ef5359ebd4ec9` |
| `words/掛け算.md` | new | identical | keep: EN unchanged; bind to d63eadf | `112b321f9e0c238b` |
| `words/採る.md` | new | identical | keep: EN unchanged; bind to d63eadf | `35e80f289a67e8d4` |
| `words/探る.md` | new | identical | keep: EN unchanged; bind to d63eadf | `72ce1594d008a520` |
| `words/掻く.md` | new | identical | keep: EN unchanged; bind to d63eadf | `26baa4bb5cb976b1` |
| `words/揉む.md` | new | identical | keep: EN unchanged; bind to d63eadf | `329bdc1ba95e6ed4` |
| `words/揚げる.md` | new | changed | keep: d63eadf only links 揚; `kanji/揚.md` absent in RU, left plain; bind to d63eadf | `19c73f787883cbcd` |
| `words/換気.md` | new | identical | keep: EN unchanged; bind to d63eadf | `80423442a640dd07` |
| `words/損得.md` | new | identical | keep: EN unchanged; bind to d63eadf | `ff5ba2f6399cf590` |
| `words/摩擦.md` | new | changed | keep: d63eadf only links 摩, 擦; `kanji/摩.md`, `kanji/擦.md` absent in RU, left plain; bind to d63eadf | `b77fdc7bb574bf40` |
| `words/撫でる.md` | new | identical | keep: EN unchanged; bind to d63eadf | `158c07220b6cd5a8` |
| `words/撮影.md` | new | changed | keep: d63eadf only links 影, 撮; `kanji/影.md`, `kanji/撮.md` absent in RU, left plain; bind to d63eadf | `5aed109c1e42a09f` |
| `words/擦る.md` | new | changed | keep: d63eadf only links 擦; `kanji/擦.md` absent in RU, left plain; bind to d63eadf | `49798f38e07edb0d` |
| `words/書く.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `e8f35452f6a1326b` |
| `words/湿気.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `a49b1c64a775d238` |
| `words/漢字.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `23fdc7add84f753a` |
| `words/濡らす.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `a17ceff099e73bbf` |
| `words/片仮名.md` | navigation-only | changed | keep: d63eadf only links 仮, 片; `kanji/仮.md`, `kanji/片.md` absent in RU, left plain; rebind to d63eadf | `ce4bdad27d87c8c9` |
| `words/箒.md` | navigation-only | identical | keep: EN unchanged; binding stays 6af98cb | `55044f4135850fac` |
| `words/送り仮名.md` | navigation-only | changed | keep: d63eadf only links 仮; `kanji/仮.md` absent in RU, left plain; rebind to d63eadf | `139e6647c5066bde` |

Binding: the 30 new cards bind to `d63eadf` source hashes. 挙げる, 片仮名 and 送り仮名 rebind to `d63eadf`, because their only EN delta links an absent kanji; at acceptance their ledger records list those absent kanji in `omittedOptionalLinks`. The other nine navigation-only files keep their earlier `6af98cb` binding, which is identical to `d63eadf` for those paths, with updated Russian hashes and appended B259 evidence. Existing evidence links are retained.

Deferred (not counted as adopted): links to the absent kanji 仮, 干, 影, 挟, 振, 掃, 掘, 採, 揚, 換, 損, 摩, 撮, 擦, 燥, 算, 挙, 片 and 湿, and to the absent words 仮名遣い, 彫る, 取り入れる, 乾杯 and ブラシ. They follow the existing convention of leaving absent targets plain and wait for those Russian cards. The acceptance ledger lists them per card in `omittedOptionalLinks`: on 18 of the 30 new cards and on six navigation records (`kanji/乾.md`, 挙げる, 湿気, 片仮名, 箒 and 送り仮名). Three of these were already absent at EN `6af98cb` but were not listed before: 乾杯 in `kanji/乾.md`, 湿 in 湿気 and ブラシ in 箒. W4 adds them; the [reviewed-source record](259-words-batch-98-reviewed-source.json) lists them under `ledgerOmissionAdditions`.

## Progress frame

At candidate stage `docs/translation-progress.json` was unchanged and still reported B258 (content version `0063d93a9c399f49`); no source progress was promoted. At acceptance it is regenerated from the committed W1 receipts `w1-en-6af98cb-inventory.json` (before) and `w1-en-d63eadf-inventory.json` (after) with the updated ledger. It reports content version `1781e913352fd676` and **4,884 reviewed-current / 1,005 source-changed / 7 draft-reviewed-runtime-blocked / 1 draft-review-stale / 5,154 pending of 11,051** entries, up from B258's 4,851 / 1,008 / 7 / 1 / 5,184: the 30 new cards leave pending, and 挙げる, 片仮名 and 送り仮名 leave source-changed. The ledger's `targetCommit` keeps its historical value.

## Authority

This record grants no runtime, device, media, voice, release or ordinary-activation approval. Acceptance of the learner content rests on W4 independent review 001 and recheck 001, recorded in the reviewed-source record.
