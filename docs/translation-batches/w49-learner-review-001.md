# W49 independent learner review — NEEDS FIX

Reviewer: `366acb7a-6464-4557-92c3-450fa210d33c`.
Private review for `stop-cran/learning-japanese-ru#237`; not publication or approval to apply changes.

## Snapshot and actual scope

- Candidate: `b6db1018b66a727842cfba78875ef366cfac364c`; tree `590c546d09ccd03ac776aff4d734f88b8358c030`.
- Author: `07cb59e604fa4ca13ff9f595d15848a6d266fc67`; tree `6fbea291ae6b64548142386e84b4682361b9dda8`.
- Authoring base: `b42b6c9d8fc63ac3bc8517ad740dceaa975f8ab0`.
- Fixed EN: `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; not re-pinned.
- No uncommitted scope. All 14 runtime files remain raw-identical across candidate, author and worktree. No repository/Git/runtime changes, init/apply, publication or additional reviewers.

Fully read all 27 grammar packets, all six article packets and all ten owner diffs, with actual full-return delimiters and raw hashes. This covers:

- `grammar/passive-participants.json`: all 30 exercises and all metadata.
- `grammar/transitivity-results.json`: all 32 exercises and all metadata.
- `articles/actions-events-and-results.md`: EN/RU lines 1–186.
- `articles/passive-and-affected-participants.md`: EN/RU lines 1–210.
- Only nine restored wrappers and four restored next/reason entries, with immediate EN/RU context, in:
  `articles/ability-and-perception.md`, `articles/ease-methods-and-descriptive-forms.md`,
  `articles/japanese-actions-states-and-time.md`, `articles/japanese-nouns-and-basic-particles.md`,
  `articles/japanese-verb-foundations.md`, `articles/sentence-composition-and-text-grammar.md`,
  `articles/trying-preparing-and-finishing.md`, `grammar/connected-text-grammar-intermediate.json`,
  `grammar/productive-descriptions.json`, `grammar/try-prepare-complete.json`.
  Unchanged owner material was not broadly re-audited.

All options, rationales, accepted strings, additional-correct branches, hints and cues were included. Mechanical controls: 62 exercises; 163 current spans; 18 constructions; eight relationships and eight groups; 138 ordinary options; two additional-correct branches; 193 accepted-string occurrences/162 unique; 55 cue groups/48 singletons. Counts are not semantic acceptance.

## Verdicts

| Facet | Verdict | Basis |
|---|---|---|
| Japanese correctness | CLEAN within the assigned textual scope | Forms, roles, polarity, time, register, answers and examples are coherent. No consequential unresolved Japanese claim identified. |
| Assigned coverage/consistency | NEEDS FIX | Complete assigned coverage and sound links/dependencies, but F1 exposes the tested distinction. |
| Russian comprehensibility | CLEAN within editorial limits | Instructions, explanations and lexical senses are understandable without English. No material mistranslation identified. |

The resultative material preserves the important limits: an intransitive statement does not deny a cause; `てある` can retain `を`; a cancelled purpose need not erase an existing result; `ておく` is not inherently future. Both arranged-wo correct branches and accepted contractions/spelling variants remain intact. The passive material distinguishes actor/recipient, retained objects and intransitive events; it does not equate passive with unhappiness or make a universal possessive-passive taxonomy claim. Ordinary passive/potential readings are separated from honorific uses.

The effective prerequisite of `transitivity-results-frames` is `n5-verb-foundations-te`, using the override. All assigned members have one owner; target IDs resolve. W49-reachable prerequisite and next graphs have no cycles or missing nodes (9 and 16 visited groups respectively). Six absent optional wrappers are intentional omissions, not dangling prerequisites; three anchors were rebound to real RU targets; twelve external URLs are retained. Missing verb-extensions material is distinguished from present trying/preparing prose.

## F1 — P1 / disclosure: four stage hints pre-answer the meeting pair

**Location:** `grammar/transitivity-results.json`, exercises `transfer-meeting-chairs` (starts line 1488) and `transfer-meeting-spares` (starts line 1617).

In **each** prompt:

- `もう`, code-point interval **18:20**, gloss **«уже»** — span text at lines **1560 / 1689**.
- `まだ`, interval **34:36**, gloss **«ещё не»** — span text at lines **1584 / 1713**.

**Consequence:** the cue asks for the item's preparation stage and defines the two labels as a result **«уже налицо»** versus an action **«ещё предстоит выполнить»**. The taps provide precisely that distinction without interpreting `並べてあります` or `印刷しておきます`. This works with buttons hidden because both labels/readings are in the cue, and with buttons shown. Removing only the queried item's hint leaves the sister question's stage exposed. Reversing the pair does not repair it.

**Correction proposed, not applied:** omit exactly these four spans; keep their prompt text as untappable grammar-target segments. Preserve every prompt/hash, key, option, accepted variant, other span identity/offset and absence of card links. Proposed total: **159**, not 163. No gloss rewrite or other membership change is proposed.

**Direct evidence:** the actual RU cue, four spans, complete prompts and both feedback branches; frozen EN `docs/content-format.md` lines 519–522 explicitly identify these meeting-stage occurrences as untappable. Exception procedure: [#195 comment 7570718913](https://github.com/stop-cran/learning-japanese-ru/issues/195#issuecomment-7570718913). That precedent does **not** itself approve W49: record exact deviations, make the real projection/checker allow only them and reject other changes, then obtain this retained reviewer's final-byte recheck.

**Confidence:** high. Read-only in-memory boundary controls accepted exactly the four omissions and rejected unchanged data, an omitted removal, an extra 今夜 removal, another offset change, prompt change, accepted-answer addition and card-link addition. These are reviewer controls, **not** executed mutation tests of a future controller checker.

## Other disclosure adjudications and replay limits

The other five pointed occurrences were examined, not silently omitted from review:

- `治った` 2:5 in `passive-participants-ichidan-potential`: retain. Neutral recovery/past meaning is contextual vocabulary, not a can/passive paraphrase or assignment of the last verb's roles.
- `休み` 3:5 in `passive-participants-kuru-potential`: retain. A day off does not itself say who comes or whether the final form is passive/potential.
- `わざと` 25:28 and `分かりません` 43:49 in `transfer-open-fridge`: retain. Intention is inside a question; not knowing a reason does not rule out deliberate arrangement. Neither tap classifies the **door statement itself**.
- `中止` 3:5 in `transfer-cancelled-meeting-namecards`: retain. Cancellation concerns the meeting, not the namecards' stage.

Coverage JSON records exact controls and limits for these decisions. The complete screen also covered unpointed hints, combined taps, readings, cue wording and both choice modes. No exact same-exercise hint/accepted-string collision or `word` link exists. `講演/公園` is a cross-exercise homophone, not a local answer leak. General preparation `しています`, tomorrow and tonight do not identify either meeting item's stage. No prompt exclamation/attitude tap was found.

**Sequential feedback is not independent unseen assessment:** the meeting pair's full feedback explains both stages in either order; actor/recipient pairs similarly teach the complementary role. Their shared example keys are retained. This is a confirmed textual exposure after the first answer, not evidence of a rendered-reader defect or a demand to mutilate correct explanations. If both responses must be unseen assessments, presentation must defer shared feedback until both responses or otherwise avoid counting the second as independent. Reordering alone is insufficient.

All replay above is **editorial text checking**, not rendered-reader/device testing. Exercise-link destination neutrality and actual feedback scheduling remain unverified at reader level; no new exercise deep-link or card path was introduced by these content changes.

## Evidence, deliverables and limits

Actual commands used `python -X utf8 -B -`, read-only `git --no-pager --no-optional-locks`, and `gh api` source/comment reads. Shell IDs and exact packet/object/range coverage are in `w49-learner-coverage-001.json`. Key results:

- `w49-context-binding`: all 43 packet raw bindings and 62 candidate contexts matched.
- `w49-frozen-answer-bindings`: 62 Japanese prompts/keys/levels/accepted arrays, 138 option labels/IDs and two extra-correct branches matched the fixed source.
- `w49-final-runtime-binding`: exact HEAD/tree, empty status, all 14 runtime hashes unchanged.
- `w49-proposal-cue-verification-03`: complete prompt reconstruction and context hashes for 62 proposals; exact grouping/hashes for 55 cues; only F1's four omissions; UTF-8/LF JSON bodies.

Two earlier private-artifact probes failed on the helper's tuple return and Windows CRLF output, not on runtime content; both were corrected before the successful check. A provenance-reporting probe also needed a guard for string-shaped tool arguments. Initial oversized instruction/contract returns and one memo return were recovered in bounded reads; the complete packet returns themselves were not truncated.

Grounding includes the fixed source and actual referenced Tofugu passive/ている, Maggie Sensei てある/adjective-change/になる–となる, Bunpro potential, and Japan Foundation `NK51_16-17.pdf` pages 16–17. The PDF directly supports both `が/を + てある` and its state/action-focus distinction. Live reference pages are corroboration, not a new source pin. Not every linked resource, paywalled book or device reader was inspected.

Author-recorded suites were **not rerun**; no independent smoke/full-suite pass is claimed. Pure parsing/hashing does not establish Japanese meaning or Russian learning effectiveness. JLPT values are unchanged curriculum estimates, not official examination guarantees. No native-speaker, proficiency, activation or release claim.

Private deliverables: this report; coverage JSON; the full 62-context vocabulary proposal; the 55-group cue registry. Proposal and registry are **non-final** pending F1 correction/adjudication and exact-byte rebinding by this reviewer.

**Optional polish, not a blocker:** affirmative passive-formation cues could omit their irrelevant “Для отрицания…” sentence. No such cue change is proposed or required.
