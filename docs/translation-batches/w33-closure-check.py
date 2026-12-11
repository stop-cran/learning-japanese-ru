"""Verify W33 against immutable English and Russian Git objects (not semantic approval)."""

import argparse
from collections import defaultdict
from copy import deepcopy
from difflib import SequenceMatcher
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from validate_grammar_vocabulary import vocabulary_problems

BASE = "a731f245dafc04a9df53a421a800fb76c7a71211"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
SET = "grammar/connected-text-grammar-intermediate.json"
ARTICLE = "articles/sentence-composition-and-text-grammar.md"
# W31's accepted article bytes (PR 204, adjudication 001), unchanged at BASE.
ARTICLE_BASE_SHA256 = "684a25e7969a63ccab3785f16b1398c97368192a9596df3d7aa29ce98fe3e0eb"
# W31 fourthSetRestoration items, as RU line ranges of the accepted article. Items 4 and 5 share line 350.
RESTORATIONS = {"1": (6, 8), "2": (182, 183), "3": (284, 284), "4-5": (347, 351)}
CHANGES = "docs/translation-batches/w33-span-changes.json"
TRACKING = "docs/translation-tracking.json"
ACCEPTED = "docs/translation-batches/w33-grammar-reviewed-source.json"
LEARNER = {
    "title", "constructions/*/label", "relationships/*/label", "introductionGroups/*/label",
    "introductionGroups/*/facets/*/label", "introductionGroups/*/next/*/reason", "exercises/*/translation",
    "exercises/*/evidence", "exercises/*/explanation", "exercises/*/options/*/rationale",
    "exercises/*/additionalCorrectOptions/*/rationale", "exercises/*/vocabulary/spans/*/gloss",
}
PREFIX = "connected-text-grammar-intermediate-"
# Exercises whose source cue text serves no other exercise; each is judged individually (w33-grammar-scope.json).
SINGLETON_CUES = frozenset(PREFIX + s for s in (
    "bakery-afternoon-b", "meeting-plan", "dog-walk", "window-wind", "classroom-windows",
    "kitchen-light", "late-inn", "guest-room", "cold-drinks"))
# Optional next entries whose destination set is absent at BASE: owner group -> [(target group, target set)].
DROPPED_NEXT = {
    PREFIX + "what-follows": [("result-topic-connectives-result", "grammar/result-topic-connectives.json")],
    PREFIX + "expectation-or-topic": [("result-topic-connectives-tokoro-pair", "grammar/result-topic-connectives.json")],
    PREFIX + "restate-add-or": [("result-topic-connectives-restate", "grammar/result-topic-connectives.json")],
    PREFIX + "contrary-or-confirmed": [
        ("correction-contrast-connectives-rather-or-contrary", "grammar/correction-contrast-connectives.json")],
    PREFIX + "both-sides-or-instead": [
        ("correction-contrast-connectives-both-sides-or-instead", "grammar/correction-contrast-connectives.json")],
    PREFIX + "voice-in-text": [("passive-participants-roles", "grammar/passive-participants.json"),
                               ("causative-perspective-causative-roles", "grammar/causative-perspective.json")],
    PREFIX + "benefit-direction": [("benefactive-requests-roles", "grammar/benefactive-requests.json")],
    PREFIX + "state-in-narration": [("transitivity-results-context", "grammar/transitivity-results.json")],
}
LINK = re.compile(r"(?<!!)\[[^]\n]*\]\(([^()\s]+)\)")
HEADING = re.compile(r"^#{1,6} .+$", re.MULTILINE)


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def projection(value, path, strings):
    if isinstance(value, dict):
        return {k: projection(v, (*path, k), strings) for k, v in value.items()}
    if isinstance(value, list):
        return [projection(v, (*path, "*"), strings) for v in value]
    key = "/".join(path)
    if key in LEARNER and isinstance(value, str):
        strings.append((key, value))
        return None
    return value


def apply_changes(data, changes, errors):
    by_id = {e["id"]: e for e in data["exercises"]}
    for change in changes:
        identity = change.get("exerciseId")
        if identity not in by_id or not change.get("reason", "").strip() or not change.get("finding", "").strip():
            errors.append(f"{identity}: unknown exercise or missing reason/finding for span change")
            continue
        spans = by_id[identity]["vocabulary"]["spans"]
        span = change["span"]
        if change["op"] == "remove" and span in spans:
            spans.remove(span)
        elif (change["op"] == "add" and "word" not in span
              and not any(s["start"] < span["end"] and span["start"] < s["end"] for s in spans)):
            spans.append(span)
            spans.sort(key=lambda s: s["start"])
        else:
            errors.append(f"{identity}: invalid span change at {span.get('start')}")


def drop_next(data, errors):
    """Remove the registered optional next entries from a copy of the source."""
    groups = {g["id"]: g for g in data["introductionGroups"]}
    for owner, drops in DROPPED_NEXT.items():
        if owner not in groups:
            errors.append(f"{owner}: registered next owner missing")
            continue
        entries = groups[owner]["next"]
        targets = [n["groupId"] for n in entries]
        if [t for t in targets if t not in groups] != [t for t, _ in drops]:
            errors.append(f"{owner}: registered next drops differ from the source's external entries")
        dropped = {t for t, _ in drops}
        groups[owner]["next"] = [n for n in entries if n["groupId"] not in dropped]
    unregistered = [(g["id"], n["groupId"]) for g in data["introductionGroups"] if g["id"] not in DROPPED_NEXT
                    for n in g["next"] if n["groupId"] not in groups]
    errors.extend(f"{a}: unregistered external next {b}" for a, b in unregistered)


def option_labels(exercise):
    return [o["label"] for o in exercise["options"]] + [o["label"] for o in exercise.get("additionalCorrectOptions", [])]


def candidates(exercise, cue):
    """The printed candidate list of a source cue, in its own order."""
    labels = sorted(option_labels(exercise), key=cue.find)
    return " / ".join(labels) if all(label in cue for label in labels) else None


def cue_problems(source, russian):
    errors = []
    source_by_id = {e["id"]: e for e in source["exercises"]}
    en_groups, ru_groups, keys, templates = defaultdict(set), defaultdict(set), defaultdict(set), set()
    for e in russian["exercises"]:
        identity, cue = e["id"], e["translation"]
        for label in option_labels(e):
            if label not in cue:
                errors.append(f"{identity}: cue omits candidate {label}")
        src = source_by_id.get(identity)
        if src is None:
            continue  # The projection already reports the changed identity.
        listed = candidates(src, src["translation"])
        if listed is None or src["translation"].count(listed) != 1:
            errors.append(f"{identity}: source cue does not print one complete candidate list")
        elif cue.count(listed) != 1:
            errors.append(f"{identity}: cue does not print the source candidate list once, in source order")
        else:
            templates.add(cue.replace(listed, "{candidates}"))
        en_groups[src["translation"]].add(identity)
        ru_groups[cue].add(identity)
        keys[cue].add(e["answer"])
    if len(templates) > 1:
        errors.append(f"cue wording varies beyond the candidate list: {len(templates)} templates")
    if set(map(frozenset, en_groups.values())) != set(map(frozenset, ru_groups.values())):
        errors.append("cue text no longer serves the same exercises as the source")
    singles = {identity for group in ru_groups.values() if len(group) == 1 for identity in group}
    if singles != SINGLETON_CUES:
        errors.append(f"single-use cues differ from the registered set: {sorted(singles ^ SINGLETON_CUES)}")
    if any(len(keys[cue]) < 2 for cue, group in ru_groups.items() if len(group) > 1):
        errors.append("repeated cue group does not have two distinct keys")
    return errors, len(templates)


def check_set(source, russian, changes, available):
    """Compare the set with its pinned source; available is the set of group IDs present in the revision."""
    errors = []
    adjusted = deepcopy(source)
    apply_changes(adjusted, changes, errors)
    drop_next(adjusted, errors)
    strings = []
    before = canonical(projection(adjusted, (), []))
    after = canonical(projection(russian, (), strings))
    if before != after:
        errors.append("non-learner projection differs from the adjusted source")
    for path, text in strings:
        if not re.search("[А-Яа-яЁё]", text):
            errors.append(f"{path}: no Russian text in {text!r}")
    for e in russian["exercises"]:
        errors.extend(f"{e['id']}: {p}" for p in vocabulary_problems(e, ROOT))
        if any("word" in s for s in e["vocabulary"]["spans"]):
            errors.append(f"{e['id']}: word link is outside the W33 ruling")
    problems, templates = cue_problems(source, russian)
    errors.extend(problems)
    kept = [(g["id"], n["groupId"]) for g in russian["introductionGroups"] for n in g["next"]]
    errors.extend(f"{a}: next {b} is not available" for a, b in kept if b not in available)
    dropped = [(owner, target, path) for owner, drops in DROPPED_NEXT.items() for target, path in drops]
    errors.extend(f"{a}: dropped next {b} is available; restore it" for a, b, _ in dropped if b in available)
    return {"sourceProjectionSha256": sha256(before).hexdigest(), "russianProjectionSha256": sha256(after).hexdigest(),
            "translatedFields": len(strings), "cueGroups": len(set(e["translation"] for e in russian["exercises"])),
            "cueTemplates": templates, "exercises": len(russian["exercises"]),
            "spans": sum(len(e["vocabulary"]["spans"]) for e in russian["exercises"]),
            "keptNext": [f"{a}->{b}" for a, b in kept],
            "droppedNext": [f"{a}->{b} ({p})" for a, b, p in dropped],
            "droppedNextSets": sorted({p for _, _, p in dropped})}, errors


def check_article(base, final):
    """Reverse-project the article: outside the registered restorations it must equal the accepted W31 bytes."""
    errors = []
    old, new = base.split("\n"), final.split("\n")
    touched = set()
    for tag, i1, i2, _, _ in SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        # A replaced or deleted base range must lie inside one restoration; an insertion may also abut it.
        owner = [k for k, (a, b) in RESTORATIONS.items()
                 if (a <= i1 + 1 and i2 <= b if i2 > i1 else a - 1 <= i1 <= b)]
        if not owner:
            errors.append(f"article base lines {i1 + 1}-{max(i1 + 1, i2)} changed outside the registered restorations")
        touched.update(owner)
    errors.extend(f"restoration {k} was not applied" for k in RESTORATIONS if k not in touched)
    if LINK.findall(base) != LINK.findall(final):
        errors.append("article links differ from the accepted W31 article")
    if HEADING.findall(base) != HEADING.findall(final):
        errors.append("article headings differ from the accepted W31 article")
    return {"restorations": sorted(touched), "linesBefore": len(old) - 1, "linesAfter": len(new) - 1}, errors


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotePath=false", *args], cwd=ROOT)


def outside_scope(changed):
    support = {"manifest.json", TRACKING, "docs/translation-progress.json", "docs/grammar-vocabulary-review.json",
               "tools/test_w33_closure.py", SET, ARTICLE}
    return sorted(p for p in changed if p not in support
                  and not re.fullmatch(r"docs/translation-batches/w33-[a-z0-9-]+\.(?:py|md|json)", p))


def ledger_errors(old, new, inputs):
    errors = []
    old_paths = [r["path"] for r in old["records"]]
    new_paths = [r["path"] for r in new["records"]]
    if SET in old_paths or new_paths != old_paths + [SET]:
        errors.append("tracking records must keep their order and append only the new set")
    else:
        index = old_paths.index(ARTICLE)
        kept = [r for i, r in enumerate(old["records"]) if i != index]
        if [r for i, r in enumerate(new["records"][:-1]) if i != index] != kept:
            errors.append("unrelated tracking records changed")
        prior = old["records"][index]
        current = new["records"][index]
        if (current.get("adaptations", [])[:len(prior["adaptations"])] != prior["adaptations"]
                or current.get("reviewEvidence", [])[:len(prior["reviewEvidence"])] != prior["reviewEvidence"]
                or len(current.get("adaptations", [])) <= len(prior["adaptations"])):
            errors.append(f"{ARTICLE}: earlier adaptations or review evidence were not preserved")
        for key in ("coverage", "omittedOptionalLinks", "sourceCommit", "sourceRawSha256", "sourceSha256"):
            if current.get(key) != prior.get(key):
                errors.append(f"{ARTICLE}: tracking {key} changed")
    if {k: v for k, v in new.items() if k != "records"} != {k: v for k, v in old.items() if k != "records"}:
        errors.append("tracking envelope changed")
    for path, (src, ru, omitted) in inputs.items():
        rows = [r for r in new["records"] if r["path"] == path]
        if len(rows) != 1:
            errors.append(f"{path}: expected one tracking record")
            continue
        rec = rows[0]

        def hexhash(b):
            return sha256(b).hexdigest()
        fields = {"coverage": "complete", "reviewStatus": "accepted", "sourceCommit": SOURCE,
                  "sourceRawSha256": hexhash(src), "sourceSha256": hexhash(src.replace(b"\r\n", b"\n")),
                  "ruGitRawSha256": hexhash(ru), "ruRawSha256": hexhash(ru),
                  "ruSha256": hexhash(ru.replace(b"\r\n", b"\n"))}
        for key, value in fields.items():
            if rec.get(key) != value:
                errors.append(f"{path}: incorrect tracking {key}")
        if rec.get("omittedOptionalLinks", []) != omitted or ACCEPTED not in rec.get("reviewEvidence", []):
            errors.append(f"{path}: tracking omissions or review evidence differ")
    return errors


def groups_at(revision, present):
    result = set()
    for path in present:
        if path.startswith("grammar/") and path.endswith(".json"):
            result.update(g["id"] for g in json.loads(git("show", f"{revision}:{path}")).get("introductionGroups", []))
    return result


def snapshot(revision, ledger=False):
    rev = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    present = set(git("ls-tree", "-r", "--name-only", "-z", rev).decode().split("\0"))
    errors, records, bindings = [], {}, {}
    changes = json.loads(git("show", f"{rev}:{CHANGES}")) if CHANGES in present else {}
    errors.extend(f"{p}: unknown span change set" for p in changes.keys() - {SET})
    base_article = git("show", f"{BASE}:{ARTICLE}")
    if sha256(base_article).hexdigest() != ARTICLE_BASE_SHA256:
        errors.append(f"{ARTICLE}: base article is not the accepted W31 bytes")
    src_article = git("show", f"{SOURCE}:{ARTICLE}")
    omitted = []
    if ARTICLE in present:
        ru = git("show", f"{rev}:{ARTICLE}")
        result, problems = check_article(base_article.decode(), ru.decode())
        errors.extend(f"{ARTICLE}: {p}" for p in problems)
        base_record = [r for r in json.loads(git("show", f"{BASE}:{TRACKING}"))["records"] if r["path"] == ARTICLE]
        omitted = base_record[0].get("omittedOptionalLinks", []) if base_record else []
        records[ARTICLE] = {**result, "baseRawSha256": ARTICLE_BASE_SHA256, "ruRawSha256": sha256(ru).hexdigest()}
        bindings[ARTICLE] = (src_article, ru, omitted)
    else:
        errors.append(f"{ARTICLE}: missing learner file")
    if SET in present:
        src, ru = (git("show", f"{r}:{SET}") for r in (SOURCE, rev))
        result, problems = check_set(json.loads(src), json.loads(ru), changes.get(SET, []), groups_at(rev, present))
        missing = [p for p in {p for drops in DROPPED_NEXT.values() for _, p in drops}
                   if p in present or p.encode() not in git("ls-tree", "--name-only", SOURCE, p)]
        problems.extend(f"dropped next set {p} is present or not a source set" for p in sorted(missing))
        records[SET] = {**result, "sourceRawSha256": sha256(src).hexdigest(), "ruRawSha256": sha256(ru).hexdigest()}
        bindings[SET] = (src, ru, [])
        errors.extend(f"{SET}: {p}" for p in problems)
    else:
        errors.append(f"{SET}: missing learner file")
    changed = git("diff", "--no-renames", "--name-only", "-z", BASE, rev).decode().split("\0")
    errors.extend(f"{p}: outside W33 scope" for p in outside_scope(filter(None, changed)))
    if ledger:
        old, new = (json.loads(git("show", f"{r}:{TRACKING}")) for r in (BASE, rev))
        errors.extend(ledger_errors(old, new, bindings))
    return {"base": BASE, "source": SOURCE, "revision": rev, "records": records, "errors": errors,
            "verifiedLedger": ledger and not errors}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--ledger", action="store_true", help="Also check accepted byte bindings and unrelated rows")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    result = snapshot(args.revision, args.ledger)
    if args.output:
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    # Lossless ASCII console JSON (PR 208): a non-Unicode stdout must not replace the summary with a traceback.
    print(json.dumps({"revision": result["revision"], "errors": result["errors"]}, ensure_ascii=True))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
