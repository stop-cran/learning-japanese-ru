"""Reproduce W44's projected freeze or remeasure it on a W42-containing baseline."""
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
BASE = "0c9efd28ecf60d8d57073b4d973fa5d33bf8357a"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
PROJECTION = "b37102f7a9549d494a70852d9e3126d4eb955078"
TRACKING, PROGRESS = "docs/translation-tracking.json", "docs/translation-progress.json"
KANJI = {f"kanji/{k}.md" for k in "丹惑慎憲懸挿描揮揺撲操既旦朗条析柄栓歓殻汁汽泡浸淡渇源滝漫漬漸濁瀬狂"}
STROKES = {f"strokes/{Path(p).stem}.json" for p in KANJI}
W42_KANJI = {f"kanji/{k}.md" for k in "企伯健傑傘僕博哲垂堀奏契姿宗嵐巣康廊弾微志悠批泣滞誕酔隠飽驚"}
W42_WORDS = {f"words/{w}.md" for w in """
企業 伯母さん 健康 傑作 傘 僕 博士 博物館 哲学 垂直 契約 姿 宗教 嵐 巣 廊下 弾 弾く
微妙 微笑む 悠々 意志 批判 批評 泣く 渋滞 滞在 演奏 濠 誕生 誕生日 酔う 酔っ払い 隠す
隠れる 顕微鏡 飽きる 飽くまで 驚かす 驚く
""".split()}
W42 = W42_KANJI | {f"strokes/{Path(p).stem}.json" for p in W42_KANJI} | W42_WORDS
W43 = set("""grammar/productive-descriptions.json grammar/descriptive-contexts.json
articles/ease-methods-and-descriptive-forms.md articles/japanese-adjective-foundations.md""".split())
ANCHORS = {}
for spec in """
やや:25:漸 一旦:28:旦 一生懸命:29:懸 分析:28:析 慎重:28:慎 憲法:27:憲
挿す:28:挿 描く:28:描 揺れる:30:揺 操作:29:操 既に:28:既 朗らか:25:朗 条件:27:条 柄:30:柄
栓:27:栓 歓迎:25:歓 殻:26:殻 汁:27:汁 汽車:24:汽 泡:24:泡 淡水:29:淡 渇く:25:渇
滝:25:滝 漫画:26:漫 漬ける:28:浸 漬ける:33:漬 濁る:28:濁 瀬戸物:28:瀬 狂う:26:狂
発揮:23:揮 相撲:24:撲 資源:29:源 迷惑:28:惑
""".split():
    word, line, char = spec.split(":")
    ANCHORS.setdefault(f"words/{word}.md", []).append((int(line), char))
CARDS, RUNTIME = KANJI | ANCHORS.keys(), KANJI | STROKES | ANCHORS.keys()
READING_OMISSIONS = {
    "kanji/丹.md": {"quizOnyomi": ["タン"]},
    "kanji/撲.md": {"quizOnyomi": ["ボク"]},
    "kanji/浸.md": {"quizKunyomi": ["ひた.す", "ひた.る"]},
    "kanji/漸.md": {"quizOnyomi": ["ゼン"]},
}


def totals(records, key):
    values = [r.get(key, {}) if key == "omittedQuizReadings" else r.get(key, []) for r in records]
    return [sum(sum(map(len, v.values())) if isinstance(v, dict) else len(v) for v in values),
            sum(bool(v) for v in values)]


def base_binding_errors(path, record, accepted, base):
    expected = (PRIOR, digest(accepted), digest(lf(accepted)), digest(lf(base)), digest(base))
    actual = tuple(record.get(k) for k in ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruSha256"))
    actual += (record.get("ruGitRawSha256", record.get("ruRawSha256")),)
    return [] if actual == expected else [f"{path}: accepted source or Russian byte domain differs"]


def wrapper_sites(data, anchors):
    lines = data.decode().splitlines()
    return [{"baseLine": line, "columnOneBased": lines[line-1].index(char)+1, "character": char,
             "baseLineText": lines[line-1]} for line, char in anchors]


def build(rev=BASE):
    full(rev)
    orig, src, prior = (W13["tree"](r) for r in (rev, SOURCE, PRIOR))
    records = {r["path"]: r for r in load(rev, TRACKING)["records"]}
    progress = load(rev, PROGRESS)
    status = {e["path"]: e["status"] for e in progress["entries"]}
    if progress["targetCommit"] != SOURCE:
        raise ValueError("fixed source binding changed")
    if len(RUNTIME) != 100 or len(W42) != 100 or RUNTIME & (W42 | W43):
        raise ValueError("W44 runtime freeze or lane disjointness changed")
    if rev == BASE:
        overlay = W13["tree"](PROJECTION)
        freeze = load(PROJECTION, "docs/translation-batches/w42-intake.json")
        if set(freeze["records"]) != W42:
            raise ValueError("W42 projected scope differs")
        orig.update({p: overlay[p] for p in W42})
        for p, row in freeze["records"].items():
            records[p] = {**records.get(p, {}), **{key: row.get(key, {} if key == "omittedQuizReadings" else [])
                          for key in ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings")}}
    else:
        if not W42 <= orig.keys():
            raise ValueError("author/adoption baseline must contain actual W42 runtime")
        initial = W13["tree"](BASE)
        if any(orig.get(p) != initial[p] for p in ANCHORS):
            raise ValueError("later baseline changes a frozen W44 word owner; remeasure")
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
            if W36["W34"]["unwrapped_body"](source) != W36["W34"]["unwrapped_body"](old):
                raise ValueError(f"{path}: source delta is not wrapper-only")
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
            row["wrapperSites"] = wrapper_sites(base, ANCHORS[path])
        elif any(f"kanji/{char}.md" not in present for char in metadata(source).get("distractors", [])):
            raise ValueError(f"{path}: required distractor missing")

    inbound = set()
    for path in orig.keys() | W43:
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
    for key, expected in (("omittedOptionalLinks", [58, 25]), ("omittedQuizExclusions", [41, 20]),
                          ("omittedQuizReadings", [5, 4])):
        before, removed, added = (totals(group, key) for group in (
            records.values(), (records[p] for p in ANCHORS), rows.values()))
        if removed != [0, 0] or added != expected:
            raise ValueError(f"{key}: W44 cohort omissions differ")
        counts[key] = {"before": before, "cohort": added,
                       "after": [b - r + a for b, r, a in zip(before, removed, added)]}
    return {
        "batch": "W44", "base": rev, "source": SOURCE, "acceptedSource": PRIOR,
        "projection": {"runtimeRevision": PROJECTION, "paths": sorted(W42)} if rev == BASE else None,
        "decision": "structural expectations; not acceptance", "records": rows, "omissions": counts,
        "disjointness": {"W42": sorted(RUNTIME & W42), "W43": sorted(RUNTIME & W43)},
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
