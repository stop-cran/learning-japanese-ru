# W59 single-author brief

**PARKED / UNREVIEWED WIP.** No author was launched. The owner parked W59 on 2026-12-13 before authoring; this brief grants no permission. Resume requires new owner go-ahead and rebind on then-current main after W57 merges. Nothing is accepted.

## Task and boundary

After resumption is authorized, author the approved Russian quantity unit against **EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`**, without repinning. Read [the scope](w59-grammar-scope.json) and [handoff](w59-handoff.md) as the exact contract. The historical [gate B](w59-authoring-gate-001.json) was superseded by the owner park. W59 is the last grammar wave of this run.

Only six runtime writes:

| Path | Operation |
|---|---|
| `grammar/degree-and-polarity.json` | Whole source set, 24 exercises / 217 spans |
| `grammar/means-and-scope.json` | Whole source set, 24 / 324 |
| `grammar/quantity-zutsu.json` | Whole source set, 16 / 80 |
| `articles/quantity-ranges-and-frequency.md` | Whole source companion, 778 lines |
| `articles/japanese-listing-and-examples.md` | Wrapper only at baseline L418 |
| `articles/numbers-and-counters.md` | Wrappers only at baseline L295,299,367,822 |

The author does not edit tooling, tracking, manifest, review registries, cards or predecessor files; does not stage, commit, push, publish or start other agents. The controller will bind and sign returned work, then launch the retained learner only when gate C opens. Private reports/scratch are supplied separately; no absolute workstation paths belong in public content.

## Immutable structures and complete localization

The three sets together contain 64 exercises, 621 vocabulary spans, 18 constructions, 9 relationships, 9 introduction groups, 128 options, zero extra-correct branches and zero prerequisites/next entries. Accepted strings have 136 occurrences, 37 as the sum of per-set distinct counts and 29 globally distinct. Preserve every source Japanese prompt/key/option label, accepted string, span offset/reading/headword, structure, level, ID, order and membership.

Translate every learner-facing English string into natural Russian: set/group/construction descriptions, cues, translations, evidence, option rationales, explanations and every span gloss. Japanese and romaji remain learning content; technical IDs/URLs/provenance are not learner-facing English. Work from the full source exercise, not a table of isolated glosses.

Preserve 22 per-set cue partitions, 21 globally distinct cues and 16 singleton partitions. A cue shared across degree and means stays exactly shared in Russian. Keep all 22 supported-first pairs in source order. Numeric answers remain exact Arabic digits, with the source operation's unit/total and no-unit-output distinction. Retain zutsu claim-to-judge wording without stating its outcome.

Do not invent gender for invited-subset participants or first-person examples. Translate Japanese functions rather than mechanically copying English grammar comparisons.

No hint removals, additions, reclassifications, span changes or gloss-as-guard corrections are authorized in this author pass. Keep ordinary accurate lexical glosses; leave occurrence-specific disclosure decisions to the independent review and coordinator. Record concerns privately rather than silently changing the operation. Later #195 removals/additions need exact occurrence findings, registry and reject/retain controls; other changes need explicit exact-value approval.

## Whole article and five wrappers

Preserve Japanese examples, contrast boundaries, heading hierarchy, all 48 external URLs in order and all seven present local target occurrences, including the four cards `words/あまり.md`, `words/全然.md`, `words/ほとんど.md`, `words/以内.md`.

Flatten exactly ten absent link occurrences listed in the scope (seven optional values) into natural prose, without "not translated yet" text. The separate 52-exercise `quantity-scope` set stays absent.

Neutralize source current-availability/discovery claims at L6–13,48–51,98–105,139–145,198–205,255–258,335,413,480–485,513–515,551–553,632–677,679–681. Keep their useful concepts/Japanese contrasts. L683–720 may describe the actual three sets' operations/counts. Localize "English instructions"; English is not a prerequisite.

Restore these exact existing phrases by adding link wrappers only:

| Owner / line | Existing text | New target |
|---|---|---|
| Listing / 418 | Тема количества, диапазонов и частотности | whole companion |
| Numbers / 295 | отдельный грамматический разбор | whole companion |
| Numbers / 299 | разбора распределения и постепенного изменения | companion section 7 |
| Numbers / 367 | самостоятельного определения этой величины | companion section 9 |
| Numbers / 822 | Возвращение после перерыва | companion section 13 |

No existing owner prose or line-ending changes. Numbers L303–316 and L821–827 already say «В полном исходном наборе» and stay unchanged. Wrapper reversal must reconstruct exact baseline bytes; tracking omissions are the controller's later work.

Bind all six retained fragments to actual unique Russian headings with W29's Unicode-preserving `slug()`:

- three incoming owner fragments to companion sections 7,9,13;
- two article-local fragments at source L10/L12 to sections 8/7;
- the Numbers fragment at source L513 to `## Следующий этап: группы разрядов, дроби и неточные количества` (baseline Numbers L318).

Do not use English source slugs. This is repository navigation integrity in GitHub rendering, not Android anchor support.

## Evidence, validation and return

Use the exact source dossiers named in the handoff and the full source bodies. They provide source evidence, not automatic Russian acceptance. Any unverified English-source concern stays in private notes, not in the public report or repository.

Run W59 pure checks against the working candidate without staging (load `w59-closure-check.py`; use `check_set`, `cue_partition_errors`, `article_errors`, `owner_errors`). The controller performs the immutable tree CLI after return. Run the focused W59 tests. Mechanical regex guards are not semantic authority: if a legitimate Russian phrasing is rejected, report the precise case rather than distorting wording to satisfy it or editing the checker.

Write complete LF UTF-8 candidate files. Self-read all six changed paths and report remaining uncertainty honestly. No claim of independent review, reader/device testing or publication.

Return a compact report (at most 11,000 UTF-8 bytes) identifying all files and raw hashes, exactly read scope, commands/exit codes, checks, incomplete coverage and remaining concerns. Also emit that exact public report via read-only stdout before final response so the controller can bind canonical returned content from execution records. Keep raw-file, Git-blob and actual tool-return hashes distinct. Do not report a guessed model family.

## Controller interface scan

| Producer / consumer | Shared interface | Resolution |
|---|---|---|
| Tooling / author | Six paths, immutable Japanese and cue partitions | Checker implements mechanical contract; semantic acceptance is later. |
| Author / learner | Full candidate, contexts and source-order replay | One author only; learner gate remains closed; no auto-acceptance. |
| Author / adoption | Wrapper-only owners and no tracking/manifest changes | Controller adopts on actual main only after W57 merge. |
| Author task itself | Ordinary gloss localization versus possible hint disclosure | Preserve spans now; independent occurrence review decides exceptions later. |
| Generic worker workflow / explicit lane handoff | Commits and reviewers | Author makes no Git mutations or workers; controller signs, one retained learner and then one technical reviewer only. |

These task-specific boundaries override generic worker scaffolding. The committed handoff and scope are the durable ledger; no additional worker pool or parallel authoring line is needed.
