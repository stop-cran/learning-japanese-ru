"""Verify W31 against immutable English and Russian Git objects (not semantic approval)."""

import argparse
from collections import defaultdict
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from validate_grammar_vocabulary import vocabulary_problems

BASE = "beb3fceb5506cfcd2844ef089147e96b38657282"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
ARTICLE = "articles/sentence-composition-and-text-grammar.md"
CLOSING = "connected-text-grammar"
SETS = ["grammar/" + slug + ".json" for slug in ("sentence-composition", CLOSING, "sentence-composition-intermediate")]
CHANGES = "docs/translation-batches/w31-span-changes.json"
TRACKING = "docs/translation-tracking.json"
ACCEPTED = "docs/translation-batches/w31-grammar-reviewed-source.json"
LEARNER = {
    "title", "constructions/*/label", "relationships/*/label", "introductionGroups/*/label",
    "introductionGroups/*/facets/*/label", "introductionGroups/*/next/*/reason", "exercises/*/translation",
    "exercises/*/evidence", "exercises/*/explanation", "exercises/*/options/*/rationale",
    "exercises/*/vocabulary/spans/*/gloss",
}
LINK = re.compile(r"(?<!!)\[[^]\n]*\]\(([^()\s]+)\)")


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
        identity = change["exerciseId"]
        if identity not in by_id or not change.get("reason", "").strip():
            errors.append(f"{identity}: unknown exercise or missing reason for span change")
            continue
        spans = by_id[identity]["vocabulary"]["spans"]
        span = change["span"]
        if change["op"] == "remove" and span in spans:
            spans.remove(span)
        elif change["op"] == "add" and not any(s["start"] == span["start"] for s in spans):
            spans.append(span)
            spans.sort(key=lambda s: s["start"])
        else:
            errors.append(f"{identity}: invalid span change at {span['start']}")


def check_set(source, russian, changes):
    errors = []
    adjusted = deepcopy(source)
    apply_changes(adjusted, changes, errors)
    strings = []
    before = canonical(projection(adjusted, (), []))
    after = canonical(projection(russian, (), strings))
    if before != after:
        errors.append("non-learner projection differs from the adjusted source")
    for path, text in strings:
        if not re.search("[А-Яа-яЁё]", text):
            errors.append(f"{path}: no Russian text in {text!r}")

    en_groups = defaultdict(set)
    ru_groups = defaultdict(set)
    keys = defaultdict(set)
    relationships = defaultdict(set)
    source_by_id = {e["id"]: e for e in source["exercises"]}
    closing = source["id"] == CLOSING
    for e in russian["exercises"]:
        identity, cue = e["id"], e["translation"]
        errors.extend(f"{identity}: {p}" for p in vocabulary_problems(e, ROOT))
        if any("word" in s for s in e["vocabulary"]["spans"]):
            errors.append(f"{identity}: word link is outside the W31 ruling")
        if identity not in source_by_id:
            continue  # The projection already reports the changed identity.
        en_groups[source_by_id[identity]["translation"]].add(identity)
        ru_groups[cue].add(identity)
        keys[cue].add(e["answer"])
        relationships[e["relationship"]].add(cue)
        for option in e["options"]:
            if (option["label"] in cue) != closing:
                errors.append(f"{identity}: wrong option disclosure in cue for {option['id']}")
    if set(map(frozenset, en_groups.values())) != set(map(frozenset, ru_groups.values())):
        errors.append("cue text no longer serves the same exercises as the source")
    if any(len(group) < 2 for group in keys.values()):
        errors.append("cue group does not have two distinct keys")
    if not closing and any(len(group) != 1 for group in relationships.values()):
        errors.append("ordering relationship does not have exactly one cue")
    return {"sourceProjectionSha256": sha256(before).hexdigest(), "russianProjectionSha256": sha256(after).hexdigest(),
            "translatedFields": len(strings), "cueGroups": len(ru_groups), "exercises": len(russian["exercises"]),
            "spans": sum(len(e["vocabulary"]["spans"]) for e in russian["exercises"])}, errors


def check_links(source, russian, present):
    def headings(text):
        return re.findall(r"^(#{1,6}) (.+)$", text, re.MULTILINE)

    def anchor(title):
        return "#" + re.sub(r"[^\w -]", "", title.strip().lower()).replace(" ", "-")

    errors, keep, omitted, plain = [], [], [], []
    en, ru = headings(source), headings(russian)
    if [h for h, _ in en] != [h for h, _ in ru]:
        errors.append("heading structure differs")
    translated_headings = {anchor(a): b.strip() for (_, a), (_, b) in zip(en, ru)}
    en_sections, ru_sections = (re.split(r"^#{1,6} .+$", text, flags=re.MULTILINE) for text in (source, russian))
    for href in LINK.findall(source):
        if href.startswith("#"):
            title = translated_headings.get(href)
            plain.append({"source": href, "russian": anchor(title) if title else None})
            if not title:
                errors.append(f"self reference has no corresponding heading: {href}")
            elif any(href in LINK.findall(a) and title not in b for a, b in zip(en_sections, ru_sections)):
                errors.append(f"plain section reference missing from its source section: {title}")
        elif href.startswith("https://") or str(PurePosixPath(ARTICLE).parent / href) in present:
            keep.append(href)
        else:
            omitted.append(href)
    if LINK.findall(russian) != keep:
        errors.append("article links differ from materialized and external source destinations")
    return {"keptLinks": keep, "plainSelfReferences": plain, "omittedOptionalLinks": sorted(set(omitted)),
            "omittedLinkOccurrences": len(omitted)}, errors


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotePath=false", *args], cwd=ROOT)


def outside_scope(changed):
    support = {"manifest.json", TRACKING, "docs/translation-progress.json", "docs/grammar-vocabulary-review.json",
               "tools/test_w31_closure.py", *SETS, ARTICLE}
    return sorted(p for p in changed if p not in support
                  and not re.fullmatch(r"docs/translation-batches/w31-[a-z0-9-]+\.(?:py|md|json)", p))


def ledger_errors(old, new, inputs):
    errors = []
    def unchanged(ledger):
        return {**ledger, "records": [r for r in ledger["records"] if r["path"] not in inputs]}
    if unchanged(new) != old:
        errors.append("unrelated tracking data changed")
    for path, (src, ru, omitted) in inputs.items():
        rows = [r for r in new["records"] if r["path"] == path]
        if len(rows) != 1:
            errors.append(f"{path}: expected one new tracking record")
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


def snapshot(revision, ledger=False):
    rev = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    present = set(git("ls-tree", "-r", "--name-only", "-z", rev).decode().split("\0"))
    errors, records, bindings = [], {}, {}
    changes = json.loads(git("show", f"{rev}:{CHANGES}")) if CHANGES in present else {}
    for path in [ARTICLE, *SETS]:
        if path not in present:
            errors.append(f"{path}: missing learner file")
            continue
        src, ru = (git("show", f"{r}:{path}") for r in (SOURCE, rev))
        if path == ARTICLE:
            result, problems = check_links(src.decode(), ru.decode(), present)
        else:
            result, problems = check_set(json.loads(src), json.loads(ru), changes.get(path, []))
        records[path] = {**result, "sourceRawSha256": sha256(src).hexdigest(), "ruRawSha256": sha256(ru).hexdigest()}
        bindings[path] = (src, ru, result.get("omittedOptionalLinks", []))
        errors.extend(f"{path}: {p}" for p in problems)
    if bindings:
        changed = git("diff", "--no-renames", "--name-only", "-z", BASE, rev).decode().split("\0")
        errors.extend(f"{p}: outside W31 scope" for p in outside_scope(filter(None, changed)))
        errors.extend(f"{p}: unknown span change set" for p in changes.keys() - set(SETS))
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
    print(json.dumps({"revision": result["revision"], "errors": result["errors"]}, ensure_ascii=False))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
