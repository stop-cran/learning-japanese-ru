"""Check W35 immutable-source structure and bounded restorations, not semantic acceptance."""

from collections import Counter, defaultdict
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import runpy


BASE = "6c2e392cb2ab4bd6dc97b6897920f731948c9eb9"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
SET = "grammar/result-topic-connectives.json"
ARTICLE = "articles/result-and-topic-connectives.md"
OLD_SET = "grammar/connected-text-grammar-intermediate.json"
OLD_ARTICLE = "articles/sentence-composition-and-text-grammar.md"
TRACKING = "docs/translation-tracking.json"
ACCEPTED = "docs/translation-batches/w35-grammar-reviewed-source.json"
CHANGES = "docs/translation-batches/w35-span-changes.json"
PREFIX = "result-topic-connectives-"
DROPPED_NEXT = {
    PREFIX + "result": [("conversation-connectors-discourse", "grammar/conversation-connectors.json")],
    PREFIX + "topic-moves": [("conversation-connectors-prefaces", "grammar/conversation-connectors.json")],
    PREFIX + "add-or-alternative": [("time-linking-alternative-pairs", "grammar/time-linking.json")],
}
RESTORED_NEXT = {
    "connected-text-grammar-intermediate-what-follows": PREFIX + "result",
    "connected-text-grammar-intermediate-expectation-or-topic": PREFIX + "tokoro-pair",
    "connected-text-grammar-intermediate-restate-add-or": PREFIX + "restate",
}
OMITTED_ARTICLES = {
    "emphatic-causes-and-reason-connectives.md": 2,
    "explanations-quotations-and-endings.md": 1,
    "reasons-and-contrasts.md": 1,
    "correction-and-contrast-connectives.md": 1,
}
SINGLETON_CUES = frozenset()
JAPANESE = re.compile(r"[ぁ-ゖァ-ヺ一-龯々〆ー]+")
RUSSIAN = re.compile("[А-Яа-яЁё]")
LINK = re.compile(r"(?<!!)\[[^]\n]*\]\(([^()\s]+)\)")


def restored_set_errors(source, base, final, restorations):
    expected, errors = deepcopy(base), []
    for owner, target in restorations.items():
        groups = [[g for g in data["introductionGroups"] if g["id"] == owner]
                  for data in (source, expected, final)]
        if any(len(matches) != 1 for matches in groups):
            errors.append(f"{owner}: restoration owner missing or duplicated")
            continue
        original, prior, current = (matches[0] for matches in groups)
        src = [n for n in original["next"] if n["groupId"] == target]
        added = [n for n in current["next"] if n["groupId"] == target]
        if (len(src) != 1 or len(added) != 1
                or any(n["groupId"] == target for n in prior["next"])):
            errors.append(f"{owner}: expected exactly one new restoration to {target}")
            continue
        reason = added[0].get("reason", "")
        if not RUSSIAN.search(reason):
            errors.append(f"{owner}: restoration reason has no Russian text")
        entries = {n["groupId"]: n for n in prior["next"]}
        entries[target] = {**src[0], "reason": reason}
        prior["next"] = [entries[n["groupId"]] for n in original["next"] if n["groupId"] in entries]
    if expected != final:
        errors.append("existing set changes outside the registered next entries and Russian reasons")
    return errors


def restored_article_errors(base, final, label, destination, occurrences):
    if base.count(label) != occurrences:
        return ["base article does not contain the registered plain label occurrences"]
    expected = base.replace(label, f"[{label}]({destination})")
    return [] if expected == final else ["article changes outside the exact registered link restorations"]


def article_errors(source, russian, omissions, present):
    errors, source_links = [], LINK.findall(source)
    if JAPANESE.findall(source) != JAPANESE.findall(russian):
        errors.append("article Japanese text differs from the source")
    if re.findall(r"^(#+) ", source, re.MULTILINE) != re.findall(r"^(#+) ", russian, re.MULTILINE):
        errors.append("article heading hierarchy differs from the source")
    if [url for url in source_links if url not in omissions] != LINK.findall(russian):
        errors.append("article links differ after registered omissions")
    for target, count in omissions.items():
        if source_links.count(target) != count:
            errors.append(f"{target}: omitted link occurrence count differs from the source")
        if posixpath.normpath("articles/" + target) in present:
            errors.append(f"{target}: omitted article is available; restore it")
    for target in LINK.findall(russian):
        if not target.startswith(("https://", "#")):
            resolved = posixpath.normpath("articles/" + target.split("#", 1)[0])
            if resolved not in present:
                errors.append(f"{target}: linked article is unavailable")
    return errors


def outside_scope(changed):
    support = {SET, ARTICLE, OLD_SET, OLD_ARTICLE, TRACKING, "manifest.json",
               "docs/translation-progress.json", "docs/grammar-vocabulary-review.json",
               "tools/test_w35_closure.py"}
    return sorted(path for path in changed if path not in support
                  and not re.fullmatch(r"docs/translation-batches/w35-[a-z0-9-]+\.(?:py|json|md)", path))


def ledger_errors(old, new, inputs):
    errors = []
    old_paths = [row["path"] for row in old["records"]]
    new_paths = [row["path"] for row in new["records"]]
    if (ARTICLE in old_paths or SET in old_paths
            or new_paths != old_paths + [ARTICLE, SET]):
        errors.append("tracking must retain row order and append only the new article and set")
    else:
        mutable = {"adaptations", "reviewEvidence", "ruRawSha256", "ruGitRawSha256", "ruSha256"}
        for prior, current in zip(old["records"], new["records"]):
            path = prior["path"]
            if path not in (OLD_ARTICLE, OLD_SET):
                if prior != current:
                    errors.append(f"{path}: unrelated tracking record changed")
                continue
            allowed = mutable | ({"omittedOptionalLinks"} if path == OLD_ARTICLE else set())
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
            errors.append(f"{path}: incorrect omissions or missing W35 acceptance evidence")
    return errors


def cue_problems(source, russian):
    """Keep source cue partitions and candidate order; allow translated suffix word order."""
    errors = []
    source_by_id = {e["id"]: e for e in source["exercises"]}
    en_groups, ru_groups, keys, templates = defaultdict(set), defaultdict(set), defaultdict(set), set()
    for exercise in russian["exercises"]:
        identity, cue = exercise["id"], exercise["translation"]
        original = source_by_id.get(identity)
        if original is None:
            continue
        source_cue = original["translation"]
        if JAPANESE.findall(source_cue.split(".", 1)[0]) != JAPANESE.findall(cue.split(".", 1)[0]):
            errors.append(f"{identity}: cue candidate clause changes Japanese order, membership or readings")
        if Counter(JAPANESE.findall(source_cue)) != Counter(JAPANESE.findall(cue)):
            errors.append(f"{identity}: cue changes Japanese candidates or accepted-spelling guidance")
        for option in exercise["options"] + exercise.get("additionalCorrectOptions", []):
            if option["label"] not in cue:
                errors.append(f"{identity}: cue omits candidate {option['label']}")
        en_groups[source_cue].add(identity)
        ru_groups[cue].add(identity)
        keys[cue].add(exercise["answer"])
        templates.add(re.sub(r"^[^.]*\.", "{candidate clause}.", cue, count=1))
    if set(map(frozenset, en_groups.values())) != set(map(frozenset, ru_groups.values())):
        errors.append("cue text no longer serves the same exercises as the source")
    singles = {identity for group in ru_groups.values() if len(group) == 1 for identity in group}
    if singles != SINGLETON_CUES:
        errors.append(f"single-use cues differ from the empty registry: {sorted(singles ^ SINGLETON_CUES)}")
    if any(len(keys[cue]) < 2 for cue, group in ru_groups.items() if len(group) > 1):
        errors.append("repeated cue group does not have two distinct keys")
    return errors, len(templates)


def snapshot(revision, ledger=False):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    present = set(git("ls-tree", "-r", "--name-only", "-z", revision).decode().split("\0"))
    paths = (ARTICLE, SET, OLD_ARTICLE, OLD_SET)
    result = {"base": BASE, "source": SOURCE, "revision": revision, "records": {}, "errors": [],
              "verifiedLedger": False}
    errors = result["errors"]
    errors.extend(f"{path}: missing learner file" for path in paths if path not in present)
    if errors:
        return result
    source = {path: git("show", f"{SOURCE}:{path}") for path in paths}
    russian = {path: git("show", f"{revision}:{path}") for path in paths}
    baseline = {path: git("show", f"{BASE}:{path}") for path in (OLD_ARTICLE, OLD_SET)}
    changes = json.loads(git("show", f"{revision}:{CHANGES}")) if CHANGES in present else {}
    errors.extend(f"{path}: unknown span change set" for path in changes.keys() - {SET})
    available = COMMON["groups_at"](revision, present)
    set_result, set_errors = check_set(json.loads(source[SET]), json.loads(russian[SET]),
                                       changes.get(SET, []), available)
    errors.extend(f"{SET}: {error}" for error in set_errors)
    for _, drops in DROPPED_NEXT.items():
        for _, path in drops:
            if path in present:
                errors.append(f"{path}: dropped next set is now present")
    checks = {
        ARTICLE: article_errors(source[ARTICLE].decode(), russian[ARTICLE].decode(), OMITTED_ARTICLES, present),
        OLD_ARTICLE: restored_article_errors(
            baseline[OLD_ARTICLE].decode(), russian[OLD_ARTICLE].decode(),
            "Связующие выражения результата и темы", "result-and-topic-connectives.md", 2),
        OLD_SET: restored_set_errors(json.loads(source[OLD_SET]), json.loads(baseline[OLD_SET]),
                                     json.loads(russian[OLD_SET]), RESTORED_NEXT),
    }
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
    errors.extend(f"{path}: outside W35 scope" for path in outside_scope(filter(None, changed)))
    if ledger:
        old = json.loads(git("show", f"{BASE}:{TRACKING}"))
        new = json.loads(git("show", f"{revision}:{TRACKING}"))
        old_omissions = next(row for row in old["records"] if row["path"] == OLD_ARTICLE)["omittedOptionalLinks"]
        omissions = {ARTICLE: sorted(OMITTED_ARTICLES), SET: [], OLD_SET: [],
                     OLD_ARTICLE: [item for item in old_omissions if item != "result-and-topic-connectives.md"]}
        inputs = {path: (source[path], russian[path], omissions[path]) for path in paths}
        errors.extend(ledger_errors(old, new, inputs))
        result["verifiedLedger"] = not errors
    return result


# Reuse the exact field mask, span controls and next projection without editing W33's receipt.
COMMON = runpy.run_path(str(Path(__file__).with_name("w33-closure-check.py")))
check_set = COMMON["check_set"]
check_set.__globals__.update(DROPPED_NEXT=DROPPED_NEXT, cue_problems=cue_problems)
git = COMMON["git"]
main = COMMON["main"]
main.__globals__.update(snapshot=snapshot, __doc__=__doc__)


if __name__ == "__main__":
    raise SystemExit(main())
