"""Verify W34 whole-card reconciliations against immutable Git objects (mechanical, not semantic approval).

Each of the 60 intake cards must equal a three-way merge of its accepted English source, the fixed target and
the Russian base: metadata, link multiplicities, Japanese runs and example pairs follow the intake rules, and
only reasoned author decisions bound to an exact reviewed commit may override them. With --ledger the cohort
records must bind the target and candidate hashes, append the reviewed-source receipt's evidence and leave
every other record unchanged.
"""

import argparse
from collections import Counter
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
RULES = runpy.run_path(str(HERE / "w34-intake.py"))
W13, W10 = RULES["W13"], RULES["W10"]
SOURCE, BASE = W10["SOURCE"], RULES["BASE"]
INTAKE = "docs/translation-batches/w34-intake.json"
# Raw bytes of the committed intake; an audited revision cannot change its own scope or expectations.
INTAKE_SHA256 = "4b8690bb084676a7940d521de6984bfcec7407533e4745e9a5222498bd312d22"
DECISIONS = "docs/translation-batches/w34-author-decisions.json"
RECEIPT = "docs/translation-batches/w34-reviewed-source.json"
TRACKING = "docs/translation-tracking.json"
OMISSIONS = ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings")
HASHES = ("sourceRawSha256", "sourceSha256", "ruRawSha256", "ruSha256")
LEDGER_MUTABLE = {"sourceCommit", "reviewEvidence", "adaptations", "ruGitRawSha256", *HASHES, *OMISSIONS}
DECISION_KINDS = ("metadata", "links", "japaneseOmissions")
links, meta, digest, lf = W10["links"], W10["metadata"], W10["digest"], RULES["lf"]


def unwrapped(data):
    return W10["LINK"].sub(lambda m: m[1], lf(data))


def check_card(path, accepted, target, base, candidate, present, decision):
    """Return (errors, row) for one card; `present` maps every candidate runtime path."""
    errors = []

    def need(condition, message):
        if not condition:
            errors.append(f"{path}: {message}")

    need(not set(decision) - set(DECISION_KINDS), "unknown author decision kind")
    entries = [*decision.get("metadata", {}).values(), *decision.get("links", {}).values(),
               *decision.get("japaneseOmissions", [])]
    need(all(isinstance(e, dict) and str(e.get("reason", "")).strip() for e in entries),
         "every author decision needs a reason")

    fields = W13["reference_fields"](path, target, present)
    expected, conflicts = RULES["expected_metadata"](meta(accepted), meta(target), meta(base))
    if "quiz_exclusions" in expected:
        expected["quiz_exclusions"] = [v for v in expected["quiz_exclusions"]
                                       if v not in fields["omittedQuizExclusions"]]
        if not expected["quiz_exclusions"]:
            expected.pop("quiz_exclusions")
    for key, dropped in fields["omittedQuizReadings"].items():
        if key in expected:
            expected[key] = [r for r in expected[key] if r not in dropped]
    overrides = decision.get("metadata", {})
    for key, entry in overrides.items():
        if entry.get("value") is None:
            expected.pop(key, None)
        else:
            expected[key] = entry["value"]
    need(not set(conflicts) - set(overrides), f"unresolved metadata conflict {conflicts}")
    actual = meta(candidate)
    need(actual == expected, "metadata differs: " + ", ".join(sorted(
        k for k in set(actual) | set(expected) if actual.get(k) != expected.get(k))))
    group = path.split("/")[0]
    for key in ("distractors", "quiz_distractors", "quiz_exclusions"):
        absent = [v for v in actual.get(key) or [] if f"{group}/{v}.md" not in present]
        need(not absent, f"{key} without a present card: {absent}")

    want = Counter({d: v["expected"] for d, v in
                    RULES["expected_links"](path, accepted, target, base, present).items()})
    for d, entry in decision.get("links", {}).items():
        want[d] = entry.get("count", 0)
    got = Counter(links(path, candidate))
    diff = {d: [got[d], want[d]] for d in sorted(got.keys() | want.keys()) if got[d] != want[d]}
    need(not diff, f"link counts [actual, expected] differ: {diff}")
    need(all(d in present for d in got), "broken outgoing link")

    omitted = {e.get("text") for e in decision.get("japaneseOmissions", [])}
    legacy = RULES["missing_runs"](accepted, base)
    missing = sorted(RULES["missing_runs"](target, candidate) - legacy - omitted)
    need(not missing, f"target Japanese runs missing: {missing}")
    pairs, lost = W10["examples"](unwrapped(target), unwrapped(candidate))
    lost = [s for s in lost if s not in omitted]
    need(not lost, f"target example/reading pairs missing: {lost}")
    need(b"\r" not in candidate, "candidate must keep LF line endings")

    row = {"decision": "whole", "baseRawSha256": digest(base),
           "sourceRawSha256": digest(target), "sourceSha256": digest(lf(target)),
           "ruRawSha256": digest(candidate), "ruSha256": digest(lf(candidate)),
           "changed": candidate != base, "examplePairs": pairs,
           "overrides": [k for k in DECISION_KINDS if decision.get(k)]}
    row.update({k: fields[k] for k in OMISSIONS})
    return errors, row


def check_receipt(git, revision, receipt, rows, cohort):
    errors = []
    accepted = str(receipt.get("acceptanceRevision", ""))
    try:
        full = git("rev-parse", "--verify", accepted + "^{commit}").decode().strip()
    except Exception:
        full = None
    if full != accepted:
        return ["reviewed-source acceptanceRevision is not a full commit ID"]
    if (receipt.get("sourceCommit"), receipt.get("publishedBaseline")) != (SOURCE, BASE):
        errors.append("reviewed-source receipt names another source or baseline")
    if set(receipt.get("records", {})) != set(cohort):
        errors.append("reviewed-source receipt records differ from the W34 cohort")
    if RECEIPT not in receipt.get("reviewEvidence", []):
        errors.append("reviewed-source receipt does not list itself as evidence")
    for p in cohort:
        bound, row = receipt.get("records", {}).get(p, {}), rows.get(p, {})
        if any(bound.get(k) != row.get(k) for k in HASHES):
            errors.append(f"{p}: reviewed-source receipt hashes differ from the candidate")
        if git("rev-parse", f"{accepted}:{p}") != git("rev-parse", f"{revision}:{p}"):
            errors.append(f"{p}: candidate bytes differ from the accepted learner revision")
    return errors


def check_ledger(base_records, records, rows, receipt):
    errors = []
    for p in sorted(base_records.keys() | records.keys() | rows.keys()):
        prev, rec, row = base_records.get(p), records.get(p), rows.get(p)
        if row is None:
            if rec != prev:
                errors.append(f"{p}: ledger record outside W34 changed")
            continue
        if prev is None or rec is None:
            errors.append(f"{p}: ledger record missing")
            continue
        if {k: v for k, v in prev.items() if k not in LEDGER_MUTABLE} != {
                k: v for k, v in rec.items() if k not in LEDGER_MUTABLE}:
            errors.append(f"{p}: unrelated ledger fields changed")
        wanted = {"sourceCommit": SOURCE, "ruGitRawSha256": row["ruRawSha256"],
                  **{k: row[k] for k in HASHES}, **{k: row[k] or None for k in OMISSIONS}}
        errors += [f"{p}: ledger {k} differs" for k, v in wanted.items() if rec.get(k) != v]
        if (rec.get("coverage"), rec.get("reviewStatus")) != ("complete", "accepted"):
            errors.append(f"{p}: ledger record is not accepted and complete")
        for key in ("reviewEvidence", "adaptations"):
            old, new = prev.get(key, []), rec.get(key, [])
            if new[:len(old)] != old:
                errors.append(f"{p}: lost prior {key}")
                continue
            added = new[len(old):]
            bound = None if receipt is None else (
                receipt.get("reviewEvidence") if key == "reviewEvidence"
                else receipt.get("records", {}).get(p, {}).get("adaptations"))
            if not added or added != bound:
                errors.append(f"{p}: new {key} are not the reviewed-source receipt's")
            elif key == "adaptations" and not all(a.startswith("W34") for a in added):
                errors.append(f"{p}: new adaptations must be W34 notes")
    return errors


def bound_decisions(git, revision, decisions_revision):
    if decisions_revision is None:
        return {}, "unbound"
    full = git("rev-parse", "--verify", decisions_revision + "^{commit}").decode().strip()
    if full != decisions_revision:
        raise ValueError("the reviewed decision revision must be a full immutable commit ID")
    entry = git("ls-tree", decisions_revision, "--", DECISIONS)
    if git("ls-tree", revision, "--", DECISIONS) != entry:
        raise ValueError("candidate decisions differ from the reviewed decision revision")
    if not entry:
        return {}, decisions_revision
    return json.loads(git("cat-file", "blob", f"{decisions_revision}:{DECISIONS}")), decisions_revision


def audit(revision, decisions_revision=None, ledger=False):
    git = W10["git"]
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    intake_raw = git("cat-file", "blob", f"{revision}:{INTAKE}")
    if digest(intake_raw) != INTAKE_SHA256:
        raise ValueError("candidate intake differs from the pinned W34 intake")
    cohort = [p for tier in json.loads(intake_raw)["tiers"] for p in tier["paths"]]
    decisions, bound = bound_decisions(git, revision, decisions_revision)
    cards = decisions.get("cards", {})
    errors = [f"{p}: author decision outside the W34 cohort" for p in sorted(set(cards) - set(cohort))]

    base_tracking = json.loads(git("cat-file", "blob", f"{BASE}:{TRACKING}"))
    base_records = {r["path"]: r for r in base_tracking.pop("records")}
    trees = {BASE: W13["tree"](BASE), SOURCE: W13["tree"](SOURCE), revision: W13["tree"](revision)}
    for commit in {base_records[p]["sourceCommit"] for p in cohort}:
        if commit not in trees:
            trees[commit] = W13["tree"](commit)
    base, target, now = trees[BASE], trees[SOURCE], trees[revision]
    rows = {}
    for p in cohort:
        if p not in now or p not in base or p not in target:
            errors.append(f"{p}: missing from base, source or candidate")
            continue
        accepted = trees[base_records[p]["sourceCommit"]][p]
        errs, rows[p] = check_card(p, accepted, target[p], base[p], now[p], now, cards.get(p, {}))
        errors += errs

    changed = set(git("diff", "--name-only", "--no-renames", "-z", BASE, revision).decode().split("\0")) - {""}
    runtime = {p for p in changed if not p.startswith(("docs/", "tools/", ".github/")) and p != "manifest.json"}
    errors += [f"{p}: runtime change outside the W34 cohort" for p in sorted(runtime - set(cohort))]
    if base.keys() != now.keys():
        errors.append("runtime inventory changed")

    receipt = None
    if ledger:
        if git("ls-tree", revision, "--", RECEIPT):
            receipt = json.loads(git("cat-file", "blob", f"{revision}:{RECEIPT}"))
            errors += check_receipt(git, revision, receipt, rows, cohort)
        tracking = json.loads(git("cat-file", "blob", f"{revision}:{TRACKING}"))
        records = {r["path"]: r for r in tracking.pop("records")}
        errors += check_ledger(base_records, records, rows, receipt)
        if tracking != base_tracking:
            errors.append("tracking envelope changed")
    return {"revision": revision, "base": BASE, "source": SOURCE, "decisionsRevision": bound,
            "receipt": receipt is not None, "records": rows, "verifiedLedger": ledger and not errors,
            "errors": errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--decisions-revision", help="exact commit holding the reviewed author decisions")
    parser.add_argument("--ledger", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = audit(args.revision, args.decisions_revision, args.ledger)
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=1) + "\n",
                               encoding="utf-8", newline="\n")
    rows = report["records"].values()
    print(json.dumps({k: v for k, v in report.items() if k != "records"} | {
        "cards": len(rows), "changed": sum(r["changed"] for r in rows),
        "overridden": sum(bool(r["overrides"]) for r in rows)}, ensure_ascii=True))
    raise SystemExit(int(bool(report["errors"])))


if __name__ == "__main__":
    main()
