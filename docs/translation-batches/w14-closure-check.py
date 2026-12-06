"""Mechanical W14 proof; immutable Git inputs, no semantic or release verdict."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy


HERE = Path(__file__).resolve().parent
W10 = runpy.run_path(str(HERE / "w10-closure-check.py"))
W13 = runpy.run_path(str(HERE / "w13-closure-check.py"))
BASE = "56c24c84b3c0563b7d5369d88f2f16d6123c8da2"
SOURCE = W10["SOURCE"]
# Raw status register reviewed with this checker; the audited revision cannot extend its own exceptions.
STATUS_EDITS_SHA256 = "9aa101e166b0ed7cc399715933506978caf7e7012e5949128b620abc64212cdc"
EVIDENCE = "docs/translation-batches/w14-kanji-reconciliation.md"
COHORT = {f"kanji/{k}.md" for k in "凝激的堪耐採張製筆且享凹封弧扱括挟氏畳皿祭管絡缶般詰谷賢階倣徳恩索極賞"}
WHOLE = {f"words/{w}.md" for w in """
主張 作製 倣う 刺激 引っ張る 急激 恩 拡張 極める 欲張り 比較的 消極的 激しい 激増 的確 目的 積極的 索引 緊張 製品
製造 道徳 鉛筆 鑑賞 随筆
""".split()}
# Russian-only direct guards appended after the available source exclusions; evidence in EVIDENCE
# (氏, 倣), in w14-kanji-review-resolution-001.md (筆, 祭, 弧, 扱, 挟), in
# w14-kanji-independent-recheck-002.md (筆→画, 祭→礼) and in w14-pr-self-review-resolution-001.md (凝).
RU_ONLY_EXCLUSIONS = {"kanji/氏.md": ["姓"], "kanji/倣.md": ["則"], "kanji/筆.md": ["房", "書", "文", "記", "画"],
                      "kanji/祭.md": ["拝", "礼"], "kanji/弧.md": ["線", "筋"], "kanji/扱.md": ["処"],
                      "kanji/挟.md": ["間", "持"], "kanji/凝.md": ["凍", "固"]}
# Curated distractors whose source kanji has no Russian lesson, replaced in the same position.
REPLACED_DISTRACTORS = {
    "kanji/凝.md": {"准": "次", "冗": "写"}, "kanji/激.md": {"撃": "敷", "滴": "漢", "漱": "洗"},
    "kanji/耐.md": {"寸": "付"}, "kanji/製.md": {"袋": "表"}, "kanji/凹.md": {"凸": "出"},
    "kanji/畳.md": {"曇": "量"}, "kanji/祭.md": {"禁": "察"}, "kanji/般.md": {"航": "設"},
    "kanji/詰.md": {"誌": "読"}, "kanji/階.md": {"陸": "陽", "隅": "院"}, "kanji/索.md": {"素": "系"},
    "kanji/極.md": {"橋": "横"}}
# Links added by the Russian distractor or exclusion explanations; every other link follows the source.
EXTRA_LINKS = {"kanji/倣.md": "則", "kanji/凝.md": "写欠次", "kanji/凹.md": "出", "kanji/極.md": "吸急横",
               "kanji/激.md": "敷洗漢", "kanji/索.md": "系", "kanji/耐.md": "付", "kanji/製.md": "表",
               "kanji/階.md": "限院陽"}
JAPANESE = W13["JAPANESE"]
LINK, links, meta, digest, tree, body = (W10["LINK"], W10["links"], W10["metadata"], W10["digest"],
                                         W13["tree"], W13["body"])
reference_fields = W13["reference_fields"]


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
        fields = reference_fields(path, source[path], current) if path.endswith(".md") else {}
        for key in ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings"):
            expected = fields.get(key, {} if key == "omittedQuizReadings" else [])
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
                expect(EVIDENCE in record.get("reviewEvidence", []), path, "ledger record lacks W14 evidence")
                expect(any(a.startswith("W14") for a in record.get("adaptations", [])), path,
                       "ledger record lacks a W14 adaptation note")
                old = (base_records or {}).get(path) or {}
                if decision in ("wrap", "restore") and base_records is not None:
                    expect(old.get("sourceSha256") == digest(lf(source[path])), path,
                           "base record missing or source changed; wrapper-only closure needs whole reconciliation")
        return row

    for p in sorted(cohort):
        stroke = f"strokes/{Path(p).stem}.json"
        if stroke not in current or current[stroke] != source.get(stroke):
            errors.append(f"{stroke}: missing or not raw-identical")
        else:
            inventory(stroke, "copy-strokes")
        if p not in current:
            errors.append(f"{p}: missing cohort lesson")
            continue
        row = inventory(p, "author")
        en, ru = meta(source[p]), meta(current[p])
        for key in (set(en) | set(ru)) - {"title", "quiz_exclusions", "distractors", "quizOnyomi", "quizKunyomi"}:
            expect(en.get(key) == ru.get(key), p, f"metadata changed: {key}")
        for key in ("quizOnyomi", "quizKunyomi"):
            dropped = row.get("omittedQuizReadings", {}).get(key, [])
            wanted = [r for r in en[key] if r not in dropped] if key in en else None
            expect(ru.get(key) == wanted, p, f"wrong {key}")
            for r in dropped:
                expect(any(line.startswith(f"| {r} |") for line in current[p].decode().splitlines()),
                       p, f"missing table row for {r}")
        extra = RU_ONLY_EXCLUSIONS.get(p, [])
        kept = [k for k in en.get("quiz_exclusions", []) if f"kanji/{k}.md" in current]
        expect(ru.get("quiz_exclusions", []) == kept + extra, p,
               "quiz_exclusions differ from available source list plus Russian-only guards")
        for k in extra:
            expect(f"kanji/{k}.md" in current, p, f"Russian-only exclusion target absent: {k}")
        if extra:
            row["ruOnlyExclusions"] = extra
        foils, wanted = ru.get("distractors", []), en.get("distractors", [])
        replaced = REPLACED_DISTRACTORS.get(p, {})
        expect(foils == [replaced.get(k, k) for k in wanted], p, "distractors differ from source plus declared replacements")
        for k in replaced:
            expect(f"kanji/{k}.md" not in current, p, f"replaced source distractor is available: {k}")
        for k in foils:
            expect(f"kanji/{k}.md" in current, p, f"distractor is not an available kanji: {k}")
            expect(k != Path(p).stem, p, "distractor names the lesson itself")
            expect(k not in ru.get("quiz_exclusions", []), p, f"distractor is also a quiz exclusion: {k}")
        expect(len(set(foils)) == len(foils), p, "distractors repeat a kanji")
        if replaced:
            row["replacedDistractors"] = [[k, v] for k, v in replaced.items()]
        extra_links = {f"kanji/{k}.md" for k in EXTRA_LINKS.get(p, "")}
        expect(set(links(p, current[p])) == set(links(p, source[p])) & current.keys() | extra_links, p,
               "outgoing link destinations differ from available source destinations plus declared additions")
        expect(extra_links <= current.keys(), p, "declared added link is broken")
        if extra_links:
            row["extraLinks"] = sorted(extra_links)
        text = body(current[p])
        absent = sorted({t for t in JAPANESE.findall(body(source[p])) if t not in text})
        expect(not absent, p, f"source Japanese text missing: {absent}")

    for p, original in base.items():
        if p in cohort:
            errors.append(f"{p}: cohort lesson already present at base")
            continue
        if not p.endswith(".md") or p not in source:
            continue

        def counts(data):
            return Counter(t for t in links(p, data) if t in cohort)
        required = counts(source[p])
        group = p.split("/")[0]
        before, target = (meta(original) or {}, meta(source[p]) or {}) if group in ("words", "kanji") else ({}, {})
        restores = {}
        if group == "kanji":
            exclusions, old = target.get("quiz_exclusions", []), before.get("quiz_exclusions", [])
            added = [k for k in exclusions if f"kanji/{k}.md" in cohort and k not in old]
            if added:
                # Base values and restored cohort kanji in target order, then Russian-only base guards in base order.
                restores["quiz_exclusions"] = [k for k in exclusions if k in old or k in added] + [
                    k for k in old if k not in exclusions]
            old_foils, new_foils = before.get("distractors", []), target.get("distractors", [])
            if len(old_foils) == len(new_foils):
                foils = [n if f"kanji/{n}.md" in cohort else o for o, n in zip(old_foils, new_foils)]
                if foils != old_foils:
                    restores["distractors"] = foils
        for key in ("quiz_exclusions", "quiz_distractors", "distractors"):
            for k in target.get(key, []):
                if (f"{group}/{k}.md" in cohort and k not in before.get(key, [])
                        and k not in restores.get(key, [])):
                    errors.append(f"{p}: unhandled {key} restoration for {k}")
        if not required and not restores and p not in whole:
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
        expect(LINK.sub(unwrap, current[p]) == expected, p, "unlisted byte change after removing wrappers")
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
        if rows.get(e["path"], {}).get("decision") != "whole":
            errors.append(f"{e['path']}: registered edit outside whole reconciliation cards")
    for p in sorted(base.keys() | current.keys()):
        if p not in rows and current.get(p) != base.get(p):
            errors.append(f"{p}: unexpected runtime change")
    if records is not None and base_records is not None:
        for p in sorted(base_records.keys() | records.keys()):
            if p not in rows and records.get(p) != base_records.get(p):
                errors.append(f"{p}: ledger record outside W14 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    git = W10["git"]
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    register = git("show", f"{revision}:docs/translation-batches/w14-status-edits.json")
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
