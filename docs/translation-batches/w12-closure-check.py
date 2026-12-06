"""Mechanical W12 proof; immutable Git inputs, no semantic or release verdict."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy


HERE = Path(__file__).resolve().parent
W10 = runpy.run_path(str(HERE / "w10-closure-check.py"))
BASE = "8364ea0a24af1194fdae97db2fff7f0d808480eb"
SOURCE = W10["SOURCE"]
# Raw status register reviewed on b6ddbbf0; the audited revision cannot extend its own exceptions.
STATUS_EDITS_SHA256 = "5c5e9bcd03993b34528f1447c7109f87c694950cb92c271168edcfe2899efe7c"
COHORT = {f"kanji/{k}.md" for k in "促凌励及司奨嬢届履循恵憶掲握昇案系統維至苗蔵触訓設貯盆級薦序鷹"}
WHOLE = {f"words/{w}.md" for w in (
    "お嬢さん 乃至 伝統 及ぼす 大統領 奨学金 履く 循環 掲示 握る 握手 案 案内 案外 盆 知恵 答案 系統 統一 統計 維持 至る 至急 草履 記憶 高級").split()}
LINK, links, meta = (W10[key] for key in ("LINK", "links", "metadata"))


def reference_fields(path, source, current):
    """Missing source destinations and selected readings that lack available examples."""
    result = {"omittedOptionalLinks": W10["relative"](path, set(links(path, source)) - current.keys())}
    group = path.split("/")[0]
    target = meta(source)
    result["omittedQuizExclusions"] = [k for k in target.get("quiz_exclusions", [])
                                        if f"{group}/{k}.md" not in current]
    dropped = {}
    for key in ("quizOnyomi", "quizKunyomi"):
        for r in target.get(key, []):
            examples = W10["reading_links"](path, source, r)
            if examples and not any(p in current for p in examples):
                dropped.setdefault(key, []).append(r)
    result["omittedQuizReadings"] = dropped
    return result


def audit(base, source, current, cohort, whole, edits, records=None):
    errors, rows = [], {}
    def expect(condition, path, message):
        if not condition:
            errors.append(f"{path}: {message}")

    def inventory(path, decision):
        row = rows[path] = {"decision":decision, "sourceRaw":W10["digest"](source[path]),
                            "ruRaw":W10["digest"](current[path])}
        if path in base:
            row["baseRaw"] = W10["digest"](base[path])
        fields = reference_fields(path, source[path], current) if path.endswith(".md") else {}
        for key in ("omittedOptionalLinks","omittedQuizExclusions","omittedQuizReadings"):
            expected = fields.get(key, {} if key == "omittedQuizReadings" else [])
            if expected:
                row[key] = expected
            if records is not None:
                value = records.get(path, {}).get(key, type(expected)())
                expect(value == expected, path, f"{key} differs from expected {expected}")
        if records is not None:
            expect(path in records, path, "missing ledger record")
        return row

    for p in sorted(cohort):
        stroke = f"strokes/{Path(p).stem}.json"
        if stroke not in current or current[stroke] != source[stroke]:
            errors.append(f"{stroke}: missing or not raw-identical")
        else:
            inventory(stroke, "copy-strokes")
        if p not in current:
            errors.append(f"{p}: missing cohort lesson")
            continue
        row = inventory(p, "author")
        en, ru = meta(source[p]), meta(current[p])
        comparable = set(en) | set(ru)
        for key in comparable - {"title","quiz_exclusions","distractors","quizOnyomi","quizKunyomi"}:
            expect(en.get(key)==ru.get(key),p,f"metadata changed: {key}")
        for key in ("quizOnyomi","quizKunyomi"):
            dropped = row.get("omittedQuizReadings",{}).get(key, [])
            expected = [r for r in en[key] if r not in dropped] if key in en else None
            expect(ru.get(key)==expected,p,f"wrong {key}")
            for r in dropped:
                expect(any(line.startswith(f"| {r} |") for line in current[p].decode().splitlines()),
                       p,f"missing table row for {r}")
        exclusions = en.get("quiz_exclusions",[])
        kept = [k for k in exclusions if f"kanji/{k}.md" in current]
        actual = ru.get("quiz_exclusions",[])
        expect([k for k in actual if k in exclusions]==kept,p,"available source exclusion order")
        row["ruOnlyExclusions"] = [k for k in actual if k not in exclusions]
        foils = ru["distractors"]
        expect(len(foils)==len(en["distractors"]) and all(f"kanji/{k}.md" in current for k in foils)
               and all(k==new or f"kanji/{k}.md" not in current
                       for k,new in zip(en["distractors"],foils)),p,"source distractor positions")
        row["replacedDistractors"] = [[k,new] for k,new in zip(en["distractors"],foils) if k!=new]

    for p, original in base.items():
        if not p.endswith(".md") or p not in source:
            continue
        def counts(data):
            return Counter(t for t in links(p,data) if t in cohort)
        required = counts(source[p])
        restores = {}
        if p.startswith("kanji/"):
            before, target = meta(original),meta(source[p])
            exclusions = target.get("quiz_exclusions",[])
            old = before.get("quiz_exclusions",[])
            added = [k for k in exclusions if f"kanji/{k}.md" in cohort and k not in old]
            if added:
                restores["quiz_exclusions"] = [k for k in exclusions if k in old or k in added]+[
                    k for k in old if k not in exclusions]
            old_foils = before.get("distractors",[])
            if len(old_foils)==len(target.get("distractors",[])):
                new_foils = [n if f"kanji/{n}.md" in cohort else o
                             for o,n in zip(old_foils,target.get("distractors",[]))]
                if old_foils!=new_foils:
                    restores["distractors"] = new_foils
        if not required and not restores and p not in whole:
            continue
        if p not in current:
            errors.append(f"{p}: missing inbound/restoration card")
            continue
        row = inventory(p,"whole" if p in whole else "restore" if restores else "wrap")
        row["addedLinks"] = dict(required-counts(original))
        expect(counts(current[p])==required,p,"cohort destination counts differ")
        if p in whole:
            expect(meta(current[p]) == meta(original), p, "whole-word metadata differs from base")
            count,missing = W10["examples"](source[p],current[p])
            row["examplePairs"] = count
            expect(not missing,p,"source example/reading pairs missing")
            continue
        expected = original
        for edit in (e for e in edits if e["path"]==p):
            old,new = edit["before"].encode(),edit["after"].encode()
            expect(expected.count(old)==1,p,"status clause not unique in base")
            expected = expected.replace(old,new,1)
        for key,values in restores.items():
            expected = re.sub(rb"(?m)^"+key.encode()+rb": [^\r\n]+",
                              f"{key}: [{', '.join(values)}]".encode(),expected)
        if restores:
            row["restoredFields"] = restores
        def unwrap(m):
            return m[1] if W10["target"](p,m[2].decode()) in cohort else m[0]
        expect(LINK.sub(unwrap,current[p])==expected,p,"unlisted byte change after removing wrappers")

    for p in cohort | whole:
        if p in current:
            en_targets = set(links(p,source[p])) & current.keys()
            ru_targets = set(links(p,current[p]))
            expect(en_targets<=ru_targets,p,"missing available source destination")
            expect(ru_targets<=current.keys(),p,"broken outgoing link")
    for p in sorted(base.keys() | current.keys()):
        if p not in rows and current.get(p)!=base.get(p):
            errors.append(f"{p}: unexpected runtime change")
    return {"base":BASE,"source":SOURCE,"records":dict(sorted(rows.items())),"errors":errors}


def snapshot(revision, ledger):
    tree = W10["tree"]
    git = W10["git"]
    revision = git("rev-parse","--verify",revision+"^{commit}").decode().strip()
    register = git("show",f"{revision}:docs/translation-batches/w12-status-edits.json")
    if W10["digest"](register) != STATUS_EDITS_SHA256:
        return {"revision":revision, "base":BASE, "source":SOURCE, "records":{},
                "errors":["status edit register differs from the reviewed bytes"]}
    edits = json.loads(register)["edits"]
    records = None
    if ledger:
        records = {r["path"]:r for r in json.loads(git("show",f"{revision}:docs/translation-tracking.json"))["records"]}
    return {"revision":revision, **audit(tree(BASE),tree(SOURCE),tree(revision),COHORT,WHOLE,edits,records)}


def main(argv=None, loader=snapshot):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--revision", default="HEAD")
    p.add_argument("--ledger", action="store_true", help="also verify every touched record's omission fields")
    p.add_argument("--output",type=Path)
    args = p.parse_args(argv)
    report = loader(args.revision,args.ledger)
    report["verifiedLedger"] = args.ledger and not report["errors"]
    if args.output:
        args.output.write_text(json.dumps(report,ensure_ascii=False,indent=1)+"\n",encoding="utf8",newline="\n")
    print(json.dumps({"revision":report.get("revision",args.revision),"verifiedLedger":report["verifiedLedger"],
                      "decisions":Counter(r["decision"] for r in report["records"].values()),
                      "errors":report["errors"]},ensure_ascii=False))
    return int(bool(report["errors"]))


if __name__=="__main__":
    raise SystemExit(main())
