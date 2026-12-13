"""Reproduce W46's W44-projected freeze or remeasure an actual W44-containing base."""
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
BASE = "8ded5ad6697db2f3cc88976502a644bb5448be63"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
PROJECTION = "78506c260da6785124d3c0fbcb15f89f5d3df34c"
TRACKING, PROGRESS = "docs/translation-tracking.json", "docs/translation-progress.json"
KANJI = {f"kanji/{k}.md" for k in "乏亜沖炎狭症癖盾睡碁磁礎秀稼穀穏穫紀紫紺絹継綱縄縛縦織翻翼耗胡腐臨臭"}
STROKES = {f"strokes/{Path(p).stem}.json" for p in KANJI}
W44_KANJI = {f"kanji/{k}.md" for k in "丹惑慎憲懸挿描揮揺撲操既旦朗条析柄栓歓殻汁汽泡浸淡渇源滝漫漬漸濁瀬狂"}
W44_WORDS = {f"words/{w}.md" for w in """
やや 一旦 一生懸命 分析 慎重 憲法 挿す 描く 揺れる 操作 既に 朗らか 条件 柄 栓 歓迎 殻 汁 汽車 泡
淡水 渇く 滝 漫画 漬ける 濁る 瀬戸物 狂う 発揮 相撲 資源 迷惑
""".split()}
W44 = W44_KANJI | {f"strokes/{Path(p).stem}.json" for p in W44_KANJI} | W44_WORDS
W43 = set("""grammar/productive-descriptions.json grammar/descriptive-contexts.json
articles/ease-methods-and-descriptive-forms.md articles/japanese-adjective-foundations.md""".split())
W45 = set("""grammar/benefactive-requests.json grammar/try-prepare-complete.json
articles/benefactive-actions.md articles/trying-preparing-and-finishing.md
articles/sentence-composition-and-text-grammar.md articles/japanese-actions-states-and-time.md
grammar/connected-text-grammar-intermediate.json""".split())
ANCHORS = {}
for spec in """
世紀:25:56:紀 優秀:34:3:秀 収穫:25:43:穫 基礎:23:29:礎 沖:24:1:沖 消耗:30:3:耗 炎:25:1:炎
狭い:30:1:狭 症状:31:1:症 癖:28:1:癖 睡眠:25:1:睡 矛盾:27:21:盾 碁:28:1:碁 磁石:25:1:磁
稼ぐ:26:1:稼 穀物:27:1:穀 穏やか:29:1:穏 紫:27:1:紫 紺:25:1:紺 組織:36:3:織 絹:25:1:絹
継続:28:1:継 綱:27:1:綱 縄:30:13:縄 縛る:28:1:縛 縦:29:1:縦 翻訳:29:1:翻 翼:26:1:翼
胡椒:25:26:胡 腐る:27:1:腐 臨時:28:1:臨 臭い:28:1:臭
""".split():
    word, line, column, char = spec.split(":")
    ANCHORS[f"words/{word}.md"] = [(int(line), int(column), char)]
CARDS, RUNTIME = KANJI | ANCHORS.keys(), KANJI | STROKES | ANCHORS.keys()
READING_OMISSIONS = {
    "kanji/乏.md": {"quizOnyomi": ["ボウ"], "quizKunyomi": ["とぼ.しい"]},
    "kanji/亜.md": {"quizOnyomi": ["ア"]},
}
RAW_DOMAIN_QUALIFICATIONS = {
    "words/縄.md": {
        "gitRawSha256": "e498d97e9b8b2dba55b8310cd3034582827a1c5df50c12d3815a883c6c42c01b",
        "historicalRawSha256": "f77c404b9f2144c92bdc3ffb051d274c41cdf590de8b717ad1da7c821df9b761",
    }
}


def totals(records, key):
    values = [r.get(key, {}) if key == "omittedQuizReadings" else r.get(key, []) for r in records]
    return [sum(sum(map(len, v.values())) if isinstance(v, dict) else len(v) for v in values),
            sum(bool(v) for v in values)]


def base_binding_errors(path, record, accepted, base):
    expected = (PRIOR, digest(accepted), digest(lf(accepted)), digest(lf(base)))
    actual = tuple(record.get(k) for k in ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruSha256"))
    raw = record.get("ruGitRawSha256", record.get("ruRawSha256"))
    raw_matches = raw == digest(base)
    qualification = RAW_DOMAIN_QUALIFICATIONS.get(path)
    if qualification and "ruGitRawSha256" not in record:
        raw_matches |= (
            b"\r" not in base
            and digest(base) == qualification["gitRawSha256"]
            and raw == qualification["historicalRawSha256"]
            and digest(base.replace(b"\n", b"\r\n")) == raw
        )
    return [] if actual == expected and raw_matches else [
        f"{path}: accepted source or Russian byte domain differs"]


def wrapper_sites(data, anchors):
    lines = data.decode().splitlines()
    sites = []
    for line, column, char in anchors:
        if not 1 <= line <= len(lines) or not 1 <= column <= len(lines[line-1]) or lines[line-1][column-1] != char:
            raise ValueError("frozen wrapper coordinates no longer match")
        sites.append({"baseLine": line, "columnOneBased": column, "character": char, "baseLineText": lines[line-1]})
    return sites


def build(rev=BASE):
    full(rev)
    orig, src, prior = (W13["tree"](r) for r in (rev, SOURCE, PRIOR))
    records = {r["path"]: r for r in load(rev, TRACKING)["records"]}
    progress = load(rev, PROGRESS)
    status = {e["path"]: e["status"] for e in progress["entries"]}
    if progress["targetCommit"] != SOURCE:
        raise ValueError("fixed source binding changed")
    if len(RUNTIME) != 100 or len(W44) != 100 or RUNTIME & (W44 | W43 | W45):
        raise ValueError("W46 runtime freeze or lane disjointness changed")
    if rev == BASE:
        overlay = W13["tree"](PROJECTION)
        freeze = load(PROJECTION, "docs/translation-batches/w44-intake.json")
        if set(freeze["records"]) != W44:
            raise ValueError("W44 projected scope differs")
        orig.update({p: overlay[p] for p in W44})
        for p, row in freeze["records"].items():
            records[p] = {**records.get(p, {}), **{key: row.get(key, {} if key == "omittedQuizReadings" else [])
                          for key in ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings")}}
    else:
        if not W44 <= orig.keys():
            raise ValueError("author/adoption baseline must contain actual W44 runtime")
        initial = W13["tree"](BASE)
        if any(orig.get(p) != initial[p] for p in ANCHORS):
            raise ValueError("later baseline changes a frozen W46 word owner; remeasure")
    present = orig.keys() | KANJI | STROKES
    rows = {}
    for path in sorted(RUNTIME):
        exists = path in ANCHORS
        if (path in orig, path in records, status[path]) != (
                exists, exists, "source-changed" if exists else "pending"):
            raise ValueError(f"{path}: unexpected baseline presence or status")
        source, old, base = src[path], prior[path] if exists else b"", orig[path] if exists else b""
        row = rows[path] = {
            "class": "copy" if path in STROKES else "new" if path in KANJI else "link-only",
            "target": identity(source),
            "accepted": identity(old) | {"commit": PRIOR} if exists else None,
            "base": identity(base) if exists else None,
        }
        if path in STROKES:
            continue
        if exists:
            errors = base_binding_errors(path, records[path], old, base)
            if errors:
                raise ValueError("; ".join(errors))
            if (W36["W34"]["unwrapped_body"](source) != W36["W34"]["unwrapped_body"](old)
                    or metadata(source) != metadata(old)):
                raise ValueError(f"{path}: source delta is not wrapper-only")
            if path in RAW_DOMAIN_QUALIFICATIONS:
                row["historicalRawBindingQualification"] = RAW_DOMAIN_QUALIFICATIONS[path]
        links = W36["expected_links"](path, old, source, base, present)
        row.update(links=links, sourceHunks=W36["source_hunks"](old, source),
                   **W36["reference_fields"](path, source, present))
        if row["omittedQuizReadings"] != READING_OMISSIONS.get(path, {}):
            raise ValueError(f"{path}: selected-reading omission differs")
        if exists:
            delta = Counter({dest: values["expected"] - values["base"]
                             for dest, values in links.items() if values["expected"] != values["base"]})
            if delta != Counter(f"kanji/{char}.md" for _, _, char in ANCHORS[path]):
                raise ValueError(f"{path}: link occurrence delta differs")
            row["wrapperSites"] = wrapper_sites(base, ANCHORS[path])
        elif any(f"kanji/{char}.md" not in present for char in metadata(source).get("distractors", [])):
            raise ValueError(f"{path}: required distractor missing")

    inbound = set()
    for path in orig.keys() | W43 | W45:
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
    for key, expected in (("omittedOptionalLinks", [51, 26]), ("omittedQuizExclusions", [42, 23]),
                          ("omittedQuizReadings", [3, 2])):
        before, removed, added = (totals(group, key) for group in (
            records.values(), (records[p] for p in ANCHORS), rows.values()))
        if removed != [0, 0] or added != expected:
            raise ValueError(f"{key}: W46 cohort omissions differ")
        counts[key] = {"before": before, "cohort": added,
                       "after": [b - r + a for b, r, a in zip(before, removed, added)]}
    return {
        "batch": "W46", "base": rev, "source": SOURCE, "acceptedSource": PRIOR,
        "projection": {"runtimeRevision": PROJECTION, "paths": sorted(W44)} if rev == BASE else None,
        "decision": "structural expectations; not acceptance", "records": rows, "omissions": counts,
        "disjointness": {"W44": sorted(RUNTIME & W44), "W43": sorted(RUNTIME & W43), "W45": sorted(RUNTIME & W45)},
        "inboundOwners": sorted(inbound), "earlierOmittedExclusionsRestored": [],
        "earlierOmittedOptionalLinksRestored": [], "earlierOmittedQuizReadingsRestored": [],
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
