"""Verify W32 changes against the immutable Russian base and pinned English source."""

import argparse
from collections import Counter
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
W13 = runpy.run_path(str(HERE / "w13-closure-check.py"))
W10 = W13["W10"]
SOURCE = W10["SOURCE"]
BASE = "9513d7bb3c899e52a024ce29d9e59552a577d76f"
INTAKE_REVISION = "e00472ba398fa706b691e358640a073ce8e2b77e"
INTAKE = "docs/translation-batches/w32-intake.json"
DECISIONS = "docs/translation-batches/w32-existing-edits.json"
GUARD_AMENDMENT = "docs/translation-batches/w32-guard-amendment-002.json"
GUARD_FOLLOWUP = "docs/translation-batches/w32-guard-amendment-003.json"
EVIDENCE = "docs/translation-batches/w32-reviewed-source.json"
TRACKING = "docs/translation-tracking.json"
PROSE = {f"kanji/{k}.md": set(lines) for k, lines in {
    "准": [45], "凌": [45, 46], "創": [56, 57], "皇": [43], "荘": [46, 50, 51, 52]}.items()}


def reverse_projection(path, original, candidate, cohort, exceptions):
    """Undo registered spans at base line anchors; elsewhere only remove added link wrappers."""
    cursor = 0
    reversed_lines = []
    seen = set()
    for number, old in enumerate(original.splitlines(keepends=True), 1):
        key = str(number)
        if key in exceptions:
            row = exceptions[key]
            after = row["after"].encode()
            if old != row["before"].encode() or not candidate.startswith(after, cursor):
                return False
            seen.add(key)
            cursor += len(after)
            reversed_lines.append(old)
            continue
        end = candidate.find(b"\n", cursor)
        end = len(candidate) if end < 0 else end + 1
        line = candidate[cursor:end]
        cursor = end
        if line != old:
            line = W10["LINK"].sub(
                lambda m: m[1] if W10["target"](path, m[2].decode()) in cohort else m[0], line)
        reversed_lines.append(line)
    return seen == exceptions.keys() and cursor == len(candidate) and b"".join(reversed_lines) == original


def check_existing(path, original, source, candidate, cohort, exceptions, deferred, authorized_prose=()):
    if deferred:
        return [] if original == candidate and not exceptions else [f"{path}: deferred bytes changed"]
    errors = []
    def counts(data):
        return Counter(q for q in W10["links"](path, data) if q in cohort)
    if counts(candidate) != counts(source):
        errors.append(f"{path}: inbound target multiplicities differ")
    if not reverse_projection(path, original, candidate, cohort, exceptions):
        errors.append(f"{path}: reverse projection did not recover exact base bytes")

    old, en, now = map(W10["metadata"], (original, source, candidate))
    expected = dict(old)
    group = path.split("/")[0]
    def incoming(value):
        return f"{group}/{value}.md" in cohort
    if any(incoming(v) for v in en.get("distractors", [])):
        if len(old.get("distractors", [])) != len(en["distractors"]):
            errors.append(f"{path}: distractor positions differ in number")
        else:
            expected["distractors"] = [v if incoming(v) else old["distractors"][i]
                                       for i, v in enumerate(en["distractors"])]
    source_order = en.get("quiz_exclusions", [])
    before = old.get("quiz_exclusions", [])
    if any(incoming(v) and v not in before for v in source_order):
        expected["quiz_exclusions"] = [v for v in source_order if incoming(v) or v in before]
        expected["quiz_exclusions"] += [v for v in before if v not in source_order]
    if now != expected:
        errors.append(f"{path}: metadata differs outside target-ordered restorations")
    field_lines = {i for i, line in enumerate(W10["front"](original).splitlines(), 1)
                   if line.partition(":")[0] in expected and old.get(line.partition(":")[0]) !=
                   expected[line.partition(":")[0]]}
    for key in exceptions:
        # front() starts immediately after '---', so its initial blank line is line 1.
        if int(key) not in field_lines and int(key) not in authorized_prose:
            errors.append(f"{path}:{key}: unauthorized registered line")
    return errors


def check_new(path, source, candidate, present, guards, subs):
    en, ru = map(W10["metadata"], (source, candidate))
    family, name = path.split("/")
    errors = []
    def need(condition, reason):
        if not condition:
            errors.append(f"{path}: {reason}")
    expected = dict(en, title=ru["title"])
    kept = [v for v in en.get("quiz_exclusions", []) if f"{family}/{v}.md" in present]
    allowed = kept + guards
    if "quiz_exclusions" in en or guards:
        expected["quiz_exclusions"] = allowed
    need(len(allowed) == len(set(allowed)) and all(f"{family}/{v}.md" in present and v != name[:-3]
                                                   for v in allowed), "invalid quiz guard")
    if family == "kanji":
        foils = en["distractors"]
        missing = {v for v in foils if f"kanji/{v}.md" not in present}
        wanted = [subs.get(v, v) for v in foils if v not in guards]
        need(missing == set(subs) and len(wanted) >= 2 and len(wanted) == len(set(wanted))
             and all(v not in allowed and v != name[:-3] and f"kanji/{v}.md" in present for v in wanted),
             "invalid distractor substitutions")
        expected["distractors"] = wanted
        for reading in en.get("quizOnyomi", []) + en.get("quizKunyomi", []):
            attached = [q for q in W10["reading_links"](path, source, reading) if q in present]
            need(attached and Counter(attached) == Counter(W10["reading_links"](path, candidate, reading)),
                 f"linked examples for reading {reading} differ")
    else:
        need(all(f"kanji/{k}.md" in present for k in en["kanji"]), "word kanji dependency missing")
        need(W13["fragments"](candidate) == W13["fragments"](source), "Japanese sentence/reading differs")
    need(ru == expected, "metadata differs from pinned readings or quiz decisions")
    outbound = W10["links"](path, source)
    expected_links = Counter(q for q in outbound if q in present)
    if family == "kanji":
        for absent, substitute in subs.items():
            expected_links[f"kanji/{substitute}.md"] += outbound.count(f"kanji/{absent}.md")
    need(Counter(W10["links"](path, candidate)) == expected_links,
         "outgoing target multiplicities differ")
    omitted = {}
    absent_links = W10["relative"](path, {q for q in outbound if q not in present})
    if absent_links:
        omitted["omittedOptionalLinks"] = absent_links
    absent_exclusions = [v for v in en.get("quiz_exclusions", []) if v not in kept]
    if absent_exclusions:
        omitted["omittedQuizExclusions"] = absent_exclusions
    return errors, omitted


def check_ledger(baseline, records, rows, cohort):
    errors = []
    mutable = {"sourceCommit", "reviewEvidence", "adaptations", "ruSha256", "ruRawSha256", "ruGitRawSha256",
               "omittedOptionalLinks", "omittedQuizExclusions"}
    for p in sorted(baseline.keys() | records.keys() | rows.keys()):
        prev, rec, row = baseline.get(p), records.get(p), rows.get(p)
        if row is None or row["decision"] == "defer":
            if rec != prev or (row and not prev):
                errors.append(f"{p}: ledger outside accepted scope changed or missing")
            continue
        if rec is None:
            errors.append(f"{p}: reviewed ledger entry missing")
            continue
        wanted = {k: row[k] for k in ("sourceSha256", "sourceRawSha256", "ruSha256", "ruRawSha256", "ruGitRawSha256")}
        wanted.update(sourceCommit=SOURCE, coverage="complete", reviewStatus="accepted")
        if row["decision"] in {"author", "copy-strokes"}:
            if prev is not None:
                errors.append(f"{p}: new ledger entry already present")
            omitted = row.get("omissions", {})
        else:
            if prev is None or prev["sourceSha256"] != wanted["sourceSha256"]:
                errors.append(f"{p}: not a reviewed-current base entry")
                continue
            if {k:v for k,v in prev.items() if k not in mutable} != {k:v for k,v in rec.items() if k not in mutable}:
                errors.append(f"{p}: unrelated ledger fields changed")
            group = p.split("/")[0]
            omitted = {"omittedOptionalLinks": [v for v in prev.get("omittedOptionalLinks", [])
                                                if W10["target"](p, v) not in cohort],
                       "omittedQuizExclusions": [v for v in prev.get("omittedQuizExclusions", [])
                                                 if f"{group}/{v}.md" not in cohort],
                       "omittedQuizReadings": prev.get("omittedQuizReadings")}
        for k in ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings"):
            wanted[k] = omitted.get(k) or None
        for k, v in wanted.items():
            if rec.get(k) != v:
                errors.append(f"{p}: ledger {k} differs")
        for key in ("adaptations", "reviewEvidence"):
            old = (prev or {}).get(key, [])
            if rec.get(key, [])[:len(old)] != old:
                errors.append(f"{p}: lost prior {key}")
        if EVIDENCE not in rec.get("reviewEvidence", []) or not any(a.startswith("W32") for a in rec.get("adaptations", [])):
            errors.append(f"{p}: W32 evidence or scope note missing")
    return errors


def hashes(source, current):
    digest = W10["digest"]
    return dict(sourceRawSha256=digest(source), sourceSha256=digest(source.replace(b"\r\n", b"\n")),
                ruRawSha256=digest(current), ruGitRawSha256=digest(current),
                ruSha256=digest(current.replace(b"\r\n", b"\n")))


def amend_guards(decisions, amendment):
    guards = dict(decisions["guards"])
    for path, change in amendment["changes"].items():
        if guards.get(path, []) != change["before"]:
            raise ValueError(f"{path}: guard amendment does not match its predecessor")
        if change["after"]:
            guards[path] = change["after"]
        else:
            guards.pop(path, None)
    return dict(decisions, guards=guards)


def reviewed_decisions(original, first, followup):
    decisions = json.loads(original)
    if first is not None:
        amendment = json.loads(first)
        if W10["digest"](original) != amendment["originalDecisionsSha256"]:
            raise ValueError("guard amendment refers to a different edit register")
        decisions = amend_guards(decisions, amendment)
    if followup is not None:
        amendment = json.loads(followup)
        if first is None or W10["digest"](first) != amendment["previousAmendmentSha256"]:
            raise ValueError("follow-up guards require the exact previous amendment")
        decisions = amend_guards(decisions, amendment)
    return decisions


def bound_decisions(revision, decisions_revision):
    git = W10["git"]
    def bound(path):
        entry = git("ls-tree", decisions_revision, "--", path)
        if git("ls-tree", revision, "--", path) != entry:
            raise ValueError(f"{path}: candidate differs from the recorded decision revision")
        return git("cat-file", "blob", decisions_revision + ":" + path) if entry else None
    original = bound(DECISIONS)
    if original is None:
        raise ValueError("missing W32 edit register")
    return reviewed_decisions(original, bound(GUARD_AMENDMENT), bound(GUARD_FOLLOWUP))


def audit(revision, decisions_revision, ledger):
    git = W10["git"]
    def blob(ref, p):
        return git("cat-file", "blob", ref + ":" + p)
    def obj(ref, p):
        return json.loads(blob(ref, p))
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    if git("rev-parse", "--verify", decisions_revision + "^{commit}").decode().strip() != decisions_revision:
        raise ValueError("the reviewed decision revision must be a full immutable commit ID")
    intake = obj(INTAKE_REVISION, INTAKE)
    decisions = bound_decisions(revision, decisions_revision)
    if blob(INTAKE_REVISION, INTAKE) != blob(revision, INTAKE):
        raise ValueError("candidate differs from pinned intake")
    cohort, strokes = set(intake["cohort"]), set(intake["strokeRaw"])
    existing = set(intake["reviewedCurrentInbound"]) | set(intake["restoreDistractors"]) | set(intake["restoreExclusions"])
    deferred = set(intake["deferredInbound"])
    errors, rows = [], {}
    base, en, now = map(W13["tree"], (BASE, SOURCE, revision))
    present = now.keys()
    if set(decisions["exceptions"]) - existing or set(decisions["guards"]) - cohort or set(decisions["substitutions"]) - cohort:
        errors.append("edit decisions name a path outside the wave")
    for p in sorted(cohort | strokes | existing | deferred):
        if p not in now or p not in en or ((p in cohort | strokes) == (p in base)):
            errors.append(f"{p}: unexpected source, base or candidate presence")
            continue
        info = hashes(en[p], now[p])
        if p in strokes:
            if en[p] != now[p] or info["sourceRawSha256"] != intake["strokeRaw"][p]:
                errors.append(f"{p}: stroke bytes differ")
            rows[p] = dict(decision="copy-strokes", **info)
        elif p in cohort:
            errs, missing = check_new(p, en[p], now[p], present, decisions["guards"].get(p, []),
                                      decisions["substitutions"].get(p, {}))
            errors += errs
            rows[p] = dict(decision="author", omissions=missing, **info)
        else:
            exceptions = decisions["exceptions"].get(p, {})
            errors += check_existing(p, base[p], en[p], now[p], cohort, exceptions, p in deferred, PROSE.get(p, ()))
            action = ("defer" if p in deferred else "restore" if p in intake["restoreExclusions"]
                      or p in intake["restoreDistractors"] else "wrap")
            def counts(data):
                return dict(sorted(Counter(q for q in W10["links"](p, data) if q in cohort).items()))
            rows[p] = dict(decision=action, sourceInbound=counts(en[p]), baseInbound=counts(base[p]),
                           finalInbound=counts(now[p]), baseRawSha256=W10["digest"](base[p]), **info)
    changed = set(git("diff", "--name-only", "--no-renames", "-z", BASE, revision).decode().split("\0")) - {""}
    expected_runtime = cohort | strokes | existing
    actual_runtime = {p for p in changed if not p.startswith(("docs/", "tools/")) and p != "manifest.json"}
    errors += [f"{p}: unexpected or missing runtime change" for p in sorted(actual_runtime ^ expected_runtime)]
    if ledger:
        old_doc, new_doc = obj(BASE, TRACKING), obj(revision, TRACKING)
        def keyed(doc):
            entries = doc.pop("records")
            out = {r["path"]:r for r in entries}
            if len(out) != len(entries):
                raise ValueError("duplicate tracking path")
            return out
        errors += check_ledger(keyed(old_doc), keyed(new_doc), rows, cohort)
        if old_doc != new_doc:
            errors.append("tracking envelope changed")
    return dict(revision=revision, base=BASE, source=SOURCE, decisionsRevision=decisions_revision,
                records=rows, verifiedLedger=ledger and not errors, errors=errors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--decisions-revision", required=True, help="exact commit holding the reviewed edit decisions")
    parser.add_argument("--ledger", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = audit(args.revision, args.decisions_revision, args.ledger)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=1) + "\n",
                               encoding="utf-8", newline="\n")
    print(json.dumps({k:v for k,v in report.items() if k != "records"} | {
        "decisions": Counter(r["decision"] for r in report["records"].values())}, ensure_ascii=True))
    raise SystemExit(int(bool(report["errors"])))


if __name__ == "__main__":
    main()
