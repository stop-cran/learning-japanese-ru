"""Reproduce W42's 100-path freeze or remeasure it on a later published baseline."""
import argparse
from collections import Counter
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
W40 = runpy.run_path(str(HERE / "w40-intake.py"))
W36, W13, W10 = (W40[k] for k in ("W36", "W13", "W10"))
git, digest, lf, identity, load, full, metadata, write = (
    W40[k] for k in ("git", "digest", "lf", "identity", "load", "full", "metadata", "write"))
BASE = "de78cd6a7a8e0515dd30f58ca49d7fea9f07b30f"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
TRACKING, PROGRESS = "docs/translation-tracking.json", "docs/translation-progress.json"
KANJI = {f"kanji/{k}.md" for k in "企伯健傑傘僕博哲垂堀奏契姿宗嵐巣康廊弾微志悠批泣滞誕酔隠飽驚"}
STROKES = {f"strokes/{Path(p).stem}.json" for p in KANJI}
W41 = set("""grammar/conditionals-core.json grammar/conditionals-contexts.json articles/japanese-conditionals.md
articles/about-targets-and-perspectives.md articles/japanese-listing-and-examples.md
words/場合.md grammar/time-linking.json""".split())
ANCHORS = {}
for entry in """
企業:25:企 伯母さん:30:伯 健康:25:健 健康:25:康 傑作:28:傑 傘:31:傘 僕:32:僕
博士:28:博 博物館:25:博 哲学:24:哲 垂直:25:垂 契約:27:契 姿:28:姿 宗教:25:宗
嵐:27:嵐 巣:26:巣 廊下:24:廊 弾:24:弾 弾く:29:弾 微妙:25:微 微笑む:28:微
悠々:29:悠 意志:25:志 批判:28:批 批評:26:批 泣く:33:泣 渋滞:26:滞 滞在:24:滞
演奏:25:奏 濠:25:堀 誕生:27:誕 誕生日:24:誕 酔う:29:酔 酔っ払い:27:酔
隠す:31:隠 隠れる:32:隠 顕微鏡:26:微 飽きる:25:飽 飽くまで:28:飽 驚かす:25:驚 驚く:29:驚
""".split():
    word, line, char = entry.split(":")
    ANCHORS.setdefault(f"words/{word}.md", []).append((int(line), char))
CARDS, RUNTIME = KANJI | ANCHORS.keys(), KANJI | STROKES | ANCHORS.keys()
READING_OMISSIONS = {
    "kanji/企.md": {"quizKunyomi": ["くわだ.てる"]},
    "kanji/伯.md": {"quizOnyomi": ["ハク"]},
    "kanji/姿.md": {"quizOnyomi": ["シ"]},
    "kanji/弾.md": {"quizOnyomi": ["ダン"]},
}
LEGACY_CRLF = {"words/傘.md", "words/廊下.md", "words/弾く.md"}
ACCEPTED_SOURCES = {"words/微笑む.md": "5f460b85b391404e7da01be0a0cded78243b7538"}


def totals(records, key):
    records = list(records)
    return [sum(len(r.get(key, [])) for r in records), sum(bool(r.get(key)) for r in records)]


def base_binding_errors(path, record, accepted, base):
    expected = (ACCEPTED_SOURCES.get(path, PRIOR), digest(accepted), digest(lf(accepted)), digest(lf(base)))
    actual = tuple(record.get(k) for k in ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruSha256"))
    if actual != expected:
        return [f"{path}: accepted source or normalized Russian binding differs"]
    raw = record.get("ruGitRawSha256", record.get("ruRawSha256"))
    if raw == digest(base):
        return []
    # These three historical receipts describe CRLF worktree bytes, not the LF Git blob.
    if (path in LEGACY_CRLF and "ruGitRawSha256" not in record
            and raw == digest(lf(base).replace(b"\n", b"\r\n"))):
        return []
    return [f"{path}: Russian raw binding differs from its declared byte domain"]


def build(rev=BASE):
    full(rev)
    orig, src, prior = (W13["tree"](r) for r in (rev, SOURCE, PRIOR))
    present = orig.keys() | KANJI | STROKES
    records = {r["path"]: r for r in load(rev, TRACKING)["records"]}
    progress = load(rev, PROGRESS)
    status = {e["path"]: e["status"] for e in progress["entries"]}
    if progress["targetCommit"] != SOURCE:
        raise ValueError("fixed source binding changed")
    reserved = set(load(BASE, "docs/translation-batches/w40-intake.json")["records"])
    if len(RUNTIME) != 100 or RUNTIME & (reserved | W41):
        raise ValueError("W42 runtime freeze or W40/W41 disjointness changed")
    if rev != BASE:
        initial = W13["tree"](BASE)
        if any(orig.get(p) != initial[p] for p in reserved | ANCHORS.keys()):
            raise ValueError("later baseline changes W40 or a frozen W42 owner; remeasure")
    rows = {}
    for path in sorted(RUNTIME):
        exists = path in ANCHORS
        if (path in orig, path in records, status[path]) != (
                exists, exists, "source-changed" if exists else "pending"):
            raise ValueError(f"{path}: unexpected baseline presence or status")
        source = src[path]
        accepted_revision = ACCEPTED_SOURCES.get(path, PRIOR)
        old = (git("cat-file", "blob", f"{accepted_revision}:{path}")
               if exists and accepted_revision != PRIOR else prior[path] if exists else b"")
        base = orig[path] if exists else b""
        row = rows[path] = {
            "class": "copy" if path in STROKES else "new" if path in KANJI else "link-only",
            "target": identity(source),
            "accepted": identity(old) | {"commit": accepted_revision} if exists else None,
            "base": identity(base) if exists else None,
        }
        if path in STROKES:
            continue
        if exists:
            errors = base_binding_errors(path, records[path], old, base)
            if errors:
                raise ValueError("; ".join(errors))
            if W36["W34"]["unwrapped_body"](source) != W36["W34"]["unwrapped_body"](old):
                raise ValueError(f"{path}: source delta is not wrapper-only")
            row["historicalRuRawSha256"] = records[path]["ruRawSha256"]
            row["historicalRawDomain"] = (
                "Git blob" if records[path]["ruRawSha256"] == digest(base) else "CRLF worktree")
        links = W36["expected_links"](path, old, source, base, present)
        row.update(links=links, sourceHunks=W36["source_hunks"](old, source),
                   **W36["reference_fields"](path, source, present))
        if row["omittedQuizReadings"] != READING_OMISSIONS.get(path, {}):
            raise ValueError(f"{path}: selected-reading omission differs")
        if exists:
            delta = Counter({dest: values["expected"] - values["base"]
                             for dest, values in links.items() if values["expected"] != values["base"]})
            if delta != Counter(f"kanji/{char}.md" for _, char in ANCHORS[path]):
                raise ValueError(f"{path}: link occurrence delta differs")
            row["wrapperSites"] = [{"baseLine": line, "character": char} for line, char in ANCHORS[path]]
        else:
            if any(f"kanji/{char}.md" not in present for char in metadata(source).get("distractors", [])):
                raise ValueError(f"{path}: required distractor missing")

    inbound = set()
    for path in orig.keys() | W41:
        if path not in src or not path.endswith(".md"):
            continue
        if {W36["destination"](d) for d in W36["links"](path, src[path])} & KANJI:
            inbound.add(path)
        if path.startswith(("words/", "kanji/")) and path in orig:
            group = path.split("/")[0]
            if any(f"{group}/{v}.md" in KANJI for key in ("quiz_exclusions", "distractors", "quiz_distractors")
                   for v in metadata(src[path]).get(key, [])):
                raise ValueError(f"{path}: unplanned inbound guard")
            if group == "words" and {f"kanji/{v}.md" for v in metadata(orig[path]).get("kanji", [])} & KANJI:
                inbound.add(path)
    if inbound != ANCHORS.keys():
        raise ValueError(f"inbound owners differ: {sorted(inbound ^ ANCHORS.keys())}")
    for path, row in records.items():
        targets = [W10["target"](path, v) for v in row.get("omittedOptionalLinks", [])]
        targets += [f"{path.split('/')[0]}/{v}.md" for v in row.get("omittedQuizExclusions", [])]
        if set(targets) & KANJI:
            raise ValueError(f"{path}: historical omission restoration was not in the freeze")
    counts = {}
    for key, expected in (("omittedOptionalLinks", [51, 24]), ("omittedQuizExclusions", [21, 13])):
        before, removed, added = (totals(group, key) for group in (
            records.values(), (records[p] for p in ANCHORS), rows.values()))
        if removed != [0, 0] or added != expected:
            raise ValueError(f"{key}: W42 cohort omissions differ")
        counts[key] = {"before": before, "cohort": added,
                       "after": [b - r + a for b, r, a in zip(before, removed, added)]}
    return {
        "batch": "W42", "base": rev, "source": SOURCE, "acceptedSource": PRIOR,
        "decision": "structural expectations; not acceptance", "records": rows, "omissions": counts,
        "disjointness": {"W40": sorted(RUNTIME & reserved), "W41": sorted(RUNTIME & W41)},
        "inboundOwners": sorted(inbound), "earlierOmittedExclusionsRestored": [],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default=BASE)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = build(args.base)
    if args.output:
        write(args.output, report)
    print(json.dumps({"base": args.base, "paths": len(report["records"]),
                      "omissions": report["omissions"], "disjointness": report["disjointness"]}))
