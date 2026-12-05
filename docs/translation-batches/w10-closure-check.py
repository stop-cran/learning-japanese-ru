"""Read-only W10 byte, link-count, restoration and omission evidence for issue #161."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import subprocess

import yaml

BASE = "0d2a21d268687a5ecb7dc62acc0657e8adb1a287"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
COHORT = "催儀勧執希幣床授推提揚施普筋納総群致装諸贈逮阪順稚童測貨油溶灯課象量"
RECONCILED = {f"words/{name}.md" for name in """
一致 催促 儀式 勧める 執筆 実施 授業 推定 推薦 提出 提案 教授 礼儀 筋 筋肉 納める 納得
紙幣 致す 行儀 逮捕 順序 鷹揚""".split()}
# W8 deferred these direct source exclusions and distractors because the targets were absent.
RESTORED_EXCLUSIONS = {"仮": "装", "房": "群", "挙": "揚催儀執逮勧提推", "整": "順",
                       "敷": "普床", "斉": "総諸", "斜": "阪", "献": "贈授施納幣",
                       "脈": "希筋", "遣": "致贈授施"}
RESTORED_DISTRACTORS = {"布": "希", "線": "総"}
LINK = re.compile(rb"(?<!!)\[([^\[\]\r\n]+)\]\(([^()\r\n]+\.md)\)")
PAREN_EXAMPLE = re.compile(
    r"(?m)^(?:- )?([^\r\n]*?[\u3040-\u30ff\u4e00-\u9fff][^\r\n]*?[。？！?!])"
    r"[ \t]*(?:\r?\n[ \t]+)?[(（]([^()（）\r\n]*[\u3040-\u30ff][^()（）\r\n]*)[)）]")
LINE_EXAMPLE = re.compile(
    r"(?m)^- ([^\r\n]+?[。？！.!?])[ \t]*\r?\n[ \t]+([\u3040-\u30ff、。？！・ 　]+?)[ \t]*\r?\n")
ROOT = Path(__file__).resolve().parents[2]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def tree(revision):
    entries = []
    for item in git("ls-tree", "-r", "-z", revision, "--", "kanji", "words", "strokes").split(b"\0"):
        if item:
            info, path = item.split(b"\t", 1)
            _mode, kind, oid = info.split()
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


def local_tree():
    result = {}
    for folder in ("kanji", "words", "strokes"):
        for item in (ROOT / folder).iterdir():
            if item.is_file():
                result[f"{folder}/{item.name}"] = item.read_bytes()
    return result


def digest(data):
    return sha256(data).hexdigest()


def target(path, link):
    return posixpath.normpath(posixpath.join(posixpath.dirname(path), link))


def links(path, data):
    return [target(path, m[2].decode("utf-8")) for m in LINK.finditer(data)
            if b"://" not in m[2]]


def front(data):
    return data.decode("utf-8").split("---", 2)[1]


def metadata(data):
    return yaml.safe_load(front(data))


def relative(path, destinations):
    return sorted(posixpath.relpath(p, posixpath.dirname(path)) for p in destinations)


def omissions(path, source, current):
    return relative(path, set(links(path, source)) - set(links(path, current)))


def cohort_counts(path, data):
    return Counter(p for p in links(path, data)
                   if p in {f"kanji/{k}.md" for k in COHORT})


def examples(source, current):
    """Target example sentence/reading pairs kept in the RU card (W9 layouts)."""
    source, current = source.decode("utf-8"), current.decode("utf-8")
    found = PAREN_EXAMPLE.findall(source) + LINE_EXAMPLE.findall(source)
    missing = [s for s, r in found
               if not re.search(re.escape(s) + r"[ \t]*(?:(?:\r?\n[ \t]+)?[(（]" + re.escape(r)
                                + r"[)）]|\r?\n[ \t]+" + re.escape(r) + r"[ \t]*\r?\n)", current)]
    return len(found), missing


def reading_links(path, data, reading):
    """Link targets in the source `## Readings` table rows for one reading."""
    found = []
    for line in data.decode("utf-8").splitlines():
        cells = line.strip().strip("|").split("|")
        if line.strip().startswith("|") and len(cells) > 2 and cells[0].strip(" *`") == reading:
            found += links(path, "|".join(cells[2:]).encode("utf-8"))
    return found


def ordered_subset(values, reference):
    """Entries of `reference` that occur in `values`, in `values` order."""
    return [v for v in values if v in reference]


def restoration(path, original, current, source, exists, errors):
    """Check one W8 lesson whose deferred exclusions or distractors W10 restores."""
    kanji = path[6:-3]
    base_meta, ru_meta, en_meta = metadata(original), metadata(current), metadata(source)
    other = lambda text: [line for line in text.splitlines()
                          if not line.startswith(("quiz_exclusions:", "distractors:"))]
    row = {"restoredExclusions": list(RESTORED_EXCLUSIONS.get(kanji, "")),
           "restoredDistractors": list(RESTORED_DISTRACTORS.get(kanji, "")),
           "baseQuizExclusions": base_meta.get("quiz_exclusions", []),
           "ruQuizExclusions": ru_meta.get("quiz_exclusions", []),
           "baseDistractors": base_meta["distractors"], "ruDistractors": ru_meta["distractors"],
           "otherMetadataUnchanged": other(front(original)) == other(front(current))}
    en_exclusions = en_meta.get("quiz_exclusions", [])
    expected = set(row["baseQuizExclusions"]) | set(row["restoredExclusions"])
    row["exclusionsRestored"] = (
        set(row["ruQuizExclusions"]) == expected
        and len(row["ruQuizExclusions"]) == len(expected)
        and ordered_subset(row["ruQuizExclusions"], en_exclusions)
        == [v for v in en_exclusions if exists(f"kanji/{v}.md")])
    row["remainingAbsentExclusions"] = [v for v in en_exclusions if not exists(f"kanji/{v}.md")]
    en_distractors = en_meta["distractors"]
    row["distractorsRestored"] = (
        ordered_subset(row["ruDistractors"], en_distractors)
        == [v for v in en_distractors if exists(f"kanji/{v}.md")]
        and (bool(row["restoredDistractors"]) or row["ruDistractors"] == row["baseDistractors"]))
    if not (row["otherMetadataUnchanged"] and row["exclusionsRestored"]
            and row["distractorsRestored"]):
        errors.append(f"{path}: restoration metadata differs")
    return row


def check():
    base, source = tree(BASE), tree(SOURCE)
    local = local_tree()
    exists = local.__contains__
    ledger = json.loads(git("show", f"{BASE}:docs/translation-tracking.json"))
    records = {r["path"]: r for r in ledger["records"]}
    progress = json.loads(git("show", f"{BASE}:docs/translation-progress.json"))
    statuses = {e["path"]: e["status"] for e in progress["entries"]}
    active = "".join(k for k in COHORT if exists(f"kanji/{k}.md"))
    result = {"base": BASE, "source": SOURCE, "cohort": list(COHORT),
              "evidenceKind": "mechanical-author-intake-not-semantic-acceptance",
              "runtimeCohort": list(active), "inbound": [], "restorations": [],
              "newLessons": [], "unexpectedChanges": [], "errors": []}
    errors = result["errors"]
    restored = {f"kanji/{k}.md" for k in RESTORED_EXCLUSIONS.keys() | RESTORED_DISTRACTORS.keys()}
    new = {f"kanji/{k}.md" for k in COHORT} | {f"strokes/{k}.json" for k in COHORT}
    inbound_paths = set()
    for path, original in sorted(base.items()):
        if not path.endswith(".md") or path not in source:
            continue
        expected = cohort_counts(path, source[path])
        if not expected:
            continue
        inbound_paths.add(path)
        current = local.get(path, b"")
        actual = cohort_counts(path, current)
        before = cohort_counts(path, original)
        row = {"path": path, "baseStatus": statuses.get(path),
               "sourceLinks": dict(expected), "baseLinks": dict(before),
               "currentLinks": dict(actual), "changed": current != original,
               "baseRawSha256": digest(original), "ruRawSha256": digest(current)}
        row["baseRecordedOmissions"] = records[path].get("omittedOptionalLinks") or []
        row["baseActualOmissions"] = omissions(path, source[path], original)
        row["currentActualOmissions"] = omissions(path, source[path], current)
        row["activeTargetCountsMatch"] = actual == expected
        if statuses.get(path) == "source-changed" and path in RECONCILED:
            row["decision"] = "whole-source-reconciliation"
            row["wholeSemanticReviewRequired"] = True
            row["addedCohortWrappers"] = dict(actual - before)
            row["sourceExampleCount"], missing = examples(source[path], current)
            row["missingSourceExamples"] = missing
            available = [p for p in set(links(path, source[path])) - set(links(path, current))
                         if exists(p)]
            row["availableSourceLinksOmitted"] = relative(path, available)
            if not row["activeTargetCountsMatch"] or missing or available:
                errors.append(f"{path}: reconciliation links or examples differ")
        elif statuses.get(path) == "source-changed":
            row["decision"] = "defer-whole-source-reconciliation"
            if current != original:
                errors.append(f"{path}: deferred source-changed card was edited")
        elif statuses.get(path) != "reviewed-current" or before:
            row["decision"] = "unexpected"
            errors.append(f"{path}: unexpected baseline status or cohort link")
        elif path in restored:
            row["decision"] = "restore-links-and-deferred-pairs"
            row["wholeSemanticReviewRequired"] = True
            if not row["activeTargetCountsMatch"]:
                errors.append(f"{path}: restoration link counts differ")
        else:
            additions = expected - before
            removed = Counter()

            def unwrap(match):
                destination = target(path, match[2].decode("utf-8"))
                if destination in additions:
                    removed[destination] += 1
                    return match[1]
                return match[0]

            row["decision"] = "restore-link-wrappers"
            row["wrapperOnly"] = LINK.sub(unwrap, current) == original
            row["addedWrappers"] = dict(removed)
            if not row["wrapperOnly"] or not row["activeTargetCountsMatch"]:
                errors.append(f"{path}: wrapper or target-count mismatch")
        result["inbound"].append(row)
    for path in sorted(restored):
        row = {"path": path, "baseStatus": statuses.get(path), "inbound": path in inbound_paths,
               "changed": local.get(path) != base[path],
               "baseRawSha256": digest(base[path]), "ruRawSha256": digest(local.get(path, b""))}
        row.update(restoration(path, base[path], local.get(path, b""), source[path],
                               exists, errors))
        result["restorations"].append(row)
    allowed = new | restored | inbound_paths
    for path in sorted(set(base) | set(local)):
        if path not in allowed and base.get(path) != local.get(path):
            result["unexpectedChanges"].append(path)
            errors.append(f"{path}: changed outside the W10 scope")
    for k in COHORT:
        path = f"kanji/{k}.md"
        if not exists(path):
            result["newLessons"].append({"path": path, "decision": "not-authored"})
            errors.append(f"{path}: not authored")
            continue
        raw = local[path]
        stroke_raw = local.get(f"strokes/{k}.json", b"")
        source_stroke = source[f"strokes/{k}.json"]
        omitted = sorted(set(links(path, source[path])) - set(links(path, raw)))
        en_meta, ru_meta = metadata(source[path]), metadata(raw)
        en_exclusions = en_meta.get("quiz_exclusions", [])
        kept = [v for v in en_exclusions if exists(f"kanji/{v}.md")]
        ru_exclusions = ru_meta.get("quiz_exclusions", [])
        row = {"path": path, "decision": "change", "authoringKind": "new-translation",
               "sourceRawSha256": digest(source[path]), "ruRawSha256": digest(raw),
               "sourceLfSha256": digest(source[path].replace(b"\r\n", b"\n")),
               "ruLfSha256": digest(raw.replace(b"\r\n", b"\n")),
               "strokeRawSha256": digest(stroke_raw),
               "sourceStrokeRawSha256": digest(source_stroke),
               "strokeByteIdentical": stroke_raw == source_stroke,
               "sourceTitle": en_meta.get("title"), "ruTitle": ru_meta.get("title"),
               "omittedOptionalLinks": relative(path, omitted),
               "absentLinkTargets": [p for p in omitted if not exists(p)],
               "sourceQuizExclusions": en_exclusions,
               "keptSourceQuizExclusions": kept,
               "omittedQuizExclusions": [v for v in en_exclusions if v not in kept],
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
                   {"title", "distractors", "quiz_exclusions", "quizOnyomi", "quizKunyomi"})}
        narrowed = {}
        for key in ("quizOnyomi", "quizKunyomi"):
            en_readings, ru_readings = en_meta.get(key), ru_meta.get(key)
            if en_readings == ru_readings:
                continue
            dropped = [v for v in en_readings or [] if v not in (ru_readings or [])]
            narrowed[key] = dropped
            if en_readings is None:
                errors.append(f"{path}: {key} added although the source has none")
            elif not isinstance(ru_readings, list) or \
                    ordered_subset(en_readings, ru_readings) != ru_readings:
                errors.append(f"{path}: {key} is not an ordered subset of the source")
            for reading in dropped:
                linked = reading_links(path, source[path], reading)
                if not linked:
                    errors.append(
                        f"{path}: {key} {reading} dropped without a linked source example")
                elif any(exists(p) for p in linked):
                    errors.append(f"{path}: {key} {reading} dropped although its example exists")
        row["omittedQuizReadings"] = narrowed
        if not row["strokeByteIdentical"]:
            errors.append(f"{path}: stroke differs")
        if not row["preservedMetadata"]:
            errors.append(f"{path}: Japanese metadata differs")
        if [v for v in ru_exclusions if v in en_exclusions] != kept:
            errors.append(f"{path}: retained source exclusions differ")
        if [v for v in en_meta["distractors"] if exists(f"kanji/{v}.md")] != \
                ordered_subset(ru_meta["distractors"], en_meta["distractors"]):
            errors.append(f"{path}: available source distractors not retained in order")
        available = [p for p in omitted if exists(p)]
        if available:
            errors.append(f"{path}: available source links omitted: {available}")
        result["newLessons"].append(row)
    inbound, lessons = result["inbound"], result["newLessons"]
    result["summary"] = {
        "inboundCards": len(inbound),
        "inboundByBaseStatus": dict(Counter(r["baseStatus"] for r in inbound)),
        "wrapperClosureCards": sum(r["decision"] == "restore-link-wrappers" for r in inbound),
        "addedLinkOccurrences": sum(sum(r.get("addedWrappers", {}).values()) for r in inbound),
        "wholeReconciledSourceChangedCards": sum(r["path"] in RECONCILED for r in inbound),
        "reconciledCardLinkOccurrences": sum(sum(r.get("addedCohortWrappers", {}).values())
                                             for r in inbound),
        "restorationCards": len(result["restorations"]),
        "restorationInboundLinkOccurrences": sum(
            sum((Counter(r["currentLinks"]) - Counter(r["baseLinks"])).values())
            for r in inbound if r["decision"] == "restore-links-and-deferred-pairs"),
        "restoredExclusionPairs": sum(len(r["restoredExclusions"])
                                      for r in result["restorations"]),
        "restoredDistractors": sum(len(r["restoredDistractors"])
                                   for r in result["restorations"]),
        "deferredSourceChangedCards": sum(r["decision"] == "defer-whole-source-reconciliation"
                                          for r in inbound),
        "newRuntimeLessons": len(active),
        "missingLessons": len(COHORT) - len(active),
        "keptSourceExclusionOccurrences": sum(
            len(r.get("keptSourceQuizExclusions", [])) for r in lessons),
        "deferredSourceExclusionOccurrences": sum(
            len(r.get("omittedQuizExclusions", [])) for r in lessons),
        "addedRuExclusionOccurrences": sum(
            len(r.get("addedRuQuizExclusions", [])) for r in lessons),
        "replacedDistractorOccurrences": sum(
            len(r.get("addedDistractors", [])) for r in lessons),
        "newLessonOmittedQuizReadings": sum(
            len(v) for r in lessons for v in r.get("omittedQuizReadings", {}).values()),
        "newLessonOmittedLinkEntries": sum(
            len(r.get("omittedOptionalLinks", [])) for r in lessons),
        "unexpectedChanges": len(result["unexpectedChanges"]),
        "errorCount": len(errors),
    }
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    report = check()
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n",
                               encoding="utf-8", newline="\n")
    print(json.dumps(report["summary"], ensure_ascii=False, sort_keys=True))
    for error in report["errors"]:
        print(error)
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
