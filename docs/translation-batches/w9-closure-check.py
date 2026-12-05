"""Read-only W9 byte, link-count and omission evidence for issue #159."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import subprocess

import yaml

BASE = "c9042d017c509e9e34b09b75ab365998936f913a"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
COHORT = tuple("""
お願いします えっと カセット 仮名遣い 子孫 かじる オーバーコート 三角 冷ます 刺さる
包帯 円周 姓 おやつ あてはまる うどん おかげさまで お手伝いさん ごちそうさま せめて
なんとなく ねじ ぶつかる クーラー ブラシ 下線 不規則 並木 並行 主語 乾杯 仲直り 会館
内線 凍える 分布 刷る 割り算 募集 単数 各々 名所 含める 四つ角 四捨五入 団地 国立 園芸
夕刊 夜間 女房 からかう""".split())
DROPPED = ("わざわざ",)
RECONCILED = {"kanji/姓.md", "words/いじめる.md", "words/お菓子.md",
              "words/宜しく.md", "words/直径.md", "words/菓子.md"}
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
    for item in git("ls-tree", "-r", "-z", revision, "--", "kanji", "words").split(b"\0"):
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
                   if p in {f"words/{w}.md" for w in cohort})


def examples(source, current):
    """Target example sentence/reading pairs kept in the RU card.

    Accepted layouts: `文。 (よみ)`, `文。（よみ）` (same or next line, bulleted or not)
    and the three-line `- 文。` / `  よみ`.
    """
    source, current = source.decode("utf-8"), current.decode("utf-8")
    found = PAREN_EXAMPLE.findall(source) + LINE_EXAMPLE.findall(source)
    missing = [s for s, r in found
               if not re.search(re.escape(s) + r"[ \t]*(?:(?:\r?\n[ \t]+)?[(（]" + re.escape(r)
                                + r"[)）]|\r?\n[ \t]+" + re.escape(r) + r"[ \t]*\r?\n)", current)]
    return len(found), missing


def check():
    base, source = tree(BASE), tree(SOURCE)
    ledger = json.loads(git("show", f"{BASE}:docs/translation-tracking.json"))
    records = {r["path"]: r for r in ledger["records"]}
    progress = json.loads(git("show", f"{BASE}:docs/translation-progress.json"))
    statuses = {e["path"]: e["status"] for e in progress["entries"]}
    active = [w for w in COHORT if (ROOT / f"words/{w}.md").is_file()]
    result = {"base": BASE, "source": SOURCE, "cohort": list(COHORT),
              "droppedCohort": list(DROPPED),
              "evidenceKind": "mechanical-author-intake-not-semantic-acceptance",
              "runtimeCohort": active, "inbound": [], "newLessons": [],
              "deferredInboundLinks": [], "errors": []}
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
        row["baseRecordedOmissions"] = records[path].get("omittedOptionalLinks") or []
        row["baseActualOmissions"] = omissions(path, source[path], original)
        row["currentActualOmissions"] = omissions(path, source[path], current)
        row["previouslyUnlistedOmissions"] = sorted(
            set(row["baseActualOmissions"]) - set(row["baseRecordedOmissions"]))
        row["staleBaseOmissions"] = sorted(
            set(row["baseRecordedOmissions"]) - set(row["baseActualOmissions"]))
        if statuses.get(path) == "source-changed" and path in RECONCILED:
            row["decision"] = "whole-source-reconciliation"
            row["wholeSemanticReviewRequired"] = True
            row["activeTargetCountsMatch"] = actual == expected
            row["addedCohortWrappers"] = dict(actual - before)
            row["sourceExampleCount"], missing = examples(source[path], current)
            row["missingSourceExamples"] = missing
            available = [p for p in set(links(path, source[path])) - set(links(path, current))
                         if (ROOT / p).is_file()]
            row["availableSourceLinksOmitted"] = relative(path, available)
            if not row["activeTargetCountsMatch"] or missing or available:
                result["errors"].append(f"{path}: reconciliation links or examples differ")
        elif statuses.get(path) == "source-changed":
            row["decision"] = "defer-whole-source-reconciliation"
            if current != original:
                result["errors"].append(f"{path}: deferred source-changed card was edited")
        else:
            if statuses.get(path) != "reviewed-current" or before:
                result["errors"].append(f"{path}: unexpected baseline status or cohort link")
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
            row["activeTargetCountsMatch"] = actual == expected
            if not row["wrapperOnly"] or not row["activeTargetCountsMatch"]:
                result["errors"].append(f"{path}: wrapper or target-count mismatch")
        result["inbound"].append(row)
    for word in DROPPED:
        destination = f"words/{word}.md"
        if (ROOT / destination).is_file():
            result["errors"].append(f"{destination}: dropped cohort word was authored")
        for path, original in sorted(base.items()):
            if path in source and cohort_counts(path, source[path], (word,)):
                current = (ROOT / path).read_bytes()
                result["deferredInboundLinks"].append({
                    "path": path, "target": destination,
                    "link": relative(path, {destination})[0],
                    "baseStatus": statuses.get(path),
                    "recordSourceCommit": records[path].get("sourceCommit"),
                    "unchanged": current == original,
                    "reason": "dropped cohort word: target quiz_exclusions name an absent RU word"})
                if current != original:
                    result["errors"].append(f"{path}: card linking a dropped word was edited")
    for word in COHORT:
        path = f"words/{word}.md"
        local = ROOT / path
        if not local.is_file():
            result["newLessons"].append({"path": path, "decision": "not-authored"})
            result["errors"].append(f"{path}: not authored")
            continue
        raw = local.read_bytes()
        omitted = sorted(set(links(path, source[path])) - set(links(path, raw)))
        en_meta, ru_meta = metadata(source[path]), metadata(raw)
        en_exclusions = en_meta.get("quiz_exclusions", [])
        kept = [v for v in en_exclusions if (ROOT / f"words/{v}.md").is_file()]
        ru_exclusions = ru_meta.get("quiz_exclusions", [])
        example_count, missing = examples(source[path], raw)
        row = {"path": path, "decision": "change", "authoringKind": "new-translation",
               "sourceRawSha256": digest(source[path]), "ruRawSha256": digest(raw),
               "sourceTitle": en_meta.get("title"), "ruTitle": ru_meta.get("title"),
               "omittedOptionalLinks": relative(path, omitted),
               "absentLinkTargets": [p for p in omitted if not (ROOT / p).is_file()],
               "sourceQuizExclusions": en_exclusions,
               "keptSourceQuizExclusions": kept,
               "omittedQuizExclusions": [v for v in en_exclusions if v not in kept],
               "ruQuizExclusions": ru_exclusions,
               "addedRuQuizExclusions": [v for v in ru_exclusions if v not in en_exclusions],
               "sourceExampleCount": example_count, "missingSourceExamples": missing,
               "preservedMetadata": all(
                   en_meta.get(key) == ru_meta.get(key)
                   for key in (en_meta.keys() | ru_meta.keys()) - {"title", "quiz_exclusions"})}
        if not row["preservedMetadata"]:
            result["errors"].append(f"{path}: Japanese metadata differs")
        if [v for v in ru_exclusions if v in en_exclusions] != kept:
            result["errors"].append(f"{path}: retained source exclusions differ")
        if missing:
            result["errors"].append(f"{path}: source examples missing: {missing}")
        available = [p for p in omitted if (ROOT / p).is_file()]
        if available:
            result["errors"].append(f"{path}: available source links omitted: {available}")
        result["newLessons"].append(row)
    inbound = result["inbound"]
    lessons = result["newLessons"]
    result["summary"] = {
        "inboundCards": len(inbound),
        "inboundByBaseStatus": dict(Counter(r["baseStatus"] for r in inbound)),
        "changedClosureCards": sum(r["changed"] and r["baseStatus"] == "reviewed-current"
                                   for r in inbound),
        "addedLinkOccurrences": sum(sum(r.get("addedWrappers", {}).values()) for r in inbound),
        "wholeReconciledSourceChangedCards": sum(r["path"] in RECONCILED for r in inbound),
        "reconciledCardLinkOccurrences": sum(sum(r.get("addedCohortWrappers", {}).values())
                                             for r in inbound),
        "deferredSourceChangedCards": sum(r["decision"] == "defer-whole-source-reconciliation"
                                          for r in inbound),
        "deferredInboundLinks": len(result["deferredInboundLinks"]),
        "newRuntimeLessons": len(active),
        "missingLessons": len(COHORT) - len(active),
        "keptSourceExclusionOccurrences": sum(
            len(r.get("keptSourceQuizExclusions", [])) for r in lessons),
        "deferredSourceExclusionOccurrences": sum(
            len(r.get("omittedQuizExclusions", [])) for r in lessons),
        "addedRuExclusionOccurrences": sum(
            len(r.get("addedRuQuizExclusions", [])) for r in lessons),
        "newLessonOmittedLinkEntries": sum(
            len(r.get("omittedOptionalLinks", [])) for r in lessons),
        "newLessonSourceExamples": sum(r.get("sourceExampleCount", 0) for r in lessons),
        "errorCount": len(result["errors"]),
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
