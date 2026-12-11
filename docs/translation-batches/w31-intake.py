"""Reproduce the W31 inventory and shared-context screen from two immutable Git trees."""

import argparse
from collections import Counter
from difflib import SequenceMatcher
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path, PurePosixPath
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from translation_progress import GitFiles, runtime

CHECK = runpy.run_path(str(HERE / "w31-closure-check.py"))
SOURCE, BASE, SETS, ARTICLE = (CHECK[k] for k in ("SOURCE", "BASE", "SETS", "ARTICLE"))
DEFERRED = "grammar/connected-text-grammar-intermediate.json"
LINK = re.compile(r"(?<!!)\[([^]\n]+)\]\(([^()\s]+)\)")


def shared(exercises):
    normalized = [re.sub(r"[^\u3041-\u3096\u30a1-\u30faー\u3400-\u9fff々0-9]", "", e["prompt"]) for e in exercises]
    pairs = []
    for a, b in combinations(range(len(exercises)), 2):
        x, y = normalized[a], normalized[b]
        match = SequenceMatcher(None, x, y, autojunk=False).find_longest_match()
        if match.size >= 16:
            pairs.append({"first": exercises[a]["id"], "second": exercises[b]["id"], "length": match.size,
                          "shared": x[match.a:match.a + match.size]})
    return sorted(pairs, key=lambda p: -p["length"])


def intake(en, ru):
    def raw(tree, path):
        return tree.read(path)[0]

    def data(tree, path):
        return json.loads(raw(tree, path))

    def family_count(paths, name):
        return sum(p.startswith(name + "/") for p in paths)

    sets = {p: data(en, p) for p in en.files if p.startswith("grammar/") and p.endswith(".json")}
    groups = {g["id"] for p in SETS for g in sets[p]["introductionGroups"]}
    new = [ARTICLE, *SETS]
    counts = {}
    source = {}
    glosses = set()
    distinct_prose = set()
    ru_manifest = data(ru, "manifest.json")
    runtime_paths = runtime(ru_manifest)
    for p in new:
        content, oid = en.read(p)
        source[p] = {"gitBlob": oid, "rawBytes": len(content), "lines": len(content.splitlines()),
                     "rawSha256": sha256(content).hexdigest(),
                     "lfSha256": sha256(content.replace(b"\r\n", b"\n")).hexdigest()}
    for path in SETS:
        s = sets[path]
        es, gs = s["exercises"], s["introductionGroups"]
        for e in es:
            distinct_prose.update([e["translation"], e["evidence"], e["explanation"], *(o["rationale"] for o in e["options"])])
            glosses.update((v["headword"], v["gloss"]) for v in e["vocabulary"]["spans"])
        counts[path] = {
            "title": s["title"], "exercises": len(es), "jlpt": Counter(e["jlpt"] for e in es),
            "constructions": len(s["constructions"]), "relationships": len(s["relationships"]),
            "groups": [{"id": g["id"], "members": [m["exerciseId"] for m in g["members"]],
                        "next": [n["groupId"] for n in g["next"]], "requires": g["requires"]} for g in gs],
            "reviewSlices": [[e["id"] for e in es if e["id"] in {m["exerciseId"] for m in g["members"]}] for g in gs],
            "choiceCounts": Counter(len(e["options"]) for e in es),
            "acceptedFormCounts": Counter(len(e["acceptedAnswers"]) for e in es),
            "spans": sum(len(e["vocabulary"]["spans"]) for e in es),
            "wordLinks": sum("word" in v for e in es for v in e["vocabulary"]["spans"]),
            "distinctEvidence": len({e["evidence"] for e in es}),
            "distinctHeadwordGlossPairs": len({(v["headword"], v["gloss"]) for e in es for v in e["vocabulary"]["spans"]}),
            "distinctCues": len({e["translation"] for e in es}), "sharedContextPairs": shared(es),
        }

    links = []
    article = raw(en, ARTICLE).decode()
    for n, line in enumerate(article.splitlines(), 1):
        for label, href in LINK.findall(line):
            decision = ("plain reference to Russian heading" if href.startswith("#")
                        else "keep external" if href.startswith("https://")
                        else "keep relative" if "articles/" + href in ru.files else "omit link, keep teaching and label")
            links.append({"line": n, "label": label, "href": href, "decision": decision})
    progress, ledger = data(ru, "docs/translation-progress.json"), data(ru, "docs/translation-tracking.json")
    terms = [PurePosixPath(p).stem for p in new]
    def matches(content):
        return [s for s in terms if s.encode() in content]
    mentions = {}
    for p in runtime_paths:
        if p.endswith((".md", ".json")):
            found = matches(raw(ru, p))
            if found:
                mentions[p] = found
    article_name = PurePosixPath(ARTICLE).name
    # One physical target link may name the destination on the same line as another.
    inbound = []
    for p in en.files:
        if p != ARTICLE and p.startswith("articles/") and p.endswith(".md"):
            for n, line in enumerate(raw(en, p).decode().splitlines(), 1):
                for label, href in LINK.findall(line):
                    if PurePosixPath(href.partition("#")[0]).name == article_name:
                        inbound.append({"path": p, "line": n, "label": label, "href": href, "presentInRu": p in ru.files})
    return {
        "state": "measured before independent review; source reading and mechanical evidence only",
        "russianBase": BASE, "sourceCommit": SOURCE, "source": source, "sets": counts,
        "sharedContextMethod": "All within-set pairs of whole Japanese prompts in array order. Keep kana, prolonged-vowel mark, kanji, 々 and digits; discard punctuation, whitespace, blank and Latin chunk labels. Longest contiguous common substring >=16. Runs can cross chunk boundaries and need not be a shared narrative.",
        "eligibleTextMetrics": {"distinctHeadwordGlossPairs": len(glosses),
                                "distinctExerciseProseChars": sum(map(len, distinct_prose)),
                                "proseFields": ["translation", "evidence", "explanation", "options[].rationale"]},
        "articleHeadings": [{"line": i, "text": l} for i, l in enumerate(article.splitlines(), 1) if l.startswith("#")],
        "links": links,
        "omittedOptionalLinks": sorted({r["href"] for r in links if r["decision"].startswith("omit")}),
        "inboundTargetArticles": inbound, "inboundRuManifestTextMentions": mentions,
        "readmeMentions": {"ru": matches(raw(ru, "README.md")), "en": matches(raw(en, "README.md"))},
        "omissionLedgerMentions": [r["path"] for r in ledger["records"] if any(t in str(r.get("omittedOptionalLinks", [])) for t in terms)],
        "inboundNextFromOtherTargetSets": [
            [path, g["id"], n["groupId"]] for path, s in sets.items() if path not in SETS
            for g in s.get("introductionGroups", []) for n in g.get("next", []) if n["groupId"] in groups],
        "baseline": {"articleCountsRuEn": [family_count(runtime_paths, "articles"), family_count(en.files, "articles")],
                     "setCountsRuEn": [family_count(runtime_paths, "grammar"), len(sets)],
                     "ruExercises": sum(len(data(ru, p)["exercises"]) for p in runtime_paths if p.startswith("grammar/")),
                     "curriculumGrammar": "curriculum/grammar.json" in ru.files,
                     "records": len(ledger["records"]), "statuses": progress["statuses"],
                     "pathStatuses": {e["path"]: e["status"] for e in progress["entries"] if e["path"] in [*new, DEFERRED]},
                     "contentVersion": ru_manifest["contentVersion"]},
        "laterUnit": {"path": DEFERRED, "exercises": len(sets[DEFERRED]["exercises"])},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    en, ru = GitFiles(ROOT, SOURCE), GitFiles(ROOT, BASE)
    try:
        result = intake(en, ru)
    finally:
        en.close()
        ru.close()
    args.output.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
