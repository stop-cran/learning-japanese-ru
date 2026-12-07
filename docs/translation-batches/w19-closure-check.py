"""Mechanical W19 proof; immutable Git inputs, no semantic, review or release verdict."""

import argparse
from collections import Counter
import difflib
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = "0816548a1fdd8c7cda256a8afe8b308f16cd02ce"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR_SOURCE = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
EVIDENCE = "docs/translation-batches/w19-grammar-scope.json"
EDITS = "docs/translation-batches/w19-listing-reconciliation-edits.json"
EDITS_SHA256 = "095219591205c59f6529ba28c9a411149367fa03660d44509ac0c36e8882d33f"
LISTING = "articles/japanese-listing-and-examples.md"
ARTICLES = ("articles/japanese-adjective-foundations.md", "articles/japanese-verb-foundations.md")
SETS = {"grammar/n5-adjective-foundations.json": 22, "grammar/n5-verb-foundations.json": 41}
NEW = set(ARTICLES) | set(SETS)
PATHS = NEW | {LISTING}
# The source listing gained exactly these target lines after the accepted 006 translation.
LISTING_SOURCE_ADDITIONS = {165, 435, 436}
# Optional `next` edges whose destination set has no Russian translation yet: group -> dropped destination.
DROPPED_NEXT = {
    "grammar/n5-adjective-foundations.json": {"n5-adjective-foundations-forms": "n5-requests-rules-acceptability"},
    "grammar/n5-verb-foundations.json": {"n5-verb-foundations-te": "n5-actions-time-aspect"},
}
# Reviewed adaptations that spell out a reading instead of a kana fragment: path -> field -> dropped runs.
JAPANESE_ADAPTATIONS = {
    "grammar/n5-verb-foundations.json": {
        "exercises/33/explanation": {"き"},
        "exercises/33/options/0/rationale": {"き"},
    },
}
SUPPORT = {"manifest.json", "docs/translation-tracking.json", "docs/translation-progress.json",
           "docs/grammar-vocabulary-review.json", "tools/test_w19_closure.py"}
SUPPORT_PREFIX = "docs/translation-batches/w19-"
LEARNER = frozenset({"title", "translation", "evidence", "explanation", "rationale", "label", "reason", "gloss"})
LINK = re.compile(r"(?<!!)\[([^\[\]\r\n]+)\]\(([^()\r\n\s]+)\)")
JAPANESE = re.compile(r"[\u3040-\u30ff\u3400-\u9fff々〜～]+")
LATIN = re.compile(r"[A-Za-z]")
CYRILLIC = re.compile(r"[А-Яа-яЁё]")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def digest(data):
    return sha256(data).hexdigest()


def lf(data):
    return data.replace(b"\r\n", b"\n")


def tree(revision, wanted=None):
    """Return ({path: oid} for the whole tree, {path: bytes} for wanted paths or prefixes)."""
    oids = {}
    for item in git("-c", "core.quotePath=false", "ls-tree", "-r", "-z", revision).split(b"\0"):
        if item:
            info, path = item.split(b"\t", 1)
            _mode, kind, oid = info.split()
            if kind == b"blob":
                oids[path.decode("utf-8")] = oid.decode()
    keep = [p for p in oids if wanted is None or any(p == w or p.startswith(w) for w in wanted)]
    blobs = {}
    if keep:
        raw = subprocess.check_output(["git", "cat-file", "--batch"], cwd=ROOT,
                                      input=b"".join(oids[p].encode() + b"\n" for p in keep))
        at = 0
        for p in keep:
            end = raw.index(b"\n", at)
            size = int(raw[at:end].split()[2])
            blobs[p] = raw[end + 1:end + 1 + size]
            at = end + 2 + size
    return oids, blobs


def links(path, text):
    """Relative Markdown links as (label, resolved file, fragment); external URLs are skipped."""
    out = []
    for m in LINK.finditer(text):
        if "://" in m[2] or m[2].startswith("mailto:"):
            continue
        file, _, fragment = m[2].partition("#")
        out.append((m[1], posixpath.normpath(posixpath.join(posixpath.dirname(path), file)), fragment))
    return out


def japanese(text):
    return Counter(JAPANESE.findall(LINK.sub(lambda m: m[1], text)))


def replay(base, edits):
    lines = base.decode("utf-8").split("\n")
    for e in sorted(edits, key=lambda e: int(e["line"]), reverse=True):
        i = int(e["line"]) - 1
        if e["operation"] == "insert-after":
            if e["before"] != "" or not e["after"].endswith("\n"):
                raise ValueError(f"malformed insert-after at {e['line']}")
            lines[i + 1:i + 1] = e["after"][:-1].split("\n")
        elif e["operation"] == "replace-line":
            if lines[i] != e["before"]:
                raise ValueError(f"replace-line anchor differs at {e['line']}")
            lines[i:i + 1] = e["after"].split("\n")
        else:
            raise ValueError(f"unknown operation {e['operation']}")
    return "\n".join(lines).encode("utf-8")


def source_additions(prior, source):
    a, b = lf(prior).decode("utf-8").split("\n"), lf(source).decode("utf-8").split("\n")
    added = set()
    for tag, _i1, _i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != "equal":
            added |= set(range(j1 + 1, j2 + 1))
        if tag in ("replace", "delete"):
            added.add(-1)
    return added


def covered(edits):
    lines = set()
    for e in edits:
        first, _, last = e["sourceLine"].partition("-")
        lines |= set(range(int(first), int(last or first) + 1))
    return lines


def audit(base, source, prior, current, paths, changed, edits, records=None, base_records=None):
    """base/source/prior/current: {path: bytes}; paths: every file in the current tree; changed: paths
    differing between BASE and the audited revision; records: ledger by path, or None to skip it."""
    errors, rows = [], {}

    def expect(ok, path, message):
        if not ok:
            errors.append(f"{path}: {message}")
        return ok

    for p in sorted(changed):
        expect(p in PATHS or p in SUPPORT or p.startswith(SUPPORT_PREFIX), p, "change outside the W19 scope")
    for p in sorted(PATHS):
        if not expect(p in current, p, "missing W19 file") or not expect(p in source, p, "missing target file"):
            continue
        expect(b"\r" not in current[p], p, "Russian file is not LF-only")
        expect((p in NEW) == (p not in base), p, "new/existing status differs from the W19 scope")
    if errors:
        return {"base": BASE, "source": SOURCE, "records": rows, "errors": errors}

    groups = set()
    for p, data in current.items():
        if p.startswith("grammar/") and p.endswith(".json"):
            groups |= {g["id"] for g in json.loads(data).get("introductionGroups", [])}

    for p, count in sorted(SETS.items()):
        en, ru = json.loads(source[p]), json.loads(current[p])
        exceptions = JAPANESE_ADAPTATIONS.get(p, {})
        seen = set()
        translated = 0

        def walk(a, b, at):
            nonlocal translated
            where = "/".join(map(str, at))
            if isinstance(a, dict):
                if not expect(isinstance(b, dict) and list(b) == list(a), p, f"{where}: keys differ"):
                    return
                for k in a:
                    walk(a[k], b[k], at + (k,))
            elif isinstance(a, list):
                if expect(isinstance(b, list) and len(b) == len(a), p, f"{where}: list differs"):
                    for i, (x, y) in enumerate(zip(a, b)):
                        walk(x, y, at + (i,))
            elif isinstance(a, str) and at and at[-1] in LEARNER and LATIN.search(a):
                translated += 1
                if expect(isinstance(b, str) and CYRILLIC.search(b) and not LATIN.search(b), p,
                          f"{where}: learner text is not Russian"):
                    dropped = japanese(a) - japanese(b)
                    allowed = Counter(exceptions.get(where, ()))
                    if dropped and dropped == allowed:
                        seen.add(where)
                    missing = dropped - allowed
                    expect(not missing, p, f"{where}: Japanese dropped {sorted(missing.elements())}")
            else:
                expect(b == a and type(b) is type(a), p, f"{where}: non-learner value differs")

        drops = DROPPED_NEXT.get(p, {})
        projected = json.loads(source[p])
        for g in projected["introductionGroups"]:
            if g["id"] in drops:
                expect([n["groupId"] for n in g["next"]] == [drops[g["id"]]], p,
                       f"{g['id']}: target next differs from the registered drop")
                expect(drops[g["id"]] not in groups, p, f"{g['id']}: dropped next {drops[g['id']]} is available")
                g["next"] = []
        expect({g["id"] for g in projected["introductionGroups"]} >= drops.keys(), p, "registered group missing")
        walk(projected, ru, ())
        for g in ru["introductionGroups"]:
            for n in g["next"]:
                expect(n["groupId"] in groups, p, f"{g['id']}: next {n['groupId']} is not available")
        expect(len(ru["exercises"]) == count, p, f"exercise count is not {count}")
        expect(seen == set(exceptions), p, "registered Japanese adaptation unused or changed")
        rows[p] = {"decision": "author", "sourceRaw": digest(source[p]), "ruRaw": digest(current[p]),
                   "exercises": len(ru["exercises"]), "translatedStrings": translated,
                   "droppedNext": dict(sorted(drops.items())),
                   "keptNext": sorted(f"{g['id']}->{n['groupId']}" for g in ru["introductionGroups"]
                                      for n in g["next"])}

    expect(all(e["path"] == LISTING for e in edits), LISTING, "edit register names another path")
    try:
        replayed = replay(base[LISTING], edits)
    except (ValueError, IndexError) as exc:
        replayed = None
        errors.append(f"{LISTING}: {exc}")
    expect(replayed == current[LISTING], LISTING, "registered edits do not reproduce the Russian file")
    added = source_additions(prior[LISTING], source[LISTING])
    expect(added == LISTING_SOURCE_ADDITIONS, LISTING, f"target additions differ: {sorted(added)}")
    expect(LISTING_SOURCE_ADDITIONS <= covered(edits), LISTING, "a target addition has no registered edit")

    for p in sorted(set(ARTICLES) | {LISTING}):
        en, ru = lf(source[p]).decode("utf-8"), current[p].decode("utf-8")
        ru_links, en_links = links(p, ru), links(p, en)
        for label, dest, fragment in ru_links:
            expect(dest in paths, p, f"broken link {dest}")
            expect(not fragment, p, f"anchor on link to {dest}")
            expect(CYRILLIC.search(label), p, f"link label is not Russian: {label}")
        kept, wanted = {d for _l, d, _f in ru_links}, {d for _l, d, _f in en_links}
        expect(kept <= wanted, p, f"links not in the target: {sorted(kept - wanted)}")
        omitted = sorted(wanted - kept)
        for dest in omitted:
            expect(dest not in paths, p, f"available target link omitted: {dest}")
        dropped = japanese(en) - japanese(ru)
        expect(not dropped, p, f"Japanese dropped {sorted(dropped.elements())}")
        if p in NEW:
            for mark in ("#", "|", ">"):
                counts = [sum(line.startswith(mark) for line in t.split("\n")) for t in (en, ru)]
                expect(counts[0] == counts[1], p, f"line count starting with {mark!r} differs")
        rows[p] = {"decision": "author" if p in NEW else "whole", "sourceRaw": digest(source[p]),
                   "ruRaw": digest(current[p]), "links": sorted(posixpath.relpath(d, "articles") for d in kept),
                   "omittedOptionalLinks": [posixpath.relpath(d, "articles") for d in omitted]}
    rows[LISTING]["edits"] = len(edits)

    if records is not None:
        base_records = base_records or {}
        for p in sorted(PATHS):
            r = records.get(p)
            if not expect(r is not None, p, "ledger record missing"):
                continue
            src, ru = source[p], current[p]
            expect(r.get("sourceCommit") == SOURCE, p, "ledger source commit differs")
            expect(r.get("sourceRawSha256") == digest(src), p, "ledger raw source hash differs")
            expect(r.get("sourceSha256") == digest(lf(src)), p, "ledger LF source hash differs")
            for key in ("ruRawSha256", "ruGitRawSha256"):
                expect(r.get(key) == digest(ru), p, f"ledger {key} differs")
            expect(r.get("ruSha256") == digest(lf(ru)), p, "ledger LF Russian hash differs")
            expect(r.get("reviewStatus") == "accepted" and r.get("coverage") == "complete", p,
                   "ledger record is not accepted and complete")
            expect(EVIDENCE in r.get("reviewEvidence", []), p, "W19 evidence missing")
            expect(any(a.startswith("W19") for a in r.get("adaptations", [])), p, "W19 adaptation missing")
            expect(r.get("omittedOptionalLinks", []) == rows[p].get("omittedOptionalLinks", []), p,
                   "omittedOptionalLinks differ from the audited omissions")
            old = base_records.get(p)
            expect((old is None) == (p in NEW), p, "base ledger status differs from the W19 scope")
            if old:
                for key in ("adaptations", "reviewEvidence"):
                    expect(r.get(key, [])[:len(old.get(key, []))] == old.get(key, []), p,
                           f"base {key} not preserved as a prefix")
        for p in sorted(base_records.keys() | records.keys()):
            if p not in PATHS and records.get(p) != base_records.get(p):
                errors.append(f"{p}: ledger record outside W19 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    register = git("show", f"{revision}:{EDITS}")
    if digest(register) != EDITS_SHA256:
        return {"revision": revision, "base": BASE, "source": SOURCE, "records": {},
                "errors": ["listing edit register differs from the reviewed bytes"]}
    wanted = sorted(PATHS) + ["grammar/"]
    base_oids, base = tree(BASE, wanted)
    _source_oids, source = tree(SOURCE, sorted(PATHS))
    _prior_oids, prior = tree(PRIOR_SOURCE, [LISTING])
    oids, current = tree(revision, wanted)
    changed = {p for p in base_oids.keys() | oids.keys() if base_oids.get(p) != oids.get(p)}
    records = base_records = None
    if ledger:
        def load(rev):
            data = json.loads(git("show", f"{rev}:docs/translation-tracking.json"))
            return {r["path"]: r for r in data["records"]}
        records, base_records = load(revision), load(BASE)
    return {"revision": revision, **audit(base, source, prior, current, set(oids), changed,
                                          json.loads(register)["edits"], records, base_records)}


def main(argv=None, loader=snapshot):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--revision", default="HEAD")
    p.add_argument("--ledger", action="store_true",
                   help="also verify the five W19 ledger records and that no other record changed")
    p.add_argument("--output", type=Path)
    args = p.parse_args(argv)
    report = loader(args.revision, args.ledger)
    report["verifiedLedger"] = args.ledger and not report["errors"]
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n",
                               encoding="utf8", newline="\n")
    print(json.dumps({"revision": report.get("revision", args.revision), "verifiedLedger": report["verifiedLedger"],
                      "decisions": Counter(r["decision"] for r in report["records"].values()),
                      "errors": report["errors"]}, ensure_ascii=False))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
