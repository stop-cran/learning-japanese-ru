"""Reproduce W48's W46-projected freeze or remeasure an actual W46-containing base."""
import argparse
from collections import Counter
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
W40 = runpy.run_path(str(HERE / "w40-intake.py"))
W36, W13, W10 = (W40[key] for key in ("W36", "W13", "W10"))
git, digest, lf, identity, load, full, metadata, write = (
    W40[key] for key in ("git", "digest", "lf", "identity", "load", "full", "metadata", "write"))
BASE = "e799afccfcaac20945853488c94c740fd96cde6c"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
PROJECTION = "46314aa0789a91b424acd81cda83c8c993fc201d"
TRACKING, PROGRESS = "docs/translation-tracking.json", "docs/translation-progress.json"
KANJI = {f"kanji/{char}.md" for char in "興舌芽茉莉華葬蒔蓄融衆衝裕裸訴誇譲豪賃躍載輝迫逸遂郷酢醜釈鉢鎖隣霜霧"}
STROKES = {f"strokes/{Path(path).stem}.json" for path in KANJI}
W46_KANJI = {f"kanji/{char}.md" for char in "乏亜沖炎狭症癖盾睡碁磁礎秀稼穀穏穫紀紫紺絹継綱縄縛縦織翻翼耗胡腐臨臭"}
W46_WORDS = {f"words/{word}.md" for word in """
世紀 優秀 収穫 基礎 沖 消耗 炎 狭い 症状 癖 睡眠 矛盾 碁 磁石 稼ぐ 穀物 穏やか 紫 紺 組織 絹
継続 綱 縄 縛る 縦 翻訳 翼 胡椒 腐る 臨時 臭い
""".split()}
W46 = W46_KANJI | {f"strokes/{Path(path).stem}.json" for path in W46_KANJI} | W46_WORDS
W47 = set("""grammar/n5-requests-rules.json grammar/ability-perception.json
articles/japanese-requests-permission-and-rules.md articles/ability-and-perception.md
articles/benefactive-actions.md articles/japanese-actions-states-and-time.md
articles/ease-methods-and-descriptive-forms.md articles/japanese-verb-foundations.md
grammar/n5-adjective-foundations.json""".split())
W49 = set("""grammar/passive-participants.json grammar/transitivity-results.json
articles/actions-events-and-results.md articles/passive-and-affected-participants.md
articles/ability-and-perception.md articles/ease-methods-and-descriptive-forms.md
articles/japanese-actions-states-and-time.md articles/japanese-nouns-and-basic-particles.md
articles/japanese-verb-foundations.md articles/sentence-composition-and-text-grammar.md
articles/trying-preparing-and-finishing.md grammar/connected-text-grammar-intermediate.json
grammar/productive-descriptions.json grammar/try-prepare-complete.json""".split())
FORMAL_NOUN = {"kanji/事.md", "kanji/程.md"} | {f"words/{word}.md" for word in """
おかげ かぎり くらい こと ころ ため だけ つもり はず ばかり ほか まま 場合 望む 気付く 訳 証明 重要
""".split()}
ANCHORS = {}
for spec in """
余裕:29:55:裕 公衆:27:52:衆 家賃:24:45:賃 故郷:28:44:郷 活躍:25:71:躍 興味:29:1:興
舌:27:6:舌 芽:27:1:芽 茉莉花:26:17:茉 茉莉花:27:42:莉 葬式:28:8:葬 蒔く:25:8:蒔
蓄える:28:1:蓄 衝突:28:1:衝 裸:27:1:裸 解釈:27:64:釈 訴える:25:1:訴 誇り:26:1:誇
譲る:28:1:譲 豪華:29:1:豪 豪華:29:45:華 載る:27:1:載 輝く:28:1:輝 迫る:28:8:迫
逸れる:28:1:逸 遂に:28:1:遂 酢:26:1:酢 醜い:27:1:醜 金融:30:43:融 鉢:28:90:鉢
鎖:29:1:鎖 隣:28:1:隣 霜:28:11:霜 霧:28:11:霧
""".split():
    word, line, column, char = spec.split(":")
    ANCHORS.setdefault(f"words/{word}.md", []).append((int(line), int(column), char))
CARDS, RUNTIME = KANJI | ANCHORS.keys(), KANJI | STROKES | ANCHORS.keys()
RAW_DOMAIN_QUALIFICATIONS = {
    "words/隣.md": {
        "gitRawSha256": "0e9f48395e51457ae42473133780260cd5b666f633b273e0b1e6f90a1357bd73",
        "historicalRawSha256": "529b9582160131fa372850f9cddea1fd1acb9a18ab5510fa0262bd2f30074233",
    }
}


def totals(records, key):
    values = [row.get(key, {}) if key == "omittedQuizReadings" else row.get(key, []) for row in records]
    return [sum(sum(map(len, value.values())) if isinstance(value, dict) else len(value) for value in values),
            sum(bool(value) for value in values)]


def base_binding_errors(path, record, accepted, base):
    expected = (PRIOR, digest(accepted), digest(lf(accepted)), digest(lf(base)))
    actual = tuple(record.get(key) for key in ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruSha256"))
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
        if not 1 <= line <= len(lines) or not 1 <= column <= len(lines[line - 1]) or lines[line - 1][column - 1] != char:
            raise ValueError("frozen wrapper coordinates no longer match")
        sites.append({"baseLine": line, "columnOneBased": column, "character": char,
                      "baseLineText": lines[line - 1]})
    return sites


def build(rev=BASE):
    full(rev)
    orig, src, prior = (W13["tree"](revision) for revision in (rev, SOURCE, PRIOR))
    records = {row["path"]: row for row in load(rev, TRACKING)["records"]}
    progress = load(rev, PROGRESS)
    status = {entry["path"]: entry["status"] for entry in progress["entries"]}
    if progress["targetCommit"] != SOURCE:
        raise ValueError("fixed source binding changed")
    reserved = {"W46": W46, "W47": W47, "W49": W49, "formalNoun": FORMAL_NOUN}
    if (len(RUNTIME) != 100 or len(W46) != 100 or len(ANCHORS) != 32
            or sum(map(len, ANCHORS.values())) != 34 or any(RUNTIME & paths for paths in reserved.values())):
        raise ValueError("W48 runtime freeze or lane disjointness changed")
    if rev == BASE:
        overlay = W13["tree"](PROJECTION)
        freeze = load(PROJECTION, "docs/translation-batches/w46-intake.json")
        if set(freeze["records"]) != W46:
            raise ValueError("W46 projected scope differs")
        orig.update({path: overlay[path] for path in W46})
        for path, row in freeze["records"].items():
            records[path] = {**records.get(path, {}), **{key: row.get(key, {} if key == "omittedQuizReadings" else [])
                             for key in ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings")}}
    else:
        if not W46 <= orig.keys():
            raise ValueError("author/adoption baseline must contain actual W46 runtime")
        initial = W13["tree"](BASE)
        if any(orig.get(path) != initial[path] for path in ANCHORS):
            raise ValueError("later baseline changes a frozen W48 word owner; remeasure")
    present = orig.keys() | KANJI | STROKES
    rows = {}
    old_restorations = []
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
        if row["omittedQuizReadings"]:
            raise ValueError(f"{path}: selected-reading omission differs from the empty W48 freeze")
        if exists:
            delta = Counter({dest: values["expected"] - values["base"]
                             for dest, values in links.items() if values["expected"] != values["base"]})
            if delta != Counter(f"kanji/{char}.md" for _, _, char in ANCHORS[path]):
                raise ValueError(f"{path}: link occurrence delta differs")
            row["wrapperSites"] = wrapper_sites(base, ANCHORS[path])
            for dest, values in links.items():
                if values["accepted"] > values["base"] and values["expected"] > values["base"]:
                    old_restorations.append({"owner": path, "destination": dest, **values})
        elif any(f"kanji/{char}.md" not in present for char in metadata(source).get("distractors", [])):
            raise ValueError(f"{path}: required distractor missing")
    if old_restorations != [{"owner": "words/茉莉花.md", "destination": "kanji/莉.md",
                             "accepted": 1, "target": 1, "base": 0, "expected": 1}]:
        raise ValueError("old unrecorded optional-link restoration differs")

    inbound = set()
    for path in orig.keys() | W47 | W49 | FORMAL_NOUN:
        if path not in src or not path.endswith(".md"):
            continue
        if {W36["destination"](dest) for dest in W36["links"](path, src[path])} & KANJI:
            inbound.add(path)
        if path.startswith(("words/", "kanji/")) and path in orig:
            group = path.split("/")[0]
            if any(f"{group}/{value}.md" in KANJI for key in ("quiz_exclusions", "distractors", "quiz_distractors")
                   for value in metadata(src[path]).get(key, [])):
                raise ValueError(f"{path}: unplanned inbound guard")
            if group == "words" and {f"kanji/{value}.md" for value in metadata(orig[path]).get("kanji", [])} & KANJI:
                inbound.add(path)
    if inbound != ANCHORS.keys():
        raise ValueError(f"inbound owners differ: {sorted(inbound ^ ANCHORS.keys())}")
    for path, row in records.items():
        targets = [W10["target"](path, value) for value in row.get("omittedOptionalLinks", [])]
        targets += [f"{path.split('/')[0]}/{value}.md" for value in row.get("omittedQuizExclusions", [])]
        if set(targets) & KANJI:
            raise ValueError(f"{path}: historical ledger restoration was not in the freeze")
    counts = {}
    for key, expected in (("omittedOptionalLinks", [53, 24]), ("omittedQuizExclusions", [46, 24]),
                          ("omittedQuizReadings", [0, 0])):
        before, removed, added = (totals(group, key) for group in (
            records.values(), (records[path] for path in ANCHORS), rows.values()))
        if removed != [0, 0] or added != expected:
            raise ValueError(f"{key}: W48 cohort omissions differ")
        counts[key] = {"before": before, "cohort": added,
                       "after": [b - r + a for b, r, a in zip(before, removed, added)]}
    return {
        "batch": "W48", "base": rev, "source": SOURCE, "acceptedSource": PRIOR,
        "projection": {"runtimeRevision": PROJECTION, "paths": sorted(W46)} if rev == BASE else None,
        "decision": "structural expectations; not acceptance", "records": rows, "omissions": counts,
        "disjointness": {name: sorted(RUNTIME & paths) for name, paths in reserved.items()},
        "inboundOwners": sorted(inbound), "earlierOmittedExclusionsRestored": [],
        "earlierOmittedOptionalLinksRestored": [], "earlierOmittedQuizReadingsRestored": [],
        "unrecordedOptionalLinkRestorations": old_restorations,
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
