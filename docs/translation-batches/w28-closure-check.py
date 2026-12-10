"""Verify the W28 candidate on immutable Git trees, optionally including accepted tracking."""

import argparse
from collections import Counter
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
W13 = runpy.run_path(str(HERE / "w13-closure-check.py"))
W10 = W13["W10"]
SOURCE = W10["SOURCE"]
BASE = "5cac72e7089fd550ba98fbe7776ebdec03fff156"
REGISTER = "docs/translation-batches/w28-existing-edits.json"
REGISTER_HASH = "fb48158e6b2e9969dbbab46b0a039e8100b4203eecfb14a6e59d53a686a4c084"
EVIDENCE = "docs/translation-batches/w28-mixed-reconciliation.md"
KANJI = "歴机枯殿湾濯燥珍療秒簡粉粒紹羽翌肯腕膚舟荷菜軒軟隻鼻齢械汗浅航隅況涙凸扇辰樹摩漱准畔擦巡帝恨梅又彫寮悔環貢"
COHORT = {f"kanji/{k}.md" for k in KANJI} | {f"words/{w}.md" for w in "おかず 助教授 准教授 帝国 皇帝".split()}
DEFERRED = {"kanji/国.md", "kanji/教.md", "words/また.md", "words/または.md"}
GUARDS = {f"kanji/{key}.md": list(values) for key, values in {
    "械":"機","樹":"木設立","簡":"札単","歴":"史","況":"情","濯":"洗漱","珍":"希","畔":"岸","療":"治","翌":"次",
    "肯":"張承","腕":"手技","膚":"皮肌","舟":"船","航":"飛泳","荷":"貨","軒":"宇","軟":"優温",
    "隅":"角","齢":"歳年歯","枯":"燥乾干","燥":"乾干"}.items()}
SUBSTITUTES = {"kanji/准.md": {"冴":"集","冶":"進","隼":"難"}, "kanji/畔.md":{"畜":"町"},
               "kanji/寮.md":{"寧":"字"}, "kanji/環.md":{"琴":"球"}, "kanji/貢.md":{"罰":"員","奪":"買"}}
digest, links, meta = (W10[k] for k in ("digest", "links", "metadata"))


def read_register(data, expected):
    if digest(data) != expected:
        raise ValueError("edit register differs from the pinned bytes")
    return json.loads(data)


def tracking_records(data):
    rows = json.loads(data)["records"]
    records = {r["path"]: r for r in rows}
    if len(records) != len(rows):
        raise ValueError("duplicate tracking path")
    return records


def outside_runtime(paths):
    protected = ("images/", "scenes/", "listening/", "audio/", "listening-tasks/",
                 "task-images/", "task-audio/", "reading-images/")
    return [p for p in paths if p == "content-language.json" or p.startswith(protected)]


def registered_bytes(data, edits):
    """Apply at original line positions, including repeated identical empty lines."""
    lines = data.splitlines(keepends=True)
    for key, entry in edits.items():
        i = int(key) - 1
        if not 0 <= i < len(lines) or lines[i].rstrip(b"\r\n") != entry["before"].encode():
            raise ValueError(f"register anchor differs at line {key}")
        old = lines[i]
        ending = old[len(old.rstrip(b"\r\n")):]
        after = entry["after"]
        lines[i] = b"" if after is None else after.encode() + ending
    return b"".join(lines)


def audit(base, source, current, cohort, register, guards, subs, deferred, records=None, base_records=None):
    errors, rows = [], {}
    def need(condition, p, message):
        if not condition:
            errors.append(f"{p}: {message}")
        return condition

    def labelled(p, data):
        return Counter((W10["target"](p, m[2].decode()), m[1].decode()) for m in W10["LINK"].finditer(data)
                       if W10["target"](p, m[2].decode()) in cohort)

    def omit(p, data):
        return {k:v for k,v in W13["reference_fields"](p,data,current).items() if v}

    def row(p, action, **attrs):
        rows[p] = dict(decision=action, sourceRaw=digest(source[p]), ruRaw=digest(current[p]), **attrs)

    def lf(data):
        return data.replace(b"\r\n", b"\n")

    for p in sorted(cohort):
        group, name = p.split("/")
        if group == "kanji":
            s = "strokes/" + name[:-3] + ".json"
            if need(s not in base and s in source and s in current and source[s] == current[s], s,
                    "stroke missing, already present at base or not raw-identical"):
                row(s, "copy-strokes")
        if not need(p not in base and p in source and p in current, p, "missing or pre-existing cohort card"):
            continue
        en, ru = meta(source[p]), meta(current[p])
        allowed = {"title", "quiz_exclusions", "distractors"} if group == "kanji" else {"title", "quiz_exclusions"}
        need({k:v for k,v in en.items() if k not in allowed} == {k:v for k,v in ru.items() if k not in allowed},
             p, "metadata outside adaptations differs")
        wanted = [v for v in en.get("quiz_exclusions", []) if f"{group}/{v}.md" in current]
        must = wanted + guards.get(p, [])
        need(ru.get("quiz_exclusions", []) == must and len(must) == len(set(must))
             and all(f"{group}/{v}.md" in current for v in must), p, "quiz_exclusions differ")
        if group == "kanji":
            replace = subs.get(p, {})
            foils = [replace.get(v,v) for v in en.get("distractors", []) if v not in guards.get(p, [])]
            need(ru.get("distractors", []) == foils and len(foils) == len(set(foils))
                 and all(f"kanji/{v}.md" in current and v not in must and v != name[:-3] for v in foils)
                 and all(v in en.get("distractors", []) and f"kanji/{v}.md" not in current for v in replace),
                 p, "distractors differ from the declared adaptations or do not resolve")
        else:
            need(W13["fragments"](current[p]) == W13["fragments"](source[p]), p, "word example or reading differs")
        need(Counter(links(p,current[p])) == Counter(q for q in links(p,source[p]) if q in current),
             p, "outbound source link counts differ")
        missing = omit(p, source[p])
        need("omittedQuizReadings" not in missing, p, "new reading lacks an available example")
        row(p, "author", omissions=missing, russianOnlyGuards=guards.get(p, []), substitutes=subs.get(p, {}))

    for p in sorted(base.keys() | current.keys()):
        if p in rows or p in cohort:
            continue
        if p in deferred:
            if need(p in base and p in source and base[p] == current.get(p), p, "deferred card changed"):
                row(p, "defer", deferredLinks=dict(Counter(q for q in links(p,source[p]) if q in cohort)))
            continue
        if p not in base or p not in source or not p.endswith(".md"):
            need(base.get(p) == current.get(p), p, "unexpected runtime change")
            continue
        directed = labelled(p,source[p])
        if p not in register:
            need(not directed, p, "inbound link missing from register")
            need(base[p] == current.get(p), p, "unexpected runtime change")
            continue
        if not need(p in current, p, "registered card missing"):
            continue
        try:
            expected = registered_bytes(base[p], register[p])
        except ValueError as exc:
            errors.append(f"{p}: {exc}")
            continue
        need(expected == current[p], p, "candidate differs from registered bytes")
        need(labelled(p,current[p]) == directed, p, "inbound wrapper count or label differs")
        old, en, now = (meta(tree[p]) for tree in (base,source,current))
        restored = {}
        for key in ("quizOnyomi", "quizKunyomi", "distractors", "quiz_exclusions"):
            before, new = old.get(key, []), en.get(key, [])
            if key.startswith("quiz") and key.endswith("yomi"):
                gained = [v for v in new if v not in before and set(W10["reading_links"](p,source[p],v)) & cohort]
            else:
                gained = [v for v in new if v not in before and f"kanji/{v}.md" in cohort]
            if gained:
                if key == "distractors":
                    wanted = [v if f"kanji/{v}.md" in current else before[i] for i,v in enumerate(new)]
                elif key == "quiz_exclusions":
                    wanted = [v for v in new if f"kanji/{v}.md" in current]
                else:
                    wanted = new
                need(now.get(key) == wanted, p, f"restored {key} differs from source order")
                restored[key] = gained
        if not restored:
            unwrapped = W10["LINK"].sub(lambda m: m[1] if W10["target"](p,m[2].decode()) in cohort else m[0],current[p])
            need(unwrapped == base[p], p, "unwrapping does not reproduce base bytes")
        row(p, "restore" if restored else "wrap", restored=restored, baseRaw=digest(base[p]),
            inbound=dict(Counter(q for q in links(p,source[p]) if q in cohort)))

    need(set(register) <= rows.keys(), REGISTER, "registered paths missing")
    if records is not None:
        if base_records is None:
            raise ValueError("baseline ledger required")
        for p in sorted(base_records.keys() | records.keys() | rows.keys()):
            old, rec = base_records.get(p), records.get(p)
            if p not in rows or rows[p]["decision"] == "defer":
                need(old == rec,p,"ledger outside scope changed")
                continue
            if not need(rec is not None, p, "missing ledger record"):
                continue
            if p in base:
                need(old is not None and old.get("sourceSha256") == digest(lf(source[p])),p,"base not reviewed-current")
            else:
                need(old is None,p,"unexpected base ledger record")
            for key, val in dict(ruRawSha256=digest(current[p]),ruGitRawSha256=digest(current[p]),
                                 ruSha256=digest(lf(current[p])),sourceRawSha256=digest(source[p]),
                                 sourceSha256=digest(lf(source[p])),sourceCommit=SOURCE,
                                 reviewStatus="accepted",coverage="complete").items():
                need(rec.get(key)==val,p,f"ledger {key} differs")
            need(EVIDENCE in rec.get("reviewEvidence",[]) and any(a.startswith("W28") for a in rec.get("adaptations",[])),
                 p,"W28 review evidence or adaptation missing")
            if p in base:
                prior = old or {}
                editable = {"sourceCommit", "adaptations", "reviewEvidence", "ruGitRawSha256", "ruRawSha256", "ruSha256",
                            "omittedOptionalLinks", "omittedQuizReadings", "omittedQuizExclusions"}
                need({k:v for k,v in prior.items() if k not in editable} ==
                     {k:v for k,v in rec.items() if k not in editable},p,"other ledger fields changed")
                for key in ("adaptations", "reviewEvidence"):
                    prior_list = prior.get(key, [])
                    need(rec.get(key, [])[:len(prior_list)] == prior_list,p,f"lost prior {key}")
                missing = {}
                for key in ("omittedOptionalLinks","omittedQuizExclusions"):
                    kept = [v for v in prior.get(key,[]) if (W10["target"](p,v) if key=="omittedOptionalLinks"
                            else f"kanji/{v}.md") not in cohort]
                    if kept: missing[key]=kept
                readings = {k:[v for v in vs if v not in rows[p]["restored"].get(k,[])]
                            for k,vs in prior.get("omittedQuizReadings",{}).items()}
                if any(readings.values()):
                    missing["omittedQuizReadings"]={k:v for k,v in readings.items() if v}
            else:
                missing = rows[p].get("omissions", {})
            for key in ("omittedOptionalLinks","omittedQuizExclusions","omittedQuizReadings"):
                need(rec.get(key) == missing.get(key),p,f"ledger {key} differs")
    return {"base":BASE,"source":SOURCE,"records":rows,"errors":errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--ledger", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    git, tree = W10["git"], W13["tree"]
    rev = git("rev-parse","--verify",args.revision+"^{commit}").decode().strip()
    edits = read_register(git("cat-file","blob",rev+":"+REGISTER),REGISTER_HASH)
    def tracking(ref):
        return tracking_records(git("cat-file","blob",ref+":docs/translation-tracking.json"))
    report = audit(tree(BASE),tree(SOURCE),tree(rev),COHORT,edits,GUARDS,SUBSTITUTES,DEFERRED,
                   tracking(rev) if args.ledger else None,tracking(BASE) if args.ledger else None)
    paths = git("diff","--name-only","--no-renames","-z",BASE,rev).decode().split("\0")
    report["errors"].extend(f"{p}: unexpected runtime change" for p in outside_runtime(paths))
    report.update(revision=rev,verifiedLedger=args.ledger and not report["errors"])
    if args.output:
        args.output.write_text(json.dumps(report,ensure_ascii=False,indent=1,sort_keys=True)+"\n",encoding="utf8",newline="\n")
    print(json.dumps({"revision":rev,"verifiedLedger":report["verifiedLedger"],"decisions":Counter(
        r["decision"] for r in report["records"].values()),"errors":report["errors"]},ensure_ascii=False))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
