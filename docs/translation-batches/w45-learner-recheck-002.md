# W45 same-reviewer recheck 002

Snapshot: `e5443e42fa3193b6b44cd7ed3ed70bc1377fb2b9`; tree `fa681b67450e4776c0811cf73daca5a8d9814fb6`. Initial reviewed snapshot: `08e45ffe58350e86df5d05e6f470e0ddd8579c81`. Fixed EN remains `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. No uncommitted repository content included.

Scope: changed/unverified-only same-reviewer recheck. Newly read the two complete corrected tasks in `grammar/try-prepare-complete.json`: `try-prepare-complete-letter-discarded` (inclusive returned lines 836–883) and `try-prepare-complete-meeting-asleep` (885–924). Both returns include prompt, Russian instruction, evidence, explanation, answer ID, all accepted strings, both alternatives/rationales, prompt hashes and every remaining vocabulary span. The unchanged 62 contexts, complete articles, cue decisions and approved owner deltas are explicitly carried forward from review 001 by exact comparisons, not claimed as newly read.

Verdicts: correctness **CLEAN**; exact-scope coverage **CLEAN**; Russian comprehensibility **CLEAN**, within this recheck and carried initial boundaries. **W45-L01 resolved.** Bounded learner acceptance only: no publication, activation, device, effectiveness or corpus-wide certification.

## Finding disposition

The exact `困った [0,3)` vocabulary objects were removed from both tasks. The Japanese `困った` remains in each prompt and is protected as `grammar-target` in the final independent segmentation. No hint overlaps that interval. Thus the prior Russian distress evaluation is no longer exposed as lexical help before either shown-choice or hidden-choice answering.

In each task the accepted strings remain `不本意` and `ふほんい`, with answer ID `unwelcome-use`; the other option remains `完了` (`completion-use`). Every instruction, Japanese predicate, accepted string, option/rationale and post-answer explanation is unchanged. Post-answer prose still explains why the contextual evaluation, rather than neutral completion, is foregrounded.

Retained controls: the discarded-letter task still provides `大事な` «важный (перед существительным)» and `手紙` «письмо», which name the modifier/object without interpreting the mishap. The asleep task retains `会議` «совещание», naming the setting rather than the auxiliary evaluation. The separate notebook-task difficulty hint and all ten initially retained pointer occurrences are unchanged and retain review 001's operation-specific decisions. No global ban on `困る` or arbitrary reduction of lexical help was introduced.

## Exact-delta and final proposal evidence

Independent forward proof: remove only the original first span in the two named initial exercises and canonical-serialize UTF-8 LF; the result equals the corrected Git blob raw bytes. Independent reverse proof: reinsert those exact original objects at index zero; serialization equals the initial raw Git blob. This establishes that every other byte in the changed runtime file is preserved. All six other runtime files are individually raw-identical. All seven current raw hashes and byte counts are recorded in the new coverage artifact.

The final complete 64-context proposal carries unchanged independently authored segments forward and preserves both protected distress intervals. All context hashes were recomputed on the corrected exercises with the real `context_hash`; real `annotations` reconstructs every prompt and generates vocabulary exactly equal to the candidate; real `vocabulary_problems` reports no errors. There are 150 hints (106 benefactive, 44 trial/preparation/completion). No vocabulary init/apply or checker modification was performed.

The registry was independently checked against actual current Russian translation strings: every exercise appears once in 41 exact partitions (30 benefactive, 11 trial/preparation/completion), with UTF-8 cue hashes. Real `accepted_cue_errors` returned no errors. Cue bytes are unchanged; this is a current binding of the initial decisions, not blind EN-review inheritance.

The private verification script completed with exit 0, including snapshot/tree, clean status, two-removal forward/reverse raw equality, six raw-equal files, all 64 context/annotation/vocabulary checks, 150 hints and 41 actual cue partitions. The existing scoped W45 closure command and targeted W45 tests were also executed separately; their actual results are recorded in coverage. Structural checks support exact-delta integrity, not Japanese or Russian semantic acceptance by themselves.

## Optional and limits

Optional: none. No new consequential unresolved claim was identified in the changed tasks. Initial source freshness, repeated-scene, pairing and presentation limits persist. No new English-source investigation, whole-corpus audit, renderer, Android/device or media check was performed. Shown/hidden-choice judgments concern the content and hint contract, not an observed app session.

Initial reading provenance used complete decoded nodes with explicit repeated-string references; this recheck's two task returns are literal immutable line-numbered fields. The controller must corroborate actual completed returns, not infer reading from requested ranges or coverage counts. Initial coverage line numbers are initial-snapshot metadata; only the new ranges above describe the corrected tasks.

Raw Git-blob hashes, LF-normalized source hashes, artifact hashes and transport/returned-content domains remain distinct. All public-compatible artifacts are LF, with no absolute local paths inside them. Initial artifacts remain unchanged; the new proposal/registry identify the current corrected revision/tree and final bounded review evidence.

A clean guarded fast-forward of the existing isolated branch was authorized and performed. There was no branch rename, repository editing, commit, push or public posting in this recheck. The initial setup branch-rename deviation remains disclosed in report 001; it is not erased by this acceptance. Stop after delivery, preserving the same review context.
