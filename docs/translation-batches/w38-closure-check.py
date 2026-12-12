"""W38 immutable-object proof; no semantic, device or release acceptance."""
import argparse
from copy import deepcopy
import difflib
import json
from pathlib import Path
import re
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
RULES = runpy.run_path(str(HERE / "w38-intake.py"))
W36 = runpy.run_path(str(HERE / "w36-closure-check.py"))
W13, W10 = RULES["W13"], RULES["W10"]
BASE, SOURCE, PRIOR = (RULES[k] for k in ("BASE", "SOURCE", "PRIOR"))
NEW, STROKE = RULES["NEW"], RULES["STROKE"]
COHORT, RUNTIME = RULES["COHORT"], RULES["RUNTIME"]
git, digest, lf = RULES["git"], RULES["digest"], RULES["lf"]
TRACKING = RULES["TRACKING"]
INTAKE = "docs/translation-batches/w38-intake.json"
INTAKE_SHA256 = "aee0980109dd5a1da2c707220dcdc1ea7d27b536cf14f9a8179b88d5f0859106"
DECISIONS = "docs/translation-batches/w38-author-decisions.json"
RECEIPT = "docs/translation-batches/w38-reviewed-source.json"
ACCEPTANCE = "docs/translation-batches/w38-learner-acceptance.json"
HASHES = ("sourceRawSha256", "sourceSha256", "ruRawSha256", "ruSha256")
OMISSIONS = ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings")


def check_existing(path, accepted, target, base, candidate, present):
    return W36["check_card"](path, accepted, target, base, candidate, present, {})


def check_new(path, target, candidate, present):
    errors, row = W36["check_markdown"](path, b"", target, b"", candidate, present, {})
    errors += check_presence(path, b"", candidate)
    expected, actual = W10["metadata"](target), W10["metadata"](candidate)
    title = actual.get("title", "")
    if not isinstance(title, str) or not re.search(r"[А-Яа-яЁё]", title) or re.search(r"[A-Za-z]", title):
        errors.append(f"{path}: new title must be Russian")
    if {k: v for k, v in actual.items() if k != "title"} != {k: v for k, v in expected.items() if k != "title"}:
        errors.append(f"{path}: only the new card title may localize metadata")
    for key in ("distractors", "quiz_distractors", "quiz_exclusions"):
        if any(f"kanji/{v}.md" not in present for v in actual.get(key, [])):
            errors.append(f"{path}: {key} without present target")
    return errors, row


def check_presence(path, base, candidate):
    errors = []
    a, b = (lf(data).decode("utf-8").splitlines() for data in (base, candidate))
    for op, _, _, start, end in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != "equal" and re.search(r"\bcard\b|карточк|стать[яеюи]", "\n".join(b[start:end]), re.I):
            errors.append(f"{path}: newly added card/article wording needs presence-neutral handling")
    for i, line in enumerate(a):
        if line.startswith("См. "):
            pointer = "\n".join(a[i:i + 2])
            if pointer not in "\n".join(b):
                errors.append(f"{path}: accepted two-line pointer changed")
    if path == "words/物騒.md":
        if "Карточки для 騒 пока нет." in "\n".join(b):
            errors.append(f"{path}: obsolete absent-kanji sentence remains")
        qualification = "Эта ассоциация — не утверждение об историческом происхождении слова."
        if qualification in "\n".join(a) and qualification not in "\n".join(b):
            errors.append(f"{path}: accepted non-derivation qualification was lost")
    return errors


def check_stroke(target, candidate):
    return [] if target == candidate else ["stroke differs from fixed-source raw bytes"]


def check_disposition(path, hunks, decision, requires_presence=False):
    errors = []
    if not isinstance(decision.get("disposition"), str) or not decision["disposition"].strip():
        errors.append(f"{path}: whole-object source disposition missing")
    rows = decision.get("sourceHunks", [])
    if [{k: h.get(k) for k in ("op", "acceptedRange", "targetRange")} for h in rows] != hunks:
        errors.append(f"{path}: exact source hunks not covered")
    if any(not isinstance(h.get("reason"), str) or not h["reason"].strip() for h in rows):
        errors.append(f"{path}: hunk disposition reason missing")
    if requires_presence and not str(decision.get("presenceDisposition", "")).strip():
        errors.append(f"{path}: presence adaptation disposition missing")
    if set(decision) - {"disposition", "sourceHunks", "presenceDisposition", "adaptations"}:
        errors.append(f"{path}: unsupported decision field")
    return errors


def expected_ledger(base, rows, receipt):
    expected = deepcopy(base)
    by_path = {r["path"]: r for r in expected["records"]}
    for p in sorted(set(rows) - set(by_path)):
        record = {"path": p, "coverage": "complete", "reviewStatus": "accepted",
                  "adaptations": [], "reviewEvidence": []}
        expected["records"].append(record)
        by_path[p] = record
    for p, row in rows.items():
        record = by_path[p]
        record.update(sourceCommit=SOURCE, ruGitRawSha256=row["ruRawSha256"],
                      **{k: row[k] for k in HASHES})
        for key in OMISSIONS:
            record.pop(key, None)
            if row[key]:
                record[key] = row[key]
        record["adaptations"] = record.get("adaptations", []) + receipt["records"][p]["adaptations"]
        record["reviewEvidence"] = record.get("reviewEvidence", []) + receipt["reviewEvidence"]
    return expected


def check_ledger(base, current, rows, receipt):
    errors = []
    for p in rows:
        notes = receipt.get("records", {}).get(p, {}).get("adaptations", [])
        if not notes or any(not isinstance(n, str) or not n.startswith("W38") for n in notes):
            errors.append(f"{p}: W38 adaptation record missing")
    if not errors and expected_ledger(base, rows, receipt) != current:
        errors.append("ledger differs from exact history-preserving update and append")
    return errors


def check_acceptance(receipt, rows, acceptance):
    errors = []
    if (receipt.get("sourceCommit"), receipt.get("publishedBaseline")) != (SOURCE, BASE):
        errors.append("receipt source/base differs")
    if set(receipt.get("records", {})) != set(rows):
        errors.append("receipt runtime scope differs")
    if RECEIPT not in receipt.get("reviewEvidence", []):
        errors.append("receipt does not cite itself")
    revision = receipt.get("acceptanceRevision", "")
    if not re.fullmatch(r"[a-f0-9]{40}", revision) or acceptance.get("acceptedRevision") != revision:
        errors.append("independent acceptance revision differs")
    if not acceptance.get("reviewerSessionId") or acceptance["reviewerSessionId"] != receipt.get("reviewerSessionId"):
        errors.append("independent reviewer identity differs")
    if sorted(acceptance.get("reviewedPaths", [])) != sorted(p for p in rows if p.endswith(".md")):
        errors.append("independent learner card scope differs")
    if acceptance.get("verdict") not in ("accepted", "accepted-qualified"):
        errors.append("independent learner acceptance missing")
    for p, row in rows.items():
        if any(receipt.get("records", {}).get(p, {}).get(k) != row[k] for k in HASHES):
            errors.append(f"{p}: acceptance receipt hashes differ")
        if p.startswith("strokes/") and acceptance.get("verifiedAssets", {}).get(p) != row["ruRawSha256"]:
            errors.append(f"{p}: reviewer mechanical asset identity missing")
    return errors


def load_at(revision, path):
    return json.loads(git("cat-file", "blob", f"{revision}:{path}"))


def check_changed_paths(changed):
    allowed = RUNTIME | {TRACKING, RULES["PROGRESS"], "manifest.json", "tools/test_w38_closure.py"}
    return [f"{p}: outside W38 scope" for p in sorted(changed)
            if p not in allowed and not p.startswith("docs/translation-batches/w38-")]


def audit(revision, decisions_revision=None, ledger=False):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    intake_raw = git("cat-file", "blob", f"{revision}:{INTAKE}")
    if digest(intake_raw) != INTAKE_SHA256:
        raise ValueError("candidate intake differs from pinned W38 intake")
    intake = json.loads(intake_raw)
    errors = []
    if decisions_revision is None:
        raise ValueError("a full immutable decisions revision is required")
    full = git("rev-parse", "--verify", decisions_revision + "^{commit}").decode().strip()
    if full != decisions_revision:
        raise ValueError("decisions revision must be a full commit ID")
    if git("rev-parse", f"{full}:{DECISIONS}") != git("rev-parse", f"{revision}:{DECISIONS}"):
        raise ValueError("candidate author decisions differ from bound revision")
    decisions = load_at(full, DECISIONS)
    if (decisions.get("batch"), decisions.get("base"), decisions.get("source")) != ("W38", BASE, SOURCE):
        errors.append("author decisions batch/base/source differs")
    choices = decisions.get("cards", {})
    if set(choices) != set(COHORT):
        errors.append("author decisions must cover exactly all 53 cards")
    base, target, accepted, now = (W13["tree"](r) for r in (BASE, SOURCE, PRIOR, revision))
    if set(now) != set(base) | {NEW, STROKE}:
        errors.append("runtime inventory differs from the two approved additions")
    rows = {}
    for p in COHORT:
        if p not in now:
            errors.append(f"{p}: missing candidate")
            continue
        if p == NEW:
            errs, row = check_new(p, target[p], now[p], now)
        else:
            errs, row = check_existing(p, accepted[p], target[p], base[p], now[p], now)
            errs += check_presence(p, base[p], now[p])
        errors += errs
        errors += check_disposition(p, intake["records"][p]["sourceHunks"], choices.get(p, {}),
                                    bool(intake["records"][p]["presenceHunks"]))
        rows[p] = row
    if STROKE not in now:
        errors.append("new stroke missing")
    else:
        errors += check_stroke(target[STROKE], now[STROKE])
        rows[STROKE] = {
            "decision": "byte-copy", "sourceRawSha256": digest(target[STROKE]),
            "sourceSha256": digest(lf(target[STROKE])),
            "ruRawSha256": digest(now[STROKE]), "ruSha256": digest(lf(now[STROKE])),
            "changed": True, "omittedOptionalLinks": [], "omittedQuizExclusions": [], "omittedQuizReadings": {},
        }
    changed = set(git("diff", "--name-only", "--no-renames", "-z", BASE, revision).decode().split("\0")) - {""}
    errors += check_changed_paths(changed)
    expected_omissions = [sum(len(r["omittedOptionalLinks"]) for r in rows.values()),
                          sum(bool(r["omittedOptionalLinks"]) for r in rows.values())]
    if expected_omissions != [103, 47]:
        errors.append(f"cohort omission totals differ: {expected_omissions}")
    receipt = None
    if ledger:
        receipt, acceptance = load_at(revision, RECEIPT), load_at(revision, ACCEPTANCE)
        errors += check_acceptance(receipt, rows, acceptance)
        accepted_head = receipt["acceptanceRevision"]
        if git("rev-parse", "--verify", accepted_head + "^{commit}").decode().strip() != accepted_head:
            errors.append("acceptance revision is not an immutable commit")
        for p in [*RUNTIME, DECISIONS]:
            if git("rev-parse", f"{accepted_head}:{p}") != git("rev-parse", f"{revision}:{p}"):
                errors.append(f"{p}: differs from learner-accepted bytes")
        current_ledger = load_at(revision, TRACKING)
        errors += check_ledger(load_at(BASE, TRACKING), current_ledger, rows, receipt)
        totals = [sum(len(r.get("omittedOptionalLinks", [])) for r in current_ledger["records"]),
                  sum(bool(r.get("omittedOptionalLinks")) for r in current_ledger["records"])]
        if totals != [814, 516]:
            errors.append(f"whole-ledger omission totals differ: {totals}")
    return {"revision": revision, "base": BASE, "source": SOURCE, "decisionsRevision": full,
            "verifiedLedger": ledger and not errors, "records": rows, "errors": errors}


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
        parser.exit(2, f"W38 proof failed: {ascii(str(exc))}\n")
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=1) + "\n",
                               encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in report.items() if k != "records"} |
                     {"objects": len(report["records"])}, ensure_ascii=True))
    raise SystemExit(int(bool(report["errors"])))


if __name__ == "__main__":
    main()
