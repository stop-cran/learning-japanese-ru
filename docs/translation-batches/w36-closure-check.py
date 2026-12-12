"""W36 immutable-object structural proof. Passing does not constitute learner acceptance."""

import argparse
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RULES = runpy.run_path(str(HERE / "w36-intake.py"))
W34, W13, W10 = RULES["W34"], RULES["W13"], RULES["W10"]
W19 = runpy.run_path(str(HERE / "w19-closure-check.py"))
sys.path.insert(0, str(ROOT / "tools"))
from validate_counters import check_expressions
sys.path.pop(0)

BASE, SOURCE, PRIOR = (RULES[k] for k in ("BASE", "SOURCE", "PRIOR"))
ARTICLE, COUNTER = RULES["ARTICLE"], RULES["COUNTER"]
INTAKE = "docs/translation-batches/w36-intake.json"
INTAKE_SHA256 = "486d8180089aa51911c1ede098254f0fa46afac0fdbbf43cd3ce79abb9e76ebf"
DECISIONS = "docs/translation-batches/w36-author-decisions.json"
EDITS = "docs/translation-batches/w36-article-edits.json"
RECEIPT = "docs/translation-batches/w36-reviewed-source.json"
ACCEPTANCE = "docs/translation-batches/w36-learner-acceptance.json"
TRACKING = RULES["TRACKING"]
HASHES = ("sourceRawSha256", "sourceSha256", "ruRawSha256", "ruSha256")
OMISSIONS = ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings")
DECISION_KINDS = ("metadata", "links", "japaneseOmissions")
digest, lf, git = RULES["digest"], RULES["lf"], RULES["git"]


def check_markdown(path, accepted, target, base, candidate, present, decision):
    errors = []

    def need(ok, message):
        if not ok:
            errors.append(f"{path}: {message}")

    need(not set(decision) - set(DECISION_KINDS), "unknown author decision kind")
    entries = [*decision.get("metadata", {}).values(), *decision.get("links", {}).values(),
               *decision.get("japaneseOmissions", [])]
    need(all(isinstance(e, dict) and isinstance(e.get("reason"), str) and e["reason"].strip()
             for e in entries), "every author decision needs a reason")
    want = Counter({d: row["expected"] for d, row in
                    RULES["expected_links"](path, accepted, target, base, present).items()})
    for d, entry in decision.get("links", {}).items():
        count = entry.get("count")
        need(type(count) is int and count >= 0, "link decision needs a nonnegative integer count")
        if type(count) is int and count >= 0:
            want[d] = count
    got = Counter(RULES["links"](path, candidate))
    diff = {d: [got[d], want[d]] for d in sorted(got.keys() | want.keys()) if got[d] != want[d]}
    need(not diff, f"link counts [actual, expected] differ: {diff}")
    need(all(RULES["destination"](d) in present for d in got), "broken outgoing link")
    omitted = {e.get("text") for e in decision.get("japaneseOmissions", [])}
    legacy = RULES["missing_runs"](accepted, base)
    missing = RULES["missing_runs"](target, candidate) - legacy - omitted
    need(not missing, f"target Japanese runs missing: {sorted(missing)}")
    pairs, lost = W10["examples"](RULES["unwrapped"](target), RULES["unwrapped"](candidate))
    need(not [s for s in lost if s not in omitted], f"target example/reading pairs missing: {lost}")
    need(b"\r" not in candidate, "candidate must keep LF line endings")
    row = {
        "decision": "whole", "baseRawSha256": digest(base),
        "sourceRawSha256": digest(target), "sourceSha256": digest(lf(target)),
        "ruRawSha256": digest(candidate), "ruSha256": digest(lf(candidate)),
        "changed": candidate != base, "examplePairs": pairs,
        "overrides": [k for k in DECISION_KINDS if decision.get(k)],
        **RULES["reference_fields"](path, target, present),
    }
    return errors, row


def check_card(path, accepted, target, base, candidate, present, decision):
    errors, row = check_markdown(path, accepted, target, base, candidate, present, decision)
    expected, conflicts = W34["expected_metadata"](*(W10["metadata"](data) for data in (accepted, target, base)))
    if "quiz_exclusions" in expected:
        expected["quiz_exclusions"] = [v for v in expected["quiz_exclusions"]
                                       if v not in row["omittedQuizExclusions"]]
        if not expected["quiz_exclusions"]:
            expected.pop("quiz_exclusions")
    for key, dropped in row["omittedQuizReadings"].items():
        expected[key] = [v for v in expected[key] if v not in dropped]
    overrides = decision.get("metadata", {})
    for key, entry in overrides.items():
        if entry.get("value") is None:
            expected.pop(key, None)
        else:
            expected[key] = entry["value"]
    if set(conflicts) - set(overrides):
        errors.append(f"{path}: unresolved metadata conflicts {conflicts}")
    actual = W10["metadata"](candidate)
    if actual != expected:
        errors.append(f"{path}: metadata differs")
    for key in ("distractors", "quiz_distractors", "quiz_exclusions"):
        if any(f"{path.split('/')[0]}/{value}.md" not in present for value in actual.get(key, [])):
            errors.append(f"{path}: {key} without a present card")
    return errors, row


def check_article(path, accepted, target, base, candidate, present, decision, register):
    errors, row = check_markdown(path, accepted, target, base, candidate, present, decision)
    if decision.get("metadata"):
        errors.append(f"{path}: article has no metadata decision surface")
    if (register.get("baseRawSha256"), register.get("sourceRawSha256")) != (digest(base), digest(target)):
        errors.append(f"{path}: edit register base/source hashes differ")
    edits = register.get("edits", [])
    hunks = register.get("sourceHunks", [])
    if not all(isinstance(item.get("reason"), str) and item["reason"].strip() for item in edits + hunks):
        errors.append(f"{path}: edit and source-hunk dispositions need reasons")
    if [{k: h.get(k) for k in ("op", "acceptedRange", "targetRange")} for h in hunks] != RULES["source_hunks"](accepted, target):
        errors.append(f"{path}: source-hunk dispositions differ from the exact source delta")
    anchors = [(e.get("line"), e.get("operation")) for e in edits]
    if len(anchors) != len(set(anchors)):
        errors.append(f"{path}: duplicate edit anchors")
    if any(type(e.get("line")) is not int or not 1 <= e["line"] <= len(lf(base).splitlines()) for e in edits):
        errors.append(f"{path}: edit line outside the base")
    try:
        replayed = W19["replay"](lf(base), edits)
    except (ValueError, KeyError, IndexError, TypeError) as exc:
        errors.append(f"{path}: cannot replay edit register: {exc}")
    else:
        if replayed != candidate:
            errors.append(f"{path}: candidate differs from exact registered replay")
    row["editRegisterSha256"] = digest(json.dumps(register, ensure_ascii=False, sort_keys=True).encode())
    return errors, row


def check_counter(target, candidate):
    """Only root title and expressions[index].cue/explanation may be localized."""
    errors = []

    def walk(a, b, at=()):
        where = "/".join(map(str, at))
        learner = at == ("title",) or (len(at) == 3 and at[0] == "expressions" and at[2] in ("cue", "explanation"))
        if learner:
            if not isinstance(b, str) or not re.search(r"[А-Яа-яЁё]", b) or re.search(r"[A-Za-z]", b):
                errors.append(f"{COUNTER}: {where} must be Russian learner text")
        elif type(a) is not type(b):
            errors.append(f"{COUNTER}: {where} type differs")
        elif isinstance(a, dict):
            if a.keys() != b.keys():
                errors.append(f"{COUNTER}: {where} fields differ")
            for key in a.keys() & b.keys():
                walk(a[key], b[key], at + (key,))
        elif isinstance(a, list):
            if len(a) != len(b):
                errors.append(f"{COUNTER}: {where} length differs")
            for i, (left, right) in enumerate(zip(a, b)):
                walk(left, right, at + (i,))
        elif a != b:
            errors.append(f"{COUNTER}: {where} differs from fixed target")
    walk(target, candidate)
    if isinstance(candidate, dict):
        check_expressions(Path(COUNTER), candidate, set(),
                          lambda path, message: errors.append(f"{path}: {message}"))
    return errors


def check_ledger(base, current, rows, receipt):
    errors = []
    old, new = base["records"], current["records"]
    if [r["path"] for r in old] != [r["path"] for r in new]:
        errors.append("ledger paths/order changed")
    if {k: v for k, v in base.items() if k != "records"} != {k: v for k, v in current.items() if k != "records"}:
        errors.append("tracking envelope changed")
    if receipt is None:
        return errors + ["reviewed-source receipt missing"]
    expected = deepcopy(base)
    for record in expected["records"]:
        p = record["path"]
        if p not in rows:
            continue
        row = rows[p]
        record.update(sourceCommit=SOURCE, ruGitRawSha256=row["ruRawSha256"],
                      **{key: row[key] for key in HASHES})
        for key in OMISSIONS:
            record.pop(key, None)
            if row[key]:
                record[key] = row[key]
        additions = receipt.get("records", {}).get(p, {}).get("adaptations", [])
        if not additions or any(not isinstance(a, str) or not a.startswith("W36") for a in additions):
            errors.append(f"{p}: receipt lacks W36 adaptation notes")
        for key, added in (("adaptations", additions), ("reviewEvidence", receipt.get("reviewEvidence", []))):
            record[key] = record.get(key, []) + added
        if (record.get("coverage"), record.get("reviewStatus")) != ("complete", "accepted"):
            errors.append(f"{p}: baseline record is not complete and accepted")
    for want, got in zip(expected["records"], new):
        if want != got:
            errors.append(f"{want['path']}: ledger record differs (including omissions/history)")
    return errors


def check_acceptance(receipt, rows, acceptance):
    errors = []
    if (receipt.get("sourceCommit"), receipt.get("publishedBaseline")) != (SOURCE, BASE):
        errors.append("receipt source/base differs")
    if set(receipt.get("records", {})) != set(rows):
        errors.append("receipt cohort differs")
    if RECEIPT not in receipt.get("reviewEvidence", []):
        errors.append("receipt does not cite itself")
    revision = receipt.get("acceptanceRevision", "")
    if not re.fullmatch(r"[a-f0-9]{40}", revision) or acceptance.get("acceptedRevision") != revision:
        errors.append("independent acceptance revision differs")
    if not acceptance.get("reviewerSessionId") or acceptance["reviewerSessionId"] != receipt.get("reviewerSessionId"):
        errors.append("independent reviewer identity differs")
    if sorted(acceptance.get("reviewedPaths", [])) != sorted(rows):
        errors.append("independent acceptance scope differs")
    if acceptance.get("verdict") not in ("accepted", "accepted-qualified"):
        errors.append("independent learner acceptance is not recorded")
    for p, row in rows.items():
        if any(receipt.get("records", {}).get(p, {}).get(k) != row[k] for k in HASHES):
            errors.append(f"{p}: receipt hashes differ")
    return errors


def load_at(revision, path):
    return json.loads(git("cat-file", "blob", f"{revision}:{path}"))


def audit(revision, decisions_revision=None, ledger=False):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    intake_raw = git("cat-file", "blob", f"{revision}:{INTAKE}")
    if digest(intake_raw) != INTAKE_SHA256:
        raise ValueError("candidate intake differs from the pinned W36 intake")
    cohort = [p for tier in json.loads(intake_raw)["tiers"] for p in tier["paths"]]
    errors = []
    decisions, register = {}, {}
    if decisions_revision is not None:
        full = git("rev-parse", "--verify", decisions_revision + "^{commit}").decode().strip()
        if full != decisions_revision:
            raise ValueError("decisions revision must be a full immutable commit ID")
        for path in (DECISIONS, EDITS):
            if git("ls-tree", revision, "--", path) != git("ls-tree", full, "--", path):
                raise ValueError(f"{path}: candidate differs from bound decisions revision")
        decisions, register = load_at(full, DECISIONS), load_at(full, EDITS)
    else:
        errors.append("author decisions and article register are unbound")
    choices = decisions.get("cards", {})
    errors += [f"{p}: author decision outside Markdown cohort" for p in set(choices) - (set(cohort) - {COUNTER})]
    base, target, accepted, now = (W13["tree"](rev) for rev in (BASE, SOURCE, PRIOR, revision))
    rows = {}
    for p in cohort:
        if any(p not in tree for tree in (base, target, accepted, now)):
            errors.append(f"{p}: missing immutable object")
            continue
        if p == COUNTER:
            errors += check_counter(json.loads(target[p]), json.loads(now[p]))
            if b"\r" in now[p]:
                errors.append(f"{p}: candidate must keep LF line endings")
            rows[p] = {
                "decision": "whole", "baseRawSha256": digest(base[p]),
                "sourceRawSha256": digest(target[p]), "sourceSha256": digest(lf(target[p])),
                "ruRawSha256": digest(now[p]), "ruSha256": digest(lf(now[p])),
                "changed": now[p] != base[p], "overrides": [],
                "omittedOptionalLinks": [], "omittedQuizExclusions": [], "omittedQuizReadings": {},
            }
        else:
            args = (p, accepted[p], target[p], base[p], now[p], now, choices.get(p, {}))
            errs, rows[p] = check_article(*args, register) if p == ARTICLE else check_card(*args)
            errors += errs
    changed = set(git("diff", "--name-only", "--no-renames", "-z", BASE, revision).decode().split("\0")) - {""}
    allowed = {INTAKE, DECISIONS, EDITS, RECEIPT, ACCEPTANCE, TRACKING,
               "docs/translation-progress.json", "manifest.json", "tools/test_w36_closure.py"}
    errors += [f"{p}: change outside W36 scope" for p in sorted(changed)
               if p not in cohort and p not in allowed and not p.startswith("docs/translation-batches/w36-")]
    if base.keys() != now.keys():
        errors.append("runtime inventory changed")
    receipt = None
    if ledger:
        receipt, acceptance = load_at(revision, RECEIPT), load_at(revision, ACCEPTANCE)
        errors += check_acceptance(receipt, rows, acceptance)
        accepted_head = receipt["acceptanceRevision"]
        if git("rev-parse", "--verify", accepted_head + "^{commit}").decode().strip() != accepted_head:
            errors.append("acceptance revision is not an immutable commit")
        for p in [*cohort, DECISIONS, EDITS]:
            if git("rev-parse", f"{accepted_head}:{p}") != git("rev-parse", f"{revision}:{p}"):
                errors.append(f"{p}: candidate differs from learner-accepted bytes")
        errors += check_ledger(load_at(BASE, TRACKING), load_at(revision, TRACKING), rows, receipt)
    return {"revision": revision, "base": BASE, "source": SOURCE, "decisionsRevision": decisions_revision,
            "receipt": receipt is not None, "verifiedLedger": ledger and not errors, "records": rows, "errors": errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--decisions-revision")
    parser.add_argument("--ledger", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        report = audit(args.revision, args.decisions_revision, args.ledger)
    except (ValueError, KeyError, subprocess.CalledProcessError) as exc:
        parser.exit(2, f"W36 proof failed: {ascii(str(exc))}\n")
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=1) + "\n",
                               encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in report.items() if k != "records"} | {
        "objects": len(report["records"]),
        "changed": sum(row["changed"] for row in report["records"].values())}, ensure_ascii=True))
    raise SystemExit(int(bool(report["errors"])))


if __name__ == "__main__":
    main()
