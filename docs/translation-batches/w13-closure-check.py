"""Mechanical W13 proof; immutable Git inputs, no semantic or release verdict."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
W10 = runpy.run_path(str(HERE / "w10-closure-check.py"))
BASE = "1ea9a086ddee149ac23b7a4b034e702bd39d637f"
SOURCE = W10["SOURCE"]
# Raw status register reviewed with this checker; the audited revision cannot extend its own exceptions.
STATUS_EDITS_SHA256 = "d985ca7e9fb4bd6f76510fd5a04324d5264dd13e8784d186d42dd543661e6d80"
FOLDERS = ("words", "kanji", "strokes", "articles", "reading", "grammar", "curriculum", "counters")
COHORT = {f"words/{w}.md" for w in """
司会 名字 上級 初級 学級 体系 体制 プログラム 下車 中指 出迎え 出迎える 割と 割合に 加速 加速度 努める 務める
売り上げ 売れ行き 外科 存じる 信ずる 存ずる 定員 あいかわらず あきれる いってまいります お出かけ かえって
かしこまりました かゆい かるた かわいがる こうして こちらこそ こんばんは ごくろうさま さきおととい さじ しあさって
しつこい しびれる しぼむ しみじみ しゃがむ しゃっくり しゃぶる じゃんけん ずらり そういえば そのころ そのため
それなのに ためらう ため息 たんす ちり紙
""".split()}
WHOLE = set()
# Russian-only quiz guards, appended after the source list; evidence is in w13-words-reconciliation.md
# and, for しつこい, w13-words-review-resolution-001.md.
RU_ONLY_EXCLUSIONS = {"words/存じる.md": ["存ずる"], "words/信ずる.md": ["信じる"], "words/出迎え.md": ["迎え"],
                      "words/さじ.md": ["スプーン"], "words/司会.md": ["アナウンサー"], "words/しつこい.md": ["強引", "うるさい"]}
JAPANESE = re.compile(r"[\u3005\u3040-\u30ff\u3400-\u9fff]+")
# A Japanese sentence, the exact separator (spaces, or one line break), and its parenthesized kana reading.
FRAGMENT = re.compile(r"([\u3005\u3040-\u30ff\u3400-\u9fff\uff01-\uff5e「」『』、。…〜ー・0-9A-Za-z]+?[。？！?!])"
                      r"([ \t]*(?:\n[ \t]*)?)([(（][^()（）\n]*[\u3040-\u30ff][^()（）\n]*[)）])")
LINK, links, meta, digest = (W10[key] for key in ("LINK", "links", "metadata", "digest"))


def tree(revision):
    entries = []
    for item in W10["git"]("ls-tree", "-r", "-z", revision, "--", *FOLDERS).split(b"\0"):
        if item:
            info, path = item.split(b"\t", 1)
            _mode, kind, oid = info.split()
            if kind == b"blob":
                entries.append((path.decode("utf-8"), oid))
    raw = subprocess.check_output(["git", "cat-file", "--batch"], cwd=W10["ROOT"],
                                  input=b"".join(oid + b"\n" for _, oid in entries))
    result, offset = {}, 0
    for path, oid in entries:
        end = raw.index(b"\n", offset)
        actual, kind, size = raw[offset:end].split()
        assert actual == oid and kind == b"blob", path
        size = int(size)
        result[path] = raw[end + 1:end + 1 + size]
        offset = end + 2 + size
    assert offset == len(raw)
    return result


def body(data):
    return data.decode("utf-8").split("---", 2)[2]


def fragments(data):
    return [m.groups() for m in FRAGMENT.finditer(body(data).replace("\r\n", "\n"))]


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
                expect(record.get("sourceRawSha256") == row["sourceRaw"], path, "ledger sourceRawSha256 differs")
                expect(record.get("sourceCommit") == SOURCE, path, "ledger sourceCommit differs")
                expect(record.get("reviewStatus") == "accepted" and record.get("coverage") == "complete",
                       path, "ledger record is not accepted and complete")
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
        if not p.endswith(".md") or p not in source or p in cohort:
            continue

        def counts(data):
            return Counter(t for t in links(p, data) if t in cohort)
        required = counts(source[p])
        group = p.split("/")[0]
        before, target = (meta(original) or {}, meta(source[p]) or {}) if group in ("words", "kanji") else ({}, {})
        for key in ("quiz_exclusions", "quiz_distractors", "distractors"):
            for k in target.get(key, []):
                if f"{group}/{k}.md" in cohort and k not in before.get(key, []):
                    errors.append(f"{p}: unhandled {key} restoration for {k}")
        restores = {}
        if p.startswith("kanji/"):
            for key in ("quizOnyomi", "quizKunyomi"):
                old = before.get(key, [])
                new = [r for r in target.get(key, []) if r in old or any(
                    x in cohort for x in W10["reading_links"](p, source[p], r))]
                if [r for r in new if r not in old]:
                    restores[key] = new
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
            expect(expected.count(old) == 1, p, "status clause not unique in base")
            expected = expected.replace(old, new, 1)
        for key, values in restores.items():
            expected = re.sub(rb"(?m)^" + key.encode() + rb": [^\r\n]+",
                              f"{key}: [{', '.join(values)}]".encode(), expected)
        if restores:
            row["restoredFields"] = restores

        def unwrap(m):
            return m[1] if W10["target"](p, m[2].decode()) in cohort else m[0]
        expect(LINK.sub(unwrap, current[p]) == expected, p, "unlisted byte change after removing wrappers")

    for e in edits:
        if e["path"] not in rows or rows[e["path"]]["decision"] == "author":
            errors.append(f"{e['path']}: status edit outside inbound/restoration cards")
    for p in sorted(base.keys() | current.keys()):
        if p not in rows and current.get(p) != base.get(p):
            errors.append(f"{p}: unexpected runtime change")
    if records is not None and base_records is not None:
        for p in sorted(base_records.keys() | records.keys()):
            if p not in rows and records.get(p) != base_records.get(p):
                errors.append(f"{p}: ledger record outside W13 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    git = W10["git"]
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    register = git("show", f"{revision}:docs/translation-batches/w13-status-edits.json")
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
