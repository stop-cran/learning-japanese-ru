# W37 same-reviewer learner recheck 002

Reviewer: native project session `b6a21297-e583-44b9-b8d6-626438a5c660`, retained CLI session `b3923567-4dda-4a50-9670-7ad03f906fca`. Auto selection; model family not established. This is a correction recheck, not a second independent review or a native-speaker claim.

## Snapshot and scope

Head `0a2ba0b1d5a6c96d2b21f3e38ffb42a7b770c629`, tree `f6561d90f380bd48f5a408f3ec1075b94adc95dd`, parent `ee118424672144d8f68be91d0de0d3c85b215eef`. Fixed EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`; accepted RU base `60abf67144a359d27d318ade3edbb5e24c083970`. The reviewer branch was advanced ff-only; the worktree is clean.

The initial full review remains the basis for the complete new article, all 31 exercises and 221 vocabulary spans in `grammar/correction-contrast-connectives.json`, and the four bounded existing owners. This recheck read the corrected article lines 100–155 and fixed EN lines 111–157, the complete article diff, and all 82 lines of `w37-author-decisions-adjudication-001.json`. Those returned ranges were complete. Byte-identical learner fields were not semantically re-reviewed.

## Verdicts and F1

- **Japanese/source fidelity: CLEAN within the declared translation boundary.** Source naturalness/native confirmation and outstanding source-level qualifications remain **UNVERIFIED**, with details retained only in private owner notes.
- **Declared-scope/dependency coverage: CLEAN.** Exact-byte checks carry forward the initial full-scope review; no dependency or omission decision changed.
- **Russian comprehensibility: CLEAN within the declared scope after F1.**

**F1 — resolved; source fidelity and Russian comprehensibility; article:145–148.** The corrected text says «здесь могут употребляться оба связующих выражения этого раздела» and restricts the avoidance to «заданиях, где нужно различать эти два выражения». The parent heading at line 103 explicitly names 一方で and 代わりに. Thus «оба» now refers to the two expressions, not two readings or the drawback/advantage pair. The paragraph preserves the source qualification that both expressions can occur when a drawback and an advantage are contrasted, and that these exercises avoid that overlapping use. It does not impose an absolute opposition or add a new Japanese claim. The preceding test and following presence-neutral boundary remain intact. Confidence: high.

The only learner change replaces parent article lines 145–147 with current lines 145–148; every other article line is unchanged. Japanese run order, Japanese example lines, headings, three local links and eight ordered Bunpro URLs are unchanged. The other five learner files are raw-byte-identical to the initial review: the new grammar set, `grammar/connected-text-grammar-intermediate.json`, and the three bounded article owners.

## Adjudication and retained dispositions

The new adjudication correctly records an author correction awaiting this review, leaves the original author record byte-identical, and distinguishes Japanese option labels from Russian definitions and feedback. All eight actual option labels were checked. O1–O8 remain **optional**, unapplied and nonblocking; no fresh acceptance is claimed for those proposed edits.

Locator-only note: the adjudication's `changedArticle.lineDelta` says “146–149”; the actual replacement is parent 145–147 → current 145–148. This does not affect the content hashes or the learner verdict.

## Vocabulary acceptance

The existing `w37-learner-review-001-vocabulary-proposal.json` is **explicitly reconfirmed and accepted for this corrected head in the qualified review boundary**:

`ef330f63558c00c65d931d0603b708b7ebea4c0224eee23709d9ce3e7e0b1ab4` — raw-file SHA-256; 61,922 bytes.

All 31 context hashes were recomputed with the unchanged `grammar_vocabulary.context_hash`. Every ordered segmentation reproduces its whole current prompt; all 221 hint objects equal the current annotations, and all 395 exclusions remain valid. Each exercise retains its own substantive review notes. Cue partitions remain 8/10/7/6. There are no span membership changes or new word links, and the span-change registry remains empty. No replacement proposal is needed.

The live inventory remains byte-identical to the parent and accepted RU base, with 492 records. A fresh, purely in-memory prospective inventory passed `coverage_problems(require_complete=True)` with 523 records while preserving the old 492 records, their relative order and the envelope. This is not a live application: neither `init` nor `apply` was run.

## Evidence and limits

The exact-head closure command returned `errors: []`, exit 0. The session verifier returned exit 0 and binds the six learner files, historical records, original artifacts, source article, adjudication and every proposal row in `w37-learner-recheck-002-bindings.json`. Detailed read and command coverage is in `w37-learner-recheck-002-coverage.json`. Hash domains distinguish raw bytes, Git object IDs and canonical-JSON context/annotation digests.

All initial artifacts, including the private owner notes, remain unchanged. This recheck does not broaden the initial source evidence: the eight Bunpro pages were previously read only for the stated levels/summary scope and were not fetched again. No reader, app, device, native-proficiency or learning-effectiveness verification is claimed; source naturalness remains qualified. Article priming and authored ordering remain inherited limitations, not 31 independent transfer tests. The full unit suite was not rerun. No new public English-content concern is disclosed.

**Disposition:** F1 closed; no required learner fix remains in the assigned scope. Qualified learner acceptance and the existing vocabulary proposal are reconfirmed for this exact head, not publication, device or release approval.
