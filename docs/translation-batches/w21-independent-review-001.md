# W21 independent learner-content review, 2026-12-08

Public summary of the single read-only native nested reviewer's initial review. Snapshot: RU `52b6a1e3737ddc3d8e5a5c39068d8451513c598b`. It contains the learner commit `9107d80bea1f0324ba477527f12610dc59515d01`: the new article, the new exercise set, the three inbound link restorations, the [scope record](w21-grammar-scope.json) and the manifest. The later commits `9306f28fca631de1051d264fae513dfd5f861125` and `52b6a1e3737ddc3d8e5a5c39068d8451513c598b` add only the W21 checker, its tests, mutation record 001, author validation 001 and closure candidate 001; no learner byte changes. Base: `5e043d0bb79ddc01fb85cff6660abe284e3167b2`. EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. The review precedes every correction. The author's response is in the [resolution](w21-review-resolution-001.md).

The reviewer was a native nested app session named “W21 content review” (Copilot session `c1188a8f-de0a-42a2-9834-0216804e74ed`). It read the snapshot in its own worktree and compared it only with immutable English Git objects at the target. It was created without a model override, so it used this author session's Auto selection. The report says “model unknown”, so this record does not attribute it to a model or family. The report states that it edited no inventory, ledger, card or tracked file and performed no apply, PR review or publication; its vocabulary proposal stayed untracked. Line numbers below are at the snapshot.

## Scope actually read

- **Article:** all of `articles/japanese-nouns-and-basic-particles.md` in both languages, its ten card links, six recommendations, unanchored links and deferrals.
- **Exercise set:** `grammar/basic-particles.json` in full, covering:
  - the set title, 31 constructions, three relationships and 11 groups with their facets, members and `next` entries;
  - all 64 exercises: 188 ordinary and five additional-correct labels with their rationales, translations, evidence, explanations, keys and accepted spellings;
  - the 159 lexical spans.

  The items were read in authored order with choices hidden; the actual choices were compared separately.
- **Word links:** all 150 source `word` occurrences compared with the 52 Russian card bodies at the base: 107 retained and 43 omitted at the snapshot.
- **Records and terminology:**
  - the W21 scope decisions and the W19 glossary notes;
  - the relevant terms in `grammar/n5-foundation-connections.json` and `articles/japanese-listing-and-examples.md`;
  - the three inbound diffs and the pre-answer and absence rules named in the brief.

## Verdicts

| Facet | Verdict |
|---|---|
| Japanese correctness | NEEDS FIX: answers are exposed before the attempt, and one meaning is narrowed; no wrong Japanese key or reversed participant |
| Declared coverage | NEEDS FIX: for the audit record, not for missing exercises or translations |
| Russian comprehensibility | NEEDS FIX: the terminology for nouns joined by と |
| Vocabulary review proposal | 64 entries for the snapshot, SHA-256 `9042a1a706f142bdfefee83ea4c77866f3c87f646e98e4ef491a8660dc0a74ad`; not applied. The report says it records the snapshot, not acceptance of the findings or approval to apply it to a successor |

NEEDS FIX and CLEAN are bounded by the scope above; neither is a native-speaker or learning-effectiveness certification.

## Findings

`G` is `grammar/basic-particles.json`; `S` is `docs/translation-batches/w21-grammar-scope.json`.

- **F1 (High, formation leakage):** G:784, 892, 950, 1060, 3439, 3503, 4109, 4164.
  - The negative instructions say to put ありません/ないです or ない after では/じゃ, which builds every accepted negative without inflecting the noun predicate.
  - The two starting-point cues name から/まで while the prompt already prints the other boundary.
  - In each affirmative-nonpast or case-framing item, only one visible option belongs to the advertised だ/です or は/も pair.

  The cues are inherited from English, not a mistranslation.
- **F2 (High, interpretation leakage):** G:3820, 3862, 3904, 3946, 3988, 4053.
  - «в три часа» against «три часа» answers clock time against duration without the Japanese.
  - «Её я прочитал» and «Я съел и рыбу …» answer the object role that the instruction labels 対象.

  At G:3327 and 3383, «ПЕРЕД の» reduces identifying the modifier to copying what precedes a character. Inherited from English.
- **F3 (High in fixed order, cross-item leakage):** G:1990, 2240, 2919, 2982, 3438, 3564.
  - The train feedback prints バスで for the following bus item, and the boarding feedback prints the following バスに乗りません.
  - The immutable prompts of the siblings, walking-interval and work-interval pairs print each other's missing piece.

  The report asks to remove the following item's worked string from the feedback. Where the Japanese prompts themselves supply it, the report asks to record a fixed-order limitation or treat the pair as a worked comparison. It makes no claim about actual device order.
- **F4 (Medium, retained card links):** G:1400, 1467, 3251, 3307, 3363, 3977, 4033, 4042. The 私 and 学校 cards print the very grouping the scope and head tasks ask for (`words/私.md:19,24`; `words/学校.md:18`). The 木 card explains the material-modifier relation (`words/木.md:32`). The 働く card models the tested duration (`words/働く.md:20`). In the book-under-は item, the 本 and 読む cards show 本を読む (`words/本.md:15`; `words/読む.md:15`). The report asks to drop these eight occurrence links, keep the glosses, and keep ある on 学校____授業があります (`words/ある.md:40–41`).
- **F5 (Medium, evidence scope):** S:869, 958, 970, 995, 1031, 1154, 1190, 1238, 1262, 1322, 1326, 1347.
  - Two of nine 学校 references were omitted, not “both of two”.
  - Analogous frames were described as exact prompts.
  - Three claimed reveals (図書館, 日本語, ノート) and four UNVERIFIED omissions (庭, 会議, 友達, 兄) do not demonstrate the tested construction.

  The report asks to restore the seven where source parity is the criterion, or retain them explicitly as precaution only. It found the other 36 omissions supported.
- **F6 (Medium, Russian terminology):** G:81, 294, 488, 500, 2856, 2920, 3047, 3057; S:694, 734. «Распространите охват … на сочинённые существительные», «связка перечня» (which reuses the copula term, article:79) and «покупают весь перечень» are unclear or misleading. Suggested: «существительные, соединённые в одну группу»; «соедините два названных существительных частицей»; «покупают оба названных предмета; частица относится ко всей группе».
- **F7 (Low, meaning):** G:3441. «Докуда простирается прогулка» adds a recreational outing to 家から駅まで歩きます; suggested «до какого места идут пешком».

## Optional point

- **O1:** G:53, 61, 2143, 2375–2380 and 2443–2448: «там, где подходит всё предложение», «Примите に цели» and «видимое задание» sound like directions to a grader. Suggested: «если это позволяет смысл предложения», «различайте цель, направление и предел пути» and «условие допускает и этот вариант».

## Limits stated in the report

- The report compared invariants and found no other structural delta beyond the 43 `word` omissions and the deferred basic-bridge `next` entry.
- The で/を speech alternatives and both destination questions' に/へ/まで/迄 are intact.
- No English-only preposition analogy or Russian-only absence prose was found.
- The pinned validator and the Android resolver source support dropping fragments.
- It was a source and content review, not a device, live-reader, native-speaker, release or learning-effectiveness test.

## Report as received

The report below is the reviewer's text. It sits in a fenced text block, so GitHub shows it as sent instead of rendering it as Markdown; the fence lines are not part of the text. It contains no local path and nothing is replaced.

The author saved the received cross-session message to a run file. That copy is 10,172 UTF-8 bytes with CRLF line ends and a final CRLF, SHA-256 `9b8981fa48dad9e7d6c73dcdaa55ac789a92581d9248e81a04e12093aba75eb3`. Below it is recorded with LF line ends and no final newline: 10,144 bytes, SHA-256 `459b74a79ae579aeb48fba7cfacd555c68747d1d2367c3512c07732c42fae268`. Neither hash is a hash of the bytes the reviewer session returned over the app channel.

````text
Snapshot: RU 52b6a1e3737ddc3d8e5a5c39068d8451513c598b (learner bytes unchanged from 9107d80b); base 5e043d0bb79ddc01fb85cff6660abe284e3167b2; EN d63eadfadc0f2615c8266870c5c8a3d61ddf273f. No tracked changes. Independent reviewer: Copilot session c1188a8f-de0a-42a2-9834-0216804e74ed, 2026-12-08; model unknown.

Scope: Read the entire noun/particle article in both languages; the set title, 31 constructions, three relationships, 11 groups including facets/members/next; all 64 exercises, all 188 ordinary and five additional-correct labels/rationales, translations, evidence, explanations, keys, accepted spellings and 159 lexical spans. Compared all 150 source word-link occurrences against the 52 Russian card bodies, including 107 retained and 43 omitted. Read the W21 scope decisions, W19 glossary notes, relevant terminology in the connections set and listing article, the three inbound diffs, and the specified pre-answer/absence rules. Checked the items in authored order with choices hidden and compared the actual choices separately.

Verdicts: correctness NEEDS FIX (exercise answer exposure and one narrow meaning shift; no wrong Japanese key or reversed participant found). Coverage NEEDS FIX for the audit record, not for missing exercises or missing translations. Russian comprehensibility NEEDS FIX for the coordination terminology. Vocabulary proposal: w21-review-proposal.json, 64 entries, SHA-256 9042a1a706f142bdfefee83ea4c77866f3c87f646e98e4ef491a8660dc0a74ad. Reopened and verified all context hashes, complete prompts, isolated blanks, exact snapshot spans and link presence/absence. It records this snapshot, not acceptance of these findings or approval to apply it to a successor.

Findings (G = grammar/basic-particles.json; S = docs/translation-batches/w21-grammar-scope.json):

F1. High; formation leakage; G:784,892,950,1060,3439,3503,4109,4164. Without looking at any choices the negative instructions say to put ありません/ないです or ない after では/じゃ: that constructs every accepted negative without inflecting a noun predicate. The two starting-point cues give から/まで while the other boundary already prints まで. With choices visible, only one option belongs to the advertised だ/です or は/も pair in each affirmative-nonpast or case-framing item. Keep the requested style, time, polarity, exclusions and role in Russian without printing the answer family or its assembly recipe. Put the worked forms after the answer. These cues are inherited from EN, not a mistranslation; preserve the valid keys. High confidence.

F2. High; interpretation leakage; G:3820,3862,3904,3946,3988,4053. Even with the Japanese sentence covered, «в три часа» vs «три часа» answers clock time vs duration. «Её я прочитал» and «Я съел и рыбу — вдобавок к другой еде» answer what was read/eaten; the instruction gives the corresponding label 対象. Keep neutral label definitions and any context necessary to disambiguate (e.g. a meal, rather than a fish doing the eating), but move the solved Russian sentence to the explanation. At G:3327,3383 «ПЕРЕД の» similarly reduces identifying the modifier to copying everything before a named character; ask which expression specifies the head, not its position. EN already contains these shortcuts. High confidence.

F3. High in fixed order; cross-item leakage; G:1990,2240,2919,2982,3438,3564. The train feedback literally gives バスで for the following bus item; the boarding feedback prints the following バスに乗りません in full. Without opening any feedback, 兄____妹が来ます shows the が missing in the next 兄と妹____来ます; the route and work interval pairs likewise print each other's missing boundary. Remove the next item's worked string from feedback. Where the immutable Japanese prompts themselves supply it, record a fixed-order limitation or treat the pair as a worked comparison, not independent retrieval. No change to keys, IDs or Android is implied. High confidence in the data; no claim about actual device order.

F4. Medium; retained card links; G:1400,1467,3251,3307,3363,3977,4033,4042. On the full-phrase tasks the 私 card parses 私の and prints これは私の本です (words/私.md:19,24); 学校 isolates 学校の先生 — «школьный учитель» as a standalone expression (words/学校.md:18). These give the very grouping requested. On the corresponding head tasks those same explanations identify the modifier/head by meaning. For 木____机です the 木 link is already correctly absent; the retained 木 is on the different task 「木の机」____. Its card does more than repeat a visible character: 木の椅子 explicitly explains the material-modifier relation and identifies 木 as the material noun (words/木.md:32). On 二時間働きます the 働く card translates 八時間働きました as working eight hours (words/働く.md:20), directly modeling the tested duration. In the book-under-は item both 本 and 読む show 本を読む, book as the thing read (words/本.md:15; words/読む.md:15). Drop these occurrence-specific word links; retain their lexical glosses. Do not blanket-remove cards or kana answers simply because a visible word is a candidate. In particular keep ある on 学校____授業があります: words/ある.md:40–41 illustrates an exam occurring, with no venue and no event-location で. High confidence in examples; medium for transfer from an analogous example.

F5. Medium; evidence scope; S:869,958,970,995,1031,1154,1190,1238,1262,1322,1326,1347. Two of nine 学校 references were omitted, not both of two; seven remain. Distinguish an exact completed prompt from an analogous frame: the lesson uses 三時, the 授業 card 九時; the scissors card uses kanji and past tense; 駅まで歩きます is a matching tail. Three claimed reveals are useful analogies, not direct demonstrations of the exact construction: 図書館で本を読みます is an activity, not an event with ある; 日本語を勉強する does not establish 話す valency (the separate 話す card does); ノートを取る is taking notes, not buying coordinated objects. An author may conservatively keep these off, but qualify the evidence rather than claiming equivalence. For the four expressly UNVERIFIED omissions, 庭に花を植える is placement, オンラインで会議をする medium/manner, 友達になる a result, and 兄と映画を見る accompaniment. None demonstrates, respectively, a cat's existence location, a physical venue, a borrower, or noun coordination. Restore the four where source parity is the criterion, or explicitly retain as precaution only. No card edit. High confidence.

The other 36 omissions are supported by an example giving the fill or directly modeling the requested role. By exercise (omit the common basic- prefix): self-student-nonpast 私/学生; book-object 本/読む; called-person-object 呼ぶ; garden-cat-location 猫/いる; library-desk-location 机/ある; park-play 公園/遊ぶ; pen-letter ペン; scissors-paper 鋏; train-library 電車; bus-school バス; speak-japanese 話す; write-english 英語; train-ride 電車/乗る; bus-ride バス/乗る; school-destination 学校/行く; library-destination 来る; three-class 授業/始まる; sister-book-loan 貸す; friend-pen-loan 貸す; friend-write 友達; brother-go 兄; siblings-group-case 来る; books-group-case 買う; school-teacher-modifier 学校/先生; wood-desk-modifier 木; walk-end 歩く. Together with the three analogous and four precautionary cases above this accounts for all 43; per-exercise notes are also in the proposal.

F6. Medium; Russian terminology; G:81,294,488,500,2856,2920,3047,3057; S:694,734. «Распространите охват … на сочинённые существительные» does not tell a beginner what is marked. «Связка перечня» reuses the term defined for the copula (article:79); «покупают весь перечень» sounds as if one buys the list. Use «существительные, соединённые в одну группу», «соедините два названных существительных частицей» and «покупают оба названных предмета; частица относится ко всей группе». Keep the facet, feedback, recommendation and glossary consistent. High confidence.

F7. Low; meaning; G:3441. «Докуда простирается прогулка» adds a recreational outing to 家から駅まで歩きます. The Japanese specifies travel on foot, not why the person walks; words/歩く.md explicitly distinguishes 散歩. Use «до какого места идут пешком». High confidence.

Optional: O1. G:53,61,2143,2375–2380,2443–2448: «там, где подходит всё предложение», «Примите に цели» and «видимое задание» sound like directions to a grader. Prefer «если это позволяет смысл предложения», «различайте цель, направление и предел пути» and «условие допускает и этот вариант».

Limits: The invariant comparison found no other structural delta after allowing exactly the 43 word omissions and the deferred basic-bridge next entry. The で/を speech alternatives and both destination questions' に/へ/まで/迄 remain intact; no English-only preposition analogy or Russian-only absence prose found. The article's ten card links, six retained recommendations, unanchored links/deferrals and the three link-only inbound diffs support the recorded decisions; the numbers wording is unchanged. The pinned validator and Android resolver source support dropping fragments. This was a source/content review, not a device, live-reader, native-speaker, release or learning-effectiveness test. No inventory, ledger, card or tracked file was edited; no apply, PR review or publication was performed.
````
