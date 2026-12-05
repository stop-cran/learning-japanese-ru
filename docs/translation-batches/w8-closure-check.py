"""Read-only W8 byte, link-count and omission evidence for issue #157."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import subprocess

import yaml

BASE = "0d4b31de3650f333e4995b60ef0d3c1f22cdff7b"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
COHORT = "塗央境斉整敷遣房献脈斜敬改札芸幹線湿挙片仮温角接混農防算鉄布"
RECONCILED = {f"words/{name}.md" for name in
              "仮定 冷房 応接 改善 整備 整理 斜め 暖房 温暖 片寄る 献立 環境 算盤 脱線 街角 調整 貢献 鉄砲 風呂敷".split()}
LINK = re.compile(rb"(?<!!)\[([^\[\]\r\n]+)\]\(([^()\r\n]+\.md)\)")
ROOT = Path(__file__).resolve().parents[2]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def tree(revision):
    entries = []
    for item in git("ls-tree", "-r", "-z", revision, "--", "kanji", "words", "strokes").split(b"\0"):
        if item:
            info, path = item.split(b"\t", 1)
            mode, kind, oid = info.split()
            if kind == b"blob":
                entries.append((path.decode("utf-8"), oid))
    raw = subprocess.check_output(
        ["git", "cat-file", "--batch"], cwd=ROOT,
        input=b"".join(oid + b"\n" for _, oid in entries))
    result, offset = {}, 0
    for path, oid in entries:
        end = raw.index(b"\n", offset)
        actual, kind, size = raw[offset:end].split()
        assert actual == oid and kind == b"blob", path
        offset = end + 1
        size = int(size)
        result[path] = raw[offset:offset + size]
        offset += size + 1
    assert offset == len(raw)
    return result


def digest(data):
    return sha256(data).hexdigest()


def target(path, link):
    return posixpath.normpath(posixpath.join(posixpath.dirname(path), link))


def links(path, data):
    return [target(path, m[2].decode("utf-8")) for m in LINK.finditer(data)
            if b"://" not in m[2]]


def metadata(data):
    return yaml.safe_load(data.decode("utf-8").split("---", 2)[1])


def relative(path, destinations):
    return sorted(posixpath.relpath(p, posixpath.dirname(path)) for p in destinations)


def omissions(path, source, current):
    return relative(path, set(links(path, source)) - set(links(path, current)))


def cohort_counts(path, data, cohort):
    return Counter(p for p in links(path, data)
                   if p in {f"kanji/{k}.md" for k in cohort})


def check():
    base, source = tree(BASE), tree(SOURCE)
    ledger = json.loads(git("show", f"{BASE}:docs/translation-tracking.json"))
    records = {r["path"]: r for r in ledger["records"]}
    progress = json.loads(git("show", f"{BASE}:docs/translation-progress.json"))
    statuses = {e["path"]: e["status"] for e in progress["entries"]}
    active = "".join(k for k in COHORT if (ROOT / f"kanji/{k}.md").is_file())
    result = {"base": BASE, "source": SOURCE, "cohort": list(COHORT),
              "evidenceKind": "mechanical-author-intake-not-semantic-acceptance",
              "runtimeCohort": list(active), "inbound": [], "newLessons": [],
              "errors": []}
    for path, original in sorted(base.items()):
        if not path.endswith(".md") or path not in source:
            continue
        expected = cohort_counts(path, source[path], COHORT)
        if not expected:
            continue
        current = (ROOT / path).read_bytes()
        actual = cohort_counts(path, current, COHORT)
        before = cohort_counts(path, original, COHORT)
        row = {"path": path, "baseStatus": statuses.get(path),
               "sourceLinks": dict(expected), "baseLinks": dict(before),
               "currentLinks": dict(actual), "changed": current != original,
               "baseRawSha256": digest(original), "ruRawSha256": digest(current)}
        row["baseRecordedOmissions"] = records[path].get("omittedOptionalLinks", [])
        row["baseActualOmissions"] = omissions(path, source[path], original)
        row["currentActualOmissions"] = omissions(path, source[path], current)
        row["previouslyUnlistedOmissions"] = sorted(
            set(row["baseActualOmissions"]) - set(row["baseRecordedOmissions"]))
        row["staleBaseOmissions"] = sorted(
            set(row["baseRecordedOmissions"]) - set(row["baseActualOmissions"]))
        if statuses.get(path) == "source-changed":
            row["unchanged"] = current == original
            if path in RECONCILED:
                row["decision"] = "whole-source-reconciliation-required-by-kanji-link-validator"
                row["wholeSemanticReviewRequired"] = True
                row["activeTargetCountsMatch"] = actual == expected
                row["addedCohortWrappers"] = dict(actual - before)
                examples = re.findall(
                    rb"(?m)^- ([^\r\n]+?[.!?]|[^\r\n]+?" +
                    "[。？！]".encode("utf-8") + rb")(\s+)\(([^()\r\n]+)\)",
                    source[path])
                row["sourceExampleCount"] = len(examples)
                row["sourceExampleLayoutPreserved"] = bool(examples) and all(
                    sentence + space + b"(" + reading + b")" in current
                    for sentence, space, reading in examples)
                if not row["activeTargetCountsMatch"] or not row["sourceExampleLayoutPreserved"]:
                    result["errors"].append(f"{path}: reconciliation links or examples differ")
            else:
                row["decision"] = "defer-whole-source-reconciliation"
                if current != original:
                    result["errors"].append(f"{path}: deferred source-changed card was edited")
        else:
            if statuses.get(path) != "reviewed-current" or before:
                result["errors"].append(f"{path}: unexpected baseline status or cohort link")
            additions = expected - before
            added_targets = {p for p in additions if p[6:-3] in active}
            removed = Counter()

            def unwrap(match):
                destination = target(path, match[2].decode("utf-8"))
                if destination in added_targets:
                    removed[destination] += 1
                    return match[1]
                return match[0]

            restored_base = LINK.sub(unwrap, current)
            row["decision"] = "restore-link-wrappers"
            row["wrapperOnly"] = restored_base == original
            row["addedWrappers"] = dict(removed)
            row["activeTargetCountsMatch"] = actual == expected
            row["deferredTargets"] = [p for p in expected if p[6:-3] not in active]
            if not row["wrapperOnly"] or not row["activeTargetCountsMatch"]:
                result["errors"].append(f"{path}: wrapper or target-count mismatch")
        result["inbound"].append(row)
    for k in COHORT:
        path = f"kanji/{k}.md"
        local = ROOT / path
        if not local.is_file():
            result["newLessons"].append({"path": path, "decision": "not-authored"})
            result["errors"].append(f"{path}: not authored")
            continue
        raw = local.read_bytes()
        stroke = ROOT / f"strokes/{k}.json"
        stroke_raw = stroke.read_bytes() if stroke.is_file() else b""
        source_stroke = source[f"strokes/{k}.json"]
        omitted = sorted(set(links(path, source[path])) - set(links(path, raw)))
        en_meta, ru_meta = metadata(source[path]), metadata(raw)
        en_exclusions = en_meta.get("quiz_exclusions", [])
        kept = [v for v in en_exclusions if (ROOT / f"kanji/{v}.md").is_file()]
        deferred = [v for v in en_exclusions if v not in kept]
        ru_exclusions = ru_meta.get("quiz_exclusions", [])
        row = {"path": path, "decision": "change",
               "authoringKind": "reauthor-held-seed" if k in "塗央境" else "new-translation",
               "sourceRawSha256": digest(source[path]), "ruRawSha256": digest(raw),
               "sourceLfSha256": digest(source[path].replace(b"\r\n", b"\n")),
               "ruLfSha256": digest(raw.replace(b"\r\n", b"\n")),
               "strokeRawSha256": digest(stroke_raw),
               "sourceStrokeRawSha256": digest(source_stroke),
               "strokeByteIdentical": stroke_raw == source_stroke,
               "omittedOptionalLinks": relative(path, omitted),
               "absentLinkTargets": [p for p in omitted if not (ROOT / p).is_file()],
               "sourceQuizExclusions": en_exclusions,
               "keptSourceQuizExclusions": kept,
               "omittedQuizExclusions": deferred,
               "ruQuizExclusions": ru_exclusions,
               "addedRuQuizExclusions": [v for v in ru_exclusions if v not in en_exclusions],
               "sourceDistractors": en_meta["distractors"],
               "ruDistractors": ru_meta["distractors"],
               "removedDistractors": [v for v in en_meta["distractors"]
                                     if v not in ru_meta["distractors"]],
               "addedDistractors": [v for v in ru_meta["distractors"]
                                   if v not in en_meta["distractors"]],
               "preservedMetadata": all(
                   en_meta.get(key) == ru_meta.get(key)
                   for key in (en_meta.keys() | ru_meta.keys()) -
                   {"title", "distractors", "quiz_exclusions"})}
        if not row["strokeByteIdentical"]:
            result["errors"].append(f"{path}: stroke differs")
        if not row["preservedMetadata"]:
            result["errors"].append(f"{path}: Japanese metadata differs")
        if [v for v in ru_exclusions if v in en_exclusions] != kept:
            result["errors"].append(f"{path}: retained source exclusions differ")
        available_omissions = [p for p in omitted if (ROOT / p).is_file()]
        if available_omissions:
            result["errors"].append(f"{path}: available source links omitted: {available_omissions}")
        result["newLessons"].append(row)
    result["summary"] = {
        "inboundCards": len(result["inbound"]),
        "inboundByBaseStatus": dict(Counter(r["baseStatus"] for r in result["inbound"])),
        "changedClosureCards": sum(r["changed"] and r["baseStatus"] == "reviewed-current"
                                   for r in result["inbound"]),
        "addedLinkOccurrences": sum(sum(r.get("addedWrappers", {}).values())
                                    for r in result["inbound"]),
        "wholeReconciledSourceChangedCards": sum(r["path"] in RECONCILED
                                                for r in result["inbound"]),
        "reconciledCardLinkOccurrences": sum(sum(r.get("addedCohortWrappers", {}).values())
                                             for r in result["inbound"]),
        "deferredSourceChangedCards": sum(r["decision"] == "defer-whole-source-reconciliation"
                                          for r in result["inbound"]),
        "newRuntimeLessons": len(active),
        "missingLessons": len(COHORT) - len(active),
        "allAuthored": all(r["decision"] != "not-authored" for r in result["newLessons"]),
        "keptSourceExclusionOccurrences": sum(
            len(r.get("keptSourceQuizExclusions", [])) for r in result["newLessons"]),
        "deferredSourceExclusionOccurrences": sum(
            len(r.get("omittedQuizExclusions", [])) for r in result["newLessons"]),
        "addedRuExclusionOccurrences": sum(
            len(r.get("addedRuQuizExclusions", [])) for r in result["newLessons"]),
        "newLessonOmittedLinkEntries": sum(
            len(r.get("omittedOptionalLinks", [])) for r in result["newLessons"]),
        "errorCount": len(result["errors"]),
    }
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = check()
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n",
                               encoding="utf-8")
    print(json.dumps(report["summary"], ensure_ascii=False, sort_keys=True))
    for error in report["errors"]:
        print(error)
    raise SystemExit(bool(report["errors"]))
