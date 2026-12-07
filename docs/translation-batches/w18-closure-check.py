"""Mechanical W18 proof; immutable Git inputs, no semantic or release verdict."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy


HERE = Path(__file__).resolve().parent
W10 = runpy.run_path(str(HERE / "w10-closure-check.py"))
W13 = runpy.run_path(str(HERE / "w13-closure-check.py"))
BASE = "964f534b7c58b40ba9887f8f2062d915f9234d55"
SOURCE = W10["SOURCE"]
# Raw status register reviewed with this checker; the audited revision cannot extend its own exceptions.
STATUS_EDITS_SHA256 = "8b561e7199720c5755c07d43bd91fdcce452f930965fae16041010379a4a8530"
EVIDENCE = "docs/translation-batches/w18-kanji-reconciliation.md"
COHORT = {f"kanji/{k}.md" for k in (
    "筒競編血裏輸逆針骨波衣銅袋泊委材林枚永灰炭照瓶略省硬符紅脂脳腰薄被複超輪辺郵鈍鉱零駐黄府橋泉濃練署臓菓著貝預層池額柱村森")}
WHOLE = set()
# Source-changed cards that link cohort kanji but wait for their own whole reconciliation; bytes and ledger
# records stay at base.
DEFERRED = {"words/こぼす.md"}
# Russian-only direct guards appended after the available source exclusions; evidence in EVIDENCE.
RU_ONLY_EXCLUSIONS = {f"kanji/{k}.md": list(v) for k, v in {
    "裏": "側", "衣": "服装", "委": "任", "永": "久長", "泊": "宿", "材": "木料", "林": "森", "略": "省減", "硬": "固",
    "符": "印札", "紅": "赤", "脂": "油", "薄": "細", "被": "受塗", "超": "越過勝凌", "辺": "周際岸", "署": "院庁局",
    "著": "書筆", "預": "蔵収保委任", "逆": "反", "府": "庁局署",
    "照": "光", "筒": "管", "輸": "運",
    "輪": "円丸", "鈍": "遅", "郵": "便", "脳": "頭", "層": "階", "練": "習", "柱": "支", "濃": "深", "腰": "背"}.items()}
# Curated distractors whose source kanji has no Russian lesson, replaced in the same position.
REPLACED_DISTRACTORS = {f"kanji/{k}.md": v for k, v in {
    "輸": {"軽": "転"}, "骨": {"胃": "育", "肩": "背"}, "委": {"季": "秋"}, "永": {"氷": "泳"}, "炭": {"岩": "灰"},
    "腰": {"肩": "服", "胸": "腹"}, "鈍": {"純": "鋭"}, "鉱": {"械": "鉄"}, "零": {"雲": "雪"}, "濃": {"浅": "混"},
    "練": {"純": "続"}, "池": {"沈": "油"}}.items()}
# Links added by the Russian distractor explanations; every other link follows the source.
EXTRA_LINKS = {f"kanji/{k}.md": v for k, v in {
    "輸": "転", "骨": "育背", "委": "秋", "永": "泳", "腰": "服腹", "鈍": "鋭", "鉱": "鉄", "零": "雪", "濃": "混",
    "練": "続", "池": "油"}.items()}
# Source tokens written in the Russian inline-reading notation instead of the source's glued kanji+kana form.
NOTATION = {
    "kanji/骨.md": {"骨こつ": "骨（こつ）", "骨ほね": "[骨](../words/骨.md)（ほね）", "骨折こっせつ": "骨折（こっせつ）",
                   "骨格こっかく": "骨格（こっかく）"},
    "kanji/黄.md": {"黄色きいろ": "黄色（きいろ）", "黄金こがね": "黄金（こがね）"}}
# Restored distractor lists follow the target list in target order, except these positions, whose target kanji
# still has no Russian lesson and whose base adaptation stays.
KEPT_ADAPTED = {"kanji/札.md": {1: "木"}, "kanji/統.md": {0: "流"}}
JAPANESE = W13["JAPANESE"]
LINK, links, meta, digest = (W10[k] for k in ("LINK", "links", "metadata", "digest"))
tree, body, reference_fields = (W13[k] for k in ("tree", "body", "reference_fields"))


def lf(data):
    return data.replace(b"\r\n", b"\n")


def audit(base, source, current, cohort, whole, edits, records=None, base_records=None, deferred=frozenset()):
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
                expect(EVIDENCE in record.get("reviewEvidence", []), path, "ledger record lacks W18 evidence")
                expect(any(a.startswith("W18") for a in record.get("adaptations", [])), path,
                       "ledger record lacks a W18 adaptation note")
                if decision in ("wrap", "restore"):
                    old = (base_records or {}).get(path) or {}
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
        notation = NOTATION.get(p, {})
        absent = sorted({t for t in JAPANESE.findall(body(source[p])) if notation.get(t, t) not in text})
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
            if any(f"kanji/{n}.md" in cohort and n not in old_foils for n in new_foils):
                # The whole target list returns in target order; W16's positional rule cannot express reorders.
                kept = KEPT_ADAPTED.get(p, {})
                restores["distractors"] = [kept.get(i, n) for i, n in enumerate(new_foils)]
                for i, k in kept.items():
                    expect(i < len(new_foils) and f"kanji/{new_foils[i]}.md" not in current, p,
                           f"kept adaptation at {i} replaces an available target kanji")
                    expect(k in old_foils and f"kanji/{k}.md" in current, p,
                           f"kept adaptation {k} is not an available base distractor")
                for k in restores["distractors"]:
                    expect(f"kanji/{k}.md" in current, p, f"restored distractor is not an available kanji: {k}")
        for key in ("quiz_exclusions", "quiz_distractors", "distractors"):
            for k in target.get(key, []):
                if (f"{group}/{k}.md" in cohort and k not in before.get(key, [])
                        and k not in restores.get(key, [])):
                    errors.append(f"{p}: unhandled {key} restoration for {k}")
        if p in deferred:
            rows[p] = {"decision": "defer", "sourceRaw": digest(source[p]), "baseRaw": digest(original),
                       "ruRaw": digest(current.get(p, b"")), "deferredLinks": dict(required)}
            expect(current.get(p) == original, p, "deferred card changed")
            expect(required or restores, p, "deferred card links no cohort lesson")
            if records is not None:
                old = (base_records or {}).get(p)
                expect(records.get(p) == old, p, "deferred ledger record changed")
                expect((old or {}).get("sourceSha256") not in (None, digest(lf(source[p]))), p,
                       "deferred card is not source-changed")
            continue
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
        # Registered replacements keep their cohort wrappers, so both sides are unwrapped; the counts above
        # prove every wrapper.
        expect(LINK.sub(unwrap, current[p]) == LINK.sub(unwrap, expected), p,
               "unlisted byte change after removing wrappers")
        # Unwrapping alone would accept a wrapper moved onto other text; each one must show its kanji.
        for m in LINK.finditer(current[p]):
            dest = W10["target"](p, m[2].decode())
            if dest in cohort:
                expect(m[1].decode() == Path(dest).stem, p,
                       f"wrapper label differs from destination glyph: {m[1].decode()}")
        expect(set(links(p, current[p])) <= current.keys(), p, "broken outgoing link")
        if p in whole:
            expect(set(links(p, source[p])) & current.keys() <= set(links(p, current[p])), p,
                   "missing available source destination")
            count, missing = W10["examples"](source[p], current[p])
            row["examplePairs"] = count
            expect(not missing, p, "source example/reading pairs missing")

    for p in sorted(whole - rows.keys()):
        errors.append(f"{p}: whole reconciliation card not audited")
    for p in sorted(deferred - rows.keys()):
        errors.append(f"{p}: deferred card not audited")
    for e in edits:
        if rows.get(e["path"], {}).get("decision") not in ("whole", "restore"):
            errors.append(f"{e['path']}: registered edit outside whole or restored cards")
    restored = {r for r, v in rows.items() if "distractors" in v.get("restoredFields", {})}
    for p in sorted(KEPT_ADAPTED.keys() - restored):
        errors.append(f"{p}: kept adaptation outside a distractor restoration")
    for p in sorted(base.keys() | current.keys()):
        if p not in rows and current.get(p) != base.get(p):
            errors.append(f"{p}: unexpected runtime change")
    if records is not None:
        base_records = base_records or {}
        for p in sorted(base_records.keys() | records.keys()):
            if p not in rows and records.get(p) != base_records.get(p):
                errors.append(f"{p}: ledger record outside W18 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    git = W10["git"]
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    register = git("show", f"{revision}:docs/translation-batches/w18-status-edits.json")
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
                                          records, base_records, DEFERRED)}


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
