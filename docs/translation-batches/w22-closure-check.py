"""Mechanical W22 proof; immutable Git inputs, no semantic or release verdict."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy


HERE = Path(__file__).resolve().parent
W10 = runpy.run_path(str(HERE / "w10-closure-check.py"))
W13 = runpy.run_path(str(HERE / "w13-closure-check.py"))
BASE = "79aa4e57e4b8949d90ecd7089d60c59a847964b1"
SOURCE = W10["SOURCE"]
# Raw status register reviewed with this checker; the audited revision cannot extend its own exceptions.
STATUS_EDITS_SHA256 = "0e2bdf018783c14d0f709ce2f4431f3af52bc7b4bffd6b8e088238a875efdeeb"
EVIDENCE = "docs/translation-batches/w22-words-reconciliation.md"
COHORT = {f"words/{w}.md" for w in """
中途 乗車 亡くす 人差し指 人文科学 人通り 付近 伝記 何々 例える 例外 便所 便箋 俄 偶数 元々 先程 入社 全身 全集
公害 公正 公表 内科 写生 分かれる 分数 分解 分類 判事 判子 利害 剃る 助かる 匂う 南北 南米 原始 友好 受験 口実 可決 合理 同格
名物 吹雪 命ずる 和服 和英 咥える 商社 問い合わせ 回り道 国王 在学 地下水 地名 地質 増やす 夕日
""".split()}
WHOLE = set()
# Russian-only quiz guards appended after the source list; evidence in EVIDENCE.
RU_ONLY_EXCLUSIONS = {f"words/{k}.md": v for k, v in {
    "先程": ["このあいだ", "近頃", "ばかり"], "分解": ["検査"], "問い合わせ": ["請求"], "増やす": ["寄せる", "広める"], "命ずる": ["言い付ける"],
    "受験": ["参加"], "原始": ["開始"], "利害": ["興味", "関心"], "在学": ["教育"], "助かる": ["安心"]}.items()}
JAPANESE, tree, body, reference_fields = (W13[k] for k in ("JAPANESE", "tree", "body", "reference_fields"))
LINK, links, meta, digest = (W10[k] for k in ("LINK", "links", "metadata", "digest"))
# W13's fragment pattern, also accepting closing quotation marks after the terminator (何々: 「…。」 (「…。」)).
FRAGMENT = re.compile(W13["FRAGMENT"].pattern.replace("[。？！?!])", "[。？！?!][」』]*)", 1))


def fragments(data):
    return [m.groups() for m in FRAGMENT.finditer(body(data).replace("\r\n", "\n"))]


def lf(data):
    return data.replace(b"\r\n", b"\n")


def audit(base, source, current, cohort, whole, edits, records=None, base_records=None):
    errors, rows = [], {}

    def expect(condition, path, message):
        if not condition:
            errors.append(f"{path}: {message}")

    def inventory(path, decision):
        row = rows[path] = {"decision": decision, "sourceRaw": digest(source[path]),
                            "ruRaw": digest(current[path])}
        if path in base:
            row["baseRaw"] = digest(base[path])
        fields = reference_fields(path, source[path], current)
        for key in ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings"):
            expected = fields[key]
            if expected:
                row[key] = expected
            if records is not None:
                value = records.get(path, {}).get(key, type(expected)())
                expect(value == expected, path, f"{key} differs from expected {expected}")
        if records is not None:
            record = records.get(path)
            expect(record is not None, path, "missing ledger record")
            if record is not None:
                expect(record.get("ruRawSha256") == row["ruRaw"], path, "ledger ruRawSha256 differs")
                expect(record.get("ruSha256") == digest(lf(current[path])), path, "ledger ruSha256 differs")
                expect(record.get("sourceRawSha256") == row["sourceRaw"], path, "ledger sourceRawSha256 differs")
                expect(record.get("sourceSha256") == digest(lf(source[path])), path, "ledger sourceSha256 differs")
                expect(record.get("sourceCommit") == SOURCE, path, "ledger sourceCommit differs")
                expect(record.get("reviewStatus") == "accepted" and record.get("coverage") == "complete",
                       path, "ledger record is not accepted and complete")
                expect(EVIDENCE in record.get("reviewEvidence", []), path, "ledger record lacks W22 evidence")
                expect(any(a.startswith("W22") for a in record.get("adaptations", [])), path,
                       "ledger record lacks a W22 adaptation note")
                if decision in ("wrap", "restore"):
                    old = (base_records or {}).get(path) or {}
                    expect(old.get("sourceSha256") == digest(lf(source[path])), path,
                           "base record missing or source changed; wrapper-only closure needs whole reconciliation")
        return row

    for p in sorted(cohort):
        if p not in current:
            errors.append(f"{p}: missing cohort lesson")
            continue
        row = inventory(p, "author")
        en, ru = meta(source[p]), meta(current[p])
        for key in (set(en) | set(ru)) - {"title", "quiz_exclusions"}:
            expect(en.get(key) == ru.get(key), p, f"metadata changed: {key}")
        extra = RU_ONLY_EXCLUSIONS.get(p, [])
        expect(ru.get("quiz_exclusions", []) == en.get("quiz_exclusions", []) + extra, p,
               "quiz_exclusions differ from source list plus Russian-only guards")
        for k in extra:
            expect(f"words/{k}.md" in current, p, f"Russian-only exclusion target absent: {k}")
            expect(k not in en.get("quiz_exclusions", []) and extra.count(k) == 1, p,
                   f"Russian-only exclusion repeats a listed value: {k}")
        if extra:
            row["ruOnlyExclusions"] = extra
        for missing in sorted(set(links(p, source[p])) - current.keys()):
            errors.append(f"{p}: required source destination absent: {missing}")
        expect(set(links(p, source[p])) == set(links(p, current[p])), p,
               "outgoing link destinations differ from source")
        wanted = fragments(source[p])
        row["exampleFragments"] = len(wanted)
        expect(fragments(current[p]) == wanted, p,
               "example/reading fragments differ from source (text, separator or order)")
        text = body(current[p])
        absent = sorted({t for t in JAPANESE.findall(body(source[p])) if t not in text})
        expect(not absent, p, f"source Japanese text missing: {absent}")

    for p, original in base.items():
        if p in cohort:
            errors.append(f"{p}: cohort lesson already present at base")
            continue
        if p not in source:
            continue

        def counts(data):
            return Counter(t for t in links(p, data) if t in cohort)
        required = counts(source[p])
        group = p.split("/")[0]
        # Only lesson front matter is YAML; other files are scanned for links alone.
        before, target = (meta(original) or {}, meta(source[p]) or {}) if group in ("words", "kanji") else ({}, {})
        for key in ("quiz_exclusions", "quiz_distractors", "distractors"):
            for k in target.get(key, []):
                if f"{group}/{k}.md" in cohort and k not in before.get(key, []):
                    errors.append(f"{p}: unhandled {key} restoration for {k}")
        restores = {}
        for key in ("quizOnyomi", "quizKunyomi"):
            old = before.get(key, [])
            # Base values and readings whose source examples link a cohort word, in source order.
            new = [r for r in target.get(key, []) if r in old or any(
                x in cohort for x in W10["reading_links"](p, source[p], r))]
            if [r for r in new if r not in old]:
                restores[key] = new
        # A restored reading links a cohort word in the source, so `required` covers restorations.
        if not required and p not in whole:
            continue
        if p not in current:
            errors.append(f"{p}: missing inbound/restoration card")
            continue
        row = inventory(p, "whole" if p in whole else "restore" if restores else "wrap")
        row["addedLinks"] = dict(required - counts(original))
        expect(counts(current[p]) == required, p, "cohort destination counts differ")
        expected = original
        for edit in (e for e in edits if e["path"] == p):
            old, new = edit["before"].encode(), edit["after"].encode()
            expect(expected.count(old) == 1, p, "registered edit anchor not unique in base")
            expected = expected.replace(old, new, 1)
        for key, values in restores.items():
            line = rb"(?m)^" + key.encode() + rb": [^\r\n]+"
            expect(len(re.findall(line, expected)) == 1, p, f"restored {key} needs exactly one base line")
            expected = re.sub(line, f"{key}: [{', '.join(values)}]".encode(), expected)
        if restores:
            row["restoredFields"] = restores

        def unwrap(m):
            return m[1] if W10["target"](p, m[2].decode()) in cohort else m[0]
        # Registered replacements keep their cohort wrappers, so both sides are unwrapped; the counts above
        # prove every wrapper.
        expect(LINK.sub(unwrap, current[p]) == LINK.sub(unwrap, expected), p,
               "unlisted byte change after removing wrappers")
        expect(set(links(p, current[p])) <= current.keys(), p, "broken outgoing link")
        if p in whole:
            expect(set(links(p, source[p])) & current.keys() <= set(links(p, current[p])), p,
                   "missing available source destination")
            count, missing = W10["examples"](source[p], current[p])
            row["examplePairs"] = count
            expect(not missing, p, "source example/reading pairs missing")

    for p in sorted(whole - rows.keys()):
        errors.append(f"{p}: whole reconciliation card not audited")
    for e in edits:
        if rows.get(e["path"], {}).get("decision") not in ("whole", "restore"):
            errors.append(f"{e['path']}: registered edit outside whole or restored cards")
    for p in sorted(base.keys() | current.keys()):
        if p not in rows and current.get(p) != base.get(p):
            errors.append(f"{p}: unexpected runtime change")
    if records is not None:
        base_records = base_records or {}
        for p in sorted(base_records.keys() | records.keys()):
            if p not in rows and records.get(p) != base_records.get(p):
                errors.append(f"{p}: ledger record outside W22 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    git = W10["git"]
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    register = git("show", f"{revision}:docs/translation-batches/w22-status-edits.json")
    if digest(register) != STATUS_EDITS_SHA256:
        return {"revision": revision, "base": BASE, "source": SOURCE, "records": {},
                "errors": ["status edit register differs from the reviewed bytes"]}
    edits = json.loads(register)["edits"]
    records = base_records = None
    if ledger:
        def load(rev):
            data = json.loads(git("show", f"{rev}:docs/translation-tracking.json"))
            return {r["path"]: r for r in data["records"]}
        records, base_records = load(revision), load(BASE)
    return {"revision": revision, **audit(tree(BASE), tree(SOURCE), tree(revision), COHORT, WHOLE, edits,
                                          records, base_records)}


def main(argv=None, loader=snapshot):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--revision", default="HEAD")
    p.add_argument("--ledger", action="store_true",
                   help="also verify touched ledger records and that no other record changed")
    p.add_argument("--output", type=Path)
    args = p.parse_args(argv)
    report = loader(args.revision, args.ledger)
    report["verifiedLedger"] = args.ledger and not report["errors"]
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n",
                               encoding="utf8", newline="\n")
    print(json.dumps({"revision": report.get("revision", args.revision), "verifiedLedger": report["verifiedLedger"],
                      "decisions": Counter(r["decision"] for r in report["records"].values()),
                      "errors": report["errors"]}, ensure_ascii=False))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
