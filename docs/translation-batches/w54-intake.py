"""Reproduce the approved W54 freeze from immutable Git objects; no learner acceptance."""
import argparse
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import re
import runpy


HERE = Path(__file__).resolve().parent
W50 = runpy.run_path(str(HERE / "w50-intake.py"))
W36, W13, W10 = (W50[key] for key in ("W36", "W13", "W10"))
git, digest, lf, identity, load, full, metadata, write, totals = (
    W50[key] for key in ("git", "digest", "lf", "identity", "load", "full", "metadata", "write", "totals"))
BASE = "1e036f0c95f55d5ebec6dffeece0ee0459e23f30"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
PROJECTION = "18364626f3c1dd669f4425513ddbb6dd647a798c"
W52_FREEZE = "docs/translation-batches/w52-intake.json"
W52_FREEZE_SHA256 = "0aa9f371996a92cc4ec76849a6d583554a1f44bf887791149914439456a80282"
TRACKING, PROGRESS = "docs/translation-tracking.json", "docs/translation-progress.json"
OMISSIONS = ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings")
KANJI = {f"kanji/{char}.md" for char in "併侍侮俗升却厘嘆嘱囚寡岐廃摘某殴沼爽竜聴訳"}
STROKES = {f"strokes/{Path(path).stem}.json" for path in KANJI}
WORDS = {f"words/{word}.md" for word in """
併用 侍 侮る 俗語 分岐 升 厘 嘆く 囚人 委嘱 寡婦 廃止 恐竜 指摘 摘む 某 沼 爽快 竜巻 聴覚 返却
""".split()}
NEW = KANJI | WORDS
PROSE = {f"kanji/{char}.md" for char in "人分婦巻快恐指止用聞覚語返"} | {
    f"words/{word}.md" for word in "さわやか なぐる 周り 周囲 聞く".split()}
LINK_ONLY = {f"words/{word}.md" for word in "信仰 修正 修理 傷 先端 典型 刀 利益 劣る 厄介 厳しい 反抗".split()}
INBOUND_ONLY = {"kanji/釈.md"} | {
    f"words/{word}.md" for word in "申し訳 申し訳ない 翻訳 訳 訳す 通訳".split()}
OWNERS = PROSE | LINK_ONLY | INBOUND_ONLY
CARDS, RUNTIME = NEW | OWNERS, NEW | STROKES | OWNERS
UNCHANGED = LINK_ONLY | {"words/周囲.md"}
ACCEPTED_PINS = {path: PRIOR for path in OWNERS}
ACCEPTED_PINS.update({"kanji/人.md": "3196c3a273b9db8375bb79bede01ab8db5bce0d0",
                      "kanji/釈.md": SOURCE, "words/翻訳.md": SOURCE})
W52_KANJI = {f"kanji/{char}.md" for char in "吉唱圏壱奉如妄姻尼尾庶搭昭朕江渉渓渦溝盲累藤購透魔"}
W52_SET = W52_KANJI | {f"strokes/{Path(path).stem}.json" for path in W52_KANJI} | {
    f"kanji/{char}.md" for char in "乗交仕入内和婚導想戸欠民点犬積計"} | {
    f"words/{word}.md" for word in """
交渉 圏内 奉仕 妄想 婚姻 尾 庶民 搭乗 昭和 欠如 江戸 盲導犬 盲点 累積 累計 藤 購入
お弁当 お風呂 しっぽ 一 一応 主義 事故 人口 休憩 休暇 価値 価格 悪魔 東京 渡る 透き通る 透明
""".split()}
W55 = set("grammar/tendency-noun-suffixes.json articles/tendency-and-noun-suffixes.md "
          "articles/ease-methods-and-descriptive-forms.md".split())
W57 = set("grammar/hearsay-naming-frames.json articles/hearsay-naming-and-topic-frames.md "
          "articles/basis-field-and-viewpoint.md".split())
FORMAL19 = W50["FORMAL_NOUN"] - {"words/訳.md"}
RESERVED = {"W50": W50["RUNTIME"], "W52": W52_SET, "W55": W55, "W57": W57, "formal19": FORMAL19}
W50_GUARDS = {"kanji/弐.md": ["二"], "kanji/嗣.md": ["紹"], "kanji/煩.md": ["悔"],
              "kanji/趣.md": ["品", "要"], "kanji/坪.md": ["畝"],
              "words/叙情.md": ["現れ"], "words/壇.md": ["スタンド"]}
LINK_DELTA = {path: Counter() for path in OWNERS}
for owner, target, count in (
        ("kanji/人.md", "words/囚人.md", 2), ("kanji/分.md", "words/分岐.md", 1),
        ("kanji/婦.md", "words/寡婦.md", 1), ("kanji/巻.md", "words/竜巻.md", 1),
        ("kanji/快.md", "words/爽快.md", 1), ("kanji/恐.md", "words/恐竜.md", 1),
        ("kanji/指.md", "words/指摘.md", 1), ("kanji/止.md", "words/廃止.md", 1),
        ("kanji/用.md", "words/併用.md", 1), ("kanji/聞.md", "kanji/聴.md", 1),
        ("kanji/覚.md", "words/聴覚.md", 1), ("kanji/語.md", "words/俗語.md", 1),
        ("kanji/返.md", "words/返却.md", 1), ("words/さわやか.md", "kanji/爽.md", 1),
        ("words/なぐる.md", "kanji/殴.md", 1), ("words/聞く.md", "kanji/聴.md", 1)):
    LINK_DELTA[owner][target] = count
for owner in INBOUND_ONLY:
    LINK_DELTA[owner]["kanji/訳.md"] = 1
INBOUND_SITES = {
    "kanji/釈.md": (52, "и 訳", 2, "訳.md"),
    "words/申し訳.md": (25, "с 訳（わけ）", 2, "../kanji/訳.md"),
    "words/申し訳ない.md": (25, "а 訳 —", 2, "../kanji/訳.md"),
    "words/翻訳.md": (30, "а 訳 —", 2, "../kanji/訳.md"),
    "words/訳.md": (49, "訳 — один знак.", 0, "../kanji/訳.md"),
    "words/訳す.md": (25, "訳 даёт", 0, "../kanji/訳.md"),
    "words/通訳.md": (28, "а 訳 —", 2, "../kanji/訳.md"),
}
PRESERVATION = {
    "words/周囲.md": {
        "acceptedRawSha256": "0a11e1c06ffce48deeebe4edb2a49105a065d77ef1b74087c9cd3bf9c17f6b7a",
        "targetRawSha256": "77666f50f82770839af33210ee858fbad4c4f17f3423df443960952c8491b23d",
        "baseRawSha256": "c5f963f6dd77c53334875df6746dd13bdae43555ac98f0fc2c2a5d2e9923c84d",
        "destination": "words/回り.md", "count": 1,
        "reason": "Parent-approved single-path preservation: the accepted Russian distinction at lines 34-36 "
                  "already uses 周り for surrounding space and separately contrasts 回り. Preserve every byte.",
    }
}
RAW_BINDING_QUALIFICATIONS = {
    "words/周り.md": {
        "staleGitRawSha256": "fc16e4c59fc61ba811db3f60818dc118541e4387228dc8d30170d6af37fc69dc",
        "currentRawSha256": "0bd2af42afb93afc4d4eb64ac0a489e2e41904d0ae3c67a8ef65efff81212753",
        "staleRevision": "24700e0fc49a06a64ac9aab9cbb5709d666f0812",
        "wrapperRevision": "19f33adb89ee28a85a4ed47393759cc5e3ed994c",
        "review": "docs/translation-batches/155-n2-batch-04-semantic-review-001.md",
        "reason": "Coordinator-approved exact stale-field qualification. B155 wrapped 周 at line 27; "
                  "current ruRawSha256 and ruSha256 match the current blob. Historical records stay unchanged; "
                  "normal W54 adoption rebinds ruGitRawSha256 to the final verified bytes.",
        "intakeLimit": "The original sealed intake checked current raw and LF fields but did not inspect "
                       "the conflicting extra ruGitRawSha256 field. This qualification does not rewrite that intake.",
    }
}


def snapshot_object(revision):
    if not re.fullmatch(r"(?:[a-f0-9]{40}|[a-f0-9]{64})", revision):
        raise ValueError("full immutable commit or staged tree ID required")
    kind = git("cat-file", "-t", revision).decode().strip()
    if kind not in ("commit", "tree"):
        raise ValueError("snapshot must be a commit or tree, not a blob or tag")
    tree = git("rev-parse", "--verify", revision + "^{tree}").decode().strip()
    return {"oid": revision, "type": kind, "tree": tree}


def base_binding_errors(path, record, accepted, base, accepted_commit):
    expected = (accepted_commit, digest(accepted), digest(lf(accepted)), digest(lf(base)), digest(base))
    raw = record.get("ruGitRawSha256", record.get("ruRawSha256"))
    qualification = RAW_BINDING_QUALIFICATIONS.get(path)
    if (qualification and digest(base) == qualification["currentRawSha256"]
            and record.get("ruRawSha256") == qualification["currentRawSha256"]
            and record.get("ruGitRawSha256") == qualification["staleGitRawSha256"]):
        raw = qualification["currentRawSha256"]
    actual = tuple(record.get(key) for key in ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruSha256")) + (
        raw,)
    return [] if actual == expected else [f"{path}: accepted source or Russian byte domain differs"]


def link_expectations(path, accepted, target, base, present):
    rows = W36["expected_links"](path, accepted, target, base, present)
    if path in PRESERVATION:
        exception = PRESERVATION[path]
        actual = [digest(data) for data in (accepted, target, base)]
        expected = [exception[key] for key in ("acceptedRawSha256", "targetRawSha256", "baseRawSha256")]
        if actual != expected or exception["destination"] not in present:
            raise ValueError(f"{path}: exact preservation exception no longer matches")
        rows[exception["destination"]]["expected"] = exception["count"]
    return rows


def mechanical_sites(path, base):
    if path not in INBOUND_SITES:
        return [], []
    line, anchor, offset, href = INBOUND_SITES[path]
    text = base.decode().splitlines()[line - 1]
    if text.count(anchor) != 1:
        raise ValueError(f"{path}: inbound restoration anchor changed")
    sites = W50["wrapper_sites"](base, [(line, text.index(anchor) + offset + 1, "訳", href)])
    edits = []
    if path == "kanji/釈.md":
        before = "quiz_exclusions: [解, 説, 放, 許, 溶, 薄, 捨, 置, 仏, 講]"
        after = "quiz_exclusions: [解, 説, 訳, 放, 許, 溶, 薄, 捨, 置, 仏, 講]"
        if base.decode().splitlines()[13] != before:
            raise ValueError("kanji/釈.md: ordered exclusion restoration anchor changed")
        edits = [{"baseLine": 14, "before": before, "after": after}]
    return sites, edits


def accounting(status):
    counts = Counter(status.values())
    unexpected = counts.keys() - {"reviewed-current", "source-changed", "pending", "draft-reviewed-runtime-blocked"}
    if unexpected:
        raise ValueError(f"unexpected progress statuses: {sorted(unexpected)}")
    return {"adopted": counts["reviewed-current"] + counts["source-changed"],
            "reviewedCurrent": counts["reviewed-current"], "sourceChanged": counts["source-changed"],
            "pending": counts["pending"], "runtimeBlocked": counts["draft-reviewed-runtime-blocked"]}


def required_target_errors(path, meta, present):
    required = list(meta.get("distractors", [])) + (meta.get("kanji", []) if path in WORDS else [])
    return [f"{path}: required kanji or distractor {value} missing"
            for value in required if f"kanji/{value}.md" not in present]


def build(rev=BASE):
    snapshot_object(rev)
    orig, src = (W13["tree"](revision) for revision in (rev, SOURCE))
    records = {row["path"]: deepcopy(row) for row in load(rev, TRACKING)["records"]}
    progress = load(rev, PROGRESS)
    status = {entry["path"]: entry["status"] for entry in progress["entries"]}
    if progress["targetCommit"] != SOURCE:
        raise ValueError("fixed English source binding changed")
    if (len(RUNTIME), len(KANJI), len(WORDS), len(PROSE), len(LINK_ONLY), len(INBOUND_ONLY)) != (100, 21, 21, 18, 12, 7):
        raise ValueError("W54 approved scope changed")
    if len(W52_SET) != 100 or len(FORMAL19) != 19 or any(RUNTIME & paths for paths in RESERVED.values()):
        raise ValueError("W54 lane or reservation intersection")
    if rev == BASE:
        raw = git("cat-file", "blob", f"{PROJECTION}:{W52_FREEZE}")
        freeze = json.loads(raw)
        if digest(raw) != W52_FREEZE_SHA256 or set(freeze["records"]) != W52_SET:
            raise ValueError("W52 projected freeze differs")
        overlay = W13["tree"](PROJECTION)
        orig.update({path: overlay[path] for path in W52_SET})
        for path, row in freeze["records"].items():
            records[path] = {**records.get(path, {}), "sourceCommit": SOURCE, **{key: row.get(
                key, {} if key == "omittedQuizReadings" else []) for key in OMISSIONS}}
            status[path] = "reviewed-current"
    elif not W52_SET <= orig.keys():
        raise ValueError("W54 author/adoption baseline must contain actual W52 runtime")
    initial = W13["tree"](BASE)
    if any(orig.get(path) != initial[path] for path in OWNERS):
        raise ValueError("later baseline changes a frozen W54 owner; remeasure before authoring")
    for path, values in W50_GUARDS.items():
        if not set(values) <= set(metadata(orig[path]).get("quiz_exclusions", [])):
            raise ValueError(f"{path}: an approved W50 guard is missing from the baseline")
    present = orig.keys() | NEW | STROKES
    rows, restored, excess_links, excess_guards = {}, [], [], []
    for path in sorted(RUNTIME):
        exists = path in OWNERS
        expected_status = "reviewed-current" if path in INBOUND_ONLY else "source-changed" if exists else "pending"
        if (path in orig, path in records, status[path]) != (exists, exists, expected_status):
            raise ValueError(f"{path}: unexpected baseline presence or status")
        target, base = src[path], orig[path] if exists else b""
        pin = ACCEPTED_PINS.get(path)
        accepted = git("cat-file", "blob", f"{pin}:{path}") if exists else b""
        kind = ("raw-copy" if path in STROKES else "new-prose" if path in NEW else "inbound-only"
                if path in INBOUND_ONLY else "link-only" if path in LINK_ONLY else "prose")
        row = rows[path] = {"class": kind, "priorStatus": expected_status, "target": identity(target),
                            "accepted": identity(accepted) | {"commit": pin} if exists else None,
                            "base": identity(base) if exists else None}
        if path in STROKES:
            row.update(omittedOptionalLinks=[], omittedQuizExclusions=[], omittedQuizReadings={})
            continue
        if exists:
            errors = base_binding_errors(path, records[path], accepted, base, pin)
            if errors:
                raise ValueError("; ".join(errors))
            if path in RAW_BINDING_QUALIFICATIONS:
                row["historicalRawBindingQualification"] = RAW_BINDING_QUALIFICATIONS[path]
        links = link_expectations(path, accepted, target, base, present)
        row.update(links=links, sourceHunks=W36["source_hunks"](accepted, target),
                   **W36["reference_fields"](path, target, present))
        if row["omittedQuizReadings"]:
            raise ValueError(f"{path}: W54 introduces no selected-reading omissions")
        if exists:
            delta = Counter({dest: value["expected"] - value["base"] for dest, value in links.items()
                             if value["expected"] != value["base"]})
            if delta != LINK_DELTA[path]:
                raise ValueError(f"{path}: required link occurrence delta differs")
            row["wrapperSites"], row["metadataEdits"] = mechanical_sites(path, base)
            if path in PRESERVATION:
                row["preservationException"] = PRESERVATION[path]
            for destination, values in links.items():
                if values["accepted"] > values["base"] and values["expected"] > values["base"]:
                    restored.append({"owner": path, "destination": destination, **values})
                if values["expected"] > values["target"]:
                    excess_links.append({"owner": path, "destination": destination,
                                         "occurrences": values["expected"] - values["target"]})
            excess_guards += [{"owner": path, "value": value} for value in W50["russian_only"](accepted, target, base)]
        errors = required_target_errors(path, metadata(target), present)
        if errors:
            raise ValueError("; ".join(errors))
    if (sum(row["occurrences"] for row in excess_links), len(excess_guards), len(restored)) != (6, 19, 7):
        raise ValueError("Russian preservation or 訳 restoration cardinality differs")
    inbound = set()
    for path in orig:
        if path not in src or not path.endswith(".md"):
            continue
        if {W36["destination"](link) for link in W36["links"](path, src[path])} & NEW:
            inbound.add(path)
        group = path.split("/")[0]
        if group in ("words", "kanji"):
            meta = metadata(src[path])
            if {f"{group}/{value}.md" for value in meta.get("quiz_exclusions", [])} & NEW:
                inbound.add(path)
            if group == "words" and {f"kanji/{value}.md" for value in meta.get("kanji", [])} & KANJI:
                inbound.add(path)
    expected_inbound = {path for path, delta in LINK_DELTA.items() if delta}
    if inbound != expected_inbound:
        raise ValueError(f"unexpected inbound owners: {sorted(inbound ^ expected_inbound)}")
    historical = {key: [] for key in OMISSIONS}
    for path, row in sorted(records.items()):
        for key in OMISSIONS[:2]:
            for value in row.get(key, []):
                destination = W10["target"](path, value) if key == "omittedOptionalLinks" else f"{path.split('/')[0]}/{value}.md"
                if destination in NEW:
                    if path not in OWNERS:
                        raise ValueError(f"{path}: unplanned historical {key} restoration")
                    historical[key].append({"owner": path, "value": value})
        if row.get("omittedQuizReadings"):
            source = git("cat-file", "blob", f"{row['sourceCommit']}:{path}")
            before = W36["reference_fields"](path, source, orig.keys())["omittedQuizReadings"]
            after = W36["reference_fields"](path, source, present)["omittedQuizReadings"]
            if before != after:
                raise ValueError(f"{path}: unplanned selected-reading restoration")
    if historical != {
            "omittedOptionalLinks": [{"owner": "kanji/釈.md", "value": "訳.md"},
                                     {"owner": "words/翻訳.md", "value": "../kanji/訳.md"}],
            "omittedQuizExclusions": [{"owner": "kanji/釈.md", "value": "訳"}], "omittedQuizReadings": []}:
        raise ValueError("historical restoration set changed")
    counts = {}
    for key in OMISSIONS:
        before, removed, added = (totals(group, key) for group in (
            records.values(), (records[path] for path in OWNERS), rows.values()))
        counts[key] = {"before": before, "removed": removed, "cohort": added,
                       "after": [b - r + a for b, r, a in zip(before, removed, added)]}
    before_accounting = accounting(status)
    status.update({path: "reviewed-current" for path in RUNTIME})
    crlf = sorted(path for path, row in rows.items() if row["target"]["crlf"])
    if crlf != ["kanji/人.md", "kanji/聞.md", "kanji/語.md", "words/聞く.md"]:
        raise ValueError("fixed-source raw/LF domains changed")
    return {
        "batch": "W54", "base": rev, "source": SOURCE, "records": rows,
        "projection": {"runtimeRevision": PROJECTION, "freeze": W52_FREEZE,
                       "freezeRawSha256": W52_FREEZE_SHA256, "paths": sorted(W52_SET)} if rev == BASE else None,
        "decision": "structural expectations only; not learner acceptance",
        "classes": dict(sorted(Counter(row["class"] for row in rows.values()).items())),
        "omissions": counts, "historicalRestorations": historical, "restoredSourceLinks": restored,
        "russianOnlyLinks": excess_links, "russianOnlyGuards": excess_guards,
        "preservedW50Guards": W50_GUARDS, "inboundOwners": sorted(inbound),
        "rebindWithoutRussianChange": sorted(UNCHANGED), "expectedChangedRuntimePaths": 87,
        "disjointness": {name: sorted(RUNTIME & paths) for name, paths in RESERVED.items()},
        "fixedSourceCrlfTargets": crlf, "accountingBefore": before_accounting, "accountingAfter": accounting(status),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default=BASE)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = build(args.base)
    if args.output:
        write(args.output, report)
    print(json.dumps({key: report[key] for key in (
        "base", "classes", "omissions", "disjointness", "accountingBefore", "accountingAfter")}))
