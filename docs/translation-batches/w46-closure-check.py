"""Verify exact W46 runtime and independent review; no semantic, device or release verdict."""
import argparse
import json
from pathlib import Path
import re
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
I = runpy.run_path(str(HERE / "w46-intake.py"))
W40 = runpy.run_path(str(HERE / "w40-closure-check.py"))
W38, W36 = W40["W38"], W40["W36"]
BASE, SOURCE, PRIOR, CARDS, KANJI, STROKES, RUNTIME = (
    I[k] for k in ("BASE", "SOURCE", "PRIOR", "CARDS", "KANJI", "STROKES", "RUNTIME"))
git, digest, lf, load = (I[k] for k in ("git", "digest", "lf", "load"))
stroke = W40["stroke"]
HASHES, expected_ledger = W38["HASHES"], W38["expected_ledger"]
INTAKE = "docs/translation-batches/w46-intake.json"
INTAKE_HASH = "6870f7fa31da1234f5f65db1a9f7e67919b8db4ffe14a0c25baa503d8b773634"
DECISIONS = "docs/translation-batches/w46-author-decisions.json"
RECEIPT = "docs/translation-batches/w46-reviewed-source.json"
ACCEPTANCE = "docs/translation-batches/w46-learner-acceptance.json"
REVIEW_REPORT_COMMIT = "5e1f05c6607b8aaae60e859e7fbf599d752c787e"
ARTIFACTS = {INTAKE, DECISIONS, RECEIPT, ACCEPTANCE} | {
    f"docs/translation-batches/{name}" for name in (
        "w46-adoption-verification-001.json",
        "w46-author-reading-provenance-001.json",
        "w46-closure-check.py",
        "w46-controller-delta-read-provenance-002.json",
        "w46-controller-learner-read-provenance-001.json",
        "w46-controller-preflight-001.json",
        "w46-controller-read-provenance-001.json",
        "w46-intake.py",
        "w46-learner-coverage-001.json",
        "w46-learner-recheck-002-coverage.json",
        "w46-learner-recheck-002-result.json",
        "w46-learner-recheck-002.md",
        "w46-learner-result-001.json",
        "w46-learner-review-001.md",
        "w46-reconciliation.md",
        "w46-technical-evidence-001.json",
        "w46-technical-recheck-002-evidence.json",
        "w46-technical-recheck-002.md",
        "w46-technical-resolution-001.json",
        "w46-technical-review-001.md",
        "w46-tooling-contract.md",
    )
}
# Exact parent-approved values only; each entry binds position and independent evidence.
GUARD_AMENDMENTS = {
    "kanji/秀.md": [{
        "value": "勝",
        "position": 8,
        "review": "docs/translation-batches/w46-learner-result-001.json",
        "reviewRawSha256": "c148c1828c6f218c4f3d41683f531c6c2699ab47b903c8d89e228d2e71e74ee6",
        "reason": "Risk: превосходить in the accepted title of 勝 fits the taught 秀でる surpass/superior sense; 秀 has the title выдающийся; превосходный.",
        "confidence": "medium",
        "qualification": "Parent-approved conservative direct answer protection, not Japanese equivalence; ordinary quiz incidence and runtime presentation were not tested.",
    }],
}


def guard_evidence_errors(read):
    reviews = {(a["review"], a["reviewRawSha256"]) for values in GUARD_AMENDMENTS.values() for a in values}
    return [f"{review}: Russian guard evidence differs from the approved publication bytes"
            for review, expected in sorted(reviews)
            if (data := read(review)) is None or digest(data) != expected]


def word_replay(path, base, sites):
    lines = base.decode().splitlines(keepends=True)
    occupied = set()
    for site in sites:
        line, column, char = site["baseLine"], site["columnOneBased"], site["character"]
        if (not 1 <= line <= len(lines) or lines[line-1].rstrip("\r\n") != site["baseLineText"]
                or len(char) != 1 or not 1 <= column <= len(site["baseLineText"])
                or lines[line-1][column-1] != char or (line, column) in occupied):
            raise ValueError(f"{path}: frozen wrapper site no longer matches")
        if any(a <= column-1 < b for a, b in (m.span() for m in W40["PROTECTED"].finditer(lines[line-1]))):
            raise ValueError(f"{path}: wrapper would alter an existing link, image or code span")
        occupied.add((line, column))
    for site in sorted(sites, key=lambda s: (s["baseLine"], s["columnOneBased"]), reverse=True):
        index, column, char = site["baseLine"]-1, site["columnOneBased"]-1, site["character"]
        lines[index] = lines[index][:column] + f"[{char}](../kanji/{char}.md)" + lines[index][column+1:]
    return "".join(lines).encode()


def word_errors(path, base, data, sites):
    return [] if data == word_replay(path, base, sites) else [f"{path}: differs from exact frozen wrapper replay"]


def check_word(path, accepted, target, base, data, present, sites):
    errors = word_errors(path, base, data, sites)
    # The legacy matcher needs a layout-only projection, not altered candidate bytes.
    projected = data.replace("\n（".encode(), "\n （".encode()).replace("\n  - Чтение: ".encode(), b"\n  ")
    checks, row = W36["check_card"](path, accepted, target, base, projected, present, {})
    row.update(ruRawSha256=digest(data), ruSha256=digest(lf(data)), changed=data != base)
    return errors + checks, row


def new_card(path, source, data, present):
    errors, row = W36["check_markdown"](path, b"", source, b"", data, present, {})
    expected, actual = (I["metadata"](value).copy() for value in (source, data))
    expected.pop("title", None)
    title = actual.pop("title", None)
    if not isinstance(title, str) or not re.search(r"[А-Яа-яЁё]", title) or re.search(r"[A-Za-z]", title):
        errors.append(f"{path}: expected a Russian title")
    if "quiz_exclusions" in expected:
        expected["quiz_exclusions"] = [v for v in expected["quiz_exclusions"]
                                        if v not in row["omittedQuizExclusions"]]
    amendments = GUARD_AMENDMENTS.get(path, [])
    for amendment in amendments:
        guards, value = expected.get("quiz_exclusions", []), amendment["value"]
        if (len(guards) != amendment["position"] or value in guards
                or f"kanji/{value}.md" not in present or value in expected.get("distractors", [])):
            errors.append(f"{path}: Russian guard {value} no longer fits its approved position or target")
        else:
            expected["quiz_exclusions"] = [*guards, value]
    if amendments:
        row["activeRussianGuardAmendments"] = amendments
    for field, omitted in row["omittedQuizReadings"].items():
        expected[field] = [v for v in expected[field] if v not in omitted]
    if actual != expected:
        errors.append(f"{path}: metadata differs from ordered presence-filtered target")
    if any(f"kanji/{v}.md" not in present for v in actual.get("distractors", [])):
        errors.append(f"{path}: required distractor missing")
    body = I["W36"]["body"](data).decode()
    if re.search(r"\b(?:this card|linked (?:above|below)|same batch)\b|карточк\w*[^\n.!?]{0,80}"
                 r"(?:пока нет|доступн|по ссылке|в этой партии)|(?:по ссылке|ссылк[аи]) (?:выше|ниже)", body, re.I):
        errors.append(f"{path}: presence-dependent learner wording")
    return errors, row


def disposition_errors(path, hunks, decision, new):
    ordinary = {k: v for k, v in decision.items() if not new or k != "titleSelfCheck"}
    errors = W38["check_disposition"](path, hunks, ordinary, new)
    if new and (not isinstance(decision.get("titleSelfCheck"), str) or not decision["titleSelfCheck"].strip()):
        errors.append(f"{path}: author title self-check missing")
    return errors


def ledger_errors(base, current, rows, receipt):
    for path in rows:
        notes = receipt.get("records", {}).get(path, {}).get("adaptations")
        if not isinstance(notes, list) or not notes or any(not isinstance(n, str) or not n.startswith("W46") for n in notes):
            return [f"{path}: missing W46 adaptation"]
    return [] if current == expected_ledger(base, rows, receipt) else [
        "tracking differs from exact W46-only history-preserving update"]


def acceptance_errors(base, rows, receipt, acceptance, independent):
    errors = []
    if acceptance != independent:
        errors.append("acceptance differs from the independently pinned learner disposition")
    if receipt.get("authority") != {"checkpointReady": False, "checkpointAuthority": None,
                                    "deviceMediaReleaseOrOrdinaryActivationApproval": False}:
        errors.append("receipt must not grant checkpoint, device, media, release or activation authority")
    if receipt.get("sourceCommit") != SOURCE or receipt.get("publishedBaseline") != base:
        errors.append("receipt source or published baseline differs")
    if not {RECEIPT, ACCEPTANCE} <= set(receipt.get("reviewEvidence", [])):
        errors.append("receipt must cite itself and independent acceptance")
    for key in ("acceptedRevision", "decisionsRevision"):
        value = independent.get(key, "")
        receipt_key = "acceptanceRevision" if key == "acceptedRevision" else key
        if not re.fullmatch(r"[a-f0-9]{40}", value) or receipt.get(receipt_key) != value:
            errors.append(f"receipt {receipt_key} differs from independent review")
    for key, receipt_key in (("reviewerSessionId", "reviewerSessionId"), ("verdict", "verdict"),
                             ("verdicts", "learnerFacets"), ("findingDispositions", "findingDispositions"),
                             ("qualifications", "qualifications")):
        if receipt.get(receipt_key) != independent.get(key):
            errors.append(f"receipt {receipt_key} contradicts the independent disposition")
    if not independent.get("reviewerSessionId") or independent.get("verdict") not in ("accepted", "accepted-qualified"):
        errors.append("independent learner acceptance missing")
    if (sorted(independent.get("reviewedPaths", [])) != sorted(p for p in rows if p.endswith(".md"))
            or independent.get("verifiedAssets") != {
                p: row["ruRawSha256"] for p, row in rows.items() if p.startswith("strokes/")}):
        errors.append("66-card learner or 34-asset mechanical scope differs")
    records = receipt.get("records", {})
    if set(records) != set(rows) or any(records.get(p, {}).get(k) != row[k]
                                       for p, row in rows.items() for k in HASHES):
        errors.append("receipt runtime identities differ")
    return errors


def allowed(path, ledger):
    if path in RUNTIME or path == "tools/test_w46_closure.py" or path in ARTIFACTS:
        return True
    return ledger and path in (I["TRACKING"], I["PROGRESS"], "manifest.json")


def audit(revision, decisions_revision, base=BASE, ledger=False):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    I["full"](decisions_revision)
    I["full"](base)
    git("merge-base", "--is-ancestor", base, revision)
    if ledger and base.encode() not in git("rev-list", "--first-parent", "origin/main").splitlines():
        raise ValueError("adoption requires an actual main first-parent baseline")
    frozen = git("cat-file", "blob", revision + ":" + INTAKE)
    if INTAKE_HASH is None or digest(frozen) != INTAKE_HASH:
        raise ValueError("candidate intake differs from the pinned W46 freeze")
    measured = I["build"](base)
    if measured["records"] != json.loads(frozen)["records"]:
        raise ValueError("baseline cohort hashes, omissions or link expectations changed; remeasure")
    decisions = load(decisions_revision, DECISIONS)
    if git("rev-parse", decisions_revision + ":" + DECISIONS) != git("rev-parse", revision + ":" + DECISIONS):
        raise ValueError("candidate author decisions differ from bound bytes")
    if (decisions.get("batch"), decisions.get("base"), decisions.get("source")) != ("W46", BASE, SOURCE):
        raise ValueError("author decisions not bound to initial W46 freeze")
    if set(decisions.get("cards", {})) != CARDS:
        raise ValueError("author decisions must cover all 66 cards")
    orig, src, prior, now = (I["W13"]["tree"](r) for r in (base, SOURCE, PRIOR, revision))
    if not I["W44"] <= orig.keys():
        raise ValueError("candidate proof requires a real W44-containing baseline, not the intake overlay")
    errors, rows = [], {}
    if now.keys() != orig.keys() | KANJI | STROKES:
        errors.append("runtime inventory differs from 34 kanji and 34 stroke additions")
    changed = set(git("diff", "--name-only", "--no-renames", "-z", base, revision).decode().split("\0")) - {""}
    errors.extend(f"{p}: out of scope" for p in sorted(changed) if not allowed(p, ledger))
    if not RUNTIME <= changed:
        errors.append(f"missing W46 runtime deltas: {sorted(RUNTIME - changed)}")
    for path in sorted(RUNTIME):
        if path not in now:
            errors.append(f"{path}: candidate missing")
            continue
        if path in STROKES:
            checks, row = stroke(path, src[path], now[path])
        elif path in KANJI:
            checks, row = new_card(path, src[path], now[path], now.keys())
        else:
            checks, row = check_word(path, prior[path], src[path], orig[path], now[path], now.keys(),
                                     measured["records"][path]["wrapperSites"])
        if path in CARDS:
            checks += disposition_errors(path, measured["records"][path]["sourceHunks"],
                                          decisions["cards"][path], path in KANJI)
        rows[path] = row
        errors += checks
    errors += guard_evidence_errors(
        lambda review: git("cat-file", "blob", f"{revision}:{review}") if review in git(
            "ls-tree", "-r", "--name-only", revision, "--", review).decode().splitlines() else None)
    if ledger:
        if REVIEW_REPORT_COMMIT is None:
            raise ValueError("independent learner report is not pinned; adoption is not authorized by this proof")
        I["full"](REVIEW_REPORT_COMMIT)
        receipt, acceptance = load(revision, RECEIPT), load(revision, ACCEPTANCE)
        independent = load(REVIEW_REPORT_COMMIT, ACCEPTANCE)
        errors += acceptance_errors(base, rows, receipt, acceptance, independent)
        if receipt.get("reviewReportCommit") != REVIEW_REPORT_COMMIT:
            errors.append("receipt independent report commit differs")
        if decisions_revision != independent["decisionsRevision"]:
            errors.append("supplied decisions revision differs from independent review")
        for path in (ACCEPTANCE, *(f"docs/translation-batches/{independent[k]}"
                                   for k in ("report", "coverage", "evidence"))):
            if (path not in receipt.get("reviewEvidence", [])
                    or git("rev-parse", revision + ":" + path) != git("rev-parse", REVIEW_REPORT_COMMIT + ":" + path)):
                errors.append(f"{path}: missing or changed independent artifact")
        accepted = I["full"](independent["acceptedRevision"])
        for path in sorted(RUNTIME | {DECISIONS}):
            if git("rev-parse", accepted + ":" + path) != git("rev-parse", revision + ":" + path):
                errors.append(f"{path}: differs from independently accepted bytes")
        current = load(revision, I["TRACKING"])
        errors += ledger_errors(load(base, I["TRACKING"]), current, rows, receipt)
        for key, counts in measured["omissions"].items():
            if counts["after"] != I["totals"](current["records"], key):
                errors.append(f"whole-ledger {key} totals differ")
    return {"base": base, "revision": revision, "decisionsRevision": decisions_revision, "source": SOURCE,
            "records": rows, "omissions": measured["omissions"], "verifiedLedger": ledger and not errors, "errors": errors}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--base", default=BASE)
    parser.add_argument("--decisions-revision", required=True)
    parser.add_argument("--ledger", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        report = audit(args.revision, args.decisions_revision, args.base, args.ledger)
    except (ValueError, KeyError, subprocess.CalledProcessError) as exc:
        parser.exit(2, f"W46 proof failed: {ascii(str(exc))}\n")
    if args.output:
        I["write"](args.output, report)
    print(json.dumps({k: v for k, v in report.items() if k != "records"} | {"objects": len(report["records"])}))
    raise SystemExit(int(bool(report["errors"])))
