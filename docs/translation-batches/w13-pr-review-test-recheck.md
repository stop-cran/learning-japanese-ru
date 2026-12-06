# W13 PR-review test recheck — 2026-12-06

The test seat and the challenger of the PR self-review at `450c7f83658fccbbce8eed7f5a1e7c86a2b0b230` found three gaps in the **test**, not in the checker, the accepted ledger or any learner bytes.

- **T1, the restoration condition.** [`w13-closure-check.py`](w13-closure-check.py) line 162 treats a kanji reading list as restored only when a target reading that is linked to a cohort word is absent at base. No fixture had a wrap-only kanji card whose target readings were all present at base already. Replacing the condition with `if new:` or with `if target.get(key, []):` left all nine tests passing. Under either replacement such a card counts as a restoration, and its reading line is rewritten to the target order before the byte comparison. A reordering of readings the base already holds would then escape the wrapper-only check.
- **T2, the space separator.** The fragment separator `([ \t]*(?:\n[ \t]*)?)` admits spaces, one line break, or both. The fixtures had only pairs with no separator or with a line break. Dropping the space alternative (`((?:\n[ \t]*)?)`) left all nine tests passing, although 83 of the 118 source fragments are separated by spaces.
- **DA-1, readings already held.** Line 160 keeps a target reading in the expected list when the base already holds it (`r in old`) or when it is linked to a cohort word. In every fixture the restored card held no reading at base, so removing the `r in old or` clause left all nine tests passing. Under that removal the expected list for a restored card drops the readings it already held, and a card that lost them would pass. The real data depend on the clause: RU `kanji/苗.md` holds `ビョウ` at base. With the clause removed, the checker run on `450c7f83` reported "kanji/苗.md: unlisted byte change after removing wrappers" and exited 1.

The revised [test](../../tools/test_w13_closure.py) adds a wrap-only kanji fixture whose target readings `[コン, キン]` are already present at base. The valid audit now asserts that this card is a `wrap` without `restoredFields`. The existing-card test asserts that reordering its readings to `[キン, コン]` in source and current yields exactly the error "unlisted byte change after removing wrappers". The new-card fixture gains a pair separated by a space (CRLF in the source), so the expected fragment count rises from 2 to 3, and a new subtest turns that space into a line break. The restored kanji fixture now holds `[ゴ]` at base and `[コ, ク, ゴ]` at the target, with the current list `[コ, ゴ]`; the valid audit expects `restoredFields` `[コ, ゴ]`, and a new case that drops `ゴ` from the current list must fail. The test still has nine methods.

The author applied seven checker mutations one at a time, on disk in a temporary detached worktree at `450c7f83`, restoring the checker after each run:

| Mutation | Old test | Revised test |
|---|---|---|
| restoration condition `if new:` | passed | failed |
| restoration condition `if target.get(key, []):` | passed | failed |
| separator without spaces | passed | failed |
| separator requiring a space | failed | failed |
| separator without line breaks | failed | failed |
| comparison ignoring the separator (`m.group(1, 3)`) | failed | failed |
| restoration dropping held readings (`if any(` without `r in old or`) | passed | failed |

The revised test file has SHA-256 `78ca6c856d0eab5181d70f26198e54ac7ce2052ebd42fc72ca4a04ba9b917940`; the old one, at `450c7f83`, `2ba06c9a9123ceacd9d7633a09c522800c588aeffccb6e6a6fe3c89ce18d1833`. With it, the unmodified checker (SHA-256 `747a1ad9744611c2ee05628b87750fb9a3beeaa560f281a52feff1100581df71`) passed the nine focused tests and the full suite `python -X utf8 -B -m unittest discover -s tools -p test_*.py` (170 tests).

This changes neither the checker nor any learner, manifest, ledger or progress bytes. The [final closure output](w13-closure-final.json) and [validation 002](w13-author-validation-002.json) remain tied to their recorded revisions; the test hash and 34-mutant campaign in validation 002 describe the earlier test. These seven mutations and the earlier 34 do not constitute exhaustive coverage of arbitrary checker modifications.

**Recheck 002 wording.** The policy seat of the same self-review noted that in [recheck 002](w13-words-independent-recheck-002.md) the combined-verdict line "Records: R1 corrected by this entry; no other open finding" can read as the reviewer's verdict. It is the author's statement. The reviewer's own records verdict was NEEDS FIX (R1, low), and, as that record's correction says, the reviewer has not reread the correction.
