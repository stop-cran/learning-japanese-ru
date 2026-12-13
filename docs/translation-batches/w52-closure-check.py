"""Verify exact W52 runtime and independent review; no semantic, device or release verdict."""
import argparse
import difflib
import json
from pathlib import Path
import re
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
I = runpy.run_path(str(HERE / "w52-intake.py"))
W40 = runpy.run_path(str(HERE / "w40-closure-check.py"))
W38, W36 = W40["W38"], W40["W36"]
BASE, SOURCE, PRIOR, CARDS, NEW, KANJI, STROKES, RUNTIME = (
    I[key] for key in ("BASE", "SOURCE", "PRIOR", "CARDS", "NEW", "KANJI", "STROKES", "RUNTIME"))
OWNERS, LINK_ONLY, PROSE, PRESENCE_EDIT, UNCHANGED, FALSE_PRESENCE = (
    I[key] for key in ("OWNERS", "LINK_ONLY", "PROSE", "PRESENCE_EDIT", "UNCHANGED", "FALSE_PRESENCE"))
git, digest, lf, load = (I[key] for key in ("git", "digest", "lf", "load"))
stroke = W40["stroke"]
HASHES, expected_ledger = W38["HASHES"], W38["expected_ledger"]
INTAKE = "docs/translation-batches/w52-intake.json"
INTAKE_HASH = "0aa9f371996a92cc4ec76849a6d583554a1f44bf887791149914439456a80282"
DECISIONS = "docs/translation-batches/w52-author-decisions.json"
RECEIPT = "docs/translation-batches/w52-reviewed-source.json"
ACCEPTANCE = "docs/translation-batches/w52-learner-acceptance.json"
# Independent learner report commit, reviewer, accepted revision and its tree; set only after acceptance.
REVIEW_PIN = {"reportCommit": "6d7b58ba68f99b3637d5a503fcc44aae408178bf",
              "reviewerSessionId": "cc81354c-e3aa-463a-b195-697e69b779aa",
              "acceptedRevision": "6e54110b825890f14423756c9b61fcae15960b9a",
              "reviewedTree": "15dc63b13bda1ff2c88301e60072b92314755ce4"}
PIN_KEYS = ("reportCommit", "reviewerSessionId", "acceptedRevision", "reviewedTree")
# Exact non-runtime W52 inventory; a new artifact name needs a checker change, not a prefix match.
ARTIFACTS = {INTAKE, DECISIONS, RECEIPT, ACCEPTANCE} | {
    f"docs/translation-batches/w52-{name}" for name in """
adoption-verification-001.json adoption-verification-002.json adoption-verification-003.json
author-reading-provenance-001.json closure-check.py
controller-author-launch-001.json controller-preflight-001.json controller-read-provenance-001.json
controller-learner-read-provenance-001.json controller-delta-read-provenance-002.json
controller-delta-read-provenance-003.json controller-learner-launch-001.json intake.py learner-coverage-001.json
learner-result-001.json learner-review-001.md learner-recheck-002.md learner-recheck-002-coverage.json
learner-recheck-002-result.json learner-recheck-003.md learner-recheck-003-coverage.json
learner-recheck-003-result.json reconciliation.md technical-evidence-001.json technical-resolution-001.json
technical-review-001.md technical-recheck-002.md technical-recheck-002-evidence.json technical-recheck-003.md
technical-recheck-003-evidence.json tooling-contract.md
""".split()}
# Exact parent-approved values only; each entry binds position and independent evidence.
_REVIEW = {
    "review": "docs/translation-batches/w52-learner-result-001.json",
    "reviewRawSha256": "3c1542d5ae5a6af95416999bcf31140eb55a92427fc87a69cee1c925168f3f46",
    "report": "docs/translation-batches/w52-learner-review-001.md",
    "reportRawSha256": "0d2f8d99fc9622c0a9b21bf20af783f261b8f7bb9b2a272428b6aaa1d03e48fd",
}
EVIDENCE_KEYS = (("review", "reviewRawSha256"), ("report", "reportRawSha256"))
_QUALIFICATION = ("Parent-approved conservative direct Russian-answer protection, not Japanese equivalence; "
                  "symmetric in the app; ordinary quiz incidence and runtime presentation were not tested.")


def _guard(value, position, finding, confidence, reason):
    return _REVIEW | {"value": value, "position": position, "finding": finding, "confidence": confidence,
                      "reason": reason, "qualification": _QUALIFICATION}


GUARD_AMENDMENTS = {
    "kanji/庶.md": [_guard("多", 2, "F1", "high",
                          "Same Russian answer многочисленный: 庶 простой народ; многочисленный and 多 много; "
                          "многочисленный.")],
    "kanji/昭.md": [_guard("冴", 4, "F2", "medium",
                          "Same Russian answer ясный: 昭 яркий; ясный and 冴 ясный; острый (об уме)."),
                   _guard("鮮", 5, "F3", "low",
                          "Overlapping answer яркий: 昭 яркий; ясный and 鮮 свежий; яркий и отчётливый.")],
    "kanji/圏.md": [_guard("限", 1, "F4", "medium",
                          "Near-identical Russian answer предел: 圏 сфера; пределы and 限 предел; ограничивать.")],
    "kanji/奉.md": [_guard("呈", 3, "F6", "medium",
                          "Near-synonymous offering answers: 奉 почтительно подносить; служить and 呈 преподносить; "
                          "предлагать; проявлять.")],
    "kanji/渉.md": [_guard("越", 4, "F8", "low",
                          "Overlapping crossing answers: 渉 переходить вброд; быть причастным and 越 пересекать; "
                          "превышать.")],
    "kanji/透.md": [_guard("過", 3, "F9", "low",
                          "Overlapping passing-through answers: 透 прозрачный; просвечивать; пропитывать and "
                          "過 проходить; превышать.")],
    "kanji/朕.md": [_guard("僕", 3, "F11", "low",
                          "Both Russian answers lead with я: 朕 я (местоимение императора) and 僕 я "
                          "(преимущественно мужская речь); слуга.")],
    "words/交渉.md": [_guard("付き合い", 5, "F12", "medium",
                            "Shared answer отношения: 交渉 переговоры; отношения and 付き合い общение; "
                            "отношения с людьми."),
                     _guard("交際", 6, "F12", "medium",
                            "Shared relations sense: 交渉 переговоры; отношения and 交際 социальные контакты; "
                            "романтические отношения."),
                     _guard("仲", 7, "F12", "medium",
                            "Shared relations sense: 交渉 переговоры; отношения and 仲 взаимоотношения "
                            "(между людьми).")],
    "words/奉仕.md": [_guard("特売", 3, "F13", "medium",
                            "Shared reduced-price sense: 奉仕 служение другим; уступка в цене and 特売 продажа "
                            "со скидкой; распродажа.")],
    "words/欠如.md": [_guard("無し", 3, "F14", "low",
                            "Shared answer отсутствие: 欠如 отсутствие необходимого; нехватка качества and "
                            "無し без; отсутствие.")],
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
    reviews = {(entry[path], entry[sha]) for values in GUARD_AMENDMENTS.values() for entry in values
               for path, sha in EVIDENCE_KEYS if path in entry}
    return [f"{review}: Russian guard evidence differs from the approved publication bytes"
            for review, expected in sorted(reviews)
            if (data := read(review)) is None or digest(data) != expected]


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
        if not isinstance(notes, list) or not notes or any(not isinstance(note, str) or not note.startswith("W52")
                                                         for note in notes):
            return [f"{path}: missing W52 adaptation"]
    return [] if current == expected_ledger(base, rows, receipt) else [
        "tracking differs from exact W52-only history-preserving update"]


def pin_errors(pin, independent, reviewed_tree):
    """W49-T1: the derived reviewer, accepted revision and reviewed tree must equal the exact independent pin."""
    if not isinstance(pin, dict):
        return ["independent learner review is not pinned; adoption is not authorized by this proof"]
    errors = [f"review pin {key} missing" for key in PIN_KEYS if not text(pin.get(key))]
    if not text(independent.get("reviewerSessionId")) or independent.get("reviewerSessionId") != pin.get(
            "reviewerSessionId"):
        errors.append("derived reviewer differs from the pinned independent reviewer")
    if independent.get("acceptedRevision") != pin.get("acceptedRevision"):
        errors.append("derived accepted revision differs from the pin")
    if (not text(reviewed_tree) or reviewed_tree != pin.get("reviewedTree")
            or independent.get("reviewedTree") != reviewed_tree):
        errors.append("derived reviewed tree differs from the pinned tree")
    return errors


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
    for key, receipt_key in (("acceptedRevision", "acceptanceRevision"), ("decisionsRevision", "decisionsRevision"),
                             ("reviewedTree", "reviewedTree")):
        value = independent.get(key, "")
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
        errors.append("75-lesson learner or 25-asset mechanical scope differs")
    records = receipt.get("records", {})
    if set(records) != set(rows) or any(records.get(path, {}).get(key) != row[key]
                                       for path, row in rows.items() for key in HASHES):
        errors.append("receipt runtime identities differ")
    return errors


def allowed(path, ledger):
    if path in RUNTIME or path == "tools/test_w52_closure.py" or path in ARTIFACTS:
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
        raise ValueError("candidate intake differs from the pinned W52 freeze")
    measured = I["build"](base)
    if measured["records"] != json.loads(frozen)["records"]:
        raise ValueError("baseline cohort hashes, omissions or link expectations changed; remeasure")
    decisions = load(decisions_revision, DECISIONS)
    if git("rev-parse", decisions_revision + ":" + DECISIONS) != git("rev-parse", revision + ":" + DECISIONS):
        raise ValueError("candidate author decisions differ from bound bytes")
    if (decisions.get("batch"), decisions.get("base"), decisions.get("source")) != ("W52", BASE, SOURCE):
        raise ValueError("author decisions not bound to initial W52 freeze")
    if set(decisions.get("cards", {})) != CARDS:
        raise ValueError("author decisions must cover all 75 lessons")
    orig, src, prior, now = (I["W13"]["tree"](rev) for rev in (base, SOURCE, PRIOR, revision))
    if not I["W50_NEW"] <= orig.keys():
        raise ValueError("candidate proof requires a real W50-containing baseline, not the intake overlay")
    errors, rows = [], {}
    if now.keys() != orig.keys() | NEW | STROKES:
        errors.append("runtime inventory differs from 42 lesson and 25 stroke additions")
    changed = set(git("diff", "--name-only", "--no-renames", "-z", base, revision).decode().split("\0")) - {""}
    errors.extend(f"{path}: out of scope" for path in sorted(changed) if not allowed(path, ledger))
    if not RUNTIME - UNCHANGED <= changed:
        errors.append(f"missing W52 runtime deltas: {sorted(RUNTIME - UNCHANGED - changed)}")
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
    errors += guard_evidence_errors(
        lambda review: git("cat-file", "blob", f"{revision}:{review}") if review in git(
            "ls-tree", "-r", "--name-only", revision, "--", review).decode().splitlines() else None)
    if ledger:
        if not isinstance(REVIEW_PIN, dict) or not text(REVIEW_PIN.get("reportCommit")):
            raise ValueError("independent learner report is not pinned; adoption is not authorized by this proof")
        report_commit = I["full"](REVIEW_PIN["reportCommit"])
        receipt, acceptance = load(revision, RECEIPT), load(revision, ACCEPTANCE)
        independent = load(report_commit, ACCEPTANCE)
        accepted = I["full"](independent.get("acceptedRevision", ""))
        tree = git("rev-parse", accepted + "^{tree}").decode().strip()
        errors += pin_errors(REVIEW_PIN, independent, tree)
        errors += acceptance_errors(base, rows, receipt, acceptance, independent)
        if receipt.get("reviewReportCommit") != REVIEW_PIN["reportCommit"]:
            errors.append("receipt independent report commit differs")
        if decisions_revision != independent["decisionsRevision"]:
            errors.append("supplied decisions revision differs from independent review")
        for path in (ACCEPTANCE, *(f"docs/translation-batches/{independent[key]}"
                                   for key in ("report", "coverage", "evidence"))):
            if (path not in receipt.get("reviewEvidence", [])
                    or git("rev-parse", revision + ":" + path) != git("rev-parse", report_commit + ":" + path)):
                errors.append(f"{path}: missing or changed independent artifact")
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
        parser.exit(2, f"W52 proof failed: {ascii(str(exc))}\n")
    if args.output:
        I["write"](args.output, report)
    print(json.dumps({key: value for key, value in report.items() if key != "records"} | {"objects": len(report["records"])}))
    raise SystemExit(int(bool(report["errors"])))
