"""Verify exact W50 runtime and independent review; no semantic, device or release verdict."""
import argparse
import difflib
import json
from pathlib import Path
import re
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
I = runpy.run_path(str(HERE / "w50-intake.py"))
W40 = runpy.run_path(str(HERE / "w40-closure-check.py"))
W38, W36 = W40["W38"], W40["W36"]
BASE, SOURCE, PRIOR, CARDS, NEW, KANJI, STROKES, RUNTIME = (
    I[key] for key in ("BASE", "SOURCE", "PRIOR", "CARDS", "NEW", "KANJI", "STROKES", "RUNTIME"))
OWNERS, LINK_ONLY, PROSE, PRESENCE_EDIT, UNCHANGED, FALSE_PRESENCE = (
    I[key] for key in ("OWNERS", "LINK_ONLY", "PROSE", "PRESENCE_EDIT", "UNCHANGED", "FALSE_PRESENCE"))
git, digest, lf, load = (I[key] for key in ("git", "digest", "lf", "load"))
stroke = W40["stroke"]
HASHES, expected_ledger = W38["HASHES"], W38["expected_ledger"]
INTAKE = "docs/translation-batches/w50-intake.json"
INTAKE_HASH = "f809180597bc63d779f2be34fc3ee66c58b65dacc9fa340674f2ccdb8cbe15b5"
DECISIONS = "docs/translation-batches/w50-author-decisions.json"
RECEIPT = "docs/translation-batches/w50-reviewed-source.json"
ACCEPTANCE = "docs/translation-batches/w50-learner-acceptance.json"
REVIEW_REPORT_COMMIT = "9a82188f082373b29faade26c982a24c840fabb9"
# Exact non-runtime W50 inventory; a new artifact name needs a checker change, not a prefix match.
ARTIFACTS = {INTAKE, DECISIONS, RECEIPT, ACCEPTANCE} | {
    f"docs/translation-batches/w50-{name}" for name in """
adoption-verification-001.json adoption-verification-002.json author-reading-provenance-001.json closure-check.py
controller-author-launch-001.json controller-preflight-001.json controller-read-provenance-001.json
controller-learner-read-provenance-001.json controller-delta-read-provenance-002.json
controller-delta-read-provenance-003.json intake.py learner-coverage-001.json learner-result-001.json
learner-review-001.md learner-recheck-002.md learner-recheck-002-coverage.json learner-recheck-002-result.json
learner-recheck-003.md learner-recheck-003-coverage.json learner-recheck-003-result.json reconciliation.md
technical-evidence-001.json technical-resolution-001.json technical-review-001.md technical-recheck-002.md
technical-recheck-002-evidence.json tooling-contract.md
""".split()}
# Exact parent-approved values only; each entry binds position and independent evidence.
_REVIEW = {
    "review": "docs/translation-batches/w50-learner-result-001.json",
    "reviewRawSha256": "459505ff6733234dffbb15e885a9419894568e6f1b11030cbfd1413d1df569e2",
}
_QUALIFICATION = ("Parent-approved conservative direct Russian-answer protection, not Japanese equivalence; "
                  "ordinary quiz incidence and runtime presentation were not tested.")


def _guard(value, position, finding, confidence, reason):
    return _REVIEW | {"value": value, "position": position, "finding": finding, "confidence": confidence,
                      "reason": reason, "qualification": _QUALIFICATION}


GUARD_AMENDMENTS = {
    "kanji/弐.md": [_guard("二", 0, "F1", "high",
                          "Same Russian answer два: 弐 два (официальное написание числа) and 二 два.")],
    "kanji/嗣.md": [_guard("紹", 1, "F2", "high",
                          "Shared Russian answer наследовать: 嗣 наследник; наследовать and "
                          "紹 представлять; наследовать.")],
    "kanji/煩.md": [_guard("悔", 4, "F3", "medium",
                          "Shared Russian answer досада: 煩 хлопоты; досада; беспокойство and "
                          "悔 сожалеть; раскаиваться; скорбеть; досада.")],
    "kanji/趣.md": [_guard("品", 7, "F4", "medium",
                          "Shared Russian answer изящество: 趣 изящество; суть замысла and 品 товары; изящество."),
                   _guard("要", 8, "F5", "medium-high",
                          "Shared Russian answer суть: 趣 изящество; суть замысла and 要 необходимость; суть.")],
    "kanji/坪.md": [_guard("畝", 0, "F6", "medium",
                          "Shared generic Russian answer мера площади: 坪 цубо (мера площади) and "
                          "畝 гряда; мера площади, although the units differ.")],
    "words/叙情.md": [_guard("現れ", 3, "F7", "medium",
                            "Overlapping Russian answer выражение: 叙情 лиризм; выражение своих чувств and "
                            "現れ проявление; выражение.")],
    "words/壇.md": [_guard("スタンド", 4, "F8", "medium",
                          "Russian трибуна can name a speaker's platform: 壇 возвышение; помост для выступлений and "
                          "スタンド трибуна; подставка, стойка; настольная или напольная лампа.")],
}
# Newly added owner lines may not announce card, collection or article availability.
PRESENCE = re.compile(r"\bcards?\b|linked (?:above|below)|карточк|коллекци|в этой партии|"
                      r"(?:по ссылке|ссылк[аи]) (?:выше|ниже)", re.I)
# A dictionary entry is «статья»; allow it only on a line that cites an external source.
ARTICLE, EXTERNAL = re.compile(r"стать[яеюи]", re.I), re.compile(r"\]\(https?://")
NEW_CARD_PRESENCE = re.compile(r"\b(?:this card|linked (?:above|below)|same batch)\b|карточк\w*[^\n.!?]{0,80}"
                               r"(?:пока нет|доступн|по ссылке|в этой партии)|(?:по ссылке|ссылк[аи]) (?:выше|ниже)",
                               re.I)
DECISION_FIELDS = {"disposition", "sourceHunks", "presenceDisposition", "adaptations"}


def text(value):
    return isinstance(value, str) and bool(value.strip())


def guard_evidence_errors(read):
    reviews = {(entry["review"], entry["reviewRawSha256"])
               for values in GUARD_AMENDMENTS.values() for entry in values}
    return [f"{review}: Russian guard evidence differs from the approved publication bytes"
            for review, expected in sorted(reviews)
            if (data := read(review)) is None or digest(data) != expected]


def guard_finding_errors(read):
    """Each registered finding ID and confidence must name the independent finding for the same card and value."""
    findings = {}
    for review in sorted({entry["review"] for values in GUARD_AMENDMENTS.values() for entry in values}):
        try:
            result = json.loads(read(review) or b"{}")
        except ValueError:
            result = {}
        rows = result.get("findings", []) if isinstance(result, dict) else []
        findings.update({(review, row.get("id")): row for row in rows if isinstance(row, dict)})
    errors = []
    for path, values in sorted(GUARD_AMENDMENTS.items()):
        for entry in values:
            row = findings.get((entry["review"], entry.get("finding")), {})
            if ((row.get("owner"), row.get("value"), str(row.get("location", "")).split(":")[0], row.get("confidence"))
                    != (path.split("/", 1)[1][:-3], entry["value"], path, entry.get("confidence"))):
                errors.append(f"{path}: Russian guard {entry['value']} finding or confidence differs from independent review")
    return errors


def report_pin_errors(receipt):
    return [] if receipt.get("reviewReportCommit") == REVIEW_REPORT_COMMIT else [
        "receipt independent report commit differs"]


def replay(path, base, sites):
    """Replay frozen text sites in reverse order; existing links, images and code stay protected."""
    lines = base.decode().splitlines(keepends=True)
    occupied = []
    for site in sites:
        line, start, value = site["baseLine"], site["columnOneBased"] - 1, site["text"]
        end = start + len(value)
        if (not 1 <= line <= len(lines) or lines[line - 1].rstrip("\r\n") != site["baseLineText"]
                or not value or start < 0 or lines[line - 1][start:end] != value
                or any(row == line and a < end and start < b for row, a, b in occupied)):
            raise ValueError(f"{path}: frozen wrapper site no longer matches")
        if any(a < end and start < b for a, b in (m.span() for m in W40["PROTECTED"].finditer(lines[line - 1]))):
            raise ValueError(f"{path}: wrapper would alter an existing link, image or code span")
        occupied.append((line, start, end))
    for site in sorted(sites, key=lambda item: (item["baseLine"], item["columnOneBased"]), reverse=True):
        index, start, value = site["baseLine"] - 1, site["columnOneBased"] - 1, site["text"]
        lines[index] = lines[index][:start] + f"[{value}]({site['href']})" + lines[index][start + len(value):]
    return "".join(lines).encode()


def projected(data):
    """Adapt only the legacy W10 example matcher's view, never the candidate bytes."""
    return data.replace("\n（".encode(), "\n （".encode()).replace("\n  - Чтение: ".encode(), b"\n  ")


def check_link_only(path, accepted, target, base, data, present, sites):
    errors = [] if data == replay(path, base, sites) else [f"{path}: differs from exact frozen wrapper replay"]
    checks, row = W36["check_card"](path, accepted, target, base, projected(data), present, {})
    row.update(ruRawSha256=digest(data), ruSha256=digest(lf(data)), changed=data != base)
    return errors + checks, row


def ru_hunks(base, data):
    a, b = (lf(value).decode().splitlines(keepends=True) for value in (base, data))
    return [{"op": op, "baseRange": [a1, a2], "candidateRange": [b1, b2]}
            for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
            if op != "equal"]


def presence_errors(path, base, data):
    errors = []
    lines = lf(data).decode().splitlines()
    for hunk in ru_hunks(base, data):
        for line in lines[slice(*hunk["candidateRange"])]:
            if PRESENCE.search(line) or (ARTICLE.search(line) and not EXTERNAL.search(line)):
                errors.append(f"{path}: newly added card, collection or article wording needs presence-neutral handling")
    if path in FALSE_PRESENCE and FALSE_PRESENCE[path][1] in data.decode():
        errors.append(f"{path}: false presence sentence remains")
    return errors


def check_owner(path, accepted, target, base, data, present):
    """Prose and presence owners: three-way links/metadata, presence wording and an exact Russian delta map."""
    checks, row = W36["check_card"](path, accepted, target, base, projected(data), present, {})
    row.update(ruRawSha256=digest(data), ruSha256=digest(lf(data)), changed=data != base,
               ruHunks=ru_hunks(base, data))
    errors = checks + presence_errors(path, base, data)
    if data == base:
        errors.append(f"{path}: source delta was not translated")
    return errors, row


def new_card(path, source, data, present):
    group = path.split("/")[0]
    errors, row = W36["check_markdown"](path, b"", source, b"", data, present, {})
    row["overrides"] = []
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
                or f"{group}/{value}.md" not in present or value in expected.get("distractors", [])):
            errors.append(f"{path}: Russian guard {value} no longer fits its approved position or target")
        else:
            expected["quiz_exclusions"] = [*guards, value]
    if amendments:
        row["activeRussianGuardAmendments"] = amendments
    for field, omitted in row["omittedQuizReadings"].items():
        expected[field] = [value for value in expected[field] if value not in omitted]
    if actual != expected:
        errors.append(f"{path}: metadata differs from ordered presence-filtered target")
    kanji = actual.get("distractors", []) + (actual.get("kanji", []) if group == "words" else [])
    if any(f"kanji/{value}.md" not in present for value in kanji):
        errors.append(f"{path}: required distractor or word kanji missing")
    if NEW_CARD_PRESENCE.search(I["W36"]["body"](data).decode()):
        errors.append(f"{path}: presence-dependent learner wording")
    return errors, row


def title_index(tree):
    return {path: " ".join(str(I["metadata"](data).get("title", "")).split()).casefold().replace("ё", "е")
            for path, data in tree.items() if path.endswith(".md") and path.startswith(("kanji/", "words/"))}


def title_duplicates(path, index):
    group = path.split("/")[0] + "/"
    return sorted(other for other, value in index.items()
                  if other != path and other.startswith(group) and value == index[path])


def title_errors(path, index):
    """Drawing shows a kanji title as its prompt (app 2919dd40 DrawScreen.kt:130) and neither kanji pool repeats one.
    Word meaning quizzes keep exact title duplicates apart (Words.kt:190-201), so those stay reviewer pointers."""
    return [f"{path}: Russian kanji title duplicates {other}"
            for other in title_duplicates(path, index) if path.startswith("kanji/")]


def disposition_errors(path, hunks, decision, kind, ru=(), presence=False):
    errors = []
    if not text(decision.get("disposition")):
        errors.append(f"{path}: whole-object source disposition missing")
    rows = decision.get("sourceHunks", [])
    if [{key: hunk.get(key) for key in ("op", "acceptedRange", "targetRange")} for hunk in rows] != hunks:
        errors.append(f"{path}: exact source hunks not covered")
    if any(not text(hunk.get("reason")) for hunk in rows):
        errors.append(f"{path}: hunk disposition reason missing")
    if (kind == "new" or presence) and not text(decision.get("presenceDisposition")):
        errors.append(f"{path}: presence adaptation disposition missing")
    allowed = DECISION_FIELDS | ({"titleSelfCheck"} if kind == "new" else set()) | (
        {"ruHunks"} if kind in ("prose", "presence-edit") else set())
    if set(decision) - allowed:
        errors.append(f"{path}: unsupported decision field")
    if kind == "new" and not text(decision.get("titleSelfCheck")):
        errors.append(f"{path}: author title self-check missing")
    if kind in ("prose", "presence-edit"):
        entries = decision.get("ruHunks", [])
        if [{key: hunk.get(key) for key in ("op", "baseRange", "candidateRange")} for hunk in entries] != list(ru):
            errors.append(f"{path}: exact Russian delta hunks not covered")
        if any(not text(hunk.get("reason")) for hunk in entries):
            errors.append(f"{path}: Russian delta reason missing")
    return errors


def ledger_errors(base, current, rows, receipt):
    for path in rows:
        notes = receipt.get("records", {}).get(path, {}).get("adaptations")
        if not isinstance(notes, list) or not notes or any(not isinstance(note, str) or not note.startswith("W50")
                                                         for note in notes):
            return [f"{path}: missing W50 adaptation"]
    return [] if current == expected_ledger(base, rows, receipt) else [
        "tracking differs from exact W50-only history-preserving update"]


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
        errors.append("70-lesson learner or 30-asset mechanical scope differs")
    records = receipt.get("records", {})
    if set(records) != set(rows) or any(records.get(path, {}).get(key) != row[key]
                                       for path, row in rows.items() for key in HASHES):
        errors.append("receipt runtime identities differ")
    return errors


def allowed(path, ledger):
    if path in RUNTIME or path == "tools/test_w50_closure.py" or path in ARTIFACTS:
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
        raise ValueError("candidate intake differs from the pinned W50 freeze")
    measured = I["build"](base)
    if measured["records"] != json.loads(frozen)["records"]:
        raise ValueError("baseline cohort hashes, omissions or link expectations changed; remeasure")
    decisions = load(decisions_revision, DECISIONS)
    if git("rev-parse", decisions_revision + ":" + DECISIONS) != git("rev-parse", revision + ":" + DECISIONS):
        raise ValueError("candidate author decisions differ from bound bytes")
    if (decisions.get("batch"), decisions.get("base"), decisions.get("source")) != ("W50", BASE, SOURCE):
        raise ValueError("author decisions not bound to initial W50 freeze")
    if set(decisions.get("cards", {})) != CARDS:
        raise ValueError("author decisions must cover all 70 lessons")
    orig, src, prior, now = (I["W13"]["tree"](rev) for rev in (base, SOURCE, PRIOR, revision))
    if not I["W48_SET"] <= orig.keys():
        raise ValueError("candidate proof requires a real W48-containing baseline, not the intake overlay")
    errors, rows = [], {}
    if now.keys() != orig.keys() | NEW | STROKES:
        errors.append("runtime inventory differs from 48 lesson and 30 stroke additions")
    changed = set(git("diff", "--name-only", "--no-renames", "-z", base, revision).decode().split("\0")) - {""}
    errors.extend(f"{path}: out of scope" for path in sorted(changed) if not allowed(path, ledger))
    if not RUNTIME - UNCHANGED <= changed:
        errors.append(f"missing W50 runtime deltas: {sorted(RUNTIME - UNCHANGED - changed)}")
    titles = title_index(now)
    for path in sorted(RUNTIME):
        if path not in now:
            errors.append(f"{path}: candidate missing")
            continue
        record = measured["records"][path]
        if path in STROKES:
            checks, row = stroke(path, src[path], now[path])
        elif path in NEW:
            checks, row = new_card(path, src[path], now[path], now.keys())
            checks += title_errors(path, titles)
            row["exactTitleDuplicates"] = title_duplicates(path, titles)
        elif path in LINK_ONLY:
            checks, row = check_link_only(path, prior[path], src[path], orig[path], now[path], now.keys(),
                                          record["wrapperSites"])
        else:
            checks, row = check_owner(path, prior[path], src[path], orig[path], now[path], now.keys())
        if path in CARDS:
            checks += disposition_errors(path, record["sourceHunks"], decisions["cards"][path], record["class"],
                                         row.get("ruHunks", ()), path in FALSE_PRESENCE)
        rows[path] = row
        errors += checks
    read_review = lambda review: git("cat-file", "blob", f"{revision}:{review}") if review in git(
        "ls-tree", "-r", "--name-only", revision, "--", review).decode().splitlines() else None
    errors += guard_evidence_errors(read_review) + guard_finding_errors(read_review)
    if ledger:
        if REVIEW_REPORT_COMMIT is None:
            raise ValueError("independent learner report is not pinned; adoption is not authorized by this proof")
        I["full"](REVIEW_REPORT_COMMIT)
        receipt, acceptance = load(revision, RECEIPT), load(revision, ACCEPTANCE)
        independent = load(REVIEW_REPORT_COMMIT, ACCEPTANCE)
        errors += acceptance_errors(base, rows, receipt, acceptance, independent) + report_pin_errors(receipt)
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
        parser.exit(2, f"W50 proof failed: {ascii(str(exc))}\n")
    if args.output:
        I["write"](args.output, report)
    print(json.dumps({key: value for key, value in report.items() if key != "records"} | {"objects": len(report["records"])}))
    raise SystemExit(int(bool(report["errors"])))
