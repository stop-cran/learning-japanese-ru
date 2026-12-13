"""Reproduce W52's W50-projected freeze or remeasure an actual W50-containing base."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy


HERE = Path(__file__).resolve().parent
W46 = runpy.run_path(str(HERE / "w46-intake.py"))
W40, W36, W13, W10 = (W46[key] for key in ("W40", "W36", "W13", "W10"))
git, digest, lf, identity, load, full, metadata, write = (
    W46[key] for key in ("git", "digest", "lf", "identity", "load", "full", "metadata", "write"))
BASE = "89d2d3992c8d819f88fc499d391eee00b786cff3"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
# W50 author candidate: structural presence only, not W50 acceptance or publication.
PROJECTION = "0009f4b56a4501d63e51def3d323e96c39d40acc"
W50_FREEZE = "docs/translation-batches/w50-intake.json"
W50_FREEZE_SHA256 = "f809180597bc63d779f2be34fc3ee66c58b65dacc9fa340674f2ccdb8cbe15b5"
TRACKING, PROGRESS = "docs/translation-tracking.json", "docs/translation-progress.json"
KANJI = {f"kanji/{char}.md" for char in "吉唱圏壱奉如妄姻尼尾庶搭昭朕江渉渓渦溝盲累藤購透魔"}
STROKES = {f"strokes/{Path(path).stem}.json" for path in KANJI}
WORDS = {f"words/{word}.md" for word in """
交渉 圏内 奉仕 妄想 婚姻 尾 庶民 搭乗 昭和 欠如 江戸 盲導犬 盲点 累積 累計 藤 購入
""".split()}
NEW = KANJI | WORDS
PROSE = {f"kanji/{char}.md" for char in "乗交仕入内和婚導想戸欠民点犬積計"} | {"words/一.md"}
PRESENCE_EDIT = {"words/透明.md"}
SITES = {}
for spec in """
しっぽ:28:68:尾:../kanji/尾.md しっぽ:36:1:尾:尾.md 悪魔:30:54:魔:../kanji/魔.md 東京:30:21:江戸:江戸.md
渡る:33:53:渉:../kanji/渉.md 透き通る:27:1:透:../kanji/透.md
""".split():
    word, line, column, text, href = spec.split(":")
    SITES.setdefault(f"words/{word}.md", []).append((int(line), int(column), text, href))
# Source wrappers to still-absent cards only: rebinding without a Russian byte change, plus exact omissions.
UNCHANGED = {f"words/{word}.md" for word in "お弁当 お風呂 一応 主義 事故 人口 休憩 休暇 価値 価格".split()}
for path in UNCHANGED:
    SITES[path] = []
LINK_ONLY = set(SITES)
OWNERS = LINK_ONLY | PROSE | PRESENCE_EDIT
CARDS, RUNTIME = NEW | OWNERS, NEW | STROKES | OWNERS
# Expected occurrence change from Russian base to frozen expectation, per owner.
LINK_DELTA = {path: Counter() for path in OWNERS}
for path, sites in SITES.items():
    LINK_DELTA[path].update(W36["destination"](link) for link in W36["links"](
        path, "".join(f"[{text}]({href})" for _, _, text, href in sites).encode()))
for spec in """
乗:words/搭乗 交:words/交渉 仕:words/奉仕 入:words/購入 内:words/圏内 内:words/圏内 和:words/昭和 婚:words/婚姻
導:words/盲導犬 想:words/妄想 戸:words/江戸 欠:words/欠如 民:words/庶民 点:words/盲点 犬:words/盲導犬
積:words/累積 計:words/累計
""".split():
    owner, dest = spec.split(":")
    LINK_DELTA[f"kanji/{owner}.md"][dest + ".md"] += 1
LINK_DELTA["words/一.md"]["kanji/壱.md"] += 1
LINK_DELTA["words/透明.md"]["kanji/透.md"] += 1
# Existing Russian sentences that the cohort makes false; they must disappear without replacement claims.
FALSE_PRESENCE = {"words/透明.md": (30, "Отдельной карточки 透 в этой коллекции нет.")}
# Fixed-source live-practice assertions that rely on absent supporting words in partial RU.
AVAILABILITY = {"kanji/唱.md": (39, r"^The reading quiz uses ショウ from 合唱\. "),
                "kanji/渓.md": (41, r"^- ケイ is selected through \[渓谷\]\(\.\./words/渓谷\.md\)\. ")}
# Fixed-source statements that remain true on the projected tree; translate them, do not announce availability.
RETAINED_TRUE = {"kanji/藤.md": (34, r"its other kanji 葛 has no card here", "kanji/葛.md", False),
                 "kanji/魔.md": (42, r"^Practice selects マ, the sole reading", "words/悪魔.md", True)}
READING_OMISSIONS = {
    "kanji/吉.md": {"quizOnyomi": ["キツ"]},
    "kanji/唱.md": {"quizOnyomi": ["ショウ"]},
    "kanji/尼.md": {"quizKunyomi": ["あま"]},
    "kanji/朕.md": {"quizOnyomi": ["チン"]},
    "kanji/渓.md": {"quizOnyomi": ["ケイ"]},
    "kanji/渦.md": {"quizOnyomi": ["カ"], "quizKunyomi": ["うず"]},
    "kanji/溝.md": {"quizOnyomi": ["コウ"], "quizKunyomi": ["みぞ"]},
}
# Historical ruRawSha256 equals an exact CRLF replay of the LF Git bytes; no explicit ruGitRawSha256 exists.
RAW_DOMAIN_QUALIFICATIONS = {
    "kanji/入.md": {
        "gitRawSha256": "ae2b423bfd0f42f3b29d5316ebde0738dd4e5d67455a5ddbd06861162606b1b7",
        "historicalRawSha256": "159132c4024e948edd7bd337bdf8fd90203ace5b20da1ba64f966209c3d53d60",
    },
    "words/人口.md": {
        "gitRawSha256": "d8ea2d8de81f75012050eeb34c9bc35cab5f65d6fd4df88c31be7e71bd307c9e",
        "historicalRawSha256": "3c9709a0df33ed21aef58c46613d393a6115c4183e32d6237794cff560a502a0",
    },
}
# Recorded accepted commit differs from PRIOR; its bytes must equal PRIOR's exactly.
ACCEPTED_COMMITS = {"words/人口.md": "3196c3a273b9db8375bb79bede01ab8db5bce0d0"}
W50_KANJI = {f"kanji/{char}.md" for char in "俵傍債匁叔叙吏喪嗣坪壇奴婆婿宴尿弐往桟棺浪煩翁芝趣銭項飼鮮黙"}
W50_NEW = W50_KANJI | {f"strokes/{Path(path).stem}.json" for path in W50_KANJI} | {f"words/{word}.md" for word in """
俵 傍観 勇ましい 匁 叔母 叙情 喪失 嗣子 坪 壇 奴 婿 官吏 尿 棺 浪費 翁 負債
""".split()}
W50_SET = W50_NEW | {f"kanji/{char}.md" for char in "勇官情母観負費"} | {f"words/{word}.md" for word in """
おばあさん 二 宴会 芝居 往復 うるさい およそ 新鮮 消費 芝生 趣味 金銭 項目 飼う 黙る
""".split()}
W51 = set("""articles/benefactive-actions.md articles/honorifics-humble-and-polite-language.md
articles/japanese-requests-permission-and-rules.md articles/sentence-composition-and-text-grammar.md
articles/volition-plans-and-goals.md grammar/honorific-humble.json grammar/plans-goals.json""".split())
W53 = set("""articles/japanese-verb-foundations.md articles/making-letting-and-being-made-to-act.md
articles/passive-and-affected-participants.md articles/sentence-composition-and-text-grammar.md
grammar/causative-perspective.json grammar/connected-text-grammar-intermediate.json
grammar/hopes-wishes.json""".split())
W53_READ_ONLY = {"articles/volition-plans-and-goals.md"}
FORMAL_NOUN = {"kanji/事.md", "kanji/程.md"} | {f"words/{word}.md" for word in """
おかげ かぎり くらい こと ころ ため だけ つもり はず ばかり ほか まま 場合 望む 気付く 訳 証明 重要
""".split()}
# Deferred to the formal-noun wave by the parent: its inbound closure edits the reserved words/訳.md.
DEFERRED = {"kanji/訳.md", "strokes/訳.json", "kanji/釈.md", "words/申し訳.md", "words/申し訳ない.md",
            "words/翻訳.md", "words/訳す.md", "words/通訳.md"}
OMISSIONS = ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings")
GUARDS = ("quiz_exclusions", "distractors", "quiz_distractors")
EXPECTED_OMISSIONS = {"omittedOptionalLinks": ([3, 3], [29, 22]), "omittedQuizExclusions": ([0, 0], [12, 6]),
                      "omittedQuizReadings": ([0, 0], [9, 7])}
EXPECTED_CLEANUPS = [{"owner": f"words/{word}.md", "field": "omittedOptionalLinks", "dropped": [f"../kanji/{char}.md"]}
                     for word, char in (("お弁当", "当"), ("お風呂", "風"), ("渡る", "渡"))]
EXPECTED_DEPENDENCIES = [
    {"owner": "kanji/民.md", "field": "distractors", "target": "kanji/母.md", "presentOnBase": True},
    {"owner": "kanji/累.md", "field": "quiz_exclusions", "target": "kanji/煩.md", "presentOnBase": False},
    {"owner": "kanji/累.md", "field": "link", "target": "kanji/煩.md", "presentOnBase": False},
    {"owner": "words/一応.md", "field": "quiz_exclusions", "target": "words/およそ.md", "presentOnBase": True},
]


def totals(records, key):
    values = [row.get(key, {}) if key == "omittedQuizReadings" else row.get(key, []) for row in records]
    return [sum(sum(map(len, value.values())) if isinstance(value, dict) else len(value) for value in values),
            sum(bool(value) for value in values)]


def base_binding_errors(path, record, accepted, base):
    expected = (ACCEPTED_COMMITS.get(path, PRIOR), digest(accepted), digest(lf(accepted)), digest(lf(base)))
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


def wrapper_sites(data, specs):
    lines = data.decode().splitlines()
    sites = []
    for line, column, text, href in specs:
        if (not 1 <= line <= len(lines) or column < 1
                or lines[line - 1][column - 1:column - 1 + len(text)] != text):
            raise ValueError("frozen wrapper coordinates no longer match")
        sites.append({"baseLine": line, "columnOneBased": column, "text": text, "href": href,
                      "baseLineText": lines[line - 1]})
    return sites


def russian_only(accepted, target, base):
    a, t, b = (metadata(value).get("quiz_exclusions", []) for value in (accepted, target, base))
    return [value for value in b if value not in a and value not in t]


def build(rev=BASE):
    full(rev)
    orig, src, prior = (W13["tree"](revision) for revision in (rev, SOURCE, PRIOR))
    main = W13["tree"](BASE)
    records = {row["path"]: row for row in load(rev, TRACKING)["records"]}
    progress = load(rev, PROGRESS)
    status = {entry["path"]: entry["status"] for entry in progress["entries"]}
    if progress["targetCommit"] != SOURCE:
        raise ValueError("fixed source binding changed")
    reserved = {"W50": W50_SET, "W51": W51, "W53": W53, "W53ReadOnly": W53_READ_ONLY, "formalNoun": FORMAL_NOUN,
                "deferredFormalNounClosure": DEFERRED}
    if (len(RUNTIME) != 100 or (len(KANJI), len(WORDS), len(LINK_ONLY), len(PROSE), len(UNCHANGED)) != (
            25, 17, 15, 17, 10) or len(W50_SET) != 100 or any(RUNTIME & paths for paths in reserved.values())):
        raise ValueError("W52 runtime freeze or lane disjointness changed")
    if rev == BASE:
        raw = git("cat-file", "blob", f"{PROJECTION}:{W50_FREEZE}")
        freeze = json.loads(raw)
        if digest(raw) != W50_FREEZE_SHA256 or set(freeze["records"]) != W50_SET:
            raise ValueError("W50 projected freeze differs")
        overlay = W13["tree"](PROJECTION)
        orig.update({path: overlay[path] for path in W50_SET})
        for path, row in freeze["records"].items():
            records[path] = {**records.get(path, {}), **{key: row.get(key, {} if key == "omittedQuizReadings" else [])
                             for key in OMISSIONS}}
    else:
        if not W50_NEW <= orig.keys():
            raise ValueError("author/adoption baseline must contain actual W50 runtime")
        if any(orig.get(path) != main[path] for path in OWNERS):
            raise ValueError("later baseline changes a frozen W52 owner; remeasure")
    present = orig.keys() | NEW | STROKES
    rows, restorations, surplus_links, surplus_guards = {}, [], [], []
    for path in sorted(RUNTIME):
        exists = path in OWNERS
        if (path in orig, path in records, status[path]) != (
                exists, exists, "source-changed" if exists else "pending"):
            raise ValueError(f"{path}: unexpected baseline presence or status")
        source, old, base = src[path], prior[path] if exists else b"", orig[path] if exists else b""
        kind = ("copy" if path in STROKES else "new" if path in NEW else "link-only" if path in LINK_ONLY
                else "presence-edit" if path in PRESENCE_EDIT else "prose")
        commit = ACCEPTED_COMMITS.get(path, PRIOR)
        row = rows[path] = {
            "class": kind, "target": identity(source),
            "accepted": identity(old) | {"commit": commit} if exists else None,
            "base": identity(base) if exists else None,
        }
        if path in STROKES:
            continue
        if exists:
            if commit != PRIOR and git("cat-file", "blob", f"{commit}:{path}") != old:
                raise ValueError(f"{path}: recorded accepted commit bytes differ from {PRIOR}")
            errors = base_binding_errors(path, records[path], old, base)
            if errors:
                raise ValueError("; ".join(errors))
            if path in RAW_DOMAIN_QUALIFICATIONS:
                row["historicalRawBindingQualification"] = RAW_DOMAIN_QUALIFICATIONS[path]
            wrapper_only = W36["W34"]["unwrapped_body"](source) == W36["W34"]["unwrapped_body"](old)
            if metadata(source) != metadata(old) or wrapper_only != (path in LINK_ONLY):
                raise ValueError(f"{path}: source delta class differs")
        links = W36["expected_links"](path, old, source, base, present)
        row.update(links=links, sourceHunks=W36["source_hunks"](old, source),
                   **W36["reference_fields"](path, source, present))
        if row["omittedQuizReadings"] != READING_OMISSIONS.get(path, {}):
            raise ValueError(f"{path}: selected-reading omission differs")
        if exists:
            delta = Counter({dest: values["expected"] - values["base"]
                             for dest, values in links.items() if values["expected"] != values["base"]})
            if delta != LINK_DELTA[path]:
                raise ValueError(f"{path}: link occurrence delta differs")
            for dest, values in links.items():
                if values["accepted"] > values["base"] and values["expected"] > values["base"]:
                    restorations.append({"owner": path, "destination": dest, **values})
                excess = values["expected"] - values["target"]
                if excess > 0:
                    surplus_links.append({"owner": path, "destination": dest, "occurrences": excess})
            guards = russian_only(old, source, base)
            surplus_guards += [{"owner": path, "value": value} for value in guards]
            if path in SITES:
                row["wrapperSites"] = wrapper_sites(base, SITES[path])
            if path in FALSE_PRESENCE:
                line, sentence = FALSE_PRESENCE[path]
                if base.decode().splitlines()[line - 1] != sentence:
                    raise ValueError(f"{path}: false presence sentence moved")
                row["falsePresenceSentence"] = {"baseLine": line, "text": sentence}
        else:
            group = path.split("/")[0]
            meta = metadata(source)
            word_kanji = meta.get("kanji", []) if group == "words" else []
            if any(f"kanji/{value}.md" not in present for value in meta.get("distractors", []) + word_kanji):
                raise ValueError(f"{path}: required distractor or word kanji missing")
            if group == "words" and meta.get("quiz_distractors"):
                raise ValueError(f"{path}: unexpected word distractors")
        lines = lf(source).decode().splitlines()
        if path in AVAILABILITY:
            line, pattern = AVAILABILITY[path]
            if not re.search(pattern, lines[line - 1]):
                raise ValueError(f"{path}: availability assertion moved")
            row["availabilityAssertions"] = [{"sourceLine": line, "text": lines[line - 1]}]
        if path in RETAINED_TRUE:
            line, pattern, support, supported = RETAINED_TRUE[path]
            if not re.search(pattern, lines[line - 1]) or (support in present) != supported:
                raise ValueError(f"{path}: retained source statement moved or became false")
            row["retainedTrueStatement"] = {"sourceLine": line, "text": lines[line - 1], "support": support,
                                            "supportPresent": supported}
    if restorations:
        raise ValueError(f"unexpected unrecorded optional-link restoration: {restorations}")
    if (len(surplus_links), sum(row["occurrences"] for row in surplus_links), len(surplus_guards)) != (7, 8, 14):
        raise ValueError("Russian-only links or guards differ")

    inbound = set()
    for path in orig.keys() | W51 | W53 | W53_READ_ONLY | FORMAL_NOUN:
        if path not in src or not path.endswith(".md"):
            continue
        if {W36["destination"](dest) for dest in W36["links"](path, src[path])} & NEW:
            inbound.add(path)
        if path.startswith(("words/", "kanji/")) and path in orig:
            group = path.split("/")[0]
            if any(f"{group}/{value}.md" in NEW for key in GUARDS for value in metadata(src[path]).get(key, [])):
                raise ValueError(f"{path}: unplanned inbound guard")
            if group == "words" and {f"kanji/{value}.md" for value in metadata(orig[path]).get("kanji", [])} & KANJI:
                inbound.add(path)
    if inbound != OWNERS - UNCHANGED:
        raise ValueError(f"inbound owners differ: {sorted(inbound ^ (OWNERS - UNCHANGED))}")
    for path, row in records.items():
        targets = [W10["target"](path, value) for value in row.get("omittedOptionalLinks", [])]
        targets += [f"{path.split('/')[0]}/{value}.md" for value in row.get("omittedQuizExclusions", [])]
        if set(targets) & NEW:
            raise ValueError(f"{path}: historical ledger restoration was not in the freeze")
    counts, cleanups = {}, []
    for path in sorted(OWNERS):
        for key in OMISSIONS:
            old_values = records[path].get(key, {} if key == "omittedQuizReadings" else [])
            new_values = rows[path][key]
            if isinstance(old_values, dict):
                dropped = {field: [value for value in values if value not in new_values.get(field, [])]
                           for field, values in old_values.items()}
                dropped = {field: values for field, values in dropped.items() if values}
            else:
                dropped = [value for value in old_values if value not in new_values]
            if dropped:
                cleanups.append({"owner": path, "field": key, "dropped": dropped})
    if cleanups != EXPECTED_CLEANUPS:
        raise ValueError(f"owner ledger cleanup differs: {cleanups}")
    for key, expected in EXPECTED_OMISSIONS.items():
        before, removed, added = (totals(group, key) for group in (
            records.values(), (records[path] for path in OWNERS), rows.values()))
        if (removed, added) != expected:
            raise ValueError(f"{key}: W52 cohort omissions differ: {[removed, added]}")
        counts[key] = {"before": before, "removed": removed, "cohort": added,
                       "after": [b - r + a for b, r, a in zip(before, removed, added)]}
    dependencies = []
    for path in sorted(CARDS):
        group, meta = path.split("/")[0], metadata(src[path])
        for key in GUARDS:
            for value in meta.get(key, []):
                dest = f"{'kanji' if key == 'distractors' else group}/{value}.md"
                if dest in W50_SET:
                    dependencies.append({"owner": path, "field": key, "target": dest, "presentOnBase": dest in main})
        for dest in sorted({W36["destination"](link) for link in W36["links"](path, src[path])}):
            if dest in W50_SET:
                dependencies.append({"owner": path, "field": "link", "target": dest, "presentOnBase": dest in main})
    if dependencies != EXPECTED_DEPENDENCIES:
        raise ValueError(f"W50 dependencies differ: {dependencies}")
    crlf = sorted(path for path, row in rows.items() if row["target"]["crlf"])
    if crlf != ["kanji/入.md", "kanji/内.md", "words/人口.md"]:
        raise ValueError(f"fixed-source CRLF targets differ: {crlf}")
    return {
        "batch": "W52", "base": rev, "source": SOURCE, "acceptedSource": PRIOR,
        "projection": {"runtimeRevision": PROJECTION, "freeze": W50_FREEZE, "freezeRawSha256": W50_FREEZE_SHA256,
                       "paths": sorted(W50_SET)} if rev == BASE else None,
        "decision": "structural expectations; not acceptance", "records": rows, "omissions": counts,
        "classes": dict(sorted(Counter(row["class"] for row in rows.values()).items())),
        "disjointness": {name: sorted(RUNTIME & paths) for name, paths in reserved.items()},
        "inboundOwners": sorted(inbound), "rebindWithoutRussianChange": sorted(UNCHANGED),
        "earlierOmittedExclusionsRestored": [], "earlierOmittedOptionalLinksRestored": [],
        "earlierOmittedQuizReadingsRestored": [], "unrecordedOptionalLinkRestorations": restorations,
        "ownerLedgerCleanups": cleanups, "russianOnlyLinks": surplus_links, "russianOnlyGuards": surplus_guards,
        "w50Dependencies": dependencies, "fixedSourceCrlfTargets": crlf,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default=BASE)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = build(args.base)
    if args.output:
        write(args.output, report)
    print(json.dumps({"base": args.base, "paths": len(report["records"]), "classes": report["classes"],
                      "omissions": report["omissions"], "disjointness": report["disjointness"]}))
