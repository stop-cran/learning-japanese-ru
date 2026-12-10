"""Mechanical W29 proof; immutable Git inputs, no semantic, review or release verdict."""

import argparse
from collections import Counter
from hashlib import sha1, sha256
import json
from pathlib import Path
import posixpath
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = "63caf275a5ce997fd32c69c4aa3b9cb54c17488a"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
EVIDENCE = "docs/translation-batches/w29-grammar-scope.json"
W23_EVIDENCE = "docs/translation-batches/w23-grammar-scope.json"
W27_EVIDENCE = "docs/translation-batches/w27-grammar-scope.json"
ARTICLE = "articles/basis-field-and-viewpoint.md"
SET = "grammar/basis-field-viewpoint.json"
SETS = {SET: 74}
TARGETS = "articles/about-targets-and-perspectives.md"
COMPARISON = "articles/comparison-and-role-relations.md"
NEW = {ARTICLE, SET}
INBOUND = {TARGETS, COMPARISON}
PATHS = NEW | INBOUND
CURRICULUM = "curriculum/grammar.json"
DEST = "basis-field-and-viewpoint.md"
LABEL = "Основание, сфера и точка зрения"
# Target links of the new article whose destinations have no Russian article yet.
ARTICLE_OMITTED = ["embedded-questions-and-reports.md", "hearsay-naming-and-topic-frames.md",
                   "koto-wake-and-formal-nouns.md"]
# Inbound links restored without an anchor: (path, target line, Russian line, label, target fragment or None,
# GitHub-style slug of the matching Russian heading or None, fragment decision).
RESTORED = [
    (TARGETS, 139, 140, LABEL, "5-viewpoint-で言うと-から言うと-and-にとって",
     "5-точка-зрения-で言うと-から言うと-и-にとって", "dropped"),
    (TARGETS, 140, 140, "разделе о сфере", "4-field-において-and-における-versus-について",
     "4-сфера-において-и-における-в-отличие-от-について", "dropped"),
    (COMPARISON, 202, 205, LABEL, None, None, "none in the target"),
]
# The one target next entry dropped because its group is absent: (owner group, target group, target line).
DROPPED_NEXT = ("basis-field-viewpoint-yoru-forms", "reports-questions-whether", 5906)
# Entries of earlier signed scope records that W29 closes without editing them: (record, list, index) -> fields.
CLOSES = {
    (W23_EVIDENCE, "inboundNextDeferred", 0): {"sourcePath": SET, "sourceLine": 5814, "targetGroup": "compound-roles"},
    (W23_EVIDENCE, "inboundNextDeferred", 1): {"sourcePath": SET, "sourceLine": 6101, "targetGroup": "compound-forms"},
    (W23_EVIDENCE, "inboundNextDeferred", 2): {"sourcePath": SET, "sourceLine": 6189, "targetGroup": "compound-roles"},
    (W23_EVIDENCE, "inboundNextDeferred", 3): {"sourcePath": SET, "sourceLine": 6382, "targetGroup": "compound-roles"},
    (W23_EVIDENCE, "optionalNavigation", 3): {"path": TARGETS, "sourceLine": 139, "destination": DEST},
    (W23_EVIDENCE, "optionalNavigation", 4): {"path": TARGETS, "sourceLine": 140, "destination": DEST},
    (W27_EVIDENCE, "optionalNavigation", 4): {"path": COMPARISON, "sourceLine": 202, "destination": DEST},
}
# Multi-item deferrals that W29 closes in part: (record, list, index) -> text the item names.
PARTIAL_CLOSES = {
    (W23_EVIDENCE, "deferrals", 0): "basis-field-viewpoint",
    (W23_EVIDENCE, "deferrals", 1): DEST,
    (W27_EVIDENCE, "deferrals", 1): DEST,
    (W27_EVIDENCE, "deferrals", 2): DEST,
}
CLOSED_ENTRIES = 8
# Reviewed adaptations that drop a Japanese run of the target text: path -> field -> dropped runs.
DROPS = {}
# Reviewed adaptations that add a Japanese run absent from the target string: path -> field -> added runs.
ADDITIONS = {SET: {"exercises/18/vocabulary/spans/1/gloss": ["て"]}}
# Japanese runs the Russian article adds: Russian line -> runs.
ARTICLE_ADDITIONS = {216: ["こと", "わけ"]}
# Exercises per relationship and distinct cue texts per relationship (W27 cue decision, applied per cue text).
RELATIONSHIPS = {"yotte-senses": 9, "yoru-forms": 6, "depends-question": 5, "basis-or-fit": 10,
                 "basis-or-fit-noun": 5, "field-or-topic": 8, "viewpoint": 10, "ten-attach": 4, "ten-scope": 4,
                 "yuumei-de": 4, "yuumei-form": 5, "kankei": 4}
CUES = {r: {"basis-or-fit": 2, "field-or-topic": 3, "viewpoint": 3}.get(r, 1) for r in RELATIONSHIPS}
PREFIX = "basis-field-viewpoint-"
# Prompts sharing one Japanese context, audited as pairs (not adjacent in W29).
SHARED = [(PREFIX + "pc-light-good-supported", PREFIX + "pc-all-good-not-established"),
          (PREFIX + "light-pc-ten", PREFIX + "pc-light-good-supported"),
          (PREFIX + "light-pc-ten", PREFIX + "pc-all-good-not-established"),
          (PREFIX + "pc-all-good-not-established", PREFIX + "shop-price-overall-not-established")]
# Exercise ids sharing a stem, audited as pairs.
STEMS = [(PREFIX + "email-means", PREFIX + "email-time-yotte"),
         (PREFIX + "weather-place-yotte", PREFIX + "weather-depends-yoru"),
         (PREFIX + "experience-advice-motozuite", PREFIX + "experience-kara-iuto")]
FINDINGS = {"checked, no change", "fixed-order limitation", "adapted"}
# W27 ruling: span-membership corrections. None means no tappable hint.
SPAN_CORRECTIONS = [
    dict(exercise=PREFIX + name, index=index, start=start, text=text, reading=reading,
         headword=headword, sourceGloss=before, russianGloss=after)
    for name, index, start, text, reading, headword, before, after in (
        ("shop-hours-case", 3, 13, "違います", "ちがいます", "違う", "differ", None),
        ("favourite-food-case", 3, 13, "さまざま", "さまざま", "さまざま", "various", None),
        ("room-view-case", 4, 17, "違います", "ちがいます", "違う", "differ", None),
        ("young-people-range", 3, 10, "間", "あいだ", "間", "among; between", None),
    )
]
MOVED = re.compile(r"Перевод: (?:текст — |утверждение — )?«([^»]+)»")
LIMIT = "W29 fixed-order limitation"
SUPPORT = {"manifest.json", "docs/translation-tracking.json", "docs/translation-progress.json",
           "docs/grammar-vocabulary-review.json", "tools/test_w29_closure.py"}
SUPPORT_PREFIX = "docs/translation-batches/w29-"
LEARNER = frozenset({"title", "translation", "evidence", "explanation", "rationale", "label", "reason", "gloss"})
BLANK = "____"
LINK = re.compile(r"(?<!!)\[([^\[\]\r\n]+)\]\(([^()\r\n\s]+)\)")
JAPANESE = re.compile(r"[\u3040-\u30ff\u3400-\u9fff々〜～]+")
LATIN = re.compile(r"[A-Za-z]")
CYRILLIC = re.compile(r"[А-Яа-яЁё]")
GROUP_ID = re.compile(r'"groupId": "([^"]+)"')
SQUASH = re.compile(r"[\s。、「」『』！？!?.,*（）()]")
RU_HASHES = ("ruRawSha256", "ruGitRawSha256", "ruSha256")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def digest(data):
    return sha256(data).hexdigest()


def blob_id(data):
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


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


def slug(heading):
    """GitHub-style heading anchor: lower case, punctuation other than '-' and '_' removed, spaces to '-'."""
    return re.sub(r"[^\w\- ]", "", heading.lstrip("#").strip().lower()).replace(" ", "-")


def slugs(text):
    return {slug(line) for line in text.split("\n") if line.startswith("#")}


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
    """Every learner string (translation, evidence, explanation, labels, rationales, glosses, reasons)."""
    if isinstance(value, dict):
        return [s for k, v in value.items() for s in learner_strings(v, k)]
    if isinstance(value, list):
        return [s for v in value for s in learner_strings(v, key)]
    return [value] if key in LEARNER and isinstance(value, str) else []


def authored(data):
    """Exercises in authored order: introduction group member order, then any exercise no group names."""
    by_id = {e["id"]: e for e in data["exercises"]}
    order = [m["exerciseId"] for g in data.get("introductionGroups", []) for m in g.get("members", [])]
    order = [i for n, i in enumerate(order) if i in by_id and i not in order[:n]]
    return [by_id[i] for i in order] + [e for e in data["exercises"] if e["id"] not in order]


def cross_hits(data):
    """(earlier exercise, later exercise, fragment): an earlier item's learner text holds a later answer fragment."""
    items = authored(data)
    hits = set()
    for j, later in enumerate(items):
        pieces = fragments(later["prompt"], later["acceptedAnswers"])
        for earlier in items[:j]:
            text = "\n".join(learner_strings(earlier))
            hits |= {(earlier["id"], later["id"], f) for f in pieces if f in text}
    return hits


def prompt_hits(data):
    """(earlier exercise, later exercise): an earlier prompt contains a filled run of a later item.

    W27 matched the bare accepted answer. W29's answers include the one-character particle で, which
    occurs in almost every prompt without solving anything, so the answer must appear with one or two
    of its own neighbouring characters (the shared-context script's part C rule)."""
    items = authored(data)
    return {(earlier["id"], later["id"]) for j, later in enumerate(items) for earlier in items[:j]
            if any(f in earlier["prompt"].replace(BLANK, "")
                   for f in fragments(later["prompt"], later["acceptedAnswers"]))}


def solved(data):
    """Each exercise's blank sentence filled with its first accepted answer, without spaces and punctuation."""
    out = {}
    for e in data["exercises"]:
        sentence = next((s for s in re.split(r"(?<=。)", e["prompt"]) if BLANK in s), None)
        if sentence is not None:
            out[e["id"]] = SQUASH.sub("", sentence.replace(BLANK, e["acceptedAnswers"][0]))
    return out


def article_hits(text, data):
    """Exercises whose solved blank sentence, or whose quoted sentence to interpret, the article prints."""
    flat = SQUASH.sub("", LINK.sub(lambda m: m[1], text))
    hits = {i for i, s in solved(data).items() if s in flat}
    for e in data["exercises"]:
        quotes = [SQUASH.sub("", q) for q in re.findall(r"「([^」]*)」", e["prompt"]) if BLANK not in q]
        if any(q and q in flat for q in quotes):
            hits.add(e["id"])
    return hits


def named(ids, note):
    """Exercise ids a note names in full or as `-<suffix>` after the shared prefix."""
    return {i for i in ids if re.search(r"(?<![\w-])(" + re.escape(i) + "|" + re.escape("-" + i[len(PREFIX):])
                                        + r")(?![\w-])", note)}


def limited(data, notes):
    """Exercise ids each W29 fixed-order limitation names."""
    ids = [e["id"] for e in data["exercises"]]
    return [named(ids, note) for note in notes if note.startswith(LIMIT)]


def audited(data, entry):
    """Exercise ids a disclosure audit pair names; an element may join ids with ' / '."""
    ids = {e["id"][len(PREFIX):]: e["id"] for e in data["exercises"]}
    return {ids[n.strip()] for item in entry.get("pair", []) for n in str(item).split(" / ") if n.strip() in ids}


def next_lines(text):
    """Target `next` entries as {(owner group, target group): 1-based line}, matched in file order."""
    found = [(n, m[1]) for n, line in enumerate(text.split("\n"), 1) for m in GROUP_ID.finditer(line)]
    parsed = [(g["id"], n["groupId"]) for g in json.loads(text).get("introductionGroups", [])
              for n in g.get("next", [])]
    if [t for _n, t in found] != [t for _o, t in parsed]:
        return {}
    return {edge: n for edge, (n, _t) in zip(parsed, found)}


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
    between BASE and the audited revision; scope: the W29 scope record; records: ledger by path, or None to
    skip it."""
    errors, rows = [], {}

    def expect(ok, path, message):
        if not ok:
            errors.append(f"{path}: {message}")
        return ok

    for p in sorted(changed):
        expect(p in PATHS or p in SUPPORT or p.startswith(SUPPORT_PREFIX), p, "change outside the W29 scope")
    for p in sorted(PATHS):
        if not expect(p in current, p, "missing W29 file") or not expect(p in source, p, "missing target file"):
            continue
        expect(b"\r" not in current[p], p, "Russian file is not LF-only")
        expect((p in base) == (p in INBOUND), p, "new status differs from the W29 scope")
    if errors:
        return {"base": BASE, "source": SOURCE, "records": rows, "errors": errors}
    expect(CURRICULUM not in paths, CURRICULUM, "curriculum file present")

    groups = set()
    for p, data in current.items():
        if p.startswith("grammar/") and p.endswith(".json"):
            groups |= {g["id"] for g in json.loads(data).get("introductionGroups", [])}

    declared = scope.get("japaneseAdaptations", {})
    expect(sorted(declared) == sorted(["note", ARTICLE, SET]), EVIDENCE, "Japanese adaptations name other paths")
    registered = {p: DROPS.get(p, {}).keys() | ADDITIONS.get(p, {}).keys() for p in SETS}
    expect(set(declared.get(SET, {})) == registered[SET], EVIDENCE,
           "Japanese adaptations differ from the checker register")
    for where, text in declared.get(SET, {}).items():
        runs = DROPS.get(SET, {}).get(where, []) + ADDITIONS.get(SET, {}).get(where, [])
        expect(all(r in str(text) for r in runs), EVIDENCE, f"{where}: adaptation note does not name {runs}")
    expect(set(declared.get(ARTICLE, {})) == {f"l{n}" for n in ARTICLE_ADDITIONS}, EVIDENCE,
           "article Japanese adaptations differ from the checker register")
    for n, runs in ARTICLE_ADDITIONS.items():
        expect(all(r in str(declared.get(ARTICLE, {}).get(f"l{n}", "")) for r in runs), EVIDENCE,
               f"l{n}: article adaptation note does not name {runs}")
    expect(sorted(scope.get("plannedAdaptations", {})) == sorted(PATHS) and all(
        a.startswith("W29") for v in scope.get("plannedAdaptations", {}).values() for a in v), EVIDENCE,
        "planned adaptations are not W29 entries for the four paths")

    closes = scope.get("closesDeferrals", [])
    expect(len(closes) == CLOSED_ENTRIES, EVIDENCE, "closed deferrals differ from the register")

    def cites(record, key, index):
        pattern = re.compile(r"(?<![\w])" + re.escape(f"{key}[{index}]"))
        return [c for c in closes if str(c.get("deferredBy", "")).startswith(record + " ")
                and pattern.search(str(c.get("deferredBy", "")))]

    for (record, key, index), fields in sorted(CLOSES.items()):
        entries = json.loads(current.get(record, b"{}")).get(key, [])
        entry = entries[index] if index < len(entries) else {}
        expect({k: entry.get(k) for k in fields} == fields, record, f"{key}[{index}] is not the closed deferral")
        expect(bool(cites(record, key, index)), EVIDENCE, f"no closed deferral names {record} {key}[{index}]")
    for (record, key, index), text in sorted(PARTIAL_CLOSES.items()):
        entries = json.loads(current.get(record, b"{}")).get(key, [])
        entry = entries[index] if index < len(entries) else {}
        expect(text in str(entry.get("item", "")), record, f"{key}[{index}] does not name {text}")
        expect(bool(cites(record, key, index)), EVIDENCE, f"no closed deferral names {record} {key}[{index}]")
    register = set(CLOSES) | set(PARTIAL_CLOSES)
    for c in closes:
        expect(any(c in cites(*k) for k in register) and str(c.get("closure", "")).startswith("W29"), EVIDENCE,
               f"closed deferral outside the register: {c.get('deferredBy')}")

    new_groups = {g["id"] for p in SETS for g in json.loads(current[p])["introductionGroups"]}
    inbound = inbound_next(source, new_groups)
    declared_inbound = [(e.get("sourcePath"), e.get("sourceLine"), e.get("targetGroup"))
                        for e in scope.get("inboundNextDeferred", [])]
    expect(sorted(declared_inbound) == sorted(inbound), EVIDENCE,
           f"inbound next entries differ from the target: {sorted(inbound)}")

    for p, count in sorted(SETS.items()):
        en, ru = json.loads(source[p]), json.loads(current[p])
        drops, additions = DROPS.get(p, {}), ADDITIONS.get(p, {})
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
                    dropped, added = japanese(a) - japanese(b), japanese(b) - japanese(a)
                    if dropped or added:
                        seen.add(where)
                    expect(dropped == Counter(drops.get(where, ())), p,
                           f"{where}: Japanese dropped {sorted(dropped.elements())}")
                    expect(added == Counter(additions.get(where, ())), p,
                           f"{where}: Japanese added {sorted(added.elements())}")
            else:
                expect(b == a and type(b) is type(a), p, f"{where}: non-learner value differs")

        projected = json.loads(source[p])
        target_spans = {e["id"]: e["vocabulary"]["spans"] for e in projected["exercises"] if "vocabulary" in e}
        for edit in SPAN_CORRECTIONS:
            ident, index = edit["exercise"], edit["index"]
            spans = target_spans.get(ident)
            form = {"start": edit["start"], "end": edit["start"] + len(edit["text"]),
                    "text": edit["text"], "reading": edit["reading"], "headword": edit["headword"]}
            before = [{**form, "gloss": edit["sourceGloss"]}] if edit["sourceGloss"] is not None else []
            after = [{**form, "gloss": edit["russianGloss"]}] if edit["russianGloss"] is not None else []
            if expect(spans is not None and 0 <= index <= len(spans) and spans[index:index + len(before)] == before,
                      p, f"{ident}/{index}: source span differs from the reviewed correction"):
                spans[index:index + len(before)] = after
        owner, target, line = DROPPED_NEXT
        lines = next_lines(source[p].decode("utf-8"))
        expect(lines.get((owner, target)) == line, p, f"target next {owner}->{target} is not at line {line}")
        for g in projected["introductionGroups"]:
            if g["id"] == owner:
                hit = [i for i, n in enumerate(g["next"]) if n["groupId"] == target]
                if expect(len(hit) == 1, p, f"{owner}: target next to {target} not found once"):
                    del g["next"][hit[0]]
        expect(target not in groups, p, f"dropped next target {target} is available")
        walk(projected, ru, ())
        for g in ru["introductionGroups"]:
            for n in g["next"]:
                expect(n["groupId"] in groups, p, f"{g['id']}: next {n['groupId']} is not available")
        expect(len(ru["exercises"]) == count, p, f"exercise count is not {count}")
        expect(seen == drops.keys() | additions.keys(), p, "registered Japanese adaptation unused or changed")
        expect(not word_links(en) and not word_links(ru), p, "vocabulary word link present")
        expect(not any(LATIN.search(s) for s in learner_strings(ru)), p, "learner text holds Latin letters")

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

        by_relation = {}
        for e in ru["exercises"]:
            by_relation.setdefault(e.get("relationship"), []).append(e)
        expect({r: len(v) for r, v in by_relation.items()} == RELATIONSHIPS, p,
               "relationships differ from the cue register")
        for relation, items in sorted(by_relation.items(), key=lambda x: str(x[0])):
            cues = {}
            for e in items:
                cues.setdefault(e["translation"], []).append(e)
            expect(len(cues) == CUES.get(relation), p, f"{relation}: cue texts differ from the register")
            for cue, users in cues.items():
                expect(len({e["target"] for e in users}) >= 2, p, f"{relation}: cue serves one key only")
                for e in users:
                    for o in e.get("options", []):
                        expect(o["label"] in cue, p, f"{e['id']}: cue does not name option {o['label']}")

        ids = {e["id"] for e in ru["exercises"]}
        moved = {e["id"] for e in ru["exercises"] if MOVED.match(e.get("explanation", ""))}
        expect(moved == ids, p, f"explanations without the moved translation: {sorted(ids - moved)}")
        for e in ru["exercises"]:
            said = MOVED.match(e.get("explanation", ""))
            if said:
                expect(said[1] not in e["translation"], p, f"{e['id']}: solved translation precedes the answer")

        en_cross, ru_cross = cross_hits(en), cross_hits(ru)
        for hit in sorted(ru_cross - en_cross):
            errors.append(f"{p}: {hit[0]} feedback holds {hit[2]}, a fragment of the later {hit[1]}")
        notes = limited(ru, scope.get("plannedAdaptations", {}).get(p, []))
        disclosure = scope.get("disclosureAudit", {})
        entries = [(audited(ru, d), d) for d in disclosure.get("pairs", [])]
        for _n, d in entries:
            expect(d.get("finding") in FINDINGS and str(d.get("detail", "")).strip(), EVIDENCE,
                   f"{p}: disclosure audit entry {d.get('pair')} has no finding")
        expect(disclosure.get("exercisesAudited") == count and disclosure.get("keysIdsLabelsPromptsChanged") == 0,
               EVIDENCE, f"{p}: disclosure audit does not cover every exercise unchanged")
        pairs = {(h[0], h[1]) for h in ru_cross} | prompt_hits(ru) | set(SHARED) | set(STEMS)
        for a, b in sorted(pairs):
            expect(a in ids and b in ids, p, f"audited pair {a} / {b} is not in the set")
            expect(any({a, b} <= n for n in notes) or any({a, b} <= n for n, _d in entries), EVIDENCE,
                   f"{p}: no disclosure audit entry or fixed-order limitation names {a} and {b}")
        for n in notes:
            expect(any({a, b} <= n for a, b in pairs), EVIDENCE, f"{p}: fixed-order limitation names no pair")

        spans = [s for e in ru["exercises"] for s in e.get("vocabulary", {}).get("spans", [])]
        actual = {"exercises": len(ru["exercises"]), "constructions": len(ru["constructions"]),
                  "relationships": len(ru["relationships"]),
                  "introductionGroups": [g["id"] for g in ru["introductionGroups"]],
                  "vocabularySpans": len(spans),
                  "exercisesWithVocabulary": sum(bool(e.get("vocabulary", {}).get("spans")) for e in ru["exercises"]),
                  "wordLinks": len(word_links(ru)), "sourceWordLinks": len(word_links(en))}
        expect(scope.get("sets", {}).get(p) == actual, EVIDENCE, f"{p}: set counts differ: {actual}")
        omissions = scope.get("wordOmissions", {})
        expect(omissions.get("entries") == [] and omissions.get("auditedSpans") == len(spans), EVIDENCE,
               "word omissions are not an empty audit of every span")
        expect(scope.get("spanCorrections") == SPAN_CORRECTIONS, EVIDENCE, "span corrections differ from the register")
        next_edges = sorted((g["id"], n["groupId"]) for g in ru["introductionGroups"] for n in g["next"])
        decisions = [d for d in scope.get("nextDecisions", []) if d.get("path") == p]
        declared_next = sorted((d.get("ownerGroup"), d.get("targetGroup")) for d in decisions
                               if d.get("decision") == "kept")
        expect(declared_next == next_edges, EVIDENCE, f"{p}: kept next decisions differ from the set")
        expect(sorted((d.get("ownerGroup"), d.get("targetGroup"), d.get("decision"))
                      for d in decisions if d.get("decision") != "kept")
               == [(owner, target, "dropped-deferred-restoration")], EVIDENCE,
               f"{p}: dropped next decision differs from the register")
        expect(all(lines.get((d.get("ownerGroup"), d.get("targetGroup"))) == d.get("sourceLine")
                   for d in decisions) and len(decisions) == len(lines), EVIDENCE,
               f"{p}: next decision lines differ from the target")
        rows[p] = {"decision": "author", "sourceRaw": digest(source[p]), "ruRaw": digest(current[p]),
                   "exercises": len(ru["exercises"]), "translatedStrings": translated,
                   "sourceWordLinks": len(word_links(en)), "keptWordLinks": 0,
                   "movedTranslations": len(moved), "crossItemHits": len(ru_cross),
                   "promptHits": len(prompt_hits(ru)), "sharedContextPairs": len(SHARED), "stemPairs": len(STEMS),
                   "auditedPairs": len(entries), "limitations": len(notes),
                   "keptNext": [f"{a}->{b}" for a, b in next_edges], "droppedNext": [f"{owner}->{target}"]}
    expect(not {d.get("path") for d in scope.get("nextDecisions", [])} - set(SETS), EVIDENCE,
           "next decision outside the W29 set")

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
    expect(scope.get("omittedOptionalLinks") == {ARTICLE: ARTICLE_OMITTED}, EVIDENCE,
           "omittedOptionalLinks differ from the register")
    for dest in wanted - kept:
        expect(dest not in paths, ARTICLE, f"available target link omitted: {dest}")
    navigation = scope.get("optionalNavigation", [])
    expect({e.get("path") for e in navigation} <= {ARTICLE} | INBOUND, EVIDENCE, "navigation outside the W29 paths")
    own = [e for e in navigation if e.get("path") == ARTICLE]
    deferred = sorted((n, posixpath.relpath(d, "articles")) for n, _l, d, _f in en_links if d not in kept)
    expect(sorted((e.get("sourceLine"), e.get("destination")) for e in own
                  if e.get("operation") == "deferred-plain-text") == deferred, EVIDENCE,
           f"optional navigation differs from the omitted target links: {deferred}")
    linked = sorted((n, posixpath.relpath(d, "articles")) for n, _l, d, _f in en_links if d in kept)
    expect(sorted((e.get("sourceLine"), e.get("destination")) for e in own
                  if e.get("operation") == "kept-link") == linked, EVIDENCE,
           f"kept-link navigation differs from the kept target links: {linked}")
    expect(len(own) == len(deferred) + len(linked), EVIDENCE, "article navigation has other operations")
    ru_lines = ru.split("\n")
    for e in own:
        first, _, last = str(e.get("russianLines", "0")).partition("-")
        lines = ru_lines[int(first) - 1:int(last or first)] if first.isdigit() and int(first) > 0 else []
        text = " ".join(" ".join(lines).split())
        linked_here = any(d == posixpath.join("articles", str(e.get("destination")))
                          for x in lines for _l, d, _f in links(ARTICLE, x))
        expect(lines and " ".join(str(e.get("russianText", "")).split()) in text
               and linked_here == (e.get("operation") == "kept-link"), EVIDENCE,
               f"navigation text not at Russian lines {e.get('russianLines')}")
    words = [d for _n, _l, d, _f in ru_links + en_links if d.startswith("words/")]
    expect(not words and scope.get("wordLinks") == [], EVIDENCE, "article word links present")
    dropped, added = japanese(en) - japanese(ru), japanese(ru) - japanese(en)
    expect(not dropped, ARTICLE, f"Japanese dropped {sorted(dropped.elements())}")
    expect(added == Counter(r for runs in ARTICLE_ADDITIONS.values() for r in runs), ARTICLE,
           f"Japanese added {sorted(added.elements())}")
    for n, runs in sorted(ARTICLE_ADDITIONS.items()):
        here = JAPANESE.findall(ru_lines[n - 1] if n <= len(ru_lines) else "")
        expect(all(r in here for r in runs), ARTICLE, f"line {n} does not hold {runs}")
    for mark in ("#", "|", ">"):
        counts = [sum(line.startswith(mark) for line in t.split("\n")) for t in (en, ru)]
        expect(counts[0] == counts[1], ARTICLE, f"line count starting with {mark!r} differs")
    data = json.loads(current[SET])
    hits = article_hits(ru, data)
    expect(hits == article_hits(en, data), ARTICLE, "article prints other solved sentences than the target")
    notes = [n for n in scope.get("plannedAdaptations", {}).get(ARTICLE, []) if n.startswith(LIMIT)]
    expect(len(notes) == 1 and named({e["id"] for e in data["exercises"]}, notes[0] if notes else "") == hits,
           EVIDENCE, f"article limitation does not name the {len(hits)} solved sentences")
    rows[ARTICLE] = {"decision": "author", "sourceRaw": digest(source[ARTICLE]), "ruRaw": digest(current[ARTICLE]),
                     "links": sorted(posixpath.relpath(d, "articles") for d in kept),
                     "omittedOptionalLinks": omitted, "deferredLinkOccurrences": len(deferred),
                     "solvedSentences": len(hits)}

    restorations = scope.get("inboundRestorations", [])
    expect(len(restorations) == len(RESTORED), EVIDENCE, "inbound restorations differ from the register")
    anchor = scope.get("anchorDecision", {})
    expect(anchor.get("decision") == "no-anchor"
           and anchor.get("sourceFragments") == [v[4] for v in RESTORED if v[4] is not None], EVIDENCE,
           "anchor decision is not no-anchor for the restored fragments")
    en_headings, ru_lines = slugs(en), ru.split("\n")
    for p, source_line, line, label, fragment, ru_slug, decision in RESTORED:
        wanted_record = {"operation": "restored", "path": p, "sourceLine": source_line, "russianLine": line,
                         "label": label, "destination": DEST, "sourceFragment": fragment,
                         "fragmentDecision": decision, "russianSlugThatWouldExist": ru_slug}
        expect(sum({k: r.get(k) for k in wanted_record} == wanted_record for r in restorations) == 1, EVIDENCE,
               f"{p}:{source_line}: inbound restoration record differs from the register")
        source_lines = lf(source[p]).decode("utf-8").split("\n")
        target_links = links(p, source_lines[source_line - 1] if source_line <= len(source_lines) else "")
        expect((posixpath.join("articles", DEST), fragment or "") in [(d, f) for _l, d, f in target_links], p,
               f"target line {source_line} has no link with fragment {fragment}")
        if fragment is not None:
            expect(fragment in en_headings, ARTICLE, f"target heading slug {fragment} not found")
        if ru_slug is not None:
            heading = [r.get("russianHeadingLine") for r in restorations
                       if r.get("path") == p and r.get("sourceLine") == source_line]
            at = heading[0] if heading and isinstance(heading[0], int) else 0
            expect(0 < at <= len(ru_lines) and ru_lines[at - 1].startswith("#")
                   and slug(ru_lines[at - 1]) == ru_slug, ARTICLE,
                   f"Russian heading slug {ru_slug} is not at line {at}")
    for p in sorted(INBOUND):
        mine = [v for v in RESTORED if v[0] == p]
        lines = sorted({v[2] for v in mine})
        nav = [e for e in navigation if e.get("path") == p]
        expect(sorted((e.get("sourceLine"), e.get("russianLines"), e.get("operation"), e.get("destination"))
                      for e in nav)
               == sorted((v[1], str(v[2]), "restored-link-without-anchor", DEST) for v in mine), EVIDENCE,
               f"{p}: navigation records differ from the restorations")
        old, new = base[p].decode("utf-8").split("\n"), current[p].decode("utf-8").split("\n")
        differ = [n for n, (x, y) in enumerate(zip(old, new), 1) if x != y]
        expect(len(old) == len(new) and differ == lines, p, f"lines other than {lines} differ from the accepted bytes")
        for line in lines:
            here = new[line - 1] if line <= len(new) else ""
            labels = [v[3] for v in mine if v[2] == line]
            expect(links(p, here) == [(x, posixpath.join("articles", DEST), "") for x in labels], p,
                   f"line {line} is not the restored links without an anchor")
            plain = here
            for x in labels:
                plain = plain.replace(f"[{x}]({DEST})", x, 1)
            expect(plain == (old[line - 1] if line <= len(old) else None), p,
                   f"line {line} differs beyond the restored links")
        prior = scope.get("priorRussian", {}).get(p, {})
        expect(prior.get("gitBlob") == blob_id(base[p]) and prior.get("rawSha256") == digest(base[p]), EVIDENCE,
               f"{p}: prior Russian bytes differ from the base")
        rows[p] = {"decision": "restore-link", "sourceRaw": digest(source[p]), "baseRuRaw": digest(base[p]),
                   "ruRaw": digest(current[p]), "restoredLines": lines, "restoredLinks": len(mine),
                   "fragments": sorted({v[6] for v in mine})}

    if records is not None:
        base_records = base_records or {}
        for p in sorted(PATHS):
            r, old = records.get(p), base_records.get(p)
            if not expect(r is not None, p, "ledger record missing"):
                continue
            expect((old is None) == (p in NEW), p, "base ledger status differs from the W29 scope")
            ru = current[p]
            for key in RU_HASHES[:2]:
                expect(r.get(key) == digest(ru), p, f"ledger {key} differs")
            expect(r.get("ruSha256") == digest(lf(ru)), p, "ledger LF Russian hash differs")
            expect(r.get("reviewStatus") == "accepted" and r.get("coverage") == "complete", p,
                   "ledger record is not accepted and complete")
            expect(EVIDENCE in r.get("reviewEvidence", []), p, "W29 evidence missing")
            src = source[p]
            expect(r.get("sourceCommit") == SOURCE, p, "ledger source commit differs")
            expect(r.get("sourceRawSha256") == digest(src), p, "ledger raw source hash differs")
            expect(r.get("sourceSha256") == digest(lf(src)), p, "ledger LF source hash differs")
            if p in NEW:
                expect(any(a.startswith("W29") for a in r.get("adaptations", [])), p, "W29 adaptation missing")
                expect(r.get("omittedOptionalLinks", []) == (ARTICLE_OMITTED if p == ARTICLE else []), p,
                       "omittedOptionalLinks differ from the audited omissions")
                continue
            if old is None:
                continue
            for key in ("adaptations", "reviewEvidence"):
                expect(r.get(key, [])[:len(old.get(key, []))] == old.get(key, []), p,
                       f"base {key} not preserved as a prefix")
            added = r.get("adaptations", [])[len(old.get("adaptations", [])):]
            expect(len(added) == 1 and added[0].startswith("W29"), p, "one W29 adaptation expected")
            expect(r.get("reviewEvidence", [])[len(old.get("reviewEvidence", [])):] == [EVIDENCE], p,
                   "W29 evidence is not the one added review evidence")
            before = old.get("omittedOptionalLinks", [])
            expect(DEST in before and r.get("omittedOptionalLinks") == [d for d in before if d != DEST], p,
                   f"omittedOptionalLinks do not drop only {DEST}")
            free = {"adaptations", "reviewEvidence", "omittedOptionalLinks", *RU_HASHES}
            expect({k: v for k, v in r.items() if k not in free} == {k: v for k, v in old.items() if k not in free},
                   p, "other ledger fields changed")
        for p in sorted(base_records.keys() | records.keys()):
            if p not in PATHS and records.get(p) != base_records.get(p):
                errors.append(f"{p}: ledger record outside W29 changed")
    return {"base": BASE, "source": SOURCE, "records": dict(sorted(rows.items())), "errors": errors}


def snapshot(revision, ledger):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    wanted = sorted(PATHS) + ["grammar/", EVIDENCE, W23_EVIDENCE, W27_EVIDENCE]
    base_oids, base = tree(BASE, wanted)
    _source_oids, source = tree(SOURCE, sorted(PATHS) + ["grammar/"])
    oids, current = tree(revision, wanted)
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
                   help="also verify the four W29 ledger records and that no other record changed")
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
