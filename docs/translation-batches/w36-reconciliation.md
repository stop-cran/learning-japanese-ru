# W36 whole-object author reconciliation

Tracker: [#215](https://github.com/stop-cran/learning-japanese-ru/issues/215), program #7.
This is the author disposition, **not independent learner acceptance or target rebinding**.

## Snapshot and boundary

- Accepted English: `6af98cb717755690a9ca793e5454a96ebd7a8f9f`.
- Fixed target English: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.
- Published Russian base: `b9ff8355ac1d3c788acecf71037f1450c1a18ddb`.
- Isolated author starting/tooling commit: `7b72fd699a29d3a402d6123d1d7fbea2faf46f73`, clean at the initial check; its selected learner blobs equal the Russian base.
- Exact scope: the 50 existing paths in `w36-intake.json`, all tiers A–E; 30 kanji, 18 words, one article and one counter. No tier cut.

For each card, the complete fixed-target English and Russian-base bodies and the
accepted-to-target normalized source delta were read, not only the incoming patch.
Both complete versions of the counter, all nine expressions, and the complete article
were read. The Russian article includes its accepted supplementary general-count section,
which is retained. An oversized three-card tool result was recovered in bounded saved-output
ranges; requested-but-truncated output was not counted as complete reading.

The five CRLF target objects (article, 手, 本, 長 and word 目) were normalized on
**both** English sides for text comparison. Raw Git hashes remain separate from normalized
hashes in the immutable intake. Candidate learner bytes remain LF. No strokes, runtime
inventory, manifest, ledger or progress file changes are made by this author task.

## Whole-object dispositions

“Changed” and “same” compare complete candidate bytes with the pinned Russian base.
Every row is a whole-object source-delta disposition; even “same” requires the subsequent
independent W36 delta review. Existing Russian titles, Japanese examples, qualifications,
links and guards remain unless the row identifies the specific change.

### Tier A

| Path | Bytes | Source-delta disposition and retained Russian context |
|---|---|---|
| `kanji/個.md` | Changed | Add 個所 with かしょ and place/counting gloss; keep the existing カ reading example and people-versus-individual-object caution. Restore the present numbers article link for general/abstract counting beyond ten. No absent 個所 card link is invented. |
| `kanji/十.md` | Changed | Restore the numbers article link for 十（とお）, numbers above ten and counters. Preserve the Russian correction that the visible 十-like portions of 千, 半 and 古 do not establish a universal component meaning “ten”. |
| `kanji/問.md` | Changed | Add 弔問, 拷問 and 諮問 with readings/glosses and the 問（もん）test-question counter/article pointer. Carry the target dictionary references without dropping the existing full 問屋 special-reading explanation or the 聞く qualification. |
| `kanji/数.md` | Changed | Restore the numbers article link. Preserve the richer Russian reading inventory, prefix/whole-word distinction, qualified origin and Russian-only 数学 links. |
| `kanji/本.md` | Changed | Add 日本刀, 抄本, 脚本 and 謄本 with readings and distinct glosses; keep 日本 inside 日本刀 as Japan, not a component-by-component translation. Add target word/name provenance and the numbers article link. Retain the complete accepted counter-reading list and visual comparisons. |
| `kanji/歳.md` | Changed | Add the numbers article link for native ages and 二十歳. Retain the accepted historical/reading qualifications, existing 歳/年 distinction and Russian-only 二十歳 pointer. The article explains native child-age alternatives; the card's ordinary 歳 construction is not a ban on those alternatives. |
| `articles/numbers-and-counters.md` | Changed | All five exact source hunks are adjudicated in the replay register: explicit N5/N4/later-level scope; ordinary compound versus counter sound changes without an absent-article pointer; young-child 歳/native ages/十 and writing-versus-reading distinction; general/abstract counting above ten and test-question 問; school-year/class numbering and context-specific 組 readings. Preserve accepted Russian heading structure, detailed later-level material, bibliography and supplementary general-count practice. Additional presence-neutral edits are bounded below. |
| `counters/age.json` | Changed | Start from accepted Russian, not an English overwrite. Add the target's three source URLs and the first four written-answer pairs (一つ/1つ, 四つ/4つ, 八つ/8つ, 十/10). Explain each native form without accepting its reading for the displayed 歳 expression. Preserve all nine Russian cues, including 1 год, 4 года and 21 год, and explanations 5–9. All non-localization values, field types, IDs, canonical forms, readings, source/order and answer/order follow the fixed target. |

### Tier B

| Path | Bytes | Source-delta disposition and retained Russian context |
|---|---|---|
| `kanji/世.md` | Changed | Add linked 世話 and unlinked 世襲 with readings/glosses; explain 世話 as a whole word rather than predicting “care” from world/talk. Add the continuation dictionary reference. Retain Russian generation/age/world qualifications and historical reading discussion. |
| `kanji/信.md` | Changed | Add the 通信→通信網 communication/transmission branch, one present 通信 link and an unlinked 通信網 common-word entry. Preserve Russian trust-versus-truth wording, 返信 context and both Russian-only 信号 links. |
| `kanji/優.md` | Changed | Link present 俳優 and add 優劣 with reading and comparative merit/inferiority gloss. Retain the fuller Russian readings, 優秀 links and cautious origin/usage explanations. |
| `kanji/利.md` | Changed | Add 利巧 linked to the existing 利口 object, explicitly the same りこう word, plus unlinked 利潤 and target dictionary attribution. Preserve 利く spelling qualifications, Russian etymological cautions and the extra 利用 link. |
| `kanji/同.md` | Changed | Add linked 同僚 and unlinked 同盟 with readings/glosses and continuation source. Preserve the accepted 同じ noun-modification exception and all three 同じ link occurrences. |
| `kanji/太.md` | Changed | Link 太る; add 太后 with its title/honorific, not bodily-thickness, sense and source. Preserve Russian 太い/厚い and rope/book distinctions and the existing 太陽 source interpretation. |
| `kanji/広.md` | Changed | Restore 広がる/広げる and add 広める navigation. Add the full four source example/reading pairs for road, fire, rumour and knowledge. Frame physical/spread-among-people differences as tendencies, including the knowledge exception, not exclusive rules. Preserve the extra 大きい comparison and 広い部屋 example. |
| `kanji/得.md` | Changed | Restore 得る navigation; add unlinked 獲得 and its source. Preserve accepted historical/phonetic qualifications and the fuller 得る/うる explanation. |
| `kanji/成.md` | Changed | Restore the 成功 link only; retain the complete Russian reading/meaning/origin treatment and existing examples. |
| `kanji/手.md` | Changed | Correct “rare prefix form” to common word-initial て with linked 手紙/手伝う and 手ぬぐい. Explain positional hyphens without inventing different pronunciations. Retain accepted 下手/た and 上手 whole-word cautions. Replace the absent-role-article pointer with the substantive 者/家/師/士/手/員/屋 comparison and non-interchangeability caution. |
| `kanji/服.md` | Changed | Add linked 克服's control/overcoming branch, unlinked 呉服 and 征服 and target dictionary references. Preserve the Russian non-literal/component caution and limitations on using 服 for wearing particular clothes. |
| `kanji/洗.md` | Changed | Add linked 洗剤 with reading and cleaning-agent gloss. Preserve the full accepted washing example and cleaning-versus-washing distinction. |
| `kanji/然.md` | Changed | Add the ネン table row with 天然痘 and present 天然 link, and the unlinked smallpox common-word entry/source. Change the table's old ゼン-only introduction to plural on-readings. Preserve Russian non-compositional/conditional qualifications and the complete 偶然 example. |
| `kanji/理.md` | Changed | Add 倫理 and restore 料理 in the リ row without removing Russian-only 理由/理解 examples or their links. Retain the existing, richer ことわり/断り distinction; explicitly associate 理（ことわり）with source entry 2412900, without upgrading a dictionary example to a frequency claim. Retain all Russian-only links to 由, 地理 and 無理. |
| `kanji/着.md` | Changed | Reconcile wear/arrive branches, link 着く, narrow the つける row and add 癒着. Preserve all target coat/child/mask/boat example readings and the distinction from 付ける, plus source spelling guidance. Retain accepted 駅に着く, 身に付ける/身に着ける preference-versus-prohibition and 着せる-versus-着させる explanations. |
| `kanji/茶.md` | Changed | Restore the third お茶 occurrence and add unlinked 抹茶/source. Keep all Russian-only 茶色/紅茶/喫茶店 links and the accepted 茶道-school/frequency qualification; do not turn it into a universal modern reading rule. |
| `kanji/許.md` | Changed | Add linked 免許 and unlinked 許諾 with readings/glosses/source; retain permission-versus-forgiveness and 言/午 visual cautions. |
| `kanji/過.md` | Changed | Add linked 過剰 and unlinked 過疎 with readings/glosses/source. Preserve time-passing/transitive/past context and the non-universal component explanation. |
| `kanji/選.md` | Changed | Restore 選ぶ in the meaning paragraph and kunyomi row (three total occurrences including the retained common-word link); add unlinked 選択肢/source. Preserve existing choose/select distinctions and mnemonic qualification. |
| `kanji/配.md` | Changed | Link 配る; accepted “распределять; раздавать” already covers target “distribute; hand out”. Do not force English source-line reflow onto Russian prose. |
| `kanji/野.md` | Changed | Add 野蛮/source and restore the second 田 link in the cultivated-field/open-country comparison. Keep it a tendency, not a universal “uncultivated” restriction; preserve the explicit cultivated-vegetables counterexample and three 野菜 links. |
| `kanji/長.md` | Changed | Add 班長/source and present 短 link. Remove the now-false claim that 短 has not been accepted. Keep the separately reviewed Russian distractors 大/食/銀 rather than overwriting them with target 大/上/良. |
| `kanji/険.md` | Changed | Restore the 冒険 link in the meaning paragraph; preserve complete Russian terrain/risk, readings and non-etymological mnemonic context. |
| `kanji/集.md` | Changed | Reconcile target compound classification and attributed bird/tree origin; add ふるとり, the traditional Shuowen short-/long-tail distinction and explicit 雉 exception, not a universal biological rule. Add general 鳥 versus 小鳥 and retain 木 in the graphic comparison. Preserve accepted particle/transitivity examples, 集う formal/literary qualification, distinct radical numbers and Russian-only 集める links. |

### Tiers C–E

| Tier | Path | Bytes | Source-delta disposition and retained Russian context |
|---|---|---|---|
| C | `words/さっぱり.md` | Changed | Add affirmative complete-forgetting use, all source example/reading pairs and すっかり comparison; distinguish it from negative “not at all” and preserve positive refreshment/food context. Keep all guards, placing source-added すっかり before the Russian-only tail under the three-way rule. Replace two absent-article pointers with a direct mimetic-use explanation; add the specific dictionary senses/usage references. |
| C | `words/丘.md` | Changed | Retain target 丘→山 guard conservatively; keep existing 坂 guard and the accepted complete topographic explanation. Absent kanji 丘 remains plain. Bounded actual-label/source evidence is below; this is neither a corpus audit nor a synonym-equivalence claim. |
| C | `words/応用.md` | Same | Target delta only links absent 応. Preserve the complete accepted batch-249 Russian adaptation and exclusions. Explicit count 0 for 申し込む retains the reviewed removal of an English apply/application comparison, not a missing article or accidental lost link. Preserve meaningful Russian применять мазь/塗る contrast. |
| C | `words/申請.md` | Same | Target delta only links absent 請. Preserve accepted formal-request, request-not-approval and non-governmental scope. Explicit count 0 for 適用 retains batch-249's reviewed removal of an English application comparison; quiz guards are not removed. |
| C | `words/目.md` | Changed | Replace the unsupported broad literary/technical label on 眼（め）with the target's physical-eye spelling restriction; link present 瞳, distinguish separate 眼（まなこ）without an absent-article pointer and add exact source references. Preserve basic 目/め, all examples, 耳 and the Russian-only 日 link. |
| D | `words/利口.md` | Changed | Add the alternate spelling 利巧, 巧→こう and unchanged primary 利口. Do not invent a separate word/reading or absent 巧 link; preserve Russian pragmatics of praise for children/pets. |
| D | `words/太る.md` | Changed | Add rare 肥る（ふとる）, clarify 肥/ふと plus kana る and distinguish 肥える（こえる）. Keep 太る primary, accepted conjugation/usage and no absent 肥 link. |
| D | `words/得る.md` | Changed | Add target alternative 獲る（える）with obtaining/hunting boundary and separate とる/source; explicitly retain 得る for experience/cooperation and do not transfer 獲 to the possibility auxiliary. Preserve fuller Russian える/うる conjugation and all Russian-only guards. |
| D | `words/過剰.md` | Changed | Only new target kanji destination 剰 is absent; keep the substantive component/reading explanation and remove the inherited Russian sentence that makes it depend on card absence. Preserve all meaning/examples/exclusions; do not add 剰. |
| D | `words/配る.md` | Changed | Clarify rare 賦る（くばる）for distribution, not the attention expressions below. Keep 配る primary and absent 賦 unlinked; preserve transitivity, people-distribution example, complete synonyms/guards and the non-universal recipient-count caution. |
| E | `words/俳優.md` | Same | Whole target delta links only absent 俳; retain existing 優 link, actor/actress meaning, examples, morphology and Russian usage explanation. No new destination or semantic edit is warranted. |
| E | `words/克服.md` | Same | Whole target delta links only absent 克; retain existing 服 link and the accepted complete overcoming explanation/examples and distinctions. |
| E | `words/免許.md` | Same | Whole target delta links only absent 免; retain 許 navigation and accepted licence/permission qualifications rather than reconstruct an English certificate comparison. |
| E | `words/冒険.md` | Same | Whole target delta links only absent 冒; retain 険 navigation, risk/adventure meanings, all examples and accepted Russian usage. |
| E | `words/同僚.md` | Same | Whole target delta links only absent 僚; retain 同 navigation and accepted colleague/coworker scope, examples and contextual distinctions. |
| E | `words/成功.md` | Same | Whole target delta links only absent 功; retain 成 navigation and accepted success/succeed explanation, examples and distinctions without importing English hit polysemy. |
| E | `words/洗剤.md` | Same | Whole target delta links only absent 剤; retain 洗 navigation, cleaning-agent scope, examples and distinctions. |
| E | `words/瞳.md` | Same | Whole target delta links only absent 瞳 kanji; retain the accepted physical pupil/eyes explanation and examples, not an English pupil-as-student comparison. |

## Russian adaptations and bounded evidence

### Two deliberate count-zero links

`w36-author-decisions.json` contains exactly the two reasoned present-destination
exceptions: `words/応用.md` → `words/申し込む.md` and `words/申請.md` →
`words/適用.md`, each count 0. The batch-249 recheck, especially comprehensibility
C1/C3, “four intentional link removals” and final correctness/consistency rechecks,
records why those English-polysemy comparisons were deliberately removed.
The current target deltas do not change the underlying Japanese distinctions.
See `249-words-batch-88-recheck-001.md`; these W36 decisions still require independent review.
No other link-count, Japanese-omission or metadata override is requested.

### 丘→山, not a broad quiz audit

The actual current Russian labels inspected are 丘 **«холм; возвышенность»** and
山 **«гора»**. The complete base 丘 card already allows 山 for hilly terrain, and
the current complete 山 card explicitly says “гора или холм”; therefore unequal
title strings do not justify removing the target guard.
The exact 山/やま object returned by
[Jisho's JMdict API](https://jisho.org/api/v1/search/words?keyword=%E5%B1%B1)
has first-sense `mountain`, `hill`, without a sense restriction in that response.
Other objects in the search response were not substituted for this one.
The API does not expose `ent_seq`; the existing card's citation 1302680 is retained,
not described as an ID newly extracted from that API response.
This supports a conservative direct guard, not universal interchangeability,
current quiz-frequency necessity, transitive exclusions or corpus-wide answer safety.
No other quiz title was changed.

### Presence-neutral decisions

Apply the owner ruling in #7 comment 7461897763 to Russian-added availability dependence:

- 長: replace the false missing-短 assertion with the present 短 link and the same linguistic contrast.
- 過剰: delete only the absent-剰 dependence, keeping components and on-readings.
- 手 and さっぱり: retain the learning distinctions directly, without dangling absent-article pointers.
- 目: explain separate 眼（まなこ）directly rather than asking the learner to open an absent article.
- Article: remove the availability-based introductory paragraph and two “Когда … доступен” conditions.
  Keep the source's full-set grammar/counter distinction, level/filter instructions and N2 supplement;
  explicitly call their set the full original set, not the public Russian exercise inventory.
  Replace missing quantity-article section pointers with standalone frequency/distribution/remaining-quantity
  distinctions. Do not indiscriminately erase accurate source descriptions merely because they discuss
  a different operation. No assertion is made that the described full grammar set is now published in Russian.

### Source evidence and its limits

The pinned target and previously reviewed Russian adaptations are the baseline evidence,
not proof that every inherited source claim has been freshly reverified.
Dictionary continuation dates/IDs copied from target provenance identify that source's evidence;
they are **not fresh author download/capture claims**. Existing licences and attributions remain.

The following bounded live source passages were additionally read through direct fetches:

- Kotobank 集, URL ending `集-526135`: **普及版 字通**, the `[字形] 会意` passage,
  grouping birds on a tree and its Shuowen quotation. The first extracted Daijisen block is
  not misattributed as the origin source.
- Kotobank 隹, URL ending `隹-621949`: Daijisen's ふるとり naming and **普及版 字通**'s
  quoted Shuowen short-tail description.
- Kotobank 鳥, URL ending `鳥-106314`: **普及版 字通**'s Shuowen long-tail description
  and explicit objection to treating tail length as a universal distinction, with 雉.
- NINJAL `https://kotoba.ninjal.ac.jp/qa/yokuaru/qa-213/`: Minamiura Ryosuke's
  discussion includes numbered くみ, named nursery ぐみ, reports of both readings after letters,
  the 金八先生 example and explicitly tentative explanations. The adaptation retains variation
  and does not promote the article's hypotheses to rules.
- Weblio `https://www.weblio.jp/content/さっぱり`: **デジタル大辞泉**, adverb sense 3,
  explicitly complete disappearance and 約束を…忘れていた, separately from negative sense 4.
- Weblio `https://www.weblio.jp/content/綺麗さっぱり`: **デジタル大辞泉**, adverb sense 1,
  no remainder and the 忘れる example, separately from the cleanliness sense.
- The exact 山/やま first-sense API object described above.

Only the named relevant passages/objects are claimed, not complete reading of all
linked dictionary pages or all search results. Kotobank and Weblio responses include
advertisements/other entries and some returned pages were truncated after the relevant passage.
No new dictionary XML snapshot, full-source capture set, native-speaker review, frequency
study, learner-outcome evidence or Android/device test was produced here.
Retain longstanding qualifications in 理, 茶, 広, 野 and the other Russian cards;
dictionary attestation, classification and qualified tendencies are not silently upgraded to CLEAN.

## Exact navigation accounting

Before the two count-zero decisions, the intake asks for 40 present-destination
restoration occurrences and zero removals. With those decisions the candidate restores
**38**. All **30** Russian-only excess occurrences are retained. The intake's absent
target count is **56 occurrences**, including three quantity-article fragment links;
the ledger-plannable optional-link lists deduplicate them to **50 values on 40 records**.
Presence/substring/count comparisons are mechanical aids, not semantic acceptance.

Retained excess counts are differences over target counts, not necessarily total candidate occurrences:

| Origin | Destination and excess occurrences |
|---|---|
| `kanji/信.md` | `words/信号.md` ×2 |
| `kanji/優.md` | `words/優秀.md` ×3 |
| `kanji/利.md` | `words/利用.md` ×1 |
| `kanji/同.md` | `words/同じ.md` ×1 |
| `kanji/広.md` | `words/大きい.md` ×1 |
| `kanji/数.md` | `words/数学.md` ×2 |
| `kanji/歳.md` | `words/二十歳.md` ×1 |
| `kanji/理.md` | `kanji/由.md` ×1; `words/地理.md` ×1; `words/無理.md` ×1; `words/理由.md` ×3; `words/理解.md` ×3 |
| `kanji/茶.md` | `words/喫茶店.md` ×2; `words/紅茶.md` ×2; `words/茶色.md` ×2 |
| `kanji/野.md` | `words/野菜.md` ×1 |
| `kanji/集.md` | `words/集める.md` ×2 |
| `words/目.md` | `kanji/日.md` ×1 |

### Ledger-plannable absent-target lists

These are exact `omittedOptionalLinks` values, relative to their origin, **not links to click**.
Every selected record has empty `omittedQuizExclusions` and `{}` `omittedQuizReadings`.
Selected records not listed below have an empty optional-link list.
No absent destination is added to runtime, and no ledger is changed here.

| Origin | `omittedOptionalLinks` |
|---|---|
| `articles/numbers-and-counters.md` | `../words/リットル.md`; `compound-sound-changes.md`; `quantity-ranges-and-frequency.md` |
| `kanji/世.md` | `../words/世襲.md` |
| `kanji/信.md` | `../words/通信網.md` |
| `kanji/個.md` | `../words/個所.md` |
| `kanji/優.md` | `../words/優劣.md` |
| `kanji/利.md` | `../words/利潤.md` |
| `kanji/同.md` | `../words/同盟.md` |
| `kanji/問.md` | `../words/弔問.md`; `../words/拷問.md`; `../words/諮問.md` |
| `kanji/太.md` | `../words/太后.md` |
| `kanji/得.md` | `../words/獲得.md` |
| `kanji/手.md` | `../articles/occupation-and-role-endings.md` |
| `kanji/服.md` | `../words/呉服.md`; `../words/征服.md` |
| `kanji/本.md` | `../words/抄本.md`; `../words/日本刀.md`; `../words/脚本.md`; `../words/謄本.md` |
| `kanji/然.md` | `../words/天然痘.md` |
| `kanji/理.md` | `../words/倫理.md` |
| `kanji/着.md` | `../words/癒着.md` |
| `kanji/茶.md` | `../words/抹茶.md` |
| `kanji/許.md` | `../words/許諾.md` |
| `kanji/過.md` | `../words/過疎.md` |
| `kanji/選.md` | `../words/選択肢.md` |
| `kanji/野.md` | `../words/野蛮.md` |
| `kanji/長.md` | `../words/班長.md` |
| `words/さっぱり.md` | `../articles/japanese-onomatopoeia.md`; `../articles/onomatopoeia-eating-and-drinking.md` |
| `words/丘.md` | `../kanji/丘.md` |
| `words/俳優.md` | `../kanji/俳.md` |
| `words/克服.md` | `../kanji/克.md` |
| `words/免許.md` | `../kanji/免.md` |
| `words/冒険.md` | `../kanji/冒.md` |
| `words/利口.md` | `../kanji/巧.md` |
| `words/同僚.md` | `../kanji/僚.md` |
| `words/太る.md` | `../kanji/肥.md` |
| `words/得る.md` | `../kanji/獲.md` |
| `words/応用.md` | `../kanji/応.md` |
| `words/成功.md` | `../kanji/功.md` |
| `words/洗剤.md` | `../kanji/剤.md` |
| `words/申請.md` | `../kanji/請.md` |
| `words/目.md` | `../kanji/眼.md`; `眼.md` |
| `words/瞳.md` | `../kanji/瞳.md` |
| `words/過剰.md` | `../kanji/剰.md` |
| `words/配る.md` | `../kanji/賦.md` |

## Article register, author checks and handoff

`w36-article-edits.json` records 19 exact W19 replay operations against original
one-based Russian base lines and all five zero-based, half-open source-hunk ranges.
Its raw base/source hashes match the immutable intake. Replay reproduces the complete
candidate article bytes, without front matter or forced English heading parity.
The two short source readings after complete sentences in the beyond-ten addition
are explicitly attached to 十一 and 十一問 in Russian, rather than mislabelled as full-sentence readings.

Baseline `python -X utf8 -B tools\validate.py` returned exit 0 and zero errors.
The preliminary working-candidate W36 checker functions returned zero errors on all
50 objects, including exact article replay and non-localized counter equality.
These are author-side structural checks, not independent linguistic approval.
Required post-commit immutable closure and repository-validator commands are run on the
committed author head; their actual exits/head/private report are provided in the handoff,
not predicted here.

Candidate outcome: **40 changed, 10 byte-identical** learner objects. The ten unchanged
paths are 応用, 申請 and all eight Tier-E words, individually adjudicated above.
All 50 source-delta dispositions, the two count-zero decisions, article changes and
all changed learner surfaces remain subject to independent review. There is no author
claim of learner acceptance, public inventory adoption, target rebinding, media/device
completion, ordinary Russian entry activation or release.
