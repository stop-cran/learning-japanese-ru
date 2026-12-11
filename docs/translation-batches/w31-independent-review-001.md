# W31 initial independent learner review — 2026-12-11

**Decision: do not accept this candidate.** Four learner objects at RU `36a5e22e74a60dde8ef60d9529609ce20f3d4f82` were compared with EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`, against RU baseline `beb3fceb5506cfcd2844ef089147e96b38657282`. No uncommitted changes were included. The reviewer found three instances of the same teaching failure: before answering, the learner can open Russian hints which supply the very distinction the question tests. They affect 14 exercises. No separate Japanese key, role, time or polarity error was established.

| Facet | Reviewer’s verdict at this revision |
|---|---|
| Correctness | NEEDS FIX (F1–F3) |
| Coverage of the assigned article and three sets | CLEAN |
| Russian comprehensibility | CLEAN |

This is the coordinator’s record of the report sent by the single native session **W31 independent learner review**, not a verbatim copy of its private report. The app gave the launch/session ID `08a81e3a-7eac-401c-ac18-57083db5d2c4` and the project-session ID `ceccf72c-5192-4a79-ae2e-e8c7da84c068`; its completion notification identifies both as the same session. The latter is the attribution in proposal 001. The launch was recorded on [the draft PR](https://github.com/stop-cran/learning-japanese-ru/pull/204#issuecomment-7618530876). No worker or second reviewer contributed; the Auto model family was not verified. The `[start,end)` offsets below are Unicode codepoints in each original Japanese prompt; all JSON line numbers refer to the reviewed Russian revision.

## What the reviewer read

The reviewer reported reading RU article lines 1–367 against EN lines 1–371 and all 64 whole exercises in authored order: **16 exercises / 207 hints** in `sentence-composition`, **12 / 250** in `connected-text-grammar` and **36 / 496** in `sentence-composition-intermediate`. The reading included every original hint occurrence, intervening gaps, pre-answer cue, evidence text, explanation, option and rationale (128 options), and all 140 accepted strings. Both hidden- and shown-choice conditions were considered. These were semantic renderings of content, not a device run.

The reviewer recorded the actual complete line ranges of the 15 rendered slices in order: 1–141, 1–145, 1–172, 1–177, 1–313, 1–313, 1–149, 1–157, 1–156, 1–157, 1–146, 1–168, 1–143, 1–158 and 1–187. Set metadata was read separately (lines 1–228 basic, 1–140 closing, 1–546 intermediate), including 15 groups and eight recommendations. The reviewer also read the issue and scope evidence, relevant author decisions and adjudications, and all nine overlap candidates. Neither truncated previews nor a complete reading of the historical author audit is claimed. These ranges describe the reviewer’s reported reads, not independent instrumentation by the coordinator.

## Findings — unresolved on this snapshot

**F1 — stage, high severity and confidence.** In six `stages` exercises the hints tell which action is already complete and which is still outstanding. For instance, in the classroom passage the list is glossed alongside «ещё не; пока не» and «писать; здесь — ещё не сделано». That rules out `書いてあります` before the learner answers. Both questions use the same passage; shortening only the first after-answer translation cannot protect either pre-answer reading. Each listed occurrence should be excluded in **both** members, leaving safe nouns and neutral future-action hints available:

| `grammar/connected-text-grammar.json` ID suffixes | Candidate lines | Exact hints to exclude in each member |
|---|---|---|
| `classroom-preparation-rules` / `-list` | 1426–1496 / 1643–1713 | `書きました` 24:29, `残っています` 35:41, `まだ` 54:56, `書いていません` 56:63 |
| `changed-meeting-place-old` / `-new` | 1852–1906 / 2029–2083 | `もう` 19:21, `印刷しました` 21:27, `捨てていません` 29:36, `まだ` 44:46, `印刷していません` 46:54 |
| `cooking-handover-vegetables` / `-meat` | 2198–2252 / 2399–2453 | `切りました` 18:23, `切った` 24:27, `まだ` 40:42, `切っていません` 42:49 |

**F2 — beneficiary role, high severity; high confidence in explicit recipient disclosure.** In `grammar/sentence-composition-intermediate.json`, `bedtime-stories` glosses `読んでくれました` 16:24 as «читать (для меня)…» (3965–3971). The learner is supposed to distinguish `私` from `祖母` as the beneficiary. In `lost-wallet`, `見つけてくれました` 25:34 gives «находить (для него)…» (3844–3850). That pronoun alone is less specific, but combined with the passage it interprets the helper/recipient relationship tested by `のおかげで` versus `は`. Exclude those two whole hints. No replacement hints were proposed; unrelated lexical verbs in the past need not be hidden.

**F3 — obligation, high severity and confidence in the combined hints.** In six `rules` items the gloss of the rule itself gives away the required/optional contrast. In the submitted-form pair, «ещё не сделано» plus «необходимость» supplies the outstanding group’s obligation; in the lunch pair, the hints for not eating, lack of need and the exception combine to supply the answer. In the membership pair, `必要` translates the obligation even though interpreting Japanese negation is still necessary. In `grammar/connected-text-grammar.json`, exclude the following occurrence in each member; retain the unrelated membership and polarity vocabulary:

| ID suffixes | Candidate lines | Hint in each member |
|---|---|---|
| `classroom-membership-friend` / `-self` | 268–274 / 445–451 | `必要` 55:57 |
| `already-submitted-friend` / `-self` | 598–604 / 807–813 | `必要` 28:30 |
| `lunch-opt-out-self` / `-friend` | 984–990 / 1201–1207 | `いりません` 19:24 |

## What remains true even after the proposed correction

- The six closing cue texts name both alternatives, each serving opposite keys; the 13 ordering cues specify attachment constraints without assigning the correct role. The reviewer’s cue-constrained assembly check matched all 116 accepted strings of the 52 ordering prompts. The remaining 24 accepted strings belong to the 12 closing reports.
- In the six shared closing passages, required/arranged always comes first, optional/prepare second. Position can answer the second item once the pattern is known. Clean-before-call/wash-before-meal shares a frame but does not supply the action; window-check/hotel-luggage-check is nonadjacent with distinct actions and keys. Marathon/commute shares a frame and repeats `tame-b`; repeating that letter works. No target/order change was requested.
- Article line 57 prints the clean-before-call answer; 72 and 77 print the two window-check orders. Line 27 prints the wrong directions-help alternative in another context; 37 explains negative receiving. These are scaffolded tasks, not evidence of unseen transfer.
- All five fourth-set dispositions were checked: 6–8 keeps 16/12/36 and both section references; 182–183 retains the reading advice; 284 avoids an item-level claim; 347–350 describes teaching rather than absent practice; 350–351 retains the editorial-level caveat without unavailable N4 item labels. The 46-question set is not part of this acceptance scope.
- One relative article link resolves, 17 occurrences for 14 absent articles remain readable without links, and 21 external URLs are unchanged. The eight recommendations form a forward in-set chain, without a new prerequisite. The 15 groups cover every assigned exercise exactly. The reviewer found 32 unchanged hard-break examples.
- Construction/facet labels name keyed roles. The integration record describes aggregate roadmap labels, not a facet attached to the current question. That evidence alone does not establish a current-item leak or prove that every route hides the label.

## Proposal and limits

Proposal 001 is **conditional remediation**, not approval of this or a later revision. It has 64 context hashes, 64 individual notes and complete ordered segmentations. The reviewer classified gaps independently, without importing an English review inventory. Proposed whole-span removals: F1 **26**, F2 **2**, F3 **6**; **919** original hints retained, no additions, no `word` links or Japanese/key changes. The reviewer reported that applying this proposal in a private 64-exercise fixture and running `check --require-complete` both exited 0 (`64/64`, `pilot`). That was not application to the Russian inventory.

The private proposal's unattached Git blob is `b8c595ee49ea0866293136f2e8f3496faa65d5ac`, SHA-256 `70a268730d3d68a53899cfbfc7dd1a14ec13c08e6200ff54e8ecb53fed16ecb8`, 246,427 bytes. The coordinator independently read back the blob, verified both identities refer to the assigned reviewer, checked all 64 context hashes and distinct notes, reconstructed the 64 prompts, and compared the annotations with the candidate. All 919 retained spans matched, each of the 34 precise removals was covered by a `grammar-target` exclusion, and the proposed segmentations contained 1,341 exclusion intervals in total. The reviewer separately reported SHA-256 `865a86dd23e62d21be5fd0226bec9cfad47ac6fbdbd8ead6aea21882d765af2f`, 11,196 bytes, for its private full report; that is **not** a hash of this public digest or of the transport. Neither private artifact is published here.

No external dictionary or grammar-page revalidation, wider corpus review, CI, manifest, archive, UI rendering, device, media, native-speaker, proficiency or learning-effectiveness claim. No optional change requested. Source acceptance, vocabulary application, self-review and publication remain separate gates; the same reviewer must first recheck the corrected learner objects.
