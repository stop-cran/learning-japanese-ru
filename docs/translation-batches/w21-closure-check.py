"""Mechanical W21 proof; immutable Git inputs, no semantic, review or release verdict."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = "5e043d0bb79ddc01fb85cff6660abe284e3167b2"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR_SOURCE = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
EVIDENCE = "docs/translation-batches/w21-grammar-scope.json"
ARTICLE = "articles/japanese-nouns-and-basic-particles.md"
SETS = {"grammar/basic-particles.json": 64}
NEW = {ARTICLE} | set(SETS)
# Existing articles whose flattened topic label becomes a link again: path -> (1-based line, source revision).
INBOUND = {
    "articles/japanese-adjective-foundations.md": (86, SOURCE),
    "articles/japanese-verb-foundations.md": (5, SOURCE),
    "articles/numbers-and-counters.md": (257, PRIOR_SOURCE),
}
LABEL = "Существительные и базовые частицы"
LINKED = f"[{LABEL}](japanese-nouns-and-basic-particles.md)"
# numbers-and-counters stays bound to its accepted source revision and takes the batch-168 wording.
BATCH_168 = ("Restored a relative navigation link at the corresponding EN-linked position; "
             "surrounding text is unchanged and the destination is verified.")
PATHS = NEW | set(INBOUND)
# Target links of the new article whose destinations have no Russian article yet.
ARTICLE_OMITTED = ["comparison-and-role-relations.md", "koto-wake-and-formal-nouns.md",
                   "passive-and-affected-participants.md", "wa-ga-mo-topic-and-inclusion.md"]
# Optional `next` edges whose destination set has no Russian translation yet: group -> dropped destination.
DROPPED_NEXT = {"grammar/basic-particles.json": {"basic-bridge": "topic-architecture"}}
# Reviewed adaptations that drop a Japanese run of the target text: path -> field -> dropped runs.
JAPANESE_ADAPTATIONS = {"grammar/basic-particles.json": {
    # Formation cues no longer print the answer family or its assembly recipe (review 001 F1).
    "exercises/0/translation": ["だ", "です"],
    "exercises/1/translation": ["だ", "です"],
    "exercises/2/translation": ["ありません", "ないです", "では", "では", "じゃ", "じゃ"],
    "exercises/3/translation": ["だ", "です"],
    "exercises/4/translation": ["だ", "です"],
    "exercises/5/translation": ["ない", "ない", "では", "では", "じゃ", "じゃ"],
    "exercises/44/translation": ["から", "まで"],
    "exercises/45/translation": ["から", "まで"],
    "exercises/56/translation": ["は", "も"],
    "exercises/57/translation": ["は", "も"],
    # The modifier tasks ask which expression specifies the head, not its position before の (F2).
    "exercises/42/translation": ["の"],
    "exercises/43/translation": ["の"],
    # Feedback no longer prints the following transport item's worked string (F3).
    "exercises/20/explanation": ["バスで"],
    "exercises/21/explanation": ["電車で"],
    "exercises/24/explanation": ["バスに乗りません", "バスで行きます"],
    "exercises/25/explanation": ["電車に乗ります", "電車で行きます"],
    # Time-type feedback names only the item's own expression and compares 五時/五時間, so it no longer
    # classifies the following prompt (recheck 002 F3).
    "exercises/50/evidence": ["九時"],
    "exercises/50/options/0/rationale": ["九時"],
    "exercises/50/explanation": ["三時", "三時間"],
    "exercises/51/evidence": ["三時"],
    "exercises/51/options/0/rationale": ["三時"],
    "exercises/51/explanation": ["三時", "三時間"],
    "exercises/52/evidence": ["二時間"],
    "exercises/52/options/0/rationale": ["二時間"],
    "exercises/53/evidence": ["三時間"],
    "exercises/53/options/0/rationale": ["三時間"],
}}
# Vocabulary `word` links omitted because the Russian card example reveals the answer, or, where the scope
# record marks the entry precaution only, as a conservative choice: path -> exercise -> span index -> word.
WORD_OMISSIONS = {"grammar/basic-particles.json": {
    "basic-self-student-nonpast": {0: "私", 1: "学生"},
    "basic-book-object": {1: "本", 2: "読む"},
    "basic-called-person-object": {2: "呼ぶ"},
    "basic-garden-cat-location": {0: "庭", 1: "猫", 2: "いる"},
    "basic-library-desk-location": {1: "机", 2: "ある"},
    "basic-park-play": {0: "公園", 1: "遊ぶ"},
    "basic-library-meeting": {0: "図書館", 1: "会議"},
    "basic-pen-letter": {0: "ペン"},
    "basic-scissors-paper": {0: "鋏"},
    "basic-train-library": {0: "電車"},
    "basic-bus-school": {0: "バス"},
    "basic-speak-japanese": {0: "日本語", 1: "話す"},
    "basic-write-english": {0: "英語"},
    "basic-train-ride": {0: "電車", 1: "乗る"},
    "basic-bus-ride": {0: "バス", 1: "乗る"},
    "basic-school-destination": {0: "学校", 1: "行く"},
    "basic-library-destination": {1: "来る"},
    "basic-three-class": {1: "授業", 2: "始まる"},
    "basic-sister-book-loan": {2: "貸す"},
    "basic-friend-pen-loan": {0: "友達", 2: "貸す"},
    "basic-friend-write": {0: "友達"},
    "basic-brother-go": {0: "兄"},
    "basic-siblings-come-list": {0: "兄"},
    "basic-siblings-group-case": {2: "来る"},
    "basic-books-group-case": {1: "ノート", 2: "買う"},
    "basic-my-book-scope": {0: "私"},
    "basic-school-teacher-scope": {0: "学校"},
    "basic-my-book-head": {0: "私"},
    "basic-school-teacher-head": {0: "学校"},
    "basic-school-teacher-modifier": {0: "学校", 1: "先生"},
    "basic-wood-desk-modifier": {0: "木"},
    "basic-wood-modifier-part": {0: "木"},
    "basic-walk-end": {2: "歩く"},
    "basic-two-hours": {0: "働く"},
    "basic-topic-book-object": {1: "本", 2: "読む"},
}}
# Card lines a kept `word` link's answer fragment matches, each adjudicated as not revealing the answer:
# (exercise, span index, card line, fragment).
KEPT_SCAN_HITS = {
    ("basic-school-class", 0, 34, "学校で"), ("basic-school-class", 0, 34, "校で"),  # 「どこの学校ですか」: copula です
    ("basic-wood-desk-modifier", 1, 20, "の机"), ("basic-wood-desk-modifier", 1, 20, "の机で"),  # この机で: demonstrative
}
SUPPORT = {"manifest.json", "docs/translation-tracking.json", "docs/translation-progress.json",
           "docs/grammar-vocabulary-review.json", "tools/test_w21_closure.py"}
SUPPORT_PREFIX = "docs/translation-batches/w21-"
LEARNER = frozenset({"title", "translation", "evidence", "explanation", "rationale", "label", "reason", "gloss"})
BLANK = "____"
LINK = re.compile(r"(?<!!)\[([^\[\]\r\n]+)\]\(([^()\r\n\s]+)\)")
JAPANESE = re.compile(r"[\u3040-\u30ff\u3400-\u9fff々〜～]+")
LATIN = re.compile(r"[A-Za-z]")
CYRILLIC = re.compile(r"[А-Яа-яЁё]")
RU_HASHES = ("ruRawSha256", "ruGitRawSha256", "ruSha256")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def digest(data):
    return sha256(data).hexdigest()


def lf(data):
    return data.replace(b"\r\n", b"\n")


def tree(revision, wanted=None):
    """Return ({path: oid} for the whole tree, {path: bytes} for wanted paths or prefixes)."""
    oids = {}
    for item in git("-c", "core.quotePath=false", "ls-tree", "-r", "-z", revision).split(b"\0"):
        if item:
            info, path = item.split(b"\t", 1)
            _mode, kind, oid = info.split()
            if kind == b"blob":
                oids[path.decode("utf-8")] = oid.decode()
    keep = [p for p in oids if wanted is None or any(p == w or p.startswith(w) for w in wanted)]
    blobs = {}
    if keep:
        raw = subprocess.check_output(["git", "cat-file", "--batch"], cwd=ROOT,
                                      input=b"".join(oids[p].encode() + b"\n" for p in keep))
        at = 0
        for p in keep:
            end = raw.index(b"\n", at)
            size = int(raw[at:end].split()[2])
            blobs[p] = raw[end + 1:end + 1 + size]
            at = end + 2 + size
    return oids, blobs


def links(path, text):
    """Relative Markdown links as (label, resolved file, fragment); external URLs are skipped."""
    out = []
    for m in LINK.finditer(text):
        if "://" in m[2] or m[2].startswith("mailto:"):
            continue
        file, _, fragment = m[2].partition("#")
        out.append((m[1], posixpath.normpath(posixpath.join(posixpath.dirname(path), file)), fragment))
    return out


def japanese(text):
    return Counter(JAPANESE.findall(LINK.sub(lambda m: m[1], text)))


def fragments(prompt, answers):
    """Each accepted answer joined to one or two Japanese characters on either side of the blank."""
    before, _, after = prompt.partition(BLANK)
    left = re.search(JAPANESE.pattern + "$", before)
    right = re.match(JAPANESE.pattern, after)
    out = set()
    for answer in answers:
        for k in (1, 2):
            if left and len(left[0]) >= k:
                out.add(left[0][-k:] + answer)
            if right and len(right[0]) >= k:
                out.add(answer + right[0][:k])
    return out


def word_links(data):
    """Every vocabulary `word` link as (exercise, span index, word)."""
    return [(e["id"], i, s["word"]) for e in data["exercises"]
            for i, s in enumerate(e.get("vocabulary", {}).get("spans", [])) if "word" in s]


def audit(base, source, prior, current, paths, changed, scope, records=None, base_records=None):
    """base/source/prior/current: {path: bytes}; paths: every file in the current tree; changed: paths
    differing between BASE and the audited revision; scope: the W21 scope record; records: ledger by
    path, or None to skip it."""
    errors, rows = [], {}

    def expect(ok, path, message):
        if not ok:
            errors.append(f"{path}: {message}")
        return ok

    for p in sorted(changed):
        expect(p in PATHS or p in SUPPORT or p.startswith(SUPPORT_PREFIX), p, "change outside the W21 scope")
    for p in sorted(PATHS):
        origin = prior if INBOUND.get(p, (0, SOURCE))[1] == PRIOR_SOURCE else source
        if not expect(p in current, p, "missing W21 file") or not expect(p in origin, p, "missing target file"):
            continue
        expect(b"\r" not in current[p], p, "Russian file is not LF-only")
        expect((p in NEW) == (p not in base), p, "new/existing status differs from the W21 scope")
    if errors:
        return {"base": BASE, "source": SOURCE, "records": rows, "errors": errors}

    groups = set()
    for p, data in current.items():
        if p.startswith("grammar/") and p.endswith(".json"):
            groups |= {g["id"] for g in json.loads(data).get("introductionGroups", [])}

    registered = {(p, e, s, w) for p, ex in WORD_OMISSIONS.items() for e, spans in ex.items()
                  for s, w in spans.items()}
    declared = [(e.get("exercise"), e.get("span"), e.get("word"))
                for e in scope.get("wordOmissions", {}).get("entries", [])]
    expect(len(declared) == len(set(declared)), EVIDENCE, "duplicate word omission")
    expect({("grammar/basic-particles.json", *d) for d in declared} == registered, EVIDENCE,
           "word omissions differ from the checker register")

    for p, count in sorted(SETS.items()):
        en, ru = json.loads(source[p]), json.loads(current[p])
        exceptions = JAPANESE_ADAPTATIONS.get(p, {})
        seen = set()
        translated = 0

        def walk(a, b, at):
            nonlocal translated
            where = "/".join(map(str, at))
            if isinstance(a, dict):
                if not expect(isinstance(b, dict) and list(b) == list(a), p, f"{where}: keys differ"):
                    return
                for k in a:
                    walk(a[k], b[k], at + (k,))
            elif isinstance(a, list):
                if expect(isinstance(b, list) and len(b) == len(a), p, f"{where}: list differs"):
                    for i, (x, y) in enumerate(zip(a, b)):
                        walk(x, y, at + (i,))
            elif isinstance(a, str) and at and at[-1] in LEARNER and LATIN.search(a):
                translated += 1
                if expect(isinstance(b, str) and CYRILLIC.search(b) and not LATIN.search(b), p,
                          f"{where}: learner text is not Russian"):
                    dropped = japanese(a) - japanese(b)
                    allowed = Counter(exceptions.get(where, ()))
                    if dropped and dropped == allowed:
                        seen.add(where)
                    missing = dropped - allowed
                    expect(not missing, p, f"{where}: Japanese dropped {sorted(missing.elements())}")
            else:
                expect(b == a and type(b) is type(a), p, f"{where}: non-learner value differs")

        drops = DROPPED_NEXT.get(p, {})
        projected = json.loads(source[p])
        for g in projected["introductionGroups"]:
            if g["id"] in drops:
                expect([n["groupId"] for n in g["next"]] == [drops[g["id"]]], p,
                       f"{g['id']}: target next differs from the registered drop")
                expect(drops[g["id"]] not in groups, p, f"{g['id']}: dropped next {drops[g['id']]} is available")
                g["next"] = []
        expect({g["id"] for g in projected["introductionGroups"]} >= drops.keys(), p, "registered group missing")
        omissions = WORD_OMISSIONS.get(p, {})
        by_id = {e["id"]: e for e in projected["exercises"]}
        for exercise, spans in sorted(omissions.items()):
            for index, word in sorted(spans.items()):
                span = by_id.get(exercise, {}).get("vocabulary", {}).get("spans", [])[index:index + 1]
                if expect(span and span[0].get("word") == word, p,
                          f"{exercise}/{index}: target span is not a {word} word link"):
                    del span[0]["word"]
        walk(projected, ru, ())
        for g in ru["introductionGroups"]:
            for n in g["next"]:
                expect(n["groupId"] in groups, p, f"{g['id']}: next {n['groupId']} is not available")
        expect(len(ru["exercises"]) == count, p, f"exercise count is not {count}")
        expect(seen == set(exceptions), p, "registered Japanese adaptation unused or changed")

        hits, kept = set(), word_links(ru)
        for exercise in ru["exercises"]:
            expect(exercise["prompt"].count(BLANK) == 1, p, f"{exercise['id']}: prompt has no single blank")
        prompts = {e["id"]: (e["prompt"], e["acceptedAnswers"]) for e in ru["exercises"]}
        for exercise, index, word in kept:
            card = f"words/{word}.md"
            if not expect(card in current, p, f"{exercise}/{index}: word card {card} missing"):
                continue
            pieces = fragments(*prompts[exercise])
            for number, line in enumerate(current[card].decode("utf-8").split("\n"), 1):
                hits |= {(exercise, index, number, f) for f in pieces if f in line}
        for hit in sorted(hits - KEPT_SCAN_HITS):
            errors.append(f"{p}: {hit[0]}/{hit[1]}: kept word link card line {hit[2]} contains {hit[3]}")
        expect(not KEPT_SCAN_HITS - hits, p, "registered scan hit no longer occurs")
        rows[p] = {"decision": "author", "sourceRaw": digest(source[p]), "ruRaw": digest(current[p]),
                   "exercises": len(ru["exercises"]), "translatedStrings": translated,
                   "sourceWordLinks": len(word_links(en)), "keptWordLinks": len(kept),
                   "omittedWordLinks": sum(map(len, omissions.values())),
                   "adjudicatedScanHits": len(hits & KEPT_SCAN_HITS),
                   "droppedNext": dict(sorted(drops.items())),
                   "keptNext": sorted(f"{g['id']}->{n['groupId']}" for g in ru["introductionGroups"]
                                      for n in g["next"])}

    en, ru = lf(source[ARTICLE]).decode("utf-8"), current[ARTICLE].decode("utf-8")
    ru_links, en_links = links(ARTICLE, ru), links(ARTICLE, en)
    for label, dest, fragment in ru_links:
        expect(dest in paths, ARTICLE, f"broken link {dest}")
        expect(not fragment, ARTICLE, f"anchor on link to {dest}")
        expect(CYRILLIC.search(label) or JAPANESE.fullmatch(label), ARTICLE, f"link label is not Russian: {label}")
    kept, wanted = {d for _l, d, _f in ru_links}, {d for _l, d, _f in en_links}
    expect(kept <= wanted, ARTICLE, f"links not in the target: {sorted(kept - wanted)}")
    omitted = sorted(posixpath.relpath(d, "articles") for d in wanted - kept)
    expect(omitted == ARTICLE_OMITTED, ARTICLE, f"omitted links differ from the register: {omitted}")
    for dest in wanted - kept:
        expect(dest not in paths, ARTICLE, f"available target link omitted: {dest}")
    dropped = japanese(en) - japanese(ru)
    expect(not dropped, ARTICLE, f"Japanese dropped {sorted(dropped.elements())}")
    for mark in ("#", "|", ">"):
        counts = [sum(line.startswith(mark) for line in t.split("\n")) for t in (en, ru)]
        expect(counts[0] == counts[1], ARTICLE, f"line count starting with {mark!r} differs")
    rows[ARTICLE] = {"decision": "author", "sourceRaw": digest(source[ARTICLE]), "ruRaw": digest(current[ARTICLE]),
                     "links": sorted(posixpath.relpath(d, "articles") for d in kept),
                     "omittedOptionalLinks": omitted}

    for p, (number, revision) in sorted(INBOUND.items()):
        origin = (prior if revision == PRIOR_SOURCE else source)[p].decode("utf-8")
        target = [d for _l, d, _f in links(p, origin) if d == ARTICLE]
        expect(len(target) == 1, p, f"source revision links the article {len(target)} times")
        old, new = base[p].decode("utf-8").split("\n"), current[p].decode("utf-8").split("\n")
        differ = [i + 1 for i, (a, b) in enumerate(zip(old, new)) if a != b]
        if expect(len(old) == len(new) and differ == [number], p, f"changed lines {differ}, expected [{number}]"):
            line = old[number - 1]
            expect(line.count(LABEL) == 1 and new[number - 1] == line.replace(LABEL, LINKED), p,
                   f"line {number} is not the registered link restoration")
        restored = [(f, d) for _l, d, f in links(p, current[p].decode("utf-8")) if d == ARTICLE]
        expect(restored == [("", ARTICLE)], p, f"restored links {restored}")
        rows[p] = {"decision": "inbound-link", "line": number, "sourceCommit": revision,
                   "ruRaw": digest(current[p])}

    if records is not None:
        base_records = base_records or {}
        name = posixpath.relpath(ARTICLE, "articles")
        for p in sorted(PATHS):
            r, old = records.get(p), base_records.get(p)
            if not expect(r is not None, p, "ledger record missing"):
                continue
            expect((old is None) == (p in NEW), p, "base ledger status differs from the W21 scope")
            ru = current[p]
            for key in RU_HASHES[:2]:
                expect(r.get(key) == digest(ru), p, f"ledger {key} differs")
            expect(r.get("ruSha256") == digest(lf(ru)), p, "ledger LF Russian hash differs")
            expect(r.get("reviewStatus") == "accepted" and r.get("coverage") == "complete", p,
                   "ledger record is not accepted and complete")
            expect(EVIDENCE in r.get("reviewEvidence", []), p, "W21 evidence missing")
            if p in NEW:
                src = source[p]
                expect(r.get("sourceCommit") == SOURCE, p, "ledger source commit differs")
                expect(r.get("sourceRawSha256") == digest(src), p, "ledger raw source hash differs")
                expect(r.get("sourceSha256") == digest(lf(src)), p, "ledger LF source hash differs")
                expect(any(a.startswith("W21") for a in r.get("adaptations", [])), p, "W21 adaptation missing")
                expect(r.get("omittedOptionalLinks", []) == rows[p].get("omittedOptionalLinks", []), p,
                       "omittedOptionalLinks differ from the audited omissions")
                continue
            if old is None:
                continue
            revision = INBOUND[p][1]
            src = (prior if revision == PRIOR_SOURCE else source)[p]
            expect(r.get("sourceCommit") == old.get("sourceCommit") == revision, p, "ledger source commit differs")
            expect(r.get("sourceRawSha256") == old.get("sourceRawSha256") == digest(src), p,
                   "ledger raw source hash differs")
            expect(r.get("sourceSha256") == old.get("sourceSha256") == digest(lf(src)), p,
                   "ledger LF source hash differs")
            for key in ("adaptations", "reviewEvidence"):
                expect(r.get(key, [])[:len(old.get(key, []))] == old.get(key, []), p,
                       f"base {key} not preserved as a prefix")
            added = r.get("adaptations", [])[len(old.get("adaptations", [])):]
            if revision == PRIOR_SOURCE:
                expect(added == [BATCH_168], p, "adaptation is not the batch-168 wording")
                expect(r.get("omittedOptionalLinks") == old.get("omittedOptionalLinks"), p,
                       "omittedOptionalLinks changed")
            else:
                expect(len(added) == 1 and added[0].startswith("W21"), p, "one W21 adaptation expected")
                was = old.get("omittedOptionalLinks", [])
                expect(name in was and r.get("omittedOptionalLinks") == [x for x in was if x != name], p,
                       "omittedOptionalLinks is not the base list without the restored article")
            free = {"adaptations", "reviewEvidence", "omittedOptionalLinks", "reviewStatus", "coverage",
                    "sourceCommit", "sourceRawSha256", "sourceSha256", *RU_HASHES}
            expect({k: v for k, v in r.items() if k not in free} == {k: v for k, v in old.items() if k not in free},
                   p, "other ledger fields changed")
        for p in sorted(base_records.keys() | records.keys()):
            if p not in PATHS and records.get(p) != base_records.get(p):
                errors.append(f"{p}: ledger record outside W21 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    wanted = sorted(PATHS) + ["grammar/", EVIDENCE]
    base_oids, base = tree(BASE, wanted)
    _source_oids, source = tree(SOURCE, sorted(PATHS))
    _prior_oids, prior = tree(PRIOR_SOURCE, sorted(p for p, (_n, r) in INBOUND.items() if r == PRIOR_SOURCE))
    oids, current = tree(revision, wanted)
    cards = sorted({f"words/{w}.md" for p in SETS if p in current for _e, _i, w in word_links(json.loads(current[p]))})
    if cards:
        current.update(tree(revision, cards)[1])
    changed = {p for p in base_oids.keys() | oids.keys() if base_oids.get(p) != oids.get(p)}
    scope = json.loads(current[EVIDENCE]) if EVIDENCE in current else {}
    records = base_records = None
    if ledger:
        def load(rev):
            data = json.loads(git("show", f"{rev}:docs/translation-tracking.json"))
            return {r["path"]: r for r in data["records"]}
        records, base_records = load(revision), load(BASE)
    return {"revision": revision, **audit(base, source, prior, current, set(oids), changed, scope,
                                          records, base_records)}


def main(argv=None, loader=snapshot):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--revision", default="HEAD")
    p.add_argument("--ledger", action="store_true",
                   help="also verify the five W21 ledger records and that no other record changed")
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
