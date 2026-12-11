"""Reproduce the W33 inventory, cue, navigation and shared-context screen from two immutable Git trees."""

import argparse
from collections import Counter, defaultdict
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

CHECK = runpy.run_path(str(HERE / "w33-closure-check.py"))
SOURCE, BASE, SET, ARTICLE = (CHECK[k] for k in ("SOURCE", "BASE", "SET", "ARTICLE"))
RESTORATIONS, candidates = CHECK["RESTORATIONS"], CHECK["candidates"]
REGISTER = "docs/translation-batches/w31-author-decisions.json"
THRESHOLD = 35


def shared(exercises, threshold=THRESHOLD):
    normalized = [re.sub(r"[^\u3041-\u3096\u30a1-\u30faー\u3400-\u9fff々0-9]", "", e["prompt"]) for e in exercises]
    pairs = []
    for a, b in combinations(range(len(exercises)), 2):
        x, y = normalized[a], normalized[b]
        match = SequenceMatcher(None, x, y, autojunk=False).find_longest_match()
        if match.size >= threshold:
            pairs.append({"first": exercises[a]["id"], "second": exercises[b]["id"], "length": match.size,
                          "shared": x[match.a:match.a + match.size]})
    return sorted(pairs, key=lambda p: -p["length"])


def intake(en, ru):
    def raw(tree, path):
        return tree.read(path)[0]

    def data(tree, path):
        return json.loads(raw(tree, path))

    sets = {p: data(en, p) for p in en.files if p.startswith("grammar/") and p.endswith(".json")}
    group_set = {g["id"]: p for p, s in sets.items() for g in s.get("introductionGroups", [])}
    s = sets[SET]
    es, gs = s["exercises"], s["introductionGroups"]
    own = {g["id"] for g in gs}
    source = {}
    for p in (SET, ARTICLE):
        content, oid = en.read(p)
        source[p] = {"gitBlob": oid, "rawBytes": len(content), "lines": len(content.splitlines()),
                     "rawSha256": sha256(content).hexdigest(),
                     "lfSha256": sha256(content.replace(b"\r\n", b"\n")).hexdigest()}
    cues = defaultdict(list)
    for e in es:
        cues[e["translation"]].append(e)
    cue_rows = []
    for cue, members in cues.items():
        listed = candidates(members[0], cue)
        cue_rows.append({"candidates": listed, "uses": len(members), "relationship": members[0]["relationship"],
                         "exercises": [{"id": e["id"], "answer": e["answer"], "jlpt": e["jlpt"],
                                        "keyLabel": next(o["label"] for o in e["options"] if o["id"] == e["answer"]),
                                        "additional": [o["label"] for o in e.get("additionalCorrectOptions", [])]}
                                       for e in members]})
    templates = {cue.replace(candidates(m[0], cue), "{candidates}") for cue, m in cues.items()}
    internal, external = [], []
    for g in gs:
        for n in g.get("next", []):
            row = {"owner": g["id"], "target": n["groupId"], "importance": n["importance"]}
            if n["groupId"] in own:
                internal.append(row)
            else:
                path = group_set.get(n["groupId"])
                external.append({**row, "targetSet": path, "presentInRu": path in ru.files})
    distinct_prose = {t for e in es for t in [e["translation"], e["evidence"], e["explanation"],
                                                 *(o["rationale"] for o in e["options"]),
                                                 *(o["rationale"] for o in e.get("additionalCorrectOptions", []))]}
    spans = [v for e in es for v in e["vocabulary"]["spans"]]
    lengths = [len(e["prompt"]) for e in es]

    ru_manifest = data(ru, "manifest.json")
    runtime_paths = runtime(ru_manifest)
    terms = [PurePosixPath(SET).stem, *sorted(own)]
    mentions = {p: [t for t in terms if t.encode() in raw(ru, p)] for p in runtime_paths if p.endswith((".md", ".json"))}
    tracking, progress = data(ru, "docs/translation-tracking.json"), data(ru, "docs/translation-progress.json")
    inventory = data(ru, "docs/grammar-vocabulary-review.json")
    article = raw(ru, ARTICLE)
    lines = article.decode().split("\n")
    register = data(ru, REGISTER)["fourthSetRestoration"]
    target_lines = raw(en, ARTICLE).decode().split("\n")

    def excerpt(text_lines, spec):
        first, last = (int(x) for x in (spec.split("-") * 2)[:2])
        return text_lines[first - 1:last]
    return {
        "state": "measured before authoring and independent review; source reading and mechanical evidence only",
        "russianBase": BASE, "sourceCommit": SOURCE, "source": source,
        "set": {
            "title": s["title"], "exercises": len(es), "jlpt": Counter(e["jlpt"] for e in es),
            "constructions": len(s["constructions"]), "relationships": len(s["relationships"]),
            "groups": [{"id": g["id"], "members": [m["exerciseId"] for m in g["members"]],
                        "next": [n["groupId"] for n in g["next"]], "requires": g["requires"]} for g in gs],
            "choiceCounts": Counter(len(e["options"]) for e in es),
            "acceptedFormCounts": Counter(len(e["acceptedAnswers"]) for e in es),
            "additionalCorrectOptions": {e["id"]: [[o["id"], o["label"]] for o in e["additionalCorrectOptions"]]
                                         for e in es if e.get("additionalCorrectOptions")},
            "spans": len(spans), "wordLinks": sum("word" in v for v in spans),
            "distinctHeadwordGlossPairs": len({(v["headword"], v["gloss"]) for v in spans}),
            "distinctEvidence": len({e["evidence"] for e in es}),
            "promptCharacters": [min(lengths), max(lengths)], "blankInEveryPrompt": all("____" in e["prompt"] for e in es),
            "distinctExerciseProseChars": sum(map(len, distinct_prose)),
        },
        "cues": {"distinct": len(cues), "singletonExercises": sorted(m[0]["id"] for m in cues.values() if len(m) == 1),
                 "sourceTemplates": sorted(templates), "rows": cue_rows,
                 "everyCueListsAllCandidates": all(candidates(e, e["translation"]) for e in es)},
        "next": {"internal": internal, "external": external,
                 "externalDistinctSets": sorted({r["targetSet"] for r in external}),
                 "inboundFromOtherTargetSets": [[p, g["id"], n["groupId"]] for p, t in sets.items() if p != SET
                                                for g in t.get("introductionGroups", []) for n in g.get("next", [])
                                                if n["groupId"] in own],
                 "requiresIntoSet": [[p, g["id"], r] for p, t in sets.items()
                                     for g in t.get("introductionGroups", []) for r in g.get("requires") or []
                                     if r in own]},
        "sharedContextMethod": (f"All within-set pairs of whole Japanese prompts in array order. Keep kana, prolonged-vowel "
                                f"mark, kanji, 々 and digits; discard punctuation, whitespace and the blank. Longest "
                                f"contiguous common substring >={THRESHOLD}. A shared run is a review candidate, not a leak."),
        "sharedContextPairs": shared(es),
        "article": {"ruRawSha256": sha256(article).hexdigest(), "ruLines": len(lines) - 1,
                    "restorations": [{"item": r["item"], "targetLines": r["targetLines"],
                                      "targetText": excerpt(target_lines, r["targetLines"]),
                                      "russianLines": r["russianLines"], "russianBase": excerpt(lines, r["russianLines"])}
                                     for r in register],
                    "checkerRanges": RESTORATIONS},
        "inbound": {"ruRuntimeMentions": {p: t for p, t in mentions.items() if t},
                    "ledgerOmissionMentions": [r["path"] for r in tracking["records"]
                                               if any(t in json.dumps(r.get("omittedOptionalLinks", [])) for t in terms)],
                    "readmeMentions": {"ru": [t for t in terms if t.encode() in raw(ru, "README.md")]}},
        "baseline": {"articleCountsRuEn": [sum(p.startswith("articles/") for p in runtime_paths),
                                           sum(p.startswith("articles/") for p in en.files)],
                     "setCountsRuEn": [sum(p.startswith("grammar/") for p in runtime_paths), len(sets)],
                     "ruExercises": sum(len(data(ru, p)["exercises"]) for p in runtime_paths if p.startswith("grammar/")),
                     "vocabularyRecords": Counter(r["status"] for r in inventory["records"]),
                     "vocabularyStage": inventory["stage"],
                     "curriculumGrammar": "curriculum/grammar.json" in ru.files,
                     "trackingRecords": len(tracking["records"]), "setInTracking": any(r["path"] == SET for r in tracking["records"]),
                     "statuses": progress["statuses"],
                     "pathStatuses": {e["path"]: e["status"] for e in progress["entries"] if e["path"] in (SET, ARTICLE)},
                     "contentVersion": ru_manifest["contentVersion"]},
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
