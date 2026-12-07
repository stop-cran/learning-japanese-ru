"""Mechanical W15 proof; immutable Git inputs, no semantic or release verdict."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy


HERE = Path(__file__).resolve().parent
W10 = runpy.run_path(str(HERE / "w10-closure-check.py"))
W13 = runpy.run_path(str(HERE / "w13-closure-check.py"))
BASE = "4f9ce57a1ce9c4a602dd734df7ce3a813afe78cb"
SOURCE = W10["SOURCE"]
# Raw status register reviewed with this checker; the audited revision cannot extend its own exceptions.
STATUS_EDITS_SHA256 = "245f97501fa532c4fa60cd1d2c201a3997797591c6c48673f7ba38a15f886ac6"
EVIDENCE = "docs/translation-batches/w15-words-reconciliation.md"
COHORT = {f"words/{w}.md" for w in """
激励 励む 励ます 凌ぐ 凌駕 勧告 凝固 凝る 凝らす 的 たえる こらえる 且つ 享受 凹む 全般 出張 北極 南極 取り入れる 取り出す 嗅ぐ 力強い
呼び掛ける 呼び出す 吊る 吊るす 儲かる 儲ける 塞がる 塞ぐ つまずく どうぞよろしく どっと どなる のこぎり はしご はじめまして ばつ ばね
ひとまず ひとりでに ふざける ぶらさげる ほどく ぼろ まあまあ まごまご またぐ まぶしい まぶた まもなく まれ むく めっきり
""".split()}
WHOLE = {"kanji/受.md", "kanji/告.md", "kanji/固.md", "words/学問.md", "words/慰める.md"}
# Russian-only quiz guards appended after the source list. Evidence: EVIDENCE for the first five;
# w15-words-review-resolution-001.md for the rest (review findings F1-F4 and the author's parallel-guard scan),
# and w15-words-review-resolution-002.md for the nine pairs the coordinator ruled after recheck 002.
RU_ONLY_EXCLUSIONS = {"words/享受.md": ["利用"], "words/はじめまして.md": ["どうぞよろしく"],
                      "words/ひとりでに.md": ["自分", "身", "思わず"], "words/まあまあ.md": ["一応"],
                      "words/まれ.md": ["ぱらぱら"], "words/まもなく.md": ["もう", "今", "近く", "まさに", "今にも"],
                      "words/ばね.md": ["刺激", "力"], "words/ぶらさげる.md": ["運ぶ"], "words/凹む.md": ["塞ぐ"],
                      "words/ひとまず.md": ["かぎり", "まだ"], "words/取り入れる.md": ["拾う", "寄せる"],
                      "words/凝固.md": ["縮小"], "words/全般.md": ["大体", "皆", "およそ"],
                      "words/ばつ.md": ["チェック", "印", "記号", "符号"], "words/はしご.md": ["訪問"],
                      "words/どっと.md": ["ふと", "ひょいと", "ばったり"],
                      "words/儲ける.md": ["もらう", "受け取る", "受ける", "いただく"]}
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
                expect(EVIDENCE in record.get("reviewEvidence", []), path, "ledger record lacks W15 evidence")
                expect(any(a.startswith("W15") for a in record.get("adaptations", [])), path,
                       "ledger record lacks a W15 adaptation note")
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
        # Registered insertions keep their cohort wrappers, so both sides are unwrapped; the counts above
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
                errors.append(f"{p}: ledger record outside W15 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    git = W10["git"]
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    register = git("show", f"{revision}:docs/translation-batches/w15-status-edits.json")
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
