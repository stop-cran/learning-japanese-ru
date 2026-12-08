"""Mechanical W23 proof; immutable Git inputs, no semantic, review or release verdict."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = "ce67f536b1c516fc95dd5fa5425e95dd1d67abbe"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
EVIDENCE = "docs/translation-batches/w23-grammar-scope.json"
W21_EVIDENCE = "docs/translation-batches/w21-grammar-scope.json"
ARTICLE = "articles/about-targets-and-perspectives.md"
CR = "grammar/compound-relations.json"
N5 = "grammar/n5-foundation-particles.json"
SETS = {CR: 48, N5: 12}
NEW = {ARTICLE} | set(SETS)
PATHS = set(NEW)
# Target links of the new article whose destinations have no Russian article yet.
ARTICLE_OMITTED = ["basis-field-and-viewpoint.md", "comparison-and-role-relations.md", "japanese-conditionals.md",
                   "koto-wake-and-formal-nouns.md", "noni-and-concessive-contrasts.md",
                   "only-and-unexpected-inclusion.md", "wa-ga-mo-topic-and-inclusion.md"]
# Reviewed adaptations that drop a Japanese run of the target text: path -> field -> dropped runs.
JAPANESE_ADAPTATIONS = {CR: {
    # Feedback no longer names the noun-modifying form the next item asks for.
    "exercises/12/explanation": ["に関する"],
    "exercises/13/explanation": ["に関する"],
    # The benefit pair no longer prints the other item's beneficiary before its answer.
    "exercises/24/translation": ["家族"],
    "exercises/24/explanation": ["家族"],
    "exercises/25/translation": ["子供"],
    "exercises/25/explanation": ["子供"],
    # Feedback no longer prints the worked noun-modifier string of the paired item.
    "exercises/42/explanation": ["に対して", "の"],
    "exercises/44/explanation": ["に対して", "の"],
    # Review 001 F1: the cue no longer lists the accepted fills before the answer.
    "exercises/18/translation": ["について", "に関して", "のことを"],
    "exercises/19/translation": ["について", "に関して", "のことを"],
    # Review 001 F3: the cue no longer names the な-adjective or rules out the only foil (の).
    "exercises/32/translation": ["な"],
    "exercises/33/translation": ["な"],
    "exercises/34/translation": ["の"],
    "exercises/35/translation": ["の"],
    # Review 001 F7: the copula and nominalizer are named apart (である, こと).
    "exercises/38/evidence": ["であること"],
    "exercises/38/options/0/rationale": ["であること"],
    "exercises/40/evidence": ["であること"],
    "exercises/40/options/0/rationale": ["であること"],
}}
# Reviewed corrections of non-learner span values of the target: path -> exercise -> span -> field -> (target, RU).
SPAN_CORRECTIONS = {N5: {"n5-particles-study-window": {0: {"headword": ("勉強", "勉強する")}}}}
# Vocabulary `word` links omitted because the Russian card example reveals the answer or models the tested
# role, or, where the scope record marks the entry precaution only, as a conservative choice:
# path -> exercise -> span index -> word.
WORD_OMISSIONS = {CR: {
    "compound-question-response": {0: "質問", 1: "答える"},
    "compound-friend-treatment": {2: "話す"},
    "compound-personal-value": {2: "大切"},
    "compound-child-directed-form": {0: "親切", 1: "話す"},
    "compound-teacher-directed-form": {1: "話す"},
    "compound-sister-koto-object": {1: "話す"},
    "compound-plan-koto-object": {0: "計画", 1: "話す"},
    "compound-children-kindness": {1: "親切", 2: "話す"},
    "compound-teacher-politeness": {0: "先生", 2: "話す"},
    "compound-rain-noun-link": {0: "雨"},
    "compound-necessary-case": {0: "必要"},
    "compound-dangerous-case": {0: "危険"},
    "compound-read-books-nominalize": {0: "本"},
    "compound-student-being": {0: "学生"},
}}
# Exercises whose solved Russian sentence moved from the pre-answer translation into the explanation.
DISCLOSURE = {
    CR: {"compound-trip-topic", "compound-history-topic", "compound-question-response", "compound-friend-treatment",
         "compound-student-difficulty", "compound-personal-value", "compound-family-matter-topic",
         "compound-trip-matter-topic", "compound-family-benefit", "compound-children-benefit",
         "compound-children-kindness", "compound-teacher-politeness", "compound-student-being",
         "compound-student-matters", "compound-teacher-being", "compound-teacher-matters",
         "compound-workplaces-compare", "compound-workplaces-nominalizer", "compound-reading-choices-compare",
         "compound-reading-choices-nominalizer", "compound-work-japan-outer-relation",
         "compound-read-books-outer-relation"},
    N5: {"n5-particles-route-bridge", "n5-particles-route-park", "n5-particles-departure-house",
         "n5-particles-departure-bus"},
}
MOVED = "Перевод: «"
LIMIT = "W23 fixed-order limitation"
# Card lines a kept `word` link's answer fragment matches, each adjudicated as not revealing the answer:
# (exercise, span index, card line, fragment).
KEPT_SCAN_HITS = set()
SUPPORT = {"manifest.json", "docs/translation-tracking.json", "docs/translation-progress.json",
           "docs/grammar-vocabulary-review.json", "tools/test_w23_closure.py"}
SUPPORT_PREFIX = "docs/translation-batches/w23-"
LEARNER = frozenset({"title", "translation", "evidence", "explanation", "rationale", "label", "reason", "gloss"})
BLANK = "____"
LINK = re.compile(r"(?<!!)\[([^\[\]\r\n]+)\]\(([^()\r\n\s]+)\)")
JAPANESE = re.compile(r"[\u3040-\u30ff\u3400-\u9fff々〜～]+")
LATIN = re.compile(r"[A-Za-z]")
CYRILLIC = re.compile(r"[А-Яа-яЁё]")
GROUP_ID = re.compile(r'"groupId": "([^"]+)"')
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


def line_links(path, text):
    """links() per 1-based line as (line, label, resolved file, fragment)."""
    return [(n, *link) for n, line in enumerate(text.split("\n"), 1) for link in links(path, line)]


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


def learner_strings(value, key=None):
    """Every learner string of an exercise (translation, evidence, explanation, labels, rationales, glosses)."""
    if isinstance(value, dict):
        return [s for k, v in value.items() for s in learner_strings(v, k)]
    if isinstance(value, list):
        return [s for v in value for s in learner_strings(v, key)]
    return [value] if key in LEARNER and isinstance(value, str) else []


def cross_hits(data):
    """(earlier exercise, later exercise, fragment): an earlier item's learner text holds a later answer fragment."""
    items = data["exercises"]
    hits = set()
    for j, later in enumerate(items):
        pieces = fragments(later["prompt"], later["acceptedAnswers"])
        for earlier in items[:j]:
            text = "\n".join(learner_strings(earlier))
            hits |= {(earlier["id"], later["id"], f) for f in pieces if f in text}
    return hits


def limited(data, notes):
    """Exercise ids each W23 fixed-order limitation names, directly or as an `a .. b` range in set order."""
    ids = [e["id"] for e in data["exercises"]]
    out = []
    for note in notes:
        if not note.startswith(LIMIT):
            continue
        named = {i for i in ids if re.search(r"(?<![\w-])" + re.escape(i) + r"(?![\w-])", note)}
        for a, b in re.findall(r"([\w-]+) \.\. ([\w-]+)", note):
            if a in ids and b in ids:
                named |= set(ids[ids.index(a):ids.index(b) + 1])
        out.append(named)
    return out


def inbound_next(source, groups):
    """Target `next` entries of other sets into the given groups as (path, 1-based line, group)."""
    out = []
    for p in sorted(source):
        if not (p.startswith("grammar/") and p.endswith(".json")) or p in SETS:
            continue
        found = [(p, n, m[1]) for n, line in enumerate(source[p].decode("utf-8").split("\n"), 1)
                 for m in GROUP_ID.finditer(line) if m[1] in groups]
        parsed = [n["groupId"] for g in json.loads(source[p]).get("introductionGroups", [])
                  for n in g.get("next", []) if n["groupId"] in groups]
        out += found if len(found) == len(parsed) else [(p, 0, "unparsed")]
    return out


def audit(base, source, current, paths, changed, scope, records=None, base_records=None):
    """base/source/current: {path: bytes}; paths: every file in the current tree; changed: paths differing
    between BASE and the audited revision; scope: the W23 scope record; records: ledger by path, or None to
    skip it."""
    errors, rows = [], {}

    def expect(ok, path, message):
        if not ok:
            errors.append(f"{path}: {message}")
        return ok

    for p in sorted(changed):
        expect(p in PATHS or p in SUPPORT or p.startswith(SUPPORT_PREFIX), p, "change outside the W23 scope")
    for p in sorted(PATHS):
        if not expect(p in current, p, "missing W23 file") or not expect(p in source, p, "missing target file"):
            continue
        expect(b"\r" not in current[p], p, "Russian file is not LF-only")
        expect(p not in base, p, "new status differs from the W23 scope")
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
    expect({(CR, *d) for d in declared} == registered, EVIDENCE, "word omissions differ from the checker register")
    corrections = {(p, e, s, f, o, n) for p, ex in SPAN_CORRECTIONS.items() for e, spans in ex.items()
                   for s, fields in spans.items() for f, (o, n) in fields.items()}
    declared_corrections = {(c.get("path"), c.get("exercise"), c.get("span"), c.get("field"), c.get("target"),
                             c.get("russian")) for c in scope.get("spanCorrections", [])}
    expect(declared_corrections == corrections and len(scope.get("spanCorrections", [])) == len(corrections),
           EVIDENCE, "span corrections differ from the checker register")
    registered_drops = {p: sorted(fields) for p, fields in JAPANESE_ADAPTATIONS.items()}
    declared_drops = {p: sorted(scope.get("japaneseAdaptations", {}).get(p, {})) for p in sorted(PATHS)}
    expect(declared_drops == {p: registered_drops.get(p, []) for p in sorted(PATHS)}, EVIDENCE,
           "Japanese adaptations differ from the checker register")
    expect(sorted(scope.get("plannedAdaptations", {})) == sorted(PATHS) and all(
        a.startswith("W23") for v in scope.get("plannedAdaptations", {}).values() for a in v), EVIDENCE,
        "planned adaptations are not W23 entries for the three paths")

    w21 = json.loads(current.get(W21_EVIDENCE, b"{}"))
    expect([d.get("item") for d in w21.get("deferrals", [])[:1]] == [N5], W21_EVIDENCE,
           "W21 deferral of the N5 set not found")
    expect([d.get("item") for d in scope.get("closesDeferrals", [])] == [N5], EVIDENCE,
           "W23 does not record closing the W21 N5 deferral")

    new_groups = {g["id"] for p in SETS for g in json.loads(current[p])["introductionGroups"]}
    inbound = inbound_next(source, new_groups)
    declared_inbound = [(e.get("sourcePath"), e.get("sourceLine"), e.get("targetGroup"))
                        for e in scope.get("inboundNextDeferred", [])]
    expect(sorted(declared_inbound) == sorted(inbound), EVIDENCE,
           f"inbound next entries differ from the target: {sorted(inbound)}")
    for e in scope.get("inboundNextDeferred", []):
        expect(e.get("sourcePath") not in paths and e.get("inRussianTree") is False, EVIDENCE,
               f"inbound next from {e.get('sourcePath')} is not a deferral to an absent set")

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

        projected = json.loads(source[p])
        omissions = WORD_OMISSIONS.get(p, {})
        by_id = {e["id"]: e for e in projected["exercises"]}
        for exercise, spans in sorted(omissions.items()):
            for index, word in sorted(spans.items()):
                span = by_id.get(exercise, {}).get("vocabulary", {}).get("spans", [])[index:index + 1]
                if expect(span and span[0].get("word") == word, p,
                          f"{exercise}/{index}: target span is not a {word} word link"):
                    del span[0]["word"]
        for exercise, spans in sorted(SPAN_CORRECTIONS.get(p, {}).items()):
            for index, fields in sorted(spans.items()):
                span = by_id.get(exercise, {}).get("vocabulary", {}).get("spans", [])[index:index + 1]
                for field, (old, new) in sorted(fields.items()):
                    if expect(span and span[0].get(field) == old, p,
                              f"{exercise}/{index}: target {field} is not {old}"):
                        span[0][field] = new
        walk(projected, ru, ())
        for g in ru["introductionGroups"]:
            for n in g["next"]:
                expect(n["groupId"] in groups, p, f"{g['id']}: next {n['groupId']} is not available")
        expect(len(ru["exercises"]) == count, p, f"exercise count is not {count}")
        expect(seen == set(exceptions), p, "registered Japanese adaptation unused or changed")

        for exercise in ru["exercises"]:
            expect(exercise["prompt"].count(BLANK) == 1, p, f"{exercise['id']}: prompt has no single blank")
            vocabulary = exercise.get("vocabulary")
            if vocabulary:
                prompt = exercise["prompt"]
                expect(vocabulary.get("promptSha256") == digest(prompt.encode("utf-8")), p,
                       f"{exercise['id']}: vocabulary promptSha256 differs from the prompt")
                for i, s in enumerate(vocabulary.get("spans", [])):
                    expect(prompt[s["start"]:s["end"]] == s["text"], p,
                           f"{exercise['id']}/{i}: span offsets do not select {s['text']}")

        moved = {e["id"] for e in ru["exercises"] if "Перевод:" in e.get("explanation", "")}
        expect(moved == DISCLOSURE[p], p, f"moved translations differ from the register: {sorted(moved ^ DISCLOSURE[p])}")
        for e in ru["exercises"]:
            if e["id"] in moved:
                said = re.match(re.escape(MOVED) + r"([^»]+)»", e["explanation"])
                if expect(said, p, f"{e['id']}: explanation does not start with the moved translation"):
                    expect(said[1] not in e["translation"], p, f"{e['id']}: solved translation still precedes the answer")

        en_cross, ru_cross = cross_hits(en), cross_hits(ru)
        for hit in sorted(ru_cross - en_cross):
            errors.append(f"{p}: {hit[0]} feedback holds {hit[2]}, a fragment of the later {hit[1]}")
        notes = limited(ru, scope.get("plannedAdaptations", {}).get(p, []))
        for a, b in sorted({(h[0], h[1]) for h in ru_cross}):
            expect(any({a, b} <= n for n in notes), EVIDENCE, f"{p}: no fixed-order limitation names {a} before {b}")

        hits, kept = set(), word_links(ru)
        prompts = {e["id"]: (e["prompt"], e["acceptedAnswers"]) for e in ru["exercises"]}
        for exercise, index, word in kept:
            card = f"words/{word}.md"
            if not expect(card in current, p, f"{exercise}/{index}: word card {card} missing"):
                continue
            pieces = fragments(*prompts[exercise])
            for number, line in enumerate(current[card].decode("utf-8").split("\n"), 1):
                hits |= {(exercise, index, number, f) for f in pieces if f in line}
        registered_hits = {h for h in KEPT_SCAN_HITS if h[0] in prompts}
        for hit in sorted(hits - registered_hits):
            errors.append(f"{p}: {hit[0]}/{hit[1]}: kept word link card line {hit[2]} contains {hit[3]}")
        expect(not registered_hits - hits, p, "registered scan hit no longer occurs")

        spans = [s for e in ru["exercises"] for s in e.get("vocabulary", {}).get("spans", [])]
        actual = {"exercises": len(ru["exercises"]), "constructions": len(ru["constructions"]),
                  "relationships": len(ru["relationships"]),
                  "introductionGroups": [g["id"] for g in ru["introductionGroups"]],
                  "vocabularySpans": len(spans),
                  "exercisesWithVocabulary": sum(bool(e.get("vocabulary", {}).get("spans")) for e in ru["exercises"]),
                  "wordLinks": len(kept), "sourceWordLinks": len(word_links(en))}
        expect(scope.get("sets", {}).get(p) == actual, EVIDENCE, f"{p}: set counts differ: {actual}")
        next_edges = sorted((g["id"], n["groupId"]) for g in ru["introductionGroups"] for n in g["next"])
        declared_next = sorted((d.get("ownerGroup"), d.get("targetGroup")) for d in scope.get("nextDecisions", [])
                               if d.get("path") == p and d.get("decision") == "kept")
        expect(declared_next == next_edges, EVIDENCE, f"{p}: kept next decisions differ from the set")
        rows[p] = {"decision": "author", "sourceRaw": digest(source[p]), "ruRaw": digest(current[p]),
                   "exercises": len(ru["exercises"]), "translatedStrings": translated,
                   "sourceWordLinks": len(word_links(en)), "keptWordLinks": len(kept),
                   "omittedWordLinks": sum(map(len, omissions.values())),
                   "adjudicatedScanHits": len(hits & registered_hits),
                   "movedTranslations": len(moved), "crossItemHits": len(ru_cross),
                   "keptNext": [f"{a}->{b}" for a, b in next_edges]}
    expect(not any(word_links(json.loads(current[N5]))), N5, "N5 set gained a word link")
    expect(not {d.get("path") for d in scope.get("nextDecisions", [])} - set(SETS), EVIDENCE,
           "next decision outside the W23 sets")

    en, ru = lf(source[ARTICLE]).decode("utf-8"), current[ARTICLE].decode("utf-8")
    ru_links, en_links = line_links(ARTICLE, ru), line_links(ARTICLE, en)
    for _n, label, dest, fragment in ru_links:
        expect(dest in paths, ARTICLE, f"broken link {dest}")
        expect(not fragment, ARTICLE, f"anchor on link to {dest}")
        expect(CYRILLIC.search(label) or JAPANESE.fullmatch(label), ARTICLE, f"link label is not Russian: {label}")
    kept, wanted = {d for _n, _l, d, _f in ru_links}, {d for _n, _l, d, _f in en_links}
    expect(kept <= wanted, ARTICLE, f"links not in the target: {sorted(kept - wanted)}")
    omitted = sorted(posixpath.relpath(d, "articles") for d in wanted - kept)
    expect(omitted == ARTICLE_OMITTED, ARTICLE, f"omitted links differ from the register: {omitted}")
    expect(scope.get("omittedOptionalLinks", {}).get(ARTICLE) == ARTICLE_OMITTED, EVIDENCE,
           "omittedOptionalLinks differ from the register")
    for dest in wanted - kept:
        expect(dest not in paths, ARTICLE, f"available target link omitted: {dest}")
    deferred = sorted((n, posixpath.relpath(d, "articles")) for n, _l, d, _f in en_links if d not in kept)
    navigation = scope.get("optionalNavigation", [])
    expect(sorted((e.get("sourceLine"), e.get("destination")) for e in navigation) == deferred, EVIDENCE,
           f"optional navigation differs from the omitted target links: {deferred}")
    ru_lines = ru.split("\n")
    for e in navigation:
        first, _, last = str(e.get("russianLines", "0")).partition("-")
        lines = ru_lines[int(first) - 1:int(last or first)] if first.isdigit() and int(first) > 0 else []
        text = " ".join(" ".join(lines).split())
        expect(" ".join(str(e.get("russianText", "")).split()) in text and lines and not any(
            LINK.search(x) for x in lines if e.get("destination") in x), EVIDENCE,
            f"deferred link text not at Russian lines {e.get('russianLines')}")
    words = sorted((n, label, posixpath.relpath(d, "articles")) for n, label, d, _f in ru_links
                   if d.startswith("words/"))
    en_words = sorted((n, label, posixpath.relpath(d, "articles")) for n, label, d, _f in en_links
                      if d.startswith("words/"))
    declared_words = scope.get("wordLinks", [])
    expect(sorted((w.get("russianLine"), w.get("russianLabel"), w.get("destination")) for w in declared_words)
           == words, EVIDENCE, f"article word links differ from the record: {words}")
    expect(sorted((w.get("sourceLine"), w.get("sourceLabel"), w.get("destination")) for w in declared_words)
           == en_words, EVIDENCE, "article word links differ from the target")
    dropped = japanese(en) - japanese(ru)
    expect(not dropped, ARTICLE, f"Japanese dropped {sorted(dropped.elements())}")
    for mark in ("#", "|", ">"):
        counts = [sum(line.startswith(mark) for line in t.split("\n")) for t in (en, ru)]
        expect(counts[0] == counts[1], ARTICLE, f"line count starting with {mark!r} differs")
    rows[ARTICLE] = {"decision": "author", "sourceRaw": digest(source[ARTICLE]), "ruRaw": digest(current[ARTICLE]),
                     "links": sorted(posixpath.relpath(d, "articles") for d in kept),
                     "omittedOptionalLinks": omitted, "deferredLinkOccurrences": len(deferred)}

    if records is not None:
        base_records = base_records or {}
        for p in sorted(PATHS):
            r = records.get(p)
            if not expect(r is not None, p, "ledger record missing"):
                continue
            expect(p not in base_records, p, "base ledger already has the W23 path")
            ru = current[p]
            for key in RU_HASHES[:2]:
                expect(r.get(key) == digest(ru), p, f"ledger {key} differs")
            expect(r.get("ruSha256") == digest(lf(ru)), p, "ledger LF Russian hash differs")
            expect(r.get("reviewStatus") == "accepted" and r.get("coverage") == "complete", p,
                   "ledger record is not accepted and complete")
            expect(EVIDENCE in r.get("reviewEvidence", []), p, "W23 evidence missing")
            src = source[p]
            expect(r.get("sourceCommit") == SOURCE, p, "ledger source commit differs")
            expect(r.get("sourceRawSha256") == digest(src), p, "ledger raw source hash differs")
            expect(r.get("sourceSha256") == digest(lf(src)), p, "ledger LF source hash differs")
            expect(any(a.startswith("W23") for a in r.get("adaptations", [])), p, "W23 adaptation missing")
            expect(r.get("omittedOptionalLinks", []) == rows[p].get("omittedOptionalLinks", []), p,
                   "omittedOptionalLinks differ from the audited omissions")
        for p in sorted(base_records.keys() | records.keys()):
            if p not in PATHS and records.get(p) != base_records.get(p):
                errors.append(f"{p}: ledger record outside W23 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    wanted = sorted(PATHS) + ["grammar/", EVIDENCE, W21_EVIDENCE]
    base_oids, base = tree(BASE, wanted)
    _source_oids, source = tree(SOURCE, sorted(PATHS) + ["grammar/"])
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
    return {"revision": revision, **audit(base, source, current, set(oids), changed, scope, records, base_records)}


def main(argv=None, loader=snapshot):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--revision", default="HEAD")
    p.add_argument("--ledger", action="store_true",
                   help="also verify the three W23 ledger records and that no other record changed")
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
