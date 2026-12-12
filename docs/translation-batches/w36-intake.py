"""Immutable W36 structural intake; not learner, semantic or publication acceptance."""

import argparse
from collections import Counter
import difflib
import json
from pathlib import Path
import posixpath
import re
import runpy

HERE = Path(__file__).resolve().parent
W34 = runpy.run_path(str(HERE / "w34-intake.py"))
W13, W10 = W34["W13"], W34["W10"]
git, digest, meta, lf = W10["git"], W10["digest"], W10["metadata"], W34["lf"]
BASE = "b9ff8355ac1d3c788acecf71037f1450c1a18ddb"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
ARTICLE = "articles/numbers-and-counters.md"
COUNTER = "counters/age.json"
TRACKING = "docs/translation-tracking.json"
PROGRESS = "docs/translation-progress.json"
LINK = re.compile(rb"(?<!!)\[([^\[\]\r\n]+)\]\(([^()\r\n\s]+)\)")
TIERS = [
    ("A", "Whole counter/article unit", W34["K"]("個 十 問 数 本 歳") + [ARTICLE, COUNTER]),
    ("B", "Deferred source-changed kanji with restoration debt",
     W34["K"]("世 信 優 利 同 太 広 得 成 手 服 洗 然 理 着 茶 許 過 選 配 野 長 険 集")),
    ("C", "Deferred source-changed words", W34["W"]("さっぱり 丘 応用 申請 目")),
    ("D", "Coupled content partners", W34["W"]("利口 太る 得る 過剰 配る")),
    ("E", "Coupled link-only partners", W34["W"]("俳優 克服 免許 冒険 同僚 成功 洗剤 瞳")),
]
COHORT = [p for _, _, paths in TIERS for p in paths]


def body(data):
    text = lf(data)
    return text.split(b"---\n", 2)[2] if text.startswith(b"---\n") else text


def unwrapped(data):
    return LINK.sub(lambda m: m[1], lf(data))


def links(path, data):
    """Relative Markdown destinations, retaining fragments for exact occurrence comparison."""
    result = []
    for match in LINK.finditer(data):
        href = match[2].decode("utf-8")
        file, separator, anchor = href.partition("#")
        if "://" in href or not file.endswith(".md"):
            continue
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), file))
        result.append(resolved + (separator + anchor if separator else ""))
    return result


def destination(link):
    return link.partition("#")[0]


def expected_links(path, accepted, target, base, present):
    a, t, r = (Counter(links(path, data)) for data in (accepted, target, base))
    rows = {}
    for d in sorted(a.keys() | t.keys() | r.keys()):
        excess = max(0, (r[d] - a[d]) - max(0, t[d] - a[d]))
        expected = t[d] + excess if destination(d) in present else 0
        rows[d] = {"accepted": a[d], "target": t[d], "base": r[d], "expected": expected}
    return rows


def missing_runs(source, current):
    original = W13["JAPANESE"].findall(unwrapped(body(source)).decode("utf-8"))
    text = unwrapped(body(current)).decode("utf-8")
    return {run for run in original if run not in text}


def source_hunks(accepted, target):
    """Zero-based, half-open line ranges, including insertions and deletions."""
    a, b = (lf(data).decode("utf-8").splitlines(keepends=True) for data in (accepted, target))
    return [{"op": op, "acceptedRange": [a1, a2], "targetRange": [b1, b2]}
            for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
            if op != "equal"]


def reference_fields(path, target, present):
    fields = (W13["reference_fields"](path, target, dict.fromkeys(present))
              if path.startswith(("kanji/", "words/")) else
              {"omittedQuizExclusions": [], "omittedQuizReadings": {}})
    absent = {destination(d) for d in links(path, target) if destination(d) not in present}
    fields["omittedOptionalLinks"] = W10["relative"](path, absent)
    return fields


def build():
    base, target, accepted = (W13["tree"](rev) for rev in (BASE, SOURCE, PRIOR))
    raw = git("cat-file", "blob", f"{BASE}:{TRACKING}")
    progress_raw = git("cat-file", "blob", f"{BASE}:{PROGRESS}")
    records = {r["path"]: r for r in json.loads(raw)["records"]}
    entries = json.loads(progress_raw)["entries"]
    status = ({e["path"]: e["status"] for e in entries} if isinstance(entries, list)
              else {p: e["status"] for p, e in entries.items()})
    errors, rows = [], {}
    for tier, _, paths in TIERS:
        for p in paths:
            rec = records[p]
            if rec["sourceCommit"] != PRIOR or status[p] != "source-changed":
                errors.append(f"{p}: not an expected source-changed binding")
            if (digest(accepted[p]), digest(lf(accepted[p])), digest(lf(base[p]))) != (
                    rec["sourceRawSha256"], rec["sourceSha256"], rec["ruSha256"]):
                errors.append(f"{p}: immutable source/base hashes differ from the ledger")
            row = {
                "tier": tier,
                "accepted": {"commit": PRIOR, "rawSha256": digest(accepted[p]), "sha256": digest(lf(accepted[p]))},
                "target": {"rawSha256": digest(target[p]), "sha256": digest(lf(target[p])),
                           "crlf": b"\r\n" in target[p]},
                "base": {"rawSha256": digest(base[p]), "sha256": digest(lf(base[p]))},
                "sourceHunks": source_hunks(accepted[p], target[p]),
            }
            if p.endswith(".md"):
                row["links"] = expected_links(p, accepted[p], target[p], base[p], base)
                row.update(reference_fields(p, target[p], base))
                row["newJapanese"] = sorted(missing_runs(target[p], base[p]) - missing_runs(accepted[p], base[p]))
                if p != ARTICLE:
                    row["metadata"], row["metadataConflicts"] = W34["expected_metadata"](
                        meta(accepted[p]), meta(target[p]), meta(base[p]))
                    if row["metadataConflicts"] or row["omittedQuizExclusions"] or row["omittedQuizReadings"]:
                        errors.append(f"{p}: unresolved metadata/quiz omission")
            if p.startswith("kanji/"):
                stroke = "strokes/" + p[6:-3] + ".json"
                row["stroke"] = {"path": stroke, "rawSha256": digest(base[stroke]),
                                 "targetRawIdentical": base[stroke] == target[stroke]}
                if base[stroke] != target[stroke]:
                    errors.append(f"{p}: unexpected stroke change")
            rows[p] = row
    markdown = [row for p, row in rows.items() if p.endswith(".md")]
    summary = {
        "objects": len(rows), "families": dict(Counter(p.split("/")[0] for p in COHORT)),
        "restoreOccurrencesBeforeDecisions": sum(max(0, v["expected"] - v["base"])
                                                for row in markdown for v in row["links"].values()),
        "removeOccurrencesBeforeDecisions": sum(max(0, v["base"] - v["expected"])
                                               for row in markdown for v in row["links"].values()),
        "absentTargetLinkOccurrences": sum(v["target"] for row in markdown for d, v in row["links"].items()
                                          if destination(d) not in base),
        "omittedOptionalLinkValues": sum(len(row["omittedOptionalLinks"]) for row in markdown),
        "omittedOptionalLinkRecords": sum(bool(row["omittedOptionalLinks"]) for row in markdown),
        "crlfTargets": [p for p, row in rows.items() if row["target"]["crlf"]],
    }
    if len(COHORT) != 50 or len(set(COHORT)) != 50:
        errors.append("cohort must contain exactly 50 distinct paths")
    return {
        "schemaVersion": 1, "batch": "W36", "base": BASE, "source": SOURCE, "acceptedSource": PRIOR,
        "decision": "structural intake only; no learner or semantic acceptance",
        "trackingSha256": digest(raw), "progressSha256": digest(progress_raw),
        "tiers": [{"tier": tier, "reason": reason, "paths": paths} for tier, reason, paths in TIERS],
        "inventory": {"status": dict(sorted(Counter(status.values()).items())),
                      "sourceChanged": dict(sorted(Counter(p.split("/")[0] for p, s in status.items()
                                                          if s == "source-changed").items())),
                      "pending": dict(sorted(Counter(p.split("/")[0] for p, s in status.items()
                                                    if s == "pending").items()))},
        "rules": {
            "links": "W34 three-way occurrence rule, with exact fragments; absent omission paths deduplicate fragments.",
            "metadata": "Unmodified W34 expected_metadata; Russian-only guards retained.",
            "japanese": "W34 set/substring and example-pair aids only, not occurrence or semantic proof.",
            "article": "Exact Russian-base edit replay plus reasoned dispositions for all source delta hunks.",
            "counter": "Fixed target projection except root title and expression cue/explanation; existing v2 validator.",
        },
        "records": rows, "summary": summary,
        "outOfScope": "All other runtime objects; global closure and quiz audits; W32 qualified leads; media/device/release/activation; English writes.",
        "errors": errors,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = build()
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=1) + "\n",
                               encoding="utf-8", newline="\n")
    print(json.dumps({"summary": report["summary"], "errors": report["errors"]}, ensure_ascii=True))
    raise SystemExit(int(bool(report["errors"])))


if __name__ == "__main__":
    main()
