"""Verify W42 against immutable inputs; no semantic, device or release verdict."""
import argparse
import json
from pathlib import Path
import re
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
I = runpy.run_path(str(HERE / "w42-intake.py"))
W40 = runpy.run_path(str(HERE / "w40-closure-check.py"))
W38, W36 = W40["W38"], W40["W36"]
BASE, SOURCE, PRIOR, CARDS, KANJI, STROKES, RUNTIME = (
    I[k] for k in ("BASE", "SOURCE", "PRIOR", "CARDS", "KANJI", "STROKES", "RUNTIME"))
git, digest, lf, load = (I[k] for k in ("git", "digest", "lf", "load"))
word_replay, word_errors, check_word, stroke = (
    W40[k] for k in ("word_replay", "word_errors", "check_word", "stroke"))
HASHES, expected_ledger = W38["HASHES"], W38["expected_ledger"]
INTAKE = "docs/translation-batches/w42-intake.json"
INTAKE_HASH = "6daadccd7184042cf937ac105352b1084fa0a1fb641a41db7f944fbcbc937f34"
DECISIONS = "docs/translation-batches/w42-author-decisions.json"
RECEIPT = "docs/translation-batches/w42-reviewed-source.json"
ACCEPTANCE = "docs/translation-batches/w42-learner-acceptance.json"
REVIEW_REPORT_COMMIT = "8026bfa4d11f3497fc89fcd4d2a84e51809fd03c"
GUARD_REVIEW = {
    "review": "docs/translation-batches/w42-learner-recheck-002-result.json",
    "reviewRawSha256": "359eb6da33b45b916b7bb1d881347c8f971c1df85fb8b108313c99592ffc4d44",
    "qualification": "Conservative Russian bare-answer protection, not Japanese equivalence; frequency and ordinary quiz incidence not measured.",
    "protectionScope": "Exact direct Russian answers only; no reverse or transitive expansion.",
}
GUARD_AMENDMENTS = {
    "kanji/姿.md": [
        {**GUARD_REVIEW, "value": "景", "position": 8, "confidence": "high",
         "reason": "Risk: bare вид fits the retained visible form/appearance of 姿."},
        {**GUARD_REVIEW, "value": "装", "position": 9, "confidence": "high",
         "reason": "Risk: наряд fits standalone 姿's independent dress/guise sense, not only 旅姿."},
        {**GUARD_REVIEW, "value": "服", "position": 10, "confidence": "high",
         "reason": "Risk: одежда fits the independently documented dress/guise noun sense of 姿."},
        {**GUARD_REVIEW, "value": "衣", "position": 11, "confidence": "high",
         "reason": "Risk: одежда/одеяние fits the independently documented dress/guise noun sense of 姿."},
        {**GUARD_REVIEW, "value": "様", "position": 12, "confidence": "high",
         "reason": "Risk: bare вид fits the retained appearance of 姿."},
        {**GUARD_REVIEW, "value": "種", "position": 13, "confidence": "qualified-medium",
         "reason": "Risk: Russian bare вид can name appearance; no Japanese appearance/category equivalence asserted."},
        {**GUARD_REVIEW, "value": "類", "position": 14, "confidence": "qualified-medium",
         "reason": "Risk: Russian bare вид can name appearance; no Japanese appearance/category equivalence asserted."},
    ],
    "kanji/驚.md": [
        {**GUARD_REVIEW, "value": "唇", "position": 2, "confidence": "qualified-medium",
         "reason": "Risk: удивляться matches the qualified inherited Jitsu sign sense おどろく.",
         "qualification": "Accepted inherited Jitsu attribution only; no fresh Jitsu entry. Contemporary frequency and ordinary guard necessity UNVERIFIED."},
    ],
    "kanji/博.md": [
        {**GUARD_REVIEW, "value": "度", "position": 4, "confidence": "qualified-medium",
         "reason": "Risk: bare степень can name the retained doctorate."},
        {**GUARD_REVIEW, "value": "程", "position": 5, "confidence": "qualified-medium",
         "reason": "Risk: bare степень can name the retained doctorate."},
    ],
    "kanji/奏.md": [
        {**GUARD_REVIEW, "value": "執", "position": 7, "confidence": "qualified-medium",
         "reason": "Risk: bare исполнять can name playing music."},
        {**GUARD_REVIEW, "value": "履", "position": 8, "confidence": "qualified-medium",
         "reason": "Risk: bare исполнять can name playing music."},
    ],
    "kanji/宗.md": [
        {**GUARD_REVIEW, "value": "校", "position": 5, "confidence": "qualified-medium",
         "reason": "Risk: bare школа fits the retained school of teaching/followers."},
        {**GUARD_REVIEW, "value": "理", "position": 6, "confidence": "high",
         "reason": "Risk: принцип fits the independently documented unrestricted 宗/むね sense; 旨-only later senses excluded."},
    ],
    "kanji/企.md": [
        {**GUARD_REVIEW, "value": "計", "position": 0, "confidence": "high",
         "reason": "Risk: планировать fits the retained planning sense of 企てる."},
        {**GUARD_REVIEW, "value": "図", "position": 1, "confidence": "qualified-medium",
         "reason": "Risk: план names the retained planned undertaking; separately documented noun 企て confirms plan/content."},
        {**GUARD_REVIEW, "value": "想", "position": 2, "confidence": "qualified-medium",
         "reason": "Risk: замысел names the retained conceived plan of 企; not inferred from splitting a compound."},
    ],
    "kanji/志.md": [
        {**GUARD_REVIEW, "value": "断", "position": 8, "confidence": "qualified-medium",
         "reason": "Risk: решимость can describe the sign's separately documented decisiveness; Kanjipedia sense ③ 思いきって, not only compound 決断."},
    ],
}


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
        guards = expected.get("quiz_exclusions", [])
        value = amendment["value"]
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


def ledger_errors(base, current, rows, receipt):
    for path in rows:
        notes = receipt.get("records", {}).get(path, {}).get("adaptations")
        if not isinstance(notes, list) or not notes or any(not isinstance(n, str) or not n.startswith("W42") for n in notes):
            return [f"{path}: missing W42 adaptation"]
    return [] if current == expected_ledger(base, rows, receipt) else [
        "tracking differs from exact W42-only history-preserving update"]


def acceptance_errors(base, rows, receipt, acceptance, independent):
    errors = []
    if acceptance != independent:
        errors.append("acceptance differs from the independently pinned learner disposition")
    authority = receipt.get("authority")
    if authority != {"checkpointReady": False, "checkpointAuthority": None,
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
        errors.append("70-card learner or 30-asset mechanical scope differs")
    records = receipt.get("records", {})
    if set(records) != set(rows) or any(records.get(p, {}).get(k) != row[k]
                                       for p, row in rows.items() for k in HASHES):
        errors.append("receipt runtime identities differ")
    return errors


def allowed(path, ledger):
    if path in RUNTIME or path == "tools/test_w42_closure.py" or path.startswith("docs/translation-batches/w42-"):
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
        raise ValueError("candidate intake differs from the pinned W42 freeze")
    measured = I["build"](base)
    if measured["records"] != json.loads(frozen)["records"]:
        raise ValueError("baseline cohort hashes, omissions or link expectations changed; remeasure")
    decisions = load(decisions_revision, DECISIONS)
    if git("rev-parse", decisions_revision + ":" + DECISIONS) != git("rev-parse", revision + ":" + DECISIONS):
        raise ValueError("candidate author decisions differ from bound bytes")
    if (decisions.get("batch"), decisions.get("base"), decisions.get("source")) != ("W42", BASE, SOURCE):
        raise ValueError("author decisions not bound to initial W42 freeze")
    if set(decisions.get("cards", {})) != CARDS:
        raise ValueError("author decisions must cover all 70 cards")
    orig, src, prior, now = (I["W13"]["tree"](r) for r in (base, SOURCE, PRIOR, revision))
    errors, rows = [], {}
    if now.keys() != orig.keys() | KANJI | STROKES:
        errors.append("runtime inventory differs from 30 kanji and 30 stroke additions")
    changed = set(git("diff", "--name-only", "--no-renames", "-z", base, revision).decode().split("\0")) - {""}
    errors.extend(f"{p}: out of scope" for p in sorted(changed) if not allowed(p, ledger))
    if not RUNTIME <= changed:
        errors.append(f"missing W42 runtime deltas: {sorted(RUNTIME - changed)}")
    for path in sorted(RUNTIME):
        if path not in now:
            errors.append(f"{path}: candidate missing")
            continue
        if path in STROKES:
            checks, row = stroke(path, src[path], now[path])
        elif path in KANJI:
            checks, row = new_card(path, src[path], now[path], now.keys())
        else:
            accepted_revision = measured["records"][path]["accepted"]["commit"]
            old = (prior[path] if accepted_revision == PRIOR else
                   git("cat-file", "blob", f"{accepted_revision}:{path}"))
            checks, row = check_word(path, old, src[path], orig[path], now[path], now.keys(), I["ANCHORS"][path])
        if path in CARDS:
            checks += W38["check_disposition"](
                path, measured["records"][path]["sourceHunks"], decisions["cards"][path], path in KANJI)
        rows[path] = row
        errors += checks
    reviews = {(amendment["review"], amendment["reviewRawSha256"])
               for amendments in GUARD_AMENDMENTS.values() for amendment in amendments}
    for review, expected_hash in sorted(reviews):
        if digest(git("cat-file", "blob", revision + ":" + review)) != expected_hash:
            errors.append(f"{review}: Russian guard evidence differs from the approved publication bytes")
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
        parser.exit(2, f"W42 proof failed: {ascii(str(exc))}\n")
    if args.output:
        I["write"](args.output, report)
    print(json.dumps({k: v for k, v in report.items() if k != "records"} | {"objects": len(report["records"])}))
    raise SystemExit(int(bool(report["errors"])))
