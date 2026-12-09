"""Mechanical W25 proof; immutable Git inputs, no semantic, review or release verdict."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = "d7fd49e2ea52c40aa5226d7ad041789a4ef10450"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
# Pilot B's English source of the accepted N5 connections set.
PRIOR_SOURCE = "5f460b85b391404e7da01be0a0cded78243b7538"
EVIDENCE = "docs/translation-batches/w25-grammar-scope.json"
PILOT_B_SOURCES = "docs/pilot-b-sources.json"
ARTICLE = "articles/japanese-listing-and-examples.md"
LISTING = "grammar/listing-and-examples.json"
N5C = "grammar/n5-foundation-connections.json"
SETS = {LISTING: 36}
NEW = {LISTING}
PATHS = {LISTING, N5C}
# The one inbound `next` entry Pilot B omitted and W25 restores; the only change to the accepted N5C bytes.
RESTORED = {"owner": "n5-foundation-connections-linking", "groupId": "listing-tari", "importance": 1,
            "sourceLine": 314, "reason": "Перейдите от обычного соединения к характерным примерам действий."}
RESTORED_AT = 312
RESTORED_LINES = 7
PILOT_B_OMISSION = "introductionGroups[0].next[0]: advisory listing-tari, not prerequisite"
CLOSES = "grammar/n5-foundation-connections.json introductionGroups[0].next[0] → listing-tari"
# Target links of the accepted article whose destinations have no Russian article yet (W19).
ARTICLE_OMITTED = ["degree-excess-and-addition.md", "focus-limits-and-intervals.md", "japanese-conditionals.md",
                   "koto-wake-and-formal-nouns.md", "noni-and-concessive-contrasts.md",
                   "quantity-ranges-and-frequency.md"]
# Reviewed adaptations that drop a Japanese run of the target text: path -> field -> dropped runs.
JAPANESE_ADAPTATIONS = {LISTING: {
    # The し cue no longer prints the accepted fills.
    "exercises/12/translation": ["し", "だし"],
    "exercises/13/translation": ["し", "だし"],
    "exercises/14/translation": ["し", "だし"],
    # The て/で cue no longer names both foils.
    "exercises/15/translation": ["し", "たり"],
    "exercises/16/translation": ["し", "たり"],
    "exercises/17/translation": ["し", "たり"],
    # The inclusion cues no longer print the answer.
    "exercises/24/translation": ["も", "も"],
    "exercises/24/options/1/rationale": ["も"],
    "exercises/25/translation": ["も"],
}}
SCOPE_NOTE = "note"
# Reviewed corrections of non-learner span values of the target: path -> exercise -> span -> field -> (target, RU).
SPAN_CORRECTIONS = {}
# Vocabulary `word` links omitted because the Russian card example reveals the answer or models the tested
# connection or reading: path -> exercise -> span index -> word.
WORD_OMISSIONS = {}
# Exercises whose solved Russian sentence moved from the pre-answer translation into the explanation.
DISCLOSURE = {LISTING: {
    "listing-meaning-single-photo", "listing-meaning-single-book", "listing-meaning-cooking-variation",
    "listing-meaning-train-variation", "listing-meaning-piano-denial", "listing-meaning-work-manga-denial",
    "listing-meaning-tastes-added", "listing-meaning-open-places", "listing-meaning-rain-reason",
    "listing-meaning-hunger-reason", "listing-meaning-sleep-contrast", "listing-meaning-heater-contrast"}}
MOVED = "Перевод: «"
LIMIT = "W25 fixed-order limitation"
# Card lines a kept `word` link's answer fragment matches, each adjudicated as not revealing the answer:
# (exercise, span index, card line, fragment). words/静か.md shows the polite 静かです, not the て/で connection.
KEPT_SCAN_HITS = {("listing-te-quiet-bright", 2, n, f) for n in (19, 22, 50) for f in ("かで", "静かで")}
SUPPORT = {"manifest.json", "docs/translation-tracking.json", "docs/translation-progress.json",
           "docs/grammar-vocabulary-review.json", "tools/test_w25_closure.py"}
SUPPORT_PREFIX = "docs/translation-batches/w25-"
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
    """Exercise ids each W25 fixed-order limitation names, directly or as an `a .. b` range in set order."""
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


def set_counts(ru, en):
    spans = [s for e in ru["exercises"] for s in e.get("vocabulary", {}).get("spans", [])]
    return {"exercises": len(ru["exercises"]), "constructions": len(ru["constructions"]),
            "relationships": len(ru["relationships"]),
            "introductionGroups": [g["id"] for g in ru["introductionGroups"]],
            "vocabularySpans": len(spans),
            "exercisesWithVocabulary": sum(bool(e.get("vocabulary", {}).get("spans")) for e in ru["exercises"]),
            "wordLinks": len(word_links(ru)), "sourceWordLinks": len(word_links(en))}


def audit(base, source, prior, current, paths, changed, scope, records=None, base_records=None):
    """base/source/prior/current: {path: bytes} at BASE, SOURCE, PRIOR_SOURCE and the audited revision; paths:
    every file in the current tree; changed: paths differing between BASE and the audited revision; scope: the
    W25 scope record; records: ledger by path, or None to skip it."""
    errors, rows = [], {}

    def expect(ok, path, message):
        if not ok:
            errors.append(f"{path}: {message}")
        return ok

    for p in sorted(changed):
        expect(p in PATHS or p in SUPPORT or p.startswith(SUPPORT_PREFIX), p, "change outside the W25 scope")
    for p in sorted(PATHS):
        if not expect(p in current, p, "missing W25 file") or not expect(p in source, p, "missing target file"):
            continue
        expect(b"\r" not in current[p], p, "Russian file is not LF-only")
        expect((p not in base) == (p in NEW), p, "new status differs from the W25 scope")
    for p in (ARTICLE, PILOT_B_SOURCES):
        expect(p in base and p in current, p, "missing accepted file")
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
    expect({(LISTING, *d) for d in declared} == registered, EVIDENCE,
           "word omissions differ from the checker register")
    corrections = {(p, e, s, f, o, n) for p, ex in SPAN_CORRECTIONS.items() for e, spans in ex.items()
                   for s, fields in spans.items() for f, (o, n) in fields.items()}
    declared_corrections = {(c.get("path"), c.get("exercise"), c.get("span"), c.get("field"), c.get("target"),
                             c.get("russian")) for c in scope.get("spanCorrections", [])}
    expect(declared_corrections == corrections and len(scope.get("spanCorrections", [])) == len(corrections),
           EVIDENCE, "span corrections differ from the checker register")
    registered_drops = {p: sorted(fields) for p, fields in JAPANESE_ADAPTATIONS.items()}
    declared_drops = {p: sorted(k for k in scope.get("japaneseAdaptations", {}).get(p, {}) if k != SCOPE_NOTE)
                      for p in sorted(PATHS)}
    expect(declared_drops == {p: registered_drops.get(p, []) for p in sorted(PATHS)}, EVIDENCE,
           "Japanese adaptations differ from the checker register")
    expect(sorted(scope.get("plannedAdaptations", {})) == sorted(PATHS) and all(
        a.startswith("W25") for v in scope.get("plannedAdaptations", {}).values() for a in v), EVIDENCE,
        "planned adaptations are not W25 entries for the two paths")

    pilot_b = json.loads(current[PILOT_B_SOURCES]).get("intentionalOmissions", {})
    expect(PILOT_B_OMISSION in pilot_b.get(N5C, []), PILOT_B_SOURCES, "Pilot B omission of the next entry not found")
    expect([d.get("item") for d in scope.get("closesDeferrals", [])] == [CLOSES], EVIDENCE,
           "W25 does not record closing the Pilot B next omission")

    new_groups = {g["id"] for p in SETS for g in json.loads(current[p])["introductionGroups"]}
    inbound = inbound_next(source, new_groups)
    restored = [i for i in inbound if i[0] == N5C]
    deferred = [i for i in inbound if i[0] != N5C]
    declared_inbound = [(e.get("sourcePath"), e.get("sourceLine"), e.get("targetGroup"))
                        for e in scope.get("inboundNextDeferred", [])]
    expect(sorted(declared_inbound) == sorted(deferred), EVIDENCE,
           f"deferred inbound next entries differ from the target: {sorted(deferred)}")
    for e in scope.get("inboundNextDeferred", []):
        expect(e.get("sourcePath") not in paths and e.get("inRussianTree") is False, EVIDENCE,
               f"inbound next from {e.get('sourcePath')} is not a deferral to an absent set")
    expect(restored == [(N5C, RESTORED["sourceLine"], RESTORED["groupId"])], EVIDENCE,
           f"restored inbound next entries differ from the target: {restored}")

    en_n5c, ru_n5c, base_n5c = json.loads(source[N5C]), json.loads(current[N5C]), json.loads(base[N5C])
    owner = [g for g in en_n5c["introductionGroups"] if g["id"] == RESTORED["owner"]]
    en_next = owner[0].get("next", []) if owner else []
    expect(len(en_next) == 1 and en_next[0].get("groupId") == RESTORED["groupId"]
           and en_next[0].get("importance") == RESTORED["importance"], N5C,
           "target next entry is not the registered restoration")
    declared_restorations = scope.get("inboundRestorations", [])
    expect(declared_restorations == [{
        "operation": "restored", "path": N5C, "ownerGroup": RESTORED["owner"], "targetGroup": RESTORED["groupId"],
        "importance": RESTORED["importance"], "sourceLine": RESTORED["sourceLine"],
        "sourceReason": en_next[0].get("reason") if en_next else None, "russianReason": RESTORED["reason"]}],
        EVIDENCE, "inbound restoration record differs from the register")
    expect(prior.get(N5C) == source[N5C], N5C, "target source bytes differ from the Pilot B source")
    base_lines, ru_lines = base[N5C].decode("utf-8").split("\n"), current[N5C].decode("utf-8").split("\n")
    at = RESTORED_AT - 1
    block = ru_lines[at:at + RESTORED_LINES]
    expect(ru_lines[:at] + ru_lines[at + RESTORED_LINES:] == base_lines, N5C,
           f"accepted bytes differ outside the restored lines {RESTORED_AT}-{RESTORED_AT + RESTORED_LINES - 1}")
    expect(block[:1] == ['      "next": ['] and block[-1:] == ['      ],'], N5C,
           "restored lines are not one next block")
    ru_groups = [g for g in ru_n5c["introductionGroups"] if g["id"] == RESTORED["owner"]]
    if expect(owner and ru_groups and list(ru_groups[0]) == list(owner[0]), N5C,
              "restored group keys differ from the target"):
        expect(ru_groups[0]["next"] == [{"groupId": RESTORED["groupId"], "importance": RESTORED["importance"],
                                         "reason": RESTORED["reason"]}], N5C, "restored next entry differs")
        undo = json.loads(current[N5C])
        for g in undo["introductionGroups"]:
            if g["id"] == RESTORED["owner"]:
                del g["next"]
        expect(undo == base_n5c, N5C, "parsed set differs from the accepted set beyond the restored entry")
        expect(RESTORED["groupId"] in groups, N5C, "restored next target is not available")
    rows[N5C] = {"decision": "restore-next", "sourceRaw": digest(source[N5C]), "baseRuRaw": digest(base[N5C]),
                 "ruRaw": digest(current[N5C]),
                 "restoredLines": f"{RESTORED_AT}-{RESTORED_AT + RESTORED_LINES - 1}",
                 "restoredNext": f"{RESTORED['owner']}->{RESTORED['groupId']}"}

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
    actual = {p: set_counts(json.loads(current[p]), json.loads(source[p])) for p in sorted(PATHS)}
    for p in sorted(PATHS):
        expect(scope.get("sets", {}).get(p) == actual[p], EVIDENCE, f"{p}: set counts differ: {actual[p]}")
    expect(not {d.get("path") for d in scope.get("nextDecisions", [])} - set(SETS), EVIDENCE,
           "next decision outside the W25 set")

    expect(current[ARTICLE] == base[ARTICLE], ARTICLE, "accepted article changed")
    en, ru = lf(source[ARTICLE]).decode("utf-8"), current[ARTICLE].decode("utf-8")
    ru_links, en_links = line_links(ARTICLE, ru), line_links(ARTICLE, en)
    for _n, _label, dest, fragment in ru_links:
        expect(dest in paths, ARTICLE, f"broken link {dest}")
        expect(not fragment, ARTICLE, f"anchor on link to {dest}")
    kept, wanted = {d for _n, _l, d, _f in ru_links}, {d for _n, _l, d, _f in en_links}
    expect(kept <= wanted, ARTICLE, f"links not in the target: {sorted(kept - wanted)}")
    omitted = sorted(posixpath.relpath(d, "articles") for d in wanted - kept)
    expect(omitted == ARTICLE_OMITTED, ARTICLE, f"omitted links differ from the W19 register: {omitted}")
    for dest in wanted - kept:
        expect(dest not in paths, ARTICLE, f"destination arrived for an omitted link: {dest}")
    for key in ("optionalNavigation", "wordLinks"):
        expect(scope.get(key) == [], EVIDENCE, f"{key} is not empty")
    expect(scope.get("omittedOptionalLinks") == {}, EVIDENCE, "omittedOptionalLinks is not empty")
    rows[ARTICLE] = {"decision": "unchanged", "ruRaw": digest(current[ARTICLE]), "relativeLinks": len(ru_links),
                     "sourceRelativeLinks": len(en_links), "linkDestinations": len(kept),
                     "omittedOptionalLinks": omitted}

    if records is not None:
        base_records = base_records or {}
        for p in sorted(PATHS):
            r, old = records.get(p), base_records.get(p)
            if not expect(r is not None, p, "ledger record missing"):
                continue
            expect((old is None) == (p in NEW), p, "base ledger status differs from the W25 scope")
            ru = current[p]
            for key in RU_HASHES[:2]:
                expect(r.get(key) == digest(ru), p, f"ledger {key} differs")
            expect(r.get("ruSha256") == digest(lf(ru)), p, "ledger LF Russian hash differs")
            expect(r.get("reviewStatus") == "accepted" and r.get("coverage") == "complete", p,
                   "ledger record is not accepted and complete")
            expect(EVIDENCE in r.get("reviewEvidence", []), p, "W25 evidence missing")
            src = source[p]
            expect(r.get("sourceCommit") == SOURCE, p, "ledger source commit differs")
            expect(r.get("sourceRawSha256") == digest(src), p, "ledger raw source hash differs")
            expect(r.get("sourceSha256") == digest(lf(src)), p, "ledger LF source hash differs")
            if p in NEW:
                expect(any(a.startswith("W25") for a in r.get("adaptations", [])), p, "W25 adaptation missing")
                expect(r.get("omittedOptionalLinks", []) == [], p, "omittedOptionalLinks is not empty")
                continue
            if old is None:
                continue
            expect(old.get("sourceRawSha256") == digest(prior[p]) and old.get("sourceSha256") == digest(lf(prior[p]))
                   and old.get("sourceCommit") == PRIOR_SOURCE, p, "base ledger source is not the Pilot B source")
            for key in ("adaptations", "reviewEvidence"):
                expect(r.get(key, [])[:len(old.get(key, []))] == old.get(key, []), p,
                       f"base {key} not preserved as a prefix")
            added = r.get("adaptations", [])[len(old.get("adaptations", [])):]
            expect(len(added) == 1 and added[0].startswith("W25"), p, "one W25 adaptation expected")
            expect(r.get("reviewEvidence", [])[len(old.get("reviewEvidence", [])):] == [EVIDENCE], p,
                   "W25 evidence is not the one added review evidence")
            free = {"adaptations", "reviewEvidence", "sourceCommit", *RU_HASHES}
            expect({k: v for k, v in r.items() if k not in free} == {k: v for k, v in old.items() if k not in free},
                   p, "other ledger fields changed")
        for p in sorted(base_records.keys() | records.keys()):
            if p not in PATHS and records.get(p) != base_records.get(p):
                errors.append(f"{p}: ledger record outside W25 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    wanted = sorted(PATHS) + ["grammar/", EVIDENCE, ARTICLE, PILOT_B_SOURCES]
    base_oids, base = tree(BASE, wanted)
    _source_oids, source = tree(SOURCE, sorted(PATHS) + ["grammar/", ARTICLE])
    _prior_oids, prior = tree(PRIOR_SOURCE, [N5C])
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
    return {"revision": revision,
            **audit(base, source, prior, current, set(oids), changed, scope, records, base_records)}


def main(argv=None, loader=snapshot):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--revision", default="HEAD")
    p.add_argument("--ledger", action="store_true",
                   help="also verify the two W25 ledger records and that no other record changed")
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
