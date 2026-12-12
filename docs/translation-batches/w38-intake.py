"""Immutable structural intake for W38 (#219); not semantic acceptance."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy


HERE = Path(__file__).resolve().parent
W36 = runpy.run_path(str(HERE / "w36-intake.py"))
W34, W13, W10 = W36["W34"], W36["W13"], W36["W10"]
git, digest, lf, meta = W36["git"], W36["digest"], W36["lf"], W36["meta"]
BASE = "badac2b66e87a56af0e934e75b61eedb5a7c759c"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
TRACKING = "docs/translation-tracking.json"
PROGRESS = "docs/translation-progress.json"
NEW = "kanji/騒.md"
STROKE = "strokes/騒.json"
TIERS = [
    ("A", "Ki expressions", W34["K"]("気") + W34["W"]("気 元気 天気 平気 空気 気に入る 気を付ける 気付く 雰囲気")),
    ("B", "Noun formation", W34["K"]("安") + W34["W"]("休み 帰り 広さ 泳ぎ 考え 読み")),
    ("C", "Compound sound changes and ways/arts", W34["W"]("失敗 学校 花火") + W34["K"]("流 術") + W34["W"]("医学")),
    ("D", "New kanji and inbound restoration", [NEW] + W34["W"]("物騒 騒ぐ 騒音 騒ぎ 騒がしい 騒々しい")),
    ("E", "Mimetic comparison partners", W34["W"](
        "ぎゅうぎゅう くよくよ ぐしゃぐしゃ ぐずぐず ぐったり ころころ しっかり すいすい ちらちら にやにや "
        "ねばねば はらはら ひょいと ひんやり びしょびしょ ふらふら ふわふわ ぶかぶか ぷにぷに べたべた "
        "ぼろぼろ ぎっしり ぴったり")),
]
COHORT = [p for _, _, paths in TIERS for p in paths]
RUNTIME = set(COHORT) | {STROKE}


def identity(revision, path, data):
    return {"gitBlob": git("rev-parse", f"{revision}:{path}").decode().strip(),
            "rawSha256": digest(data), "sha256": digest(lf(data)), "crlf": b"\r\n" in data}


def presence_hunks(accepted, target):
    lines = lf(target).decode("utf-8").splitlines()
    return [h for h in W36["source_hunks"](accepted, target)
            if re.search(r"\bcard\b|linked above", "\n".join(lines[slice(*h["targetRange"])]), re.I)]


def build():
    base, target, accepted = (W13["tree"](revision) for revision in (BASE, SOURCE, PRIOR))
    tracking_raw = git("cat-file", "blob", f"{BASE}:{TRACKING}")
    progress_raw = git("cat-file", "blob", f"{BASE}:{PROGRESS}")
    ledger = json.loads(tracking_raw)
    records = {r["path"]: r for r in ledger["records"]}
    status = {e["path"]: e["status"] for e in json.loads(progress_raw)["entries"]}
    present = set(base) | {NEW, STROKE}
    rows, errors = {}, []
    for p in COHORT:
        t = target[p]
        a, b = (b"", b"") if p == NEW else (accepted[p], base[p])
        is_new = p == NEW
        row = {
            "kind": "new-translation" if is_new else "reconcile",
            "status": status[p], "target": identity(SOURCE, p, t),
            "accepted": None if is_new else identity(PRIOR, p, a),
            "base": None if is_new else identity(BASE, p, b),
            "sourceHunks": W36["source_hunks"](a, t),
            "presenceHunks": presence_hunks(a, t) if not is_new else [],
            "links": W36["expected_links"](p, a, t, b, present),
            "newJapanese": sorted(W36["missing_runs"](t, b) - W36["missing_runs"](a, b)),
            **W36["reference_fields"](p, t, present),
            "previousOmittedOptionalLinks": records.get(p, {}).get("omittedOptionalLinks", []),
        }
        if is_new:
            row["metadata"] = meta(t)
            row["metadataConflicts"] = {}
            if p in base or status[p] != "pending":
                errors.append(f"{p}: expected a pending absent object")
        else:
            rec = records[p]
            if rec["sourceCommit"] != PRIOR or status[p] != "source-changed":
                errors.append(f"{p}: accepted revision/status differs")
            if (digest(a), digest(lf(a)), digest(lf(b))) != (
                    rec["sourceRawSha256"], rec["sourceSha256"], rec["ruSha256"]):
                errors.append(f"{p}: source/base ledger hashes differ")
            row["metadata"], row["metadataConflicts"] = W34["expected_metadata"](meta(a), meta(t), meta(b))
            if row["metadata"] != meta(b):
                errors.append(f"{p}: unexpected metadata change")
            row["class"] = "link-only" if W34["unwrapped_body"](a) == W34["unwrapped_body"](t) else "content"
            row["russianOnlyExclusions"] = [v for v in meta(b).get("quiz_exclusions", [])
                                           if v not in meta(a).get("quiz_exclusions", [])
                                           and v not in meta(t).get("quiz_exclusions", [])]
        if row["metadataConflicts"] or row["omittedQuizExclusions"] or row["omittedQuizReadings"]:
            errors.append(f"{p}: unexpected omitted guard/reading or metadata conflict")
        if p.startswith("kanji/") and not is_new:
            stroke = f"strokes/{Path(p).stem}.json"
            if base[stroke] != target[stroke]:
                errors.append(f"{p}: existing stroke differs from target")
        rows[p] = row
    before_values = sum(len(r.get("omittedOptionalLinks", [])) for r in records.values())
    before_records = sum(bool(r.get("omittedOptionalLinks")) for r in records.values())
    old_values = sum(len(r["previousOmittedOptionalLinks"]) for r in rows.values())
    old_records = sum(bool(r["previousOmittedOptionalLinks"]) for r in rows.values())
    new_values = sum(len(r["omittedOptionalLinks"]) for r in rows.values())
    new_records = sum(bool(r["omittedOptionalLinks"]) for r in rows.values())
    summary = {
        "cards": len(rows), "assets": 1, "adoptedReconciled": len(rows) - 1,
        "classes": dict(Counter(r.get("class", "new") for r in rows.values())),
        "restorations": sum(max(0, v["expected"] - v["base"]) for r in rows.values()
                            if r["kind"] == "reconcile" for v in r["links"].values()),
        "absentLinkOccurrences": sum(v["target"] for r in rows.values() for d, v in r["links"].items()
                                    if W36["destination"](d) not in present),
        "cohortOmissions": [new_values, new_records],
        "ledgerOmissionsBefore": [before_values, before_records],
        "ledgerOmissionsAfter": [before_values - old_values + new_values,
                                 before_records - old_records + new_records],
        "russianOnlyExclusions": sum(len(r.get("russianOnlyExclusions", [])) for r in rows.values()),
        "newJapaneseInReconciledCards": sum(len(r["newJapanese"]) for p, r in rows.items() if p != NEW),
        "crlfTargets": sorted(p for p, r in rows.items() if r["target"]["crlf"]),
    }
    expected = {"cards": 53, "restorations": 6, "absentLinkOccurrences": 104,
                "cohortOmissions": [103, 47], "ledgerOmissionsBefore": [714, 471],
                "ledgerOmissionsAfter": [814, 516], "russianOnlyExclusions": 74,
                "newJapaneseInReconciledCards": 71}
    errors += [f"{k}: unexpected aggregate" for k, v in expected.items() if summary[k] != v]
    if STROKE in base or status[STROKE] != "pending":
        errors.append("new stroke is not pending and absent")
    return {
        "schemaVersion": 1, "batch": "W38", "base": BASE, "source": SOURCE, "acceptedSource": PRIOR,
        "decision": "structural intake only; no learner or semantic acceptance",
        "trackingSha256": digest(tracking_raw), "progressSha256": digest(progress_raw),
        "tiers": [{"tier": t, "reason": reason, "paths": paths} for t, reason, paths in TIERS],
        "records": rows, "assets": {STROKE: identity(SOURCE, STROKE, target[STROKE])},
        "summary": summary, "errors": errors,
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
