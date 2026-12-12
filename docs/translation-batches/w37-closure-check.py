"""Check W37 immutable-source structure and exact restorations, not semantic acceptance."""

from collections import defaultdict
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import re
import runpy


BASE = "60abf67144a359d27d318ade3edbb5e24c083970"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
SET = "grammar/correction-contrast-connectives.json"
ARTICLE = "articles/correction-and-contrast-connectives.md"
OLD_SET = "grammar/connected-text-grammar-intermediate.json"
RESTORED_ARTICLES = {
    "articles/comparison-and-role-relations.md": "Связующие выражения поправки и противопоставления",
    "articles/result-and-topic-connectives.md": "Поправка к сказанному и противопоставление",
    "articles/sentence-composition-and-text-grammar.md": "Связующие выражения поправки и противопоставления",
}
TRACKING = "docs/translation-tracking.json"
ACCEPTED = "docs/translation-batches/w37-grammar-reviewed-source.json"
CHANGES = "docs/translation-batches/w37-span-changes.json"
PREFIX = "correction-contrast-connectives-"
DROPPED_NEXT = {
    PREFIX + "correction": [
        ("n5-reasons-contrasts-reason-or-contrast", "grammar/n5-reasons-contrasts.json")],
    PREFIX + "rather-or-contrary": [
        ("noni-contrasts-overlap", "grammar/noni-contrasts.json")],
    PREFIX + "both-sides-or-instead": [
        ("formal-nouns-causes-instead-or-while", "grammar/formal-nouns-causes.json"),
        ("formal-nouns-causes-cause-or-tradeoff", "grammar/formal-nouns-causes.json")],
    PREFIX + "qualify-or-add": [
        ("conversation-connectors-discourse", "grammar/conversation-connectors.json")],
}
RESTORED_NEXT = {
    "connected-text-grammar-intermediate-contrary-or-confirmed": PREFIX + "rather-or-contrary",
    "connected-text-grammar-intermediate-both-sides-or-instead": PREFIX + "both-sides-or-instead",
}
OMITTED_ARTICLES = {
    "reasons-and-contrasts.md": 1,
    "noni-and-concessive-contrasts.md": 1,
    "koto-wake-and-formal-nouns.md": 1,
    "emphatic-causes-and-reason-connectives.md": 1,
    "concession-and-supposition.md": 1,
}
JAPANESE = re.compile(r"[ぁ-ゖァ-ヺ一-龯々〆ー]+")
SINGLETON_CUES = frozenset()
OPERATION_PREFIXES = {
    "Interpretation task:": "Определите функцию",
    "Insert only ": "Вставьте только ",
}


def cue_problems(source, russian):
    """Preserve whole instruction partitions and Japanese order, including label definitions."""
    errors = []
    source_by_id = {e["id"]: e for e in source["exercises"]}
    en_groups, ru_groups, keys = defaultdict(set), defaultdict(set), defaultdict(set)
    for exercise in russian["exercises"]:
        identity, cue = exercise["id"], exercise["translation"]
        original = source_by_id.get(identity)
        if original is None:
            continue
        source_cue = original["translation"]
        if JAPANESE.findall(source_cue) != JAPANESE.findall(cue):
            errors.append(f"{identity}: full cue changes Japanese order, labels, readings or variants")
        prefixes = [ru for en, ru in OPERATION_PREFIXES.items() if source_cue.startswith(en)]
        if len(prefixes) != 1 or not cue.startswith(prefixes[0]):
            errors.append(f"{identity}: cue does not state the registered interpretation/insertion operation")
        for option in exercise["options"] + exercise.get("additionalCorrectOptions", []):
            if option["label"] not in cue:
                errors.append(f"{identity}: cue omits candidate {option['label']}")
        en_groups[source_cue].add(identity)
        ru_groups[cue].add(identity)
        keys[cue].add(exercise["answer"])
    if set(map(frozenset, en_groups.values())) != set(map(frozenset, ru_groups.values())):
        errors.append("cue text no longer serves the same exercises as the source")
    singles = {identity for group in ru_groups.values() if len(group) == 1 for identity in group}
    if singles != SINGLETON_CUES:
        errors.append(f"single-use cues differ from the empty registry: {sorted(singles ^ SINGLETON_CUES)}")
    if any(len(keys[cue]) < 2 for cue, group in ru_groups.items() if len(group) > 1):
        errors.append("repeated cue group does not have two distinct keys")
    return errors, len(ru_groups)


def restored_set_bytes_errors(source, base, final, restorations):
    prior, current = json.loads(base), json.loads(final)
    errors = REUSE["restored_set_errors"](source, prior, current, restorations)
    if errors:
        return errors
    serialize = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
    if serialize(prior) != base:
        return ["baseline set serialization is not the verified two-space LF form"]
    expected = deepcopy(prior)
    for owner, target in restorations.items():
        original = next(g for g in source["introductionGroups"] if g["id"] == owner)
        before = next(g for g in expected["introductionGroups"] if g["id"] == owner)
        after = next(g for g in current["introductionGroups"] if g["id"] == owner)
        reason = next(n["reason"] for n in after["next"] if n["groupId"] == target)
        added = {**next(n for n in original["next"] if n["groupId"] == target), "reason": reason}
        entries = {n["groupId"]: n for n in before["next"]}
        entries[target] = added
        before["next"] = [entries[n["groupId"]] for n in original["next"] if n["groupId"] in entries]
    if serialize(expected) != final:
        errors.append("existing set bytes change outside the registered next entries and Russian reasons")
    return errors


def outside_scope(changed):
    support = {SET, ARTICLE, OLD_SET, *RESTORED_ARTICLES, TRACKING, "manifest.json",
               "docs/translation-progress.json", "docs/grammar-vocabulary-review.json",
               "tools/test_w37_closure.py"}
    return sorted(path for path in changed if path not in support
                  and not re.fullmatch(r"docs/translation-batches/w37-[a-z0-9-]+\.(?:py|json|md)", path))


def ledger_errors(old, new, inputs):
    errors = []
    old_paths = [row["path"] for row in old["records"]]
    new_paths = [row["path"] for row in new["records"]]
    if ARTICLE in old_paths or SET in old_paths or new_paths != old_paths + [ARTICLE, SET]:
        errors.append("tracking must retain row order and append only the new article and set")
    else:
        mutable = {"adaptations", "reviewEvidence", "ruRawSha256", "ruGitRawSha256", "ruSha256"}
        for prior, current in zip(old["records"], new["records"]):
            path = prior["path"]
            if path not in {*RESTORED_ARTICLES, OLD_SET}:
                if prior != current:
                    errors.append(f"{path}: unrelated tracking record changed")
                continue
            allowed = mutable | ({"omittedOptionalLinks"} if path in RESTORED_ARTICLES else set())
            if {k: v for k, v in prior.items() if k not in allowed} != {
                    k: v for k, v in current.items() if k not in allowed}:
                errors.append(f"{path}: earlier source binding or metadata changed")
            for field in ("adaptations", "reviewEvidence"):
                earlier, later = prior.get(field, []), current.get(field, [])
                if later[:len(earlier)] != earlier or len(later) <= len(earlier):
                    errors.append(f"{path}: earlier {field} must be preserved and extended")
    if {k: v for k, v in old.items() if k != "records"} != {
            k: v for k, v in new.items() if k != "records"}:
        errors.append("tracking envelope changed")
    for path, (source, russian, omissions) in inputs.items():
        rows = [row for row in new["records"] if row["path"] == path]
        if len(rows) != 1:
            errors.append(f"{path}: expected one tracking record")
            continue
        row = rows[0]
        expected = {
            "coverage": "complete", "reviewStatus": "accepted", "sourceCommit": SOURCE,
            "sourceRawSha256": sha256(source).hexdigest(),
            "sourceSha256": sha256(source.replace(b"\r\n", b"\n")).hexdigest(),
            "ruGitRawSha256": sha256(russian).hexdigest(), "ruRawSha256": sha256(russian).hexdigest(),
            "ruSha256": sha256(russian.replace(b"\r\n", b"\n")).hexdigest(),
        }
        for key, value in expected.items():
            if row.get(key) != value:
                errors.append(f"{path}: incorrect tracking {key}")
        if row.get("omittedOptionalLinks", []) != omissions or ACCEPTED not in row.get("reviewEvidence", []):
            errors.append(f"{path}: incorrect omissions or missing W37 acceptance evidence")
    return errors


def snapshot(revision, ledger=False):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    present = set(git("ls-tree", "-r", "--name-only", "-z", revision).decode().split("\0"))
    paths = (ARTICLE, SET, *RESTORED_ARTICLES, OLD_SET)
    result = {"base": BASE, "source": SOURCE, "revision": revision, "records": {}, "errors": [],
              "verifiedLedger": False}
    errors = result["errors"]
    errors.extend(f"{path}: missing learner file" for path in paths if path not in present)
    if errors:
        return result
    source = {path: git("show", f"{SOURCE}:{path}") for path in paths}
    russian = {path: git("show", f"{revision}:{path}") for path in paths}
    baseline = {path: git("show", f"{BASE}:{path}") for path in (*RESTORED_ARTICLES, OLD_SET)}
    changes = json.loads(git("show", f"{revision}:{CHANGES}")) if CHANGES in present else {}
    errors.extend(f"{path}: unknown span change set" for path in changes.keys() - {SET})
    available = COMMON["groups_at"](revision, present)
    set_result, set_errors = check_set(json.loads(source[SET]), json.loads(russian[SET]),
                                      changes.get(SET, []), available)
    errors.extend(f"{SET}: {error}" for error in set_errors)
    for drops in DROPPED_NEXT.values():
        for _, path in drops:
            if path in present:
                errors.append(f"{path}: dropped next set is now present")
    checks = {
        ARTICLE: article_errors(source[ARTICLE].decode(), russian[ARTICLE].decode(), OMITTED_ARTICLES, present),
        OLD_SET: restored_set_bytes_errors(json.loads(source[OLD_SET]), baseline[OLD_SET],
                                           russian[OLD_SET], RESTORED_NEXT),
    }
    for path, label in RESTORED_ARTICLES.items():
        checks[path] = restored_article_errors(baseline[path].decode(), russian[path].decode(),
                                              label, "correction-and-contrast-connectives.md", 1)
    for path, findings in checks.items():
        errors.extend(f"{path}: {error}" for error in findings)
    for path in paths:
        result["records"][path] = {
            "sourceRawSha256": sha256(source[path]).hexdigest(),
            "ruRawSha256": sha256(russian[path]).hexdigest(),
            **({"baseRawSha256": sha256(baseline[path]).hexdigest()} if path in baseline else {}),
            **(set_result if path == SET else {}),
        }
    changed = git("diff", "--no-renames", "--name-only", "-z", BASE, revision).decode().split("\0")
    errors.extend(f"{path}: outside W37 scope" for path in outside_scope(filter(None, changed)))
    if ledger:
        old = json.loads(git("show", f"{BASE}:{TRACKING}"))
        new = json.loads(git("show", f"{revision}:{TRACKING}"))
        old_rows = {row["path"]: row for row in old["records"]}
        omissions = {ARTICLE: sorted(OMITTED_ARTICLES), SET: [], OLD_SET: []}
        for path in RESTORED_ARTICLES:
            omissions[path] = [item for item in old_rows[path].get("omittedOptionalLinks", [])
                               if item != "correction-and-contrast-connectives.md"]
        inputs = {path: (source[path], russian[path], omissions[path]) for path in paths}
        errors.extend(ledger_errors(old, new, inputs))
        result["verifiedLedger"] = not errors
    return result


# Reuse reviewed projections without altering the historical W33/W35 controls.
REUSE = runpy.run_path(str(Path(__file__).with_name("w35-closure-check.py")))
COMMON = REUSE["COMMON"]
restored_article_errors = REUSE["restored_article_errors"]
article_errors = REUSE["article_errors"]
check_set = REUSE["check_set"]
check_set.__globals__.update(DROPPED_NEXT=DROPPED_NEXT, cue_problems=cue_problems)
git = REUSE["git"]
main = REUSE["main"]
main.__globals__.update(snapshot=snapshot, __doc__=__doc__)


if __name__ == "__main__":
    raise SystemExit(main())
