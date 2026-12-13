"""Reproduce W50's W48-projected freeze or remeasure an actual W48-containing base."""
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
BASE = "23fda3a4b326b9522a62fcea1fbe6067792ab452"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
# W48 author candidate: structural presence only, not W48 acceptance or publication.
PROJECTION = "279f3f7837bd1376ee96b3b878a8dd16ed9cc296"
W48_FREEZE = "docs/translation-batches/w48-intake.json"
W48_FREEZE_SHA256 = "8041ea68e89248c62356fafc3599a59780bea48eaba1363c87f12e3c24ddc45e"
TRACKING, PROGRESS = "docs/translation-tracking.json", "docs/translation-progress.json"
KANJI = {f"kanji/{char}.md" for char in "俵傍債匁叔叙吏喪嗣坪壇奴婆婿宴尿弐往桟棺浪煩翁芝趣銭項飼鮮黙"}
STROKES = {f"strokes/{Path(path).stem}.json" for path in KANJI}
WORDS = {f"words/{word}.md" for word in """
俵 傍観 勇ましい 匁 叔母 叙情 喪失 嗣子 坪 壇 奴 婿 官吏 尿 棺 浪費 翁 負債
""".split()}
NEW = KANJI | WORDS
PROSE = {f"kanji/{char}.md" for char in "勇官情母観負費"} | {
    f"words/{word}.md" for word in "おばあさん 二 宴会 芝居".split()}
PRESENCE_EDIT = {"words/往復.md"}
SITES = {}
for spec in """
うるさい:30:32:煩:../kanji/煩.md 新鮮:27:36:鮮:../kanji/鮮.md 消費:28:92:浪費:浪費.md
芝生:27:1:芝:../kanji/芝.md 趣味:35:1:趣:../kanji/趣.md 金銭:27:65:銭:../kanji/銭.md
項目:25:1:項:../kanji/項.md 飼う:25:1:飼:../kanji/飼.md 黙る:24:1:黙:../kanji/黙.md
""".split():
    word, line, column, text, href = spec.split(":")
    SITES.setdefault(f"words/{word}.md", []).append((int(line), int(column), text, href))
# Source wrapper to absent 凡: rebinding only, with an exact optional-link omission.
SITES["words/およそ.md"] = []
LINK_ONLY = set(SITES)
OWNERS = LINK_ONLY | PROSE | PRESENCE_EDIT
CARDS, RUNTIME = NEW | OWNERS, NEW | STROKES | OWNERS
UNCHANGED = {"words/およそ.md"}
# Expected occurrence change from Russian base to frozen expectation, per owner.
LINK_DELTA = {path: Counter() for path in OWNERS}
for path, sites in SITES.items():
    LINK_DELTA[path].update(W36["destination"](link) for link in W36["links"](
        path, "".join(f"[{text}]({href})" for _, _, text, href in sites).encode()))
for path, dest in (("kanji/勇.md", "words/勇ましい.md"), ("kanji/官.md", "words/官吏.md"),
                   ("kanji/情.md", "words/叙情.md"), ("kanji/母.md", "words/叔母.md"),
                   ("kanji/観.md", "words/傍観.md"), ("kanji/負.md", "words/負債.md"),
                   ("kanji/費.md", "words/浪費.md"), ("words/おばあさん.md", "kanji/婆.md"),
                   ("words/二.md", "kanji/弐.md"), ("words/宴会.md", "kanji/宴.md"),
                   ("words/芝居.md", "kanji/芝.md"), ("words/往復.md", "kanji/往.md")):
    LINK_DELTA[path][dest] += 1
# Existing Russian sentences that the cohort makes false; they must disappear without replacement claims.
FALSE_PRESENCE = {
    "words/宴会.md": (29, "宴 сохраняется в написании, хотя отдельной карточки этого кандзи в коллекции нет."),
    "words/往復.md": (31, "往 входит в запись слова, хотя отдельной карточки этого кандзи здесь нет."),
}
# Fixed-source guard-availability assertions that would be false with absent targets in partial RU.
AVAILABILITY = {"kanji/趣.md": [45], "kanji/飼.md": [44], "kanji/鮮.md": [43], "kanji/黙.md": [47],
                "kanji/煩.md": [48]}
READING_OMISSIONS = {
    "kanji/桟.md": {"quizOnyomi": ["サン"]},
    "kanji/煩.md": {"quizOnyomi": ["ハン", "ボン"], "quizKunyomi": ["わずら.う"]},
}
RAW_DOMAIN_QUALIFICATIONS = {
    "words/おばあさん.md": {
        "gitRawSha256": "76dec6539ede232b28e7721ee09604262b81b2a4e91b9205229d1972436fe8e2",
        "historicalRawSha256": "653f1b192f1fc340c9ed86d48fb1083712ea926db3ce9805d40fd2b36f08c994",
    }
}
W46_KANJI = {f"kanji/{char}.md" for char in "乏亜沖炎狭症癖盾睡碁磁礎秀稼穀穏穫紀紫紺絹継綱縄縛縦織翻翼耗胡腐臨臭"}
W46_SET = W46_KANJI | {f"strokes/{Path(path).stem}.json" for path in W46_KANJI} | {
    f"words/{word}.md" for word in """
世紀 優秀 収穫 基礎 沖 消耗 炎 狭い 症状 癖 睡眠 矛盾 碁 磁石 稼ぐ 穀物 穏やか 紫 紺 組織 絹
継続 綱 縄 縛る 縦 翻訳 翼 胡椒 腐る 臨時 臭い
""".split()}
W48_KANJI = {f"kanji/{char}.md" for char in "興舌芽茉莉華葬蒔蓄融衆衝裕裸訴誇譲豪賃躍載輝迫逸遂郷酢醜釈鉢鎖隣霜霧"}
W48_SET = W48_KANJI | {f"strokes/{Path(path).stem}.json" for path in W48_KANJI} | {
    f"words/{word}.md" for word in """
余裕 公衆 家賃 故郷 活躍 興味 舌 芽 茉莉花 葬式 蒔く 蓄える 衝突 裸 解釈 訴える 誇り 譲る 豪華 載る 輝く
迫る 逸れる 遂に 酢 醜い 金融 鉢 鎖 隣 霜 霧
""".split()}
W49 = set("""grammar/passive-participants.json grammar/transitivity-results.json
articles/actions-events-and-results.md articles/passive-and-affected-participants.md
articles/ability-and-perception.md articles/ease-methods-and-descriptive-forms.md
articles/japanese-actions-states-and-time.md articles/japanese-nouns-and-basic-particles.md
articles/japanese-verb-foundations.md articles/sentence-composition-and-text-grammar.md
articles/trying-preparing-and-finishing.md grammar/connected-text-grammar-intermediate.json
grammar/productive-descriptions.json grammar/try-prepare-complete.json""".split())
W51 = set("""articles/benefactive-actions.md articles/honorifics-humble-and-polite-language.md
articles/japanese-requests-permission-and-rules.md articles/sentence-composition-and-text-grammar.md
articles/volition-plans-and-goals.md grammar/honorific-humble.json grammar/plans-goals.json""".split())
FORMAL_NOUN = {"kanji/事.md", "kanji/程.md"} | {f"words/{word}.md" for word in """
おかげ かぎり くらい こと ころ ため だけ つもり はず ばかり ほか まま 場合 望む 気付く 訳 証明 重要
""".split()}
OMISSIONS = ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings")
GUARDS = ("quiz_exclusions", "distractors", "quiz_distractors")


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
    records = {row["path"]: row for row in load(rev, TRACKING)["records"]}
    progress = load(rev, PROGRESS)
    status = {entry["path"]: entry["status"] for entry in progress["entries"]}
    if progress["targetCommit"] != SOURCE:
        raise ValueError("fixed source binding changed")
    reserved = {"W46": W46_SET, "W48": W48_SET, "W49": W49, "W51": W51, "formalNoun": FORMAL_NOUN}
    if (len(RUNTIME) != 100 or (len(KANJI), len(WORDS), len(LINK_ONLY), len(PROSE)) != (30, 18, 10, 11)
            or len(W46_SET) != 100 or len(W48_SET) != 100 or any(RUNTIME & paths for paths in reserved.values())):
        raise ValueError("W50 runtime freeze or lane disjointness changed")
    if rev == BASE:
        raw = git("cat-file", "blob", f"{PROJECTION}:{W48_FREEZE}")
        freeze = json.loads(raw)
        if digest(raw) != W48_FREEZE_SHA256 or set(freeze["records"]) != W48_SET:
            raise ValueError("W48 projected freeze differs")
        overlay = W13["tree"](PROJECTION)
        orig.update({path: overlay[path] for path in W48_SET})
        for path, row in freeze["records"].items():
            records[path] = {**records.get(path, {}), **{key: row.get(key, {} if key == "omittedQuizReadings" else [])
                             for key in OMISSIONS}}
    else:
        if not W48_SET <= orig.keys():
            raise ValueError("author/adoption baseline must contain actual W48 runtime")
        initial = W13["tree"](BASE)
        if any(orig.get(path) != initial[path] for path in OWNERS):
            raise ValueError("later baseline changes a frozen W50 owner; remeasure")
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
        row = rows[path] = {
            "class": kind, "target": identity(source),
            "accepted": identity(old) | {"commit": PRIOR} if exists else None,
            "base": identity(base) if exists else None,
        }
        if path in STROKES:
            continue
        if exists:
            errors = base_binding_errors(path, records[path], old, base)
            if errors:
                raise ValueError("; ".join(errors))
            wrapper_only = W36["W34"]["unwrapped_body"](source) == W36["W34"]["unwrapped_body"](old)
            if metadata(source) != metadata(old) or wrapper_only != (path in LINK_ONLY):
                raise ValueError(f"{path}: source delta class differs")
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
        if path in AVAILABILITY:
            lines = lf(source).decode().splitlines()
            row["availabilityAssertions"] = [{"sourceLine": line, "text": lines[line - 1]}
                                             for line in AVAILABILITY[path]]
            if not all(re.search(r"These \w+ cards are excluded|\[憂\]\(憂\.md\)", lines[line - 1])
                       for line in AVAILABILITY[path]):
                raise ValueError(f"{path}: availability assertion moved")
    if restorations != [{"owner": "kanji/勇.md", "destination": "words/勇ましい.md",
                         "accepted": 1, "target": 1, "base": 0, "expected": 1}]:
        raise ValueError("old unrecorded optional-link restoration differs")
    if (len(surplus_links), len(surplus_guards)) != (4, 13):
        raise ValueError("Russian-only links or guards differ")

    inbound = set()
    for path in orig.keys() | W49 | W51 | FORMAL_NOUN:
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
    if cleanups != [{"owner": "words/うるさい.md", "field": "omittedOptionalLinks", "dropped": ["静か.md"]}]:
        raise ValueError(f"owner ledger cleanup differs: {cleanups}")
    for key, expected in (("omittedOptionalLinks", ([1, 1], [15, 9])), ("omittedQuizExclusions", ([0, 0], [9, 6])),
                          ("omittedQuizReadings", ([0, 0], [4, 2]))):
        before, removed, added = (totals(group, key) for group in (
            records.values(), (records[path] for path in OWNERS), rows.values()))
        if (removed, added) != expected:
            raise ValueError(f"{key}: W50 cohort omissions differ")
        counts[key] = {"before": before, "removed": removed, "cohort": added,
                       "after": [b - r + a for b, r, a in zip(before, removed, added)]}
    dependencies = []
    for path in sorted(NEW):
        group, meta = path.split("/")[0], metadata(src[path])
        for key in GUARDS:
            for value in meta.get(key, []):
                dest = f"{'kanji' if key == 'distractors' else group}/{value}.md"
                for lane, paths in (("W46", W46_SET), ("W48", W48_SET)):
                    if dest in paths:
                        dependencies.append({"owner": path, "field": key, "target": dest, "lane": lane})
        for dest in sorted({W36["destination"](link) for link in W36["links"](path, src[path])}):
            for lane, paths in (("W46", W46_SET), ("W48", W48_SET)):
                if dest in paths:
                    dependencies.append({"owner": path, "field": "link", "target": dest, "lane": lane})
    crlf = sorted(path for path, row in rows.items() if row["target"]["crlf"])
    if crlf != ["kanji/匁.md", "kanji/弐.md", "kanji/母.md", "words/匁.md"]:
        raise ValueError(f"fixed-source CRLF targets differ: {crlf}")
    return {
        "batch": "W50", "base": rev, "source": SOURCE, "acceptedSource": PRIOR,
        "projection": {"runtimeRevision": PROJECTION, "freeze": W48_FREEZE, "freezeRawSha256": W48_FREEZE_SHA256,
                       "paths": sorted(W48_SET)} if rev == BASE else None,
        "decision": "structural expectations; not acceptance", "records": rows, "omissions": counts,
        "classes": dict(sorted(Counter(row["class"] for row in rows.values()).items())),
        "disjointness": {name: sorted(RUNTIME & paths) for name, paths in reserved.items()},
        "inboundOwners": sorted(inbound), "rebindWithoutRussianChange": sorted(UNCHANGED),
        "earlierOmittedExclusionsRestored": [], "earlierOmittedOptionalLinksRestored": [],
        "earlierOmittedQuizReadingsRestored": [], "unrecordedOptionalLinkRestorations": restorations,
        "ownerLedgerCleanups": cleanups, "russianOnlyLinks": surplus_links, "russianOnlyGuards": surplus_guards,
        "presenceDependencies": dependencies, "fixedSourceCrlfTargets": crlf,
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
