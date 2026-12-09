"""Mechanical W26 proof; immutable Git inputs, no semantic or release verdict."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy


HERE = Path(__file__).resolve().parent
W10 = runpy.run_path(str(HERE / "w10-closure-check.py"))
W13 = runpy.run_path(str(HERE / "w13-closure-check.py"))
BASE = "fb4d57217edb1d4230da142f326e36dc75efa01f"
SOURCE = W10["SOURCE"]
# Raw status register reviewed with this checker; the audited revision cannot extend its own exceptions.
STATUS_EDITS_SHA256 = "f24d50b1cd7be2af6f79cfe18e534db13855a1b97a4f4ce2fc8512f35c5c8386"
EVIDENCE = "docs/translation-batches/w26-mixed-reconciliation.md"
KANJI = {f"kanji/{k}.md" for k in "版軽焼燃爆甘磨祈綿耕肌臣荒販貿跡踊郊録門革麦旧氷沈泥滴県禁緑胸誌陸雇岩曇肩雲巨枝"}
WORDS = {f"words/{w}.md" for w in """
下書き 中間 夕立 外部 夜行 大して 大学院 大工 大通り 夫妻 姪 孝行 定休日 実る 実感 実物 実習 客席 家主 容積
""".split()}
COHORT = KANJI | WORDS
# No source-changed card links a cohort lesson or needs a restoration at this base; the ledger check proves every
# wrapped or restored card's base record still matches the source.
DEFERRED = frozenset()
# Russian-only direct guards appended after the available source exclusions; evidence in EVIDENCE.
RU_ONLY_EXCLUSIONS = {f"kanji/{k}.md": list(v) for k, v in {
    "軽": "易楽", "焼": "燃揚", "磨": "研", "祈": "願", "肌": "皮", "販": "売", "貿": "商換", "踊": "舞",
    "録": "記誌籍", "革": "皮肌改", "旧": "古元", "氷": "凍", "県": "府", "緑": "青", "胸": "乳感情心", "誌": "記",
    "陸": "六", "巨": "大", "枝": "支"}.items()} | {"words/大して.md": ["なにも"]}
# Curated distractors whose source kanji has no Russian lesson, replaced in the same position.
REPLACED_DISTRACTORS = {f"kanji/{k}.md": v for k, v in {
    "軽": {"怪": "径"}, "燃": {"械": "灯"}, "爆": {"替": "暮"}, "磨": {"歴": "原", "庫": "座"}, "肌": {"机": "処"},
    "革": {"軍": "草"}, "沈": {"机": "決"}}.items()}
# Links added by the Russian explanations; every other link follows the available source destinations.
EXTRA_LINKS = {f"kanji/{k}.md": {f"kanji/{d}.md" for d in v} for k, v in {
    "軽": "径易楽", "焼": "燃揚", "燃": "灯", "爆": "暮", "磨": "原座研", "祈": "願", "肌": "処皮", "販": "売",
    "貿": "商換", "踊": "舞", "録": "記誌籍", "革": "草肌改", "旧": "古元", "氷": "凍", "沈": "決", "胸": "乳感情心",
    "誌": "記", "枝": "支"}.items()}
# Source tokens written in the Russian inline-reading notation instead of the source's glued kanji+kana form.
NOTATION = {"kanji/麦.md": {"麦むぎ": "麦（むぎ）", "小麦こむぎ": "小麦（こむぎ）", "大麦おおむぎ": "大麦（おおむぎ）",
                          "麦芽ばくが": "麦芽（ばくが）"}}
# Restored distractor lists follow the target list in target order, except these positions, whose target kanji
# still has no Russian lesson and whose base adaptation stays.
KEPT_ADAPTED = {"kanji/旬.md": {0: "準"}, "kanji/激.md": {0: "敷", 2: "洗"}, "kanji/階.md": {2: "院"}}
JAPANESE = W13["JAPANESE"]
LINK, links, meta, digest = (W10[k] for k in ("LINK", "links", "metadata", "digest"))
tree, body, reference_fields = (W13[k] for k in ("tree", "body", "reference_fields"))
# W13's fragment pattern, also accepting closing quotation marks after the terminator (W22).
FRAGMENT = re.compile(W13["FRAGMENT"].pattern.replace("[。？！?!])", "[。？！?!][」』]*)", 1))


def fragments(data):
    return [m.groups() for m in FRAGMENT.finditer(body(data).replace("\r\n", "\n"))]


def lf(data):
    return data.replace(b"\r\n", b"\n")


def labelled(path, data, cohort):
    """Wrapper labels with their cohort destinations, in text order."""
    return [(m[1].decode(), d) for m in LINK.finditer(data) if (d := W10["target"](path, m[2].decode())) in cohort]


def audit(base, source, current, cohort, edits, records=None, base_records=None, deferred=frozenset()):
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
                expect(EVIDENCE in record.get("reviewEvidence", []), path, "ledger record lacks W26 evidence")
                expect(any(a.startswith("W26") for a in record.get("adaptations", [])), path,
                       "ledger record lacks a W26 adaptation note")
                if decision in ("wrap", "restore"):
                    old = (base_records or {}).get(path) or {}
                    expect(old.get("sourceSha256") == digest(lf(source[path])), path,
                           "base record missing or source changed; wrapper-only closure needs whole reconciliation")
        return row

    for p in sorted(cohort):
        group = p.split("/")[0]
        if group == "kanji":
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
        free = {"title", "quiz_exclusions"} | ({"distractors", "quizOnyomi", "quizKunyomi"} if group == "kanji" else set())
        for key in (set(en) | set(ru)) - free:
            expect(en.get(key) == ru.get(key), p, f"metadata changed: {key}")
        for key in ("quizOnyomi", "quizKunyomi") if group == "kanji" else ():
            dropped = row.get("omittedQuizReadings", {}).get(key, [])
            wanted = [r for r in en[key] if r not in dropped] if key in en else None
            expect(ru.get(key) == wanted, p, f"wrong {key}")
            for r in dropped:
                expect(any(line.startswith(f"| {r} |") for line in current[p].decode().splitlines()),
                       p, f"missing table row for {r}")
        extra = RU_ONLY_EXCLUSIONS.get(p, [])
        kept = [k for k in en.get("quiz_exclusions", []) if f"{group}/{k}.md" in current]
        expect(ru.get("quiz_exclusions", []) == kept + extra, p,
               "quiz_exclusions differ from available source list plus Russian-only guards")
        for k in extra:
            expect(f"{group}/{k}.md" in current, p, f"Russian-only exclusion target absent: {k}")
            expect(k not in en.get("quiz_exclusions", []) and extra.count(k) == 1, p,
                   f"Russian-only exclusion repeats a listed value: {k}")
        if extra:
            row["ruOnlyExclusions"] = extra
        if group == "kanji":
            foils, wanted = ru.get("distractors", []), en.get("distractors", [])
            replaced = REPLACED_DISTRACTORS.get(p, {})
            expect(foils == [replaced.get(k, k) for k in wanted], p,
                   "distractors differ from source plus declared replacements")
            for k in replaced:
                expect(f"kanji/{k}.md" not in current, p, f"replaced source distractor is available: {k}")
            for k in foils:
                expect(f"kanji/{k}.md" in current, p, f"distractor is not an available kanji: {k}")
                expect(k != Path(p).stem, p, "distractor names the lesson itself")
                expect(k not in ru.get("quiz_exclusions", []), p, f"distractor is also a quiz exclusion: {k}")
            expect(len(set(foils)) == len(foils), p, "distractors repeat a kanji")
            if replaced:
                row["replacedDistractors"] = [[k, v] for k, v in replaced.items()]
        else:
            wanted = fragments(source[p])
            row["exampleFragments"] = len(wanted)
            expect(fragments(current[p]) == wanted, p,
                   "example/reading fragments differ from source (text, separator or order)")
        extra_links = EXTRA_LINKS.get(p, set())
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
            for key in ("quizOnyomi", "quizKunyomi"):
                for r in target.get(key, []):
                    if r not in before.get(key, []) and any(
                            x in cohort for x in W10["reading_links"](p, source[p], r)):
                        errors.append(f"{p}: unhandled {key} restoration for {r}")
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
        if not required and not restores:
            continue
        if p not in current:
            errors.append(f"{p}: missing inbound/restoration card")
            continue
        row = inventory(p, "restore" if restores else "wrap")
        row["addedLinks"] = dict(required)
        expect(counts(current[p]) == required, p, "cohort destination counts differ")
        expected = original
        for edit in (e for e in edits if e["path"] == p):
            # Both operations act on one whole line, which must be unique and sit at the line the register records.
            before, line = edit["before"].encode(), int(edit["line"])
            expect(line >= 1 and original.split(b"\n")[line - 1:line] == [before], p,
                   "registered edit not at its recorded line")
            if edit["operation"] == "delete-line":
                replacement = []
            else:
                expect(edit["operation"] == "replace-line", p, f"unknown edit operation {edit['operation']}")
                replacement = [edit["after"].encode()]
                expect(b"\n" not in replacement[0], p, "registered replacement spans lines")
            lines = expected.split(b"\n")
            expect(lines.count(before) == 1, p, "registered edit anchor not unique in base")
            if before in lines:
                i = lines.index(before)
                expected = b"\n".join(lines[:i] + replacement + lines[i + 1:])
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
        # Unwrapping alone would accept a wrapper moved onto other text; each one must carry the source's label.
        expect(Counter(labelled(p, current[p], cohort)) == Counter(labelled(p, source[p], cohort)), p,
               "wrapper labels differ from the source's labels for cohort destinations")
        expect(set(links(p, current[p])) <= current.keys(), p, "broken outgoing link")

    for p in sorted(deferred - rows.keys()):
        errors.append(f"{p}: deferred card not audited")
    for e in edits:
        if rows.get(e["path"], {}).get("decision") != "restore":
            errors.append(f"{e['path']}: registered edit outside restored cards")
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
                errors.append(f"{p}: ledger record outside W26 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    git = W10["git"]
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    register = git("show", f"{revision}:docs/translation-batches/w26-status-edits.json")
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
    return {"revision": revision, **audit(tree(BASE), tree(SOURCE), tree(revision), COHORT, edits,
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
