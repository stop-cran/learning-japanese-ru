"""Verify the exact W44 candidate and independent review; no semantic or release verdict."""
import argparse
import json
from pathlib import Path
import re
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
I = runpy.run_path(str(HERE / "w44-intake.py"))
W40 = runpy.run_path(str(HERE / "w40-closure-check.py"))
W38, W36 = W40["W38"], W40["W36"]
BASE, SOURCE, PRIOR, CARDS, KANJI, STROKES, RUNTIME = (
    I[k] for k in ("BASE", "SOURCE", "PRIOR", "CARDS", "KANJI", "STROKES", "RUNTIME"))
git, digest, lf, load = (I[k] for k in ("git", "digest", "lf", "load"))
stroke = W40["stroke"]
HASHES, expected_ledger = W38["HASHES"], W38["expected_ledger"]
INTAKE = "docs/translation-batches/w44-intake.json"
INTAKE_HASH = "6a45c68db02f896d189d233d70b65a006462af46b9be4779bc85edbcb62781d7"
DECISIONS = "docs/translation-batches/w44-author-decisions.json"
RECEIPT = "docs/translation-batches/w44-reviewed-source.json"
ACCEPTANCE = "docs/translation-batches/w44-learner-acceptance.json"
REVIEW_REPORT_COMMIT = "86d46b5a6c6aa6b8e0952508c453c0ca218dea80"
# Exact coordinator-approved Russian-only guards: path -> [{value, position, review, reviewRawSha256, reason}].
GUARD_REVIEW = {
    "review": "docs/translation-batches/w44-learner-result-001.json",
    "reviewRawSha256": "5fb5a89a33e4bcf5133b455ce4f1f0829fe4aecb83b7479982dfdecc7395a102",
    "qualification": "Conservative Russian bare-answer protection, not Japanese equivalence; frequency and ordinary quiz incidence not measured.",
    "protectionScope": "Exact direct Russian answers only, declared on the W44 owner; no reverse-file or transitive expansion.",
}
SECONDARY = {"qualification": "Coordinator-approved qualified secondary-sense guard; frequency and ordinary quiz incidence UNVERIFIED."}
GUARD_AMENDMENTS = {
    "kanji/懸.md": [
        {**GUARD_REVIEW, "value": "掲", "position": 6, "confidence": "high",
         "reason": "Risk: вывешивать/выставлять напоказ fit the taught hanging and display senses of 懸 (懸賞)."},
    ],
    "kanji/挿.md": [
        {**GUARD_REVIEW, "value": "閉", "position": 5, "confidence": "medium",
         "reason": "Risk: закрывать fits the taught rare 挿す sense of closing, locking or fastening."},
    ],
    "kanji/揺.md": [
        {**GUARD_REVIEW, "value": "迷", "position": 3, "confidence": "high",
         "reason": "Risk: колебаться fits the taught wavering of feelings (揺れる, 動揺)."},
    ],
    "kanji/揮.md": [
        {**GUARD_REVIEW, "value": "呈", "position": 7, "confidence": "high",
         "reason": "Risk: проявлять fits the taught 揮う sense of exercising ability."},
        {**GUARD_REVIEW, "value": "司", "position": 8, "confidence": "qualified-medium-low",
         "reason": "Risk: руководить fits the taught word-level direction sense of 指揮, not a general gloss of 揮う."},
    ],
    "kanji/操.md": [
        {**GUARD_REVIEW, "value": "御", "position": 3, "confidence": "high",
         "reason": "Risk: управлять fits the taught handling sense of 操る, 操縦 and 操作."},
        {**GUARD_REVIEW, "value": "治", "position": 4, "confidence": "high",
         "reason": "Risk: управлять fits the taught handling sense of 操る, 操縦 and 操作."},
        {**GUARD_REVIEW, **SECONDARY, "value": "局", "position": 5, "confidence": "qualified-low-medium",
         "reason": "Risk: bare управление can name the taught handling of 操 (操作, 操車)."},
        {**GUARD_REVIEW, **SECONDARY, "value": "政", "position": 6, "confidence": "qualified-low-medium",
         "reason": "Risk: bare управление can name the taught handling of 操 (操作, 操車)."},
    ],
    "kanji/旦.md": [
        {**GUARD_REVIEW, "value": "明", "position": 2, "confidence": "medium-high",
         "reason": "Risk: рассвет, the title of 旦, fits the taught 明ける/夜明け sense of 明; declared on 旦 only."},
    ],
    "kanji/条.md": [
        {**GUARD_REVIEW, "value": "枝", "position": 11, "confidence": "medium",
         "reason": "Risk: ветка fits the taught twig sense of 条 (枝条, 柳条)."},
        {**GUARD_REVIEW, "value": "画", "position": 12, "confidence": "low-medium",
         "reason": "Risk: черта can name the taught line or streak sense of 条; no kanji-stroke equivalence asserted."},
    ],
    "kanji/渇.md": [
        {**GUARD_REVIEW, "value": "願", "position": 7, "confidence": "qualified-medium-low",
         "reason": "Risk: желание fits the taught strong craving of 渇き and 渇愛."},
    ],
    "kanji/源.md": [
        {**GUARD_REVIEW, "value": "始", "position": 12, "confidence": "high",
         "reason": "Risk: начало fits the taught origin sense of 源, already guarded against 元, 初 and 緒."},
        {**GUARD_REVIEW, "value": "序", "position": 13, "confidence": "medium",
         "reason": "Risk: начало fits the taught origin sense of 源; the preface sense of 序 is not asserted."},
    ],
    "kanji/瀬.md": [
        {**GUARD_REVIEW, "value": "所", "position": 6, "confidence": "medium",
         "reason": "Risk: место fits the taught independent noun sense of 瀬 as position or place (立つ瀬)."},
        {**GUARD_REVIEW, "value": "場", "position": 7, "confidence": "medium",
         "reason": "Risk: место fits the taught independent noun sense of 瀬 as position or place (立つ瀬)."},
        {**GUARD_REVIEW, "value": "機", "position": 8, "confidence": "medium-high",
         "reason": "Risk: удобный случай fits the taught opportunity sense of 瀬."},
        {**GUARD_REVIEW, "value": "能", "position": 9, "confidence": "qualified-low-medium",
         "reason": "Risk: bare возможность fits the taught opportunity sense of 瀬; ability is not asserted."},
        {**GUARD_REVIEW, "value": "際", "position": 10, "confidence": "medium-low",
         "reason": "Risk: случай fits the taught opportunity sense of 瀬."},
    ],
    "kanji/憲.md": [
        {**GUARD_REVIEW, "value": "司", "position": 36, "confidence": "qualified-medium",
         "reason": "Risk: должностное лицо fits the taught regulation-and-officials branch of 憲 (憲兵, 官憲)."},
    ],
    "kanji/浸.md": [
        {**GUARD_REVIEW, "value": "沈", "position": 2, "confidence": "qualified-medium",
         "reason": "Risk: погружать fits both the title of 浸 and the accepted 沈める sense of 沈."},
    ],
    "kanji/丹.md": [
        {**GUARD_REVIEW, **SECONDARY, "value": "真", "position": 3, "confidence": "qualified-low-medium",
         "reason": "Risk: искренность in the title of 丹 fits the taught まこと sincerity sense of 真."},
    ],
    "kanji/淡.md": [
        {**GUARD_REVIEW, **SECONDARY, "value": "明", "position": 8, "confidence": "qualified-low-medium",
         "reason": "Risk: светлый fits the taught light-colour sense of 淡."},
    ],
    "kanji/狂.md": [
        {**GUARD_REVIEW, **SECONDARY, "value": "凝", "position": 8, "confidence": "qualified-low-medium",
         "reason": "Risk: увлекаться fits the taught 狂 sense of becoming wildly absorbed."},
    ],
}


def guard_evidence_errors(read, digest=digest):
    reviews = {(a["review"], a["reviewRawSha256"]) for values in GUARD_AMENDMENTS.values() for a in values}
    return [f"{review}: Russian guard evidence differs from the approved publication bytes"
            for review, expected in sorted(reviews)
            if (data := read(review)) is None or digest(data) != expected]


def word_replay(path, base, sites):
    """Replay the frozen columns, including approved component and repeated-character sites."""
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
    # Adapt only the legacy extractor's view, never the frozen candidate bytes.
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
        if not isinstance(notes, list) or not notes or any(not isinstance(n, str) or not n.startswith("W44") for n in notes):
            return [f"{path}: missing W44 adaptation"]
    return [] if current == expected_ledger(base, rows, receipt) else [
        "tracking differs from exact W44-only history-preserving update"]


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
    if path in RUNTIME or path == "tools/test_w44_closure.py" or path.startswith("docs/translation-batches/w44-"):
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
        raise ValueError("candidate intake differs from the pinned W44 freeze")
    measured = I["build"](base)
    if measured["records"] != json.loads(frozen)["records"]:
        raise ValueError("baseline cohort hashes, omissions or link expectations changed; remeasure")
    decisions = load(decisions_revision, DECISIONS)
    if git("rev-parse", decisions_revision + ":" + DECISIONS) != git("rev-parse", revision + ":" + DECISIONS):
        raise ValueError("candidate author decisions differ from bound bytes")
    if (decisions.get("batch"), decisions.get("base"), decisions.get("source")) != ("W44", BASE, SOURCE):
        raise ValueError("author decisions not bound to initial W44 freeze")
    if set(decisions.get("cards", {})) != CARDS:
        raise ValueError("author decisions must cover all 66 cards")
    orig, src, prior, now = (I["W13"]["tree"](r) for r in (base, SOURCE, PRIOR, revision))
    if not I["W42"] <= orig.keys():
        raise ValueError("candidate proof requires a real W42-containing baseline, not the intake overlay")
    errors, rows = [], {}
    if now.keys() != orig.keys() | KANJI | STROKES:
        errors.append("runtime inventory differs from 34 kanji and 34 stroke additions")
    changed = set(git("diff", "--name-only", "--no-renames", "-z", base, revision).decode().split("\0")) - {""}
    errors.extend(f"{p}: out of scope" for p in sorted(changed) if not allowed(p, ledger))
    if not RUNTIME <= changed:
        errors.append(f"missing W44 runtime deltas: {sorted(RUNTIME - changed)}")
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
        parser.exit(2, f"W44 proof failed: {ascii(str(exc))}\n")
    if args.output:
        I["write"](args.output, report)
    print(json.dumps({k: v for k, v in report.items() if k != "records"} | {"objects": len(report["records"])}))
    raise SystemExit(int(bool(report["errors"])))
