"""Mechanical W20 proof; immutable Git inputs, no semantic or release verdict."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy


HERE = Path(__file__).resolve().parent
W10 = runpy.run_path(str(HERE / "w10-closure-check.py"))
W13 = runpy.run_path(str(HERE / "w13-closure-check.py"))
BASE = "c1844a2abd06ccefca9653764c2e0986a51a87d6"
SOURCE = W10["SOURCE"]
# Raw status register reviewed with this checker; the audited revision cannot extend its own exceptions.
STATUS_EDITS_SHA256 = "e3cb56a8fade9d92e6953154651eea397d29d634c99e04f4981f93b844c0c285"
EVIDENCE = "docs/translation-batches/w20-words-reconciliation.md"
COHORT = {f"words/{w}.md" for w in """
反省 周辺 反映 ネックレス ハンドル バケツ バランス バンド パンツ ビタミン ビルディング ファスナー フライパン
フリー ブラウス ブローチ プラットホーム プリント ヘリコプター ベテラン ペンチ ボーナス ポスター マイナス
マスク マフラー マラソン マンション ミシン ミリ メニュー メーター モダン モデル モノレール モーター
ラッシュアワー ランチ ランニング リズム リボン レインコート レベル レンズ ロッカー ロビー ローマ字 ワンピース
一定 万歳 三日月 上り 下る 下水 下町 不運 両側 中世 中年 中性
""".split()}
WHOLE = set()
# Russian-only quiz guards appended after the source list; evidence in EVIDENCE.
RU_ONLY_EXCLUSIONS = {f"words/{k}.md": v for k, v in {
    "ボーナス": ["賞", "賞金"], "バランス": ["平均"], "パンツ": ["ジーンズ"], "フリー": ["ぶかぶか", "緩い", "ノー", "無し"],
    "マイナス": ["穴", "過失"], "モダン": ["洒落"], "レベル": ["ステージ", "地位"], "一定": ["明確", "永久"], "上り": ["起床", "方向"],
    "反映": ["影"], "周辺": ["回り"], "ベテラン": ["プロ"], "ペンチ": ["道具"], "マラソン": ["競争"], "中世": ["時代", "年代"],
    "モーター": ["装置", "機械"], "メーター": ["時計", "器具"], "中年": ["年齢", "年"], "バンド": ["団体", "集団", "組"]}.items()}
JAPANESE, fragments, tree, body, reference_fields = (W13[k] for k in (
    "JAPANESE", "fragments", "tree", "body", "reference_fields"))
LINK, links, meta, digest = (W10[k] for k in ("LINK", "links", "metadata", "digest"))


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
                expect(EVIDENCE in record.get("reviewEvidence", []), path, "ledger record lacks W20 evidence")
                expect(any(a.startswith("W20") for a in record.get("adaptations", [])), path,
                       "ledger record lacks a W20 adaptation note")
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
                errors.append(f"{p}: ledger record outside W20 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    git = W10["git"]
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    register = git("show", f"{revision}:docs/translation-batches/w20-status-edits.json")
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
