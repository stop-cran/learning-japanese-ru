"""W54 immutable runtime/ledger proof; not a semantic, device or release verdict."""
import argparse
import json
from pathlib import Path
import re
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
I = runpy.run_path(str(HERE / "w54-intake.py"))
W50 = runpy.run_path(str(HERE / "w50-closure-check.py"))
W36, W38 = W50["W36"], W50["W38"]
BASE, SOURCE, CARDS, NEW, OWNERS, KANJI, STROKES, RUNTIME, UNCHANGED = (
    I[key] for key in ("BASE", "SOURCE", "CARDS", "NEW", "OWNERS", "KANJI", "STROKES", "RUNTIME", "UNCHANGED"))
git, digest, lf, load = (I[key] for key in ("git", "digest", "lf", "load"))
snapshot_object = I["snapshot_object"]
HASHES, expected_ledger = W50["HASHES"], W50["expected_ledger"]
INTAKE = "docs/translation-batches/w54-intake.json"
INTAKE_HASH = "42971a5de628b11fcdc6e249e3a2792a42e4e7de5a18958868396c8ffe06d82c"
DECISIONS = "docs/translation-batches/w54-author-decisions.json"
RECEIPT = "docs/translation-batches/w54-reviewed-source.json"
ACCEPTANCE = "docs/translation-batches/w54-learner-acceptance.json"
REVIEW_REPORT_COMMIT = "f08759589f95bff3c6087f954e16da32fa6cacf7"


def _guard(value, position, section, index, confidence="high"):
    return {
        "value": value, "position": position,
        "review": "docs/translation-batches/w54-learner-result-001.json",
        "reviewRawSha256": "1b47dbfce80f374e93d3862814d94ff3cd9e57c0c2066f5a36f0d62387ab5b13",
        "findingSection": section, "findingIndex": index, "confidence": confidence,
        "approvalSourceToolCallId": "toolu_01UqwPvYHDcuyKkpj1GKQBjP",
        "reason": "Direct Russian displayed-answer protection; exact labels, sense evidence and limits "
                  "are in the bound independent row. This does not assert Japanese synonymy.",
    }


GUARD_AMENDMENTS = {
    "kanji/併.md": [_guard("組", 10, "pointers", 0)],
    "kanji/侍.md": [_guard("奉", 5, "pointers", 1), _guard("奴", 6, "independentFindings", 0)],
    "kanji/俗.md": [_guard("慣", 1, "pointers", 2)],
    "kanji/嘱.md": [_guard("願", 5, "pointers", 3)],
    "kanji/寡.md": [_guard("乏", 1, "independentFindings", 1)],
    "kanji/岐.md": [_guard("支", 2, "pointers", 4)],
    "kanji/廃.md": [_guard("停", 3, "pointers", 5)],
    "kanji/沼.md": [_guard("泥", 2, "independentFindings", 2)],
    "kanji/爽.md": [_guard("冴", 8, "pointers", 6)],
    "kanji/竜.md": [_guard("蛇", 1, "pointers", 9)],
    "kanji/訳.md": [_guard("意", 0, "pointers", 7), _guard("説", 1, "pointers", 8),
                   _guard("因", 2, "independentFindings", 3), _guard("由", 3, "independentFindings", 4)],
    "words/分岐.md": [_guard("相違", 2, "independentFindings", 5, "medium-high")],
    "words/委嘱.md": [_guard("頼む", 2, "pointers", 10, "medium-high")],
    "words/指摘.md": [_guard("指定", 2, "pointers", 11), _guard("注意", 3, "pointers", 12)],
    "words/摘む.md": [_guard("採る", 3, "pointers", 13)],
}
ARTIFACTS = {INTAKE, DECISIONS, RECEIPT, ACCEPTANCE} | {
    f"docs/translation-batches/w54-{name}" for name in """
intake.py closure-check.py tooling-contract.md reconciliation.md controller-preflight-001.json
controller-author-launch-001.json author-reading-provenance-001.json controller-read-provenance-001.json
controller-learner-read-provenance-001.json controller-delta-read-provenance-002.json
guard-fix-verification-001.json formal-handoff.json learner-acceptance-proposal-002.json
learner-review-001.md learner-coverage-001.json learner-result-001.json
learner-recheck-002.md learner-recheck-002-coverage.json learner-recheck-002-result.json
adoption-verification-001.json technical-review-001.md technical-evidence-001.json
technical-resolution-001.json technical-recheck-002.md technical-recheck-002-evidence.json
""".split()}
ru_hunks, title_index, title_errors, title_duplicates = (
    W50[key] for key in ("ru_hunks", "title_index", "title_errors", "title_duplicates"))


def guard_evidence_errors(read):
    reviews = {(entry["review"], entry["reviewRawSha256"])
               for values in GUARD_AMENDMENTS.values() for entry in values}
    return [f"{review}: Russian guard evidence differs from the approved bytes"
            for review, expected in sorted(reviews)
            if (data := read(review)) is None or digest(data) != expected]


def guard_finding_errors(read):
    reports = {}
    for review in sorted({entry["review"] for values in GUARD_AMENDMENTS.values() for entry in values}):
        try:
            result = json.loads(read(review) or b"{}")
        except ValueError:
            result = {}
        reports[review] = result if isinstance(result, dict) else {}
    errors = []
    for path, entries in sorted(GUARD_AMENDMENTS.items()):
        for entry in entries:
            section, index = entry.get("findingSection"), entry.get("findingIndex")
            rows = reports[entry["review"]].get(section, [])
            row = (rows[index] if isinstance(rows, list) and type(index) is int
                   and 0 <= index < len(rows) else {})
            target = f"{path.split('/')[0]}/{entry['value']}.md"
            if (section not in ("pointers", "independentFindings") or not isinstance(row, dict)
                    or (row.get("owner"), row.get("target"), row.get("confidence"))
                    != (path, target, entry.get("confidence"))
                    or section == "pointers" and row.get("disposition") != "accept"):
                errors.append(f"{path}: Russian guard {entry['value']} finding or confidence differs "
                              "from independent review")
    return errors


def mechanical_replay(path, base, record):
    data = W50["replay"](path, base, record.get("wrapperSites", []))
    lines = data.decode().splitlines(keepends=True)
    touched = set()
    for edit in record.get("metadataEdits", []):
        index = edit["baseLine"] - 1
        if (index in touched or not 0 <= index < len(lines)
                or lines[index].rstrip("\r\n") != edit["before"]
                or not edit["before"].startswith("quiz_exclusions: ")
                or not edit["after"].startswith("quiz_exclusions: ")
                or "\n" in edit["after"] or "\r" in edit["after"]):
            raise ValueError(f"{path}: frozen metadata restoration no longer matches")
        ending = lines[index][len(edit["before"]):]
        lines[index] = edit["after"] + ending
        touched.add(index)
    return "".join(lines).encode()


def check_existing(path, accepted, target, base, data, present, record):
    override = {}
    if path in I["PRESERVATION"]:
        I["link_expectations"](path, accepted, target, base, present)
        entry = I["PRESERVATION"][path]
        override = {"links": {entry["destination"]: {"count": entry["count"], "reason": entry["reason"]}}}
    checks, row = W36["check_card"](path, accepted, target, base, W50["projected"](data), present, override)
    row.update(ruRawSha256=digest(data), ruSha256=digest(lf(data)), changed=data != base)
    if path in UNCHANGED or record["class"] in ("link-only", "inbound-only"):
        if data != mechanical_replay(path, base, record):
            checks.append(f"{path}: differs from exact frozen mechanical replay")
    else:
        row["ruHunks"] = ru_hunks(base, data)
        checks += W50["presence_errors"](path, base, data)
        if data == base:
            checks.append(f"{path}: source prose delta was not translated")
    return checks, row


def new_card(path, source, data, present):
    errors, row = W36["check_markdown"](path, b"", source, b"", data, present, {})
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
        if (len(guards) != amendment["position"] or value in guards or value == Path(path).stem
                or f"{path.split('/')[0]}/{value}.md" not in present
                or value in expected.get("distractors", [])):
            errors.append(f"{path}: Russian guard {value} no longer fits its approved position or target")
        else:
            expected["quiz_exclusions"] = [*guards, value]
    if amendments:
        row["activeRussianGuardAmendments"] = amendments
    for field, omitted in row["omittedQuizReadings"].items():
        expected[field] = [value for value in expected[field] if value not in omitted]
    if actual != expected:
        errors.append(f"{path}: metadata differs from ordered presence-filtered target")
    required = actual.get("distractors", []) + (actual.get("kanji", []) if path.startswith("words/") else [])
    if any(f"kanji/{value}.md" not in present for value in required):
        errors.append(f"{path}: required distractor or word kanji missing")
    if W50["NEW_CARD_PRESENCE"].search(I["W36"]["body"](data).decode()):
        errors.append(f"{path}: presence-dependent learner wording")
    return errors, row


def disposition_errors(path, record, decision, row):
    kind = "new" if record["class"] == "new-prose" else record["class"]
    if path in UNCHANGED:
        kind = "link-only"
    return W50["disposition_errors"](
        path, record["sourceHunks"], decision, kind, row.get("ruHunks", ()),
        path in {"words/さわやか.md", "words/なぐる.md"})


def ledger_errors(base, current, rows, receipt):
    for path in rows:
        notes = receipt.get("records", {}).get(path, {}).get("adaptations")
        if not isinstance(notes, list) or not notes or any(
                not isinstance(note, str) or not note.startswith("W54") for note in notes):
            return [f"{path}: missing W54 adaptation"]
    return [] if current == expected_ledger(base, rows, receipt) else [
        "tracking differs from exact W54-only history-preserving update"]


def acceptance_errors(base, rows, receipt, acceptance, independent):
    errors = []
    if acceptance != independent:
        errors.append("acceptance differs from independently pinned learner disposition")
    if receipt.get("authority") != {"checkpointReady": False, "checkpointAuthority": None,
                                    "deviceMediaReleaseOrOrdinaryActivationApproval": False}:
        errors.append("receipt must not grant checkpoint, device, media, release or activation authority")
    if receipt.get("sourceCommit") != SOURCE or receipt.get("publishedBaseline") != base:
        errors.append("receipt source or published baseline differs")
    if not {RECEIPT, ACCEPTANCE} <= set(receipt.get("reviewEvidence", [])):
        errors.append("receipt must cite itself and independent acceptance")
    for key, target_key in (("acceptedRevision", "acceptanceRevision"), ("decisionsRevision", "decisionsRevision")):
        value = independent.get(key, "")
        if not isinstance(value, str) or not re.fullmatch(r"[a-f0-9]{40}", value) or receipt.get(target_key) != value:
            errors.append(f"receipt {target_key} differs from independent review")
    for key, target_key in (("reviewerSessionId", "reviewerSessionId"), ("verdict", "verdict"),
                             ("verdicts", "learnerFacets"), ("findingDispositions", "findingDispositions"),
                             ("qualifications", "qualifications")):
        if receipt.get(target_key) != independent.get(key):
            errors.append(f"receipt {target_key} contradicts independent disposition")
    if not independent.get("reviewerSessionId") or independent.get("verdict") not in ("accepted", "accepted-qualified"):
        errors.append("independent learner acceptance missing")
    if (sorted(independent.get("reviewedPaths", [])) != sorted(CARDS)
            or independent.get("verifiedAssets") != {
                path: row["ruRawSha256"] for path, row in rows.items() if path in STROKES}):
        errors.append("79-lesson learner or 21-asset mechanical scope differs")
    records = receipt.get("records", {})
    if set(records) != set(rows) or any(records.get(path, {}).get(key) != row[key]
                                       for path, row in rows.items() for key in HASHES):
        errors.append("receipt runtime identities differ")
    return errors


def allowed(path, ledger):
    return (path in RUNTIME or path == "tools/test_w54_closure.py" or path in ARTIFACTS
            or ledger and path in (I["TRACKING"], I["PROGRESS"], "manifest.json"))


def audit(revision, decisions_revision, base=BASE, ledger=False):
    candidate, baseline = snapshot_object(revision), snapshot_object(base)
    snapshot_object(decisions_revision)
    if candidate["type"] == baseline["type"] == "commit":
        git("merge-base", "--is-ancestor", base, revision)
    if ledger:
        I["full"](base)
        if base.encode() not in git("rev-list", "--first-parent", "origin/main").splitlines():
            raise ValueError("adoption requires an actual main first-parent baseline")
    frozen = git("cat-file", "blob", revision + ":" + INTAKE)
    if INTAKE_HASH is None or digest(frozen) != INTAKE_HASH:
        raise ValueError("candidate intake differs from the approved W54 freeze")
    measured = I["build"](base)
    if measured["records"] != json.loads(frozen)["records"]:
        raise ValueError("cohort hashes, omissions or link expectations changed; remeasure before adoption")
    decisions = load(decisions_revision, DECISIONS)
    if git("rev-parse", decisions_revision + ":" + DECISIONS) != git("rev-parse", revision + ":" + DECISIONS):
        raise ValueError("candidate decisions differ from their bound bytes")
    if (decisions.get("batch"), decisions.get("base"), decisions.get("source")) != ("W54", BASE, SOURCE):
        raise ValueError("author decisions not bound to W54 freeze")
    if set(decisions.get("cards", {})) != CARDS:
        raise ValueError("author decisions must cover all 79 lessons")
    orig, src, now = (I["W13"]["tree"](rev) for rev in (base, SOURCE, revision))
    if not I["W52_SET"] <= orig.keys():
        raise ValueError("candidate proof requires a real W52-containing baseline, not the intake overlay")
    errors, rows = [], {}
    read = lambda path: git("cat-file", "blob", revision + ":" + path)
    errors += guard_evidence_errors(read) + guard_finding_errors(read)
    if now.keys() != orig.keys() | NEW | STROKES:
        errors.append("runtime inventory differs from 42 lesson and 21 stroke additions")
    changed = set(git("diff", "--name-only", "--no-renames", "-z", base, revision).decode().split("\0")) - {""}
    errors += [f"{path}: out of scope" for path in sorted(changed) if not allowed(path, ledger)]
    if (changed & RUNTIME) != RUNTIME - UNCHANGED:
        errors.append("runtime changes differ from the 87 planned changed paths and 13 byte-preserving rebinds")
    titles = title_index(now)
    for path in sorted(RUNTIME):
        if path not in now:
            errors.append(f"{path}: candidate missing")
            continue
        record = measured["records"][path]
        if path in STROKES:
            checks, row = W50["stroke"](path, src[path], now[path])
        elif path in NEW:
            checks, row = new_card(path, src[path], now[path], now.keys())
            checks += title_errors(path, titles)
            row["exactTitleDuplicates"] = title_duplicates(path, titles)
        else:
            accepted = git("cat-file", "blob", f"{record['accepted']['commit']}:{path}")
            checks, row = check_existing(path, accepted, src[path], orig[path], now[path], now.keys(), record)
        if path in CARDS:
            checks += disposition_errors(path, record, decisions["cards"][path], row)
        rows[path] = row
        errors += checks
    if ledger:
        if REVIEW_REPORT_COMMIT is None:
            raise ValueError("independent report is not pinned; adoption is not authorized by this proof")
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
        accepted = snapshot_object(independent["acceptedRevision"])["oid"]
        for path in sorted(RUNTIME | {DECISIONS}):
            if git("rev-parse", accepted + ":" + path) != git("rev-parse", revision + ":" + path):
                errors.append(f"{path}: differs from independently accepted bytes")
        current = load(revision, I["TRACKING"])
        errors += ledger_errors(load(base, I["TRACKING"]), current, rows, receipt)
        for key, counts in measured["omissions"].items():
            if counts["after"] != I["totals"](current["records"], key):
                errors.append(f"whole-ledger {key} totals differ")
    return {"base": base, "baselineSnapshot": baseline, "revision": revision, "candidateSnapshot": candidate,
            "decisionsRevision": decisions_revision, "source": SOURCE,
            "records": rows, "omissions": measured["omissions"], "verifiedLedger": ledger and not errors, "errors": errors}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default=git("rev-parse", "HEAD").decode().strip())
    parser.add_argument("--base", default=BASE)
    parser.add_argument("--decisions-revision", required=True)
    parser.add_argument("--ledger", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        report = audit(args.revision, args.decisions_revision, args.base, args.ledger)
    except (ValueError, KeyError, subprocess.CalledProcessError) as exc:
        parser.exit(2, f"W54 proof failed: {ascii(str(exc))}\n")
    if args.output:
        I["write"](args.output, report)
    print(json.dumps({key: value for key, value in report.items() if key != "records"} | {"objects": len(report["records"])}))
    raise SystemExit(int(bool(report["errors"])))
