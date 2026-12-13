"""Verify exact W48 runtime and independent review; no semantic, device or release verdict."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
I = runpy.run_path(str(HERE / "w48-intake.py"))
W44 = runpy.run_path(str(HERE / "w44-closure-check.py"))
W40, W38, W36 = (W44[key] for key in ("W40", "W38", "W36"))
BASE, SOURCE, PRIOR, CARDS, KANJI, STROKES, RUNTIME = (
    I[key] for key in ("BASE", "SOURCE", "PRIOR", "CARDS", "KANJI", "STROKES", "RUNTIME"))
git, digest, lf, load = (I[key] for key in ("git", "digest", "lf", "load"))
stroke = W40["stroke"]
word_replay, word_errors, check_word, disposition_errors = (
    W44[key] for key in ("word_replay", "word_errors", "check_word", "disposition_errors"))
HASHES, expected_ledger = W38["HASHES"], W38["expected_ledger"]
INTAKE = "docs/translation-batches/w48-intake.json"
INTAKE_HASH = "8041ea68e89248c62356fafc3599a59780bea48eaba1363c87f12e3c24ddc45e"
DECISIONS = "docs/translation-batches/w48-author-decisions.json"
RECEIPT = "docs/translation-batches/w48-reviewed-source.json"
ACCEPTANCE = "docs/translation-batches/w48-learner-acceptance.json"
REVIEW_REPORT_COMMIT = "c6f261f9200cd0455d4eeb00bd7eeda38bed566a"
ARTIFACTS = {INTAKE, DECISIONS, RECEIPT, ACCEPTANCE} | {
    f"docs/translation-batches/{name}" for name in (
        "w48-adoption-verification-001.json",
        "w48-adoption-verification-002.json",
        "w48-closure-check.py",
        "w48-controller-author-launch-001.json",
        "w48-controller-delta-read-provenance-002.json",
        "w48-controller-learner-read-provenance-001.json",
        "w48-controller-preflight-001.json",
        "w48-controller-read-provenance-001.json",
        "w48-intake.py",
        "w48-learner-coverage-001.json",
        "w48-learner-recheck-002-coverage.json",
        "w48-learner-recheck-002-result.json",
        "w48-learner-recheck-002.md",
        "w48-learner-result-001.json",
        "w48-learner-review-001.md",
        "w48-reconciliation.md",
        "w48-technical-evidence-001.json",
        "w48-technical-recheck-002-evidence.json",
        "w48-technical-recheck-002.md",
        "w48-technical-resolution-001.json",
        "w48-technical-review-001.md",
        "w48-tooling-contract.md",
    )
}
# Exact parent-approved values only; each entry binds position and independent evidence.
_REVIEW = {
    "review": "docs/translation-batches/w48-learner-result-001.json",
    "reviewRawSha256": "fc11af76352c7fdabcbbdad0b42e0ba994f789c6c74de44d92090e529da39b26",
}
_QUALIFICATION = ("Parent-approved conservative direct Russian-answer protection, not Japanese equivalence; "
                  "ordinary quiz incidence and runtime presentation were not tested.")
GUARD_AMENDMENTS = {
    "kanji/譲.md": [_REVIEW | {
        "value": "渡", "position": 14, "finding": "F1", "confidence": "high",
        "reason": "Identical Russian answer передавать: 譲 передавать другому; уступать and 渡 пересекать; передавать.",
        "qualification": _QUALIFICATION,
    }],
    "kanji/豪.md": [_REVIEW | {
        "value": "英", "position": 9, "finding": "F2", "confidence": "medium-high",
        "reason": "Near-synonymous Russian answers: 豪 мощный; незаурядный and 英 английский; выдающийся.",
        "qualification": _QUALIFICATION,
    }, _REVIEW | {
        "value": "優", "position": 10, "finding": "F3", "confidence": "medium",
        "reason": "Overlapping Russian quality answers: 豪 мощный; незаурядный and 優 мягкий; превосходный.",
        "qualification": _QUALIFICATION,
    }],
}
# W10's example pattern also matches this English source explanation; it is not a Japanese example/reading pair.
EXAMPLE_PARSE_QUALIFICATIONS = {
    "kanji/躍.md": [("跳 (“hop; spring up”): Kanjipedia gives 跳 the second sense おどる。おどりあがる。",
                     "with おどる outside the Joyo table")],
}
JAPANESE_RUN = re.compile(r"[\u3005\u3040-\u30ff\u3400-\u9fff]+")


def example_parse_errors(path, source, data):
    unwrapped = I["W36"]["unwrapped"]
    text, candidate = (unwrapped(value).decode() for value in (source, data))
    parsed = set(I["W10"]["PAREN_EXAMPLE"].findall(text) + I["W10"]["LINE_EXAMPLE"].findall(text))
    lines = [Counter(JAPANESE_RUN.findall(line)) for line in candidate.splitlines()]
    errors = []
    for sentence, reading in EXAMPLE_PARSE_QUALIFICATIONS.get(path, []):
        owners = [line for line in text.splitlines() if sentence in line]
        if (sentence, reading) not in parsed or len(owners) != 1:
            errors.append(f"{path}: stale example-parse qualification")
        elif not any(Counter(JAPANESE_RUN.findall(owners[0])) <= line for line in lines):
            errors.append(f"{path}: Japanese runs of the qualified source line are not kept on one line")
    return errors


def guard_evidence_errors(read):
    reviews = {(entry["review"], entry["reviewRawSha256"])
               for values in GUARD_AMENDMENTS.values() for entry in values}
    return [f"{review}: Russian guard evidence differs from the approved publication bytes"
            for review, expected in sorted(reviews)
            if (data := read(review)) is None or digest(data) != expected]


def new_card(path, source, data, present):
    qualified = EXAMPLE_PARSE_QUALIFICATIONS.get(path, [])
    decision = {"japaneseOmissions": [{"text": sentence, "reason": "W10 false example parse"}
                                      for sentence, _ in qualified]} if qualified else {}
    errors, row = W36["check_markdown"](path, b"", source, b"", data, present, decision)
    errors += example_parse_errors(path, source, data)
    row["overrides"] = []
    if qualified:
        row["exampleParseQualifications"] = [{"sentence": sentence, "reading": reading}
                                             for sentence, reading in qualified]
    expected, actual = (I["metadata"](value).copy() for value in (source, data))
    expected.pop("title", None)
    title = actual.pop("title", None)
    if not isinstance(title, str) or not re.search(r"[А-Яа-яЁё]", title) or re.search(r"[A-Za-z]", title):
        errors.append(f"{path}: expected a Russian title")
    if "quiz_exclusions" in expected:
        expected["quiz_exclusions"] = [value for value in expected["quiz_exclusions"]
                                        if value not in row["omittedQuizExclusions"]]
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
        expected[field] = [value for value in expected[field] if value not in omitted]
    if actual != expected:
        errors.append(f"{path}: metadata differs from ordered presence-filtered target")
    if any(f"kanji/{value}.md" not in present for value in actual.get("distractors", [])):
        errors.append(f"{path}: required distractor missing")
    body = I["W36"]["body"](data).decode()
    if re.search(r"\b(?:this card|linked (?:above|below)|same batch)\b|карточк\w*[^\n.!?]{0,80}"
                 r"(?:пока нет|доступн|по ссылке|в этой партии)|(?:по ссылке|ссылк[аи]) (?:выше|ниже)", body, re.I):
        errors.append(f"{path}: presence-dependent learner wording")
    return errors, row


def ledger_errors(base, current, rows, receipt):
    for path in rows:
        notes = receipt.get("records", {}).get(path, {}).get("adaptations")
        if not isinstance(notes, list) or not notes or any(not isinstance(note, str) or not note.startswith("W48")
                                                         for note in notes):
            return [f"{path}: missing W48 adaptation"]
    return [] if current == expected_ledger(base, rows, receipt) else [
        "tracking differs from exact W48-only history-preserving update"]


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
    if (sorted(independent.get("reviewedPaths", [])) != sorted(path for path in rows if path.endswith(".md"))
            or independent.get("verifiedAssets") != {
                path: row["ruRawSha256"] for path, row in rows.items() if path.startswith("strokes/")}):
        errors.append("66-card learner or 34-asset mechanical scope differs")
    records = receipt.get("records", {})
    if set(records) != set(rows) or any(records.get(path, {}).get(key) != row[key]
                                       for path, row in rows.items() for key in HASHES):
        errors.append("receipt runtime identities differ")
    return errors


def allowed(path, ledger):
    if path in RUNTIME or path == "tools/test_w48_closure.py" or path in ARTIFACTS:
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
        raise ValueError("candidate intake differs from the pinned W48 freeze")
    measured = I["build"](base)
    if measured["records"] != json.loads(frozen)["records"]:
        raise ValueError("baseline cohort hashes, omissions or link expectations changed; remeasure")
    decisions = load(decisions_revision, DECISIONS)
    if git("rev-parse", decisions_revision + ":" + DECISIONS) != git("rev-parse", revision + ":" + DECISIONS):
        raise ValueError("candidate author decisions differ from bound bytes")
    if (decisions.get("batch"), decisions.get("base"), decisions.get("source")) != ("W48", BASE, SOURCE):
        raise ValueError("author decisions not bound to initial W48 freeze")
    if set(decisions.get("cards", {})) != CARDS:
        raise ValueError("author decisions must cover all 66 cards")
    orig, src, prior, now = (I["W13"]["tree"](rev) for rev in (base, SOURCE, PRIOR, revision))
    if not I["W46"] <= orig.keys():
        raise ValueError("candidate proof requires a real W46-containing baseline, not the intake overlay")
    errors, rows = [], {}
    if now.keys() != orig.keys() | KANJI | STROKES:
        errors.append("runtime inventory differs from 34 kanji and 34 stroke additions")
    changed = set(git("diff", "--name-only", "--no-renames", "-z", base, revision).decode().split("\0")) - {""}
    errors.extend(f"{path}: out of scope" for path in sorted(changed) if not allowed(path, ledger))
    if not RUNTIME <= changed:
        errors.append(f"missing W48 runtime deltas: {sorted(RUNTIME - changed)}")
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
        for path in (ACCEPTANCE, *(f"docs/translation-batches/{independent[key]}"
                                   for key in ("report", "coverage", "evidence"))):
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
        parser.exit(2, f"W48 proof failed: {ascii(str(exc))}\n")
    if args.output:
        I["write"](args.output, report)
    print(json.dumps({key: value for key, value in report.items() if key != "records"} | {"objects": len(report["records"])}))
    raise SystemExit(int(bool(report["errors"])))
