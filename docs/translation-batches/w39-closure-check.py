"""Check W39 paired grammar projections and bounded restorations, not semantic acceptance."""

import argparse
from collections import Counter, defaultdict
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import runpy


BASE = "badac2b66e87a56af0e934e75b61eedb5a7c759c"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
ARTICLE = "articles/japanese-actions-states-and-time.md"
SETS = ("grammar/n5-actions-time.json", "grammar/time-linking.json")
NEW = (ARTICLE, *SETS)
RESTORED_ARTICLES = {
    "articles/japanese-verb-foundations.md": 2,
    "articles/sentence-composition-and-text-grammar.md": 1,
}
RESTORED_NEXT = {
    "grammar/n5-verb-foundations.json": {"n5-verb-foundations-te": "n5-actions-time-aspect"},
    "grammar/result-topic-connectives.json": {
        "result-topic-connectives-add-or-alternative": "time-linking-alternative-pairs"},
}
OWNERS = (*RESTORED_ARTICLES, *RESTORED_NEXT)
TRACKING = "docs/translation-tracking.json"
SCOPE = "docs/translation-batches/w39-grammar-scope.json"
CHANGES = "docs/translation-batches/w39-span-changes.json"
CUES = "docs/translation-batches/w39-cue-review.json"
ACCEPTED = "docs/translation-batches/w39-grammar-reviewed-source.json"
DROPPED_NEXT = {
    "grammar/time-linking.json": {
        "time-linking-relative-time": ("temporal-sequence", "n4-existing-time-references"),
        "time-linking-overlap": ("n4-existing-intervals",),
        "time-linking-negative-messages": ("necessity-instructions-gladness-forms",),
        "time-linking-concession-messages": ("conditionals-contexts-timing", "noni-contrasts-forms"),
    },
    "grammar/n5-actions-time.json": {"n5-actions-time-sequence": ("temporal-sequence",)},
}
OMITTED_ARTICLES = {
    "koto-wake-and-formal-nouns.md#ところ-locating-an-actions-stage": 1,
    "koto-wake-and-formal-nouns.md#time-recurrence-and-occasions": 1,
    "koto-wake-and-formal-nouns.md#とき-versus-ころ": 1,
    "koto-wake-and-formal-nouns.md#うち-and-あいだ-a-window-a-developing-change-or-a-continuing-state": 1,
    "time-spans-and-immediacy.md#3-うちに-or-間に-a-window-that-closes-or-an-interval-with-edges": 1,
    "written-register-and-casual-markers.md#5-ずに-ないで-and-なくて": 1,
    "necessity-advice-and-instructions.md#てよかった-glad-about-what-happened-or-did-not-happen": 1,
    "japanese-requests-permission-and-rules.md": 1,
    "necessity-advice-and-instructions.md": 1,
    "reasons-and-contrasts.md#て-links-for-reasons-means-and-parallel-facts": 1,
    "koto-wake-and-formal-nouns.md#learn-the-whole-construction": 1,
    "actions-events-and-results.md": 1,
    "verb-extensions-direction-and-aspect.md#leaving-a-state-in-place": 1,
    "koto-wake-and-formal-nouns.md#まま-a-state-remains-unchanged": 1,
    "trying-preparing-and-finishing.md": 1,
    "verb-extensions-direction-and-aspect.md": 1,
    "verb-extensions-direction-and-aspect.md#7-an-actions-stage-is-not-a-stopwatch": 1,
}
ANCHORS = {
    "japanese-listing-and-examples.md#て-くて-and-で-connecting-is-not-always-listing-examples":
        "japanese-listing-and-examples.md",
    "japanese-nouns-and-basic-particles.md#まで-is-not-the-same-task-as-までに":
        "japanese-nouns-and-basic-particles.md",
}
FORMATION = {
    "grammar/time-linking.json": {"relative-time", "overlap", "negative-forms", "concession-forms", "alternative-pairs"},
    "grammar/n5-actions-time.json": {"sequence"},
}
# Learner review F01 of 2787c956 (#195 comment 7570718913): these glosses supply the recurrence answer 習慣.
SPAN_EXCEPTIONS = {
    "grammar/n5-actions-time.json": (
        ("n5-time-running-habit", "remove", 1, 3, "毎朝"),
        ("n5-time-teaching-habit", "remove", 1, 3, "毎週"),
    ),
}
# Learner review F02 of 2787c956: the pre-answer cue mapped 経験 to the form printed in the prompt;
# the mapping stays only in the answer-side explanation.
CUE_RUN_REMOVALS = {
    "grammar/n5-actions-time.json": {identity: "たことがある" for identity in (
        "n5-time-experience-kyoto", "n5-time-experience-sushi", "n5-time-episode-kyoto", "n5-time-episode-sushi")},
}
# The same learner reviewer's recheck accepted exactly this head and delivered exactly this cue registry.
REVIEWED_HEAD = ("2b0ed67ce312eb3b43b53f7cdda2e2f782f31b18", "216951139f9988df202d74c82722e99eee01094f")
CUE_REGISTRY_SHA256 = "7b4bda970dd7839c3b429372b7cf8d9560243dde942aa591a9d4637dacf992ca"
JAPANESE = re.compile(r"[ぁ-ゖァ-ヺ一-龯々〆ー]+")
RUSSIAN = re.compile("[А-Яа-яЁё]")
LINK = re.compile(r"(?<!!)\[[^]\n]*\]\(([^()\s]+)\)")

# Reuse reviewed pure helpers, without modifying the historical controls or their globals.
REUSE = runpy.run_path(str(Path(__file__).with_name("w37-closure-check.py")))
COMMON = REUSE["COMMON"]
git = REUSE["git"]


def adjusted_source(path, source, changes, available):
    adjusted, errors = deepcopy(source), []
    COMMON["apply_changes"](adjusted, changes, errors)
    for group in adjusted["introductionGroups"]:
        drops = DROPPED_NEXT[path].get(group["id"], ())
        targets = [n["groupId"] for n in group.get("next", [])]
        if [n for n in targets if n in drops] != list(drops):
            errors.append(f"{group['id']}: registered omissions differ from the source")
        errors.extend(f"{group['id']}: omitted target {target} is now available" for target in drops if target in available)
        group["next"] = [n for n in group.get("next", []) if n["groupId"] not in drops]
        errors.extend(f"{group['id']}: kept target {n['groupId']} is unavailable"
                      for n in group["next"] if n["groupId"] not in available)
    return adjusted, errors


def projection_errors(source, russian):
    strings = []
    before = COMMON["projection"](source, (), [])
    after = COMMON["projection"](russian, (), strings)
    errors = [] if before == after else ["non-learner projection differs from the adjusted source"]
    errors.extend(f"{path}: no Russian text" for path, text in strings if not RUSSIAN.search(text))
    return errors


def partitions(exercises):
    groups = defaultdict(set)
    for exercise in exercises:
        groups[exercise["translation"]].add(exercise["id"])
    return {frozenset(ids) for ids in groups.values()}


def cue_problems(path, source, russian):
    errors, originals = [], {e["id"]: e for e in source["exercises"]}
    for exercise in russian["exercises"]:
        identity, cue = exercise["id"], exercise["translation"]
        original = originals.get(identity)
        if original is None:
            errors.append(f"{identity}: unknown cue owner")
            continue
        formation = original["relationship"] in FORMATION[path]
        prefix = "Образуйте" if formation else "Определите"
        if not cue.startswith(prefix):
            errors.append(f"{identity}: cue must preserve its {prefix} operation")
        expected = JAPANESE.findall(original["translation"])
        removed = CUE_RUN_REMOVALS.get(path, {}).get(identity)
        if removed is not None:
            if removed in expected:
                expected.remove(removed)
            else:
                errors.append(f"{identity}: registered cue removal is absent from the source")
            if removed not in exercise.get("explanation", ""):
                errors.append(f"{identity}: removed cue mapping is missing from the answer-side explanation")
        if expected != JAPANESE.findall(cue):
            errors.append(f"{identity}: cue Japanese bases, readings, labels or order differ")
        if not formation and any(o["label"] not in cue for o in original["options"] +
                                 original.get("additionalCorrectOptions", [])):
            errors.append(f"{identity}: interpretation cue omits a response label")
    if path == "grammar/time-linking.json" and partitions(source["exercises"]) != partitions(russian["exercises"]):
        errors.append("time-linking cue membership differs from the source")
    return errors


def span_change_errors(changes, final):
    """Recorded span changes must be registered exceptions; adoption requires exactly all of them."""
    errors = []
    for path in sorted(set(changes) | set(SPAN_EXCEPTIONS)):
        recorded = Counter((c.get("exerciseId"), c.get("op"), c.get("span", {}).get("start"),
                            c.get("span", {}).get("end"), c.get("span", {}).get("text"))
                           for c in changes.get(path, []))
        allowed = Counter(SPAN_EXCEPTIONS.get(path, ()))
        if recorded - allowed:
            errors.append(f"{path}: unregistered span change")
        if final and recorded != allowed:
            errors.append(f"{path}: reviewed span exceptions are not exactly recorded")
    return errors


def accepted_cue_errors(russian, registry):
    errors, by_id, seen = [], {e["id"]: e for e in russian["exercises"]}, []
    registered = set()
    for row in registry:
        ids = row["exerciseIds"]
        if not ids or len(ids) != len(set(ids)):
            errors.append("empty or duplicate reviewed cue membership")
        registered.add(frozenset(ids))
        seen.extend(ids)
        for identity in ids:
            if identity not in by_id or sha256(by_id[identity]["translation"].encode()).hexdigest() != row["cueSha256"]:
                errors.append(f"{identity}: cue differs from reviewed bytes")
    if Counter(seen) != Counter(by_id.keys()) or registered != partitions(russian["exercises"]):
        errors.append("reviewed cue registry does not exactly cover the current partitions")
    return errors


def article_errors(source, russian, omissions, present):
    source, russian = source.replace("\r\n", "\n"), russian.replace("\r\n", "\n")
    errors, urls = [], LINK.findall(source)
    visible = lambda text: LINK.sub(lambda match: match.group(0).split("](", 1)[0][1:], text)
    if JAPANESE.findall(visible(source)) != JAPANESE.findall(visible(russian)):
        errors.append("article Japanese text differs")
    if re.findall(r"^(#+) ", source, re.MULTILINE) != re.findall(r"^(#+) ", russian, re.MULTILINE):
        errors.append("article heading hierarchy differs")
    expected = [ANCHORS.get(url, url) for url in urls if url not in omissions]
    if LINK.findall(russian) != expected:
        errors.append("article ordered links differ after registered omissions and anchor substitutions")
    for url, count in omissions.items():
        if urls.count(url) != count:
            errors.append(f"{url}: omitted occurrence count differs")
        if posixpath.normpath("articles/" + url.split("#", 1)[0]) in present:
            errors.append(f"{url}: omitted article is available")
    for url in LINK.findall(russian):
        if not url.startswith(("https://", "#")) and posixpath.normpath("articles/" + url.split("#", 1)[0]) not in present:
            errors.append(f"{url}: retained target unavailable")
    return errors


def check_set(path, source, russian, changes, available, registry=None):
    adjusted, errors = adjusted_source(path, source, changes, available)
    errors.extend(projection_errors(adjusted, russian))
    errors.extend(cue_problems(path, source, russian))
    if registry is not None:
        errors.extend(accepted_cue_errors(russian, registry))
    for exercise in russian["exercises"]:
        errors.extend(f"{exercise['id']}: {p}" for p in COMMON["vocabulary_problems"](exercise, COMMON["ROOT"]))
        if any("word" in span for span in exercise["vocabulary"]["spans"]):
            errors.append(f"{exercise['id']}: word link is outside W39")
    before = COMMON["canonical"](COMMON["projection"](adjusted, (), []))
    after = COMMON["canonical"](COMMON["projection"](russian, (), []))
    return {
        "sourceProjectionSha256": sha256(before).hexdigest(), "russianProjectionSha256": sha256(after).hexdigest(),
        "exercises": len(russian["exercises"]),
        "spans": sum(len(e["vocabulary"]["spans"]) for e in russian["exercises"]),
        "cuePartitions": len(partitions(russian["exercises"])),
        "singletons": sorted(next(iter(p)) for p in partitions(russian["exercises"]) if len(p) == 1),
        "keptNext": [f"{g['id']}->{n['groupId']}" for g in russian["introductionGroups"] for n in g.get("next", [])],
        "reviewedCueRegistryChecked": registry is not None,
    }, errors


def outside_scope(changed):
    support = {*NEW, *OWNERS, TRACKING, "manifest.json", "docs/translation-progress.json",
               "docs/grammar-vocabulary-review.json", "tools/test_w39_closure.py"}
    return sorted(p for p in changed if p not in support
                  and not re.fullmatch(r"docs/translation-batches/w39-[a-z0-9-]+\.(?:py|json|md)", p))


def ledger_errors(old, new, inputs):
    errors = []
    old_paths = [r["path"] for r in old["records"]]
    if any(p in old_paths for p in NEW) or [r["path"] for r in new["records"]] != old_paths + list(NEW):
        errors.append("tracking must preserve row order and append only the three new objects")
    else:
        for prior, current in zip(old["records"], new["records"]):
            path = prior["path"]
            if path not in OWNERS:
                if prior != current:
                    errors.append(f"{path}: unrelated tracking record changed")
                continue
            mutable = {"adaptations", "reviewEvidence", "ruRawSha256", "ruGitRawSha256", "ruSha256"}
            if path in RESTORED_ARTICLES:
                mutable.add("omittedOptionalLinks")
            if {k: v for k, v in prior.items() if k not in mutable} != {
                    k: v for k, v in current.items() if k not in mutable}:
                errors.append(f"{path}: earlier source binding or metadata changed")
            for field in ("adaptations", "reviewEvidence"):
                before, after = prior.get(field, []), current.get(field, [])
                if after[:len(before)] != before or len(after) <= len(before):
                    errors.append(f"{path}: historical {field} must be preserved and extended")
    if {k: v for k, v in old.items() if k != "records"} != {k: v for k, v in new.items() if k != "records"}:
        errors.append("tracking envelope changed")
    for path, (source, russian, omissions) in inputs.items():
        rows = [r for r in new["records"] if r["path"] == path]
        if len(rows) != 1:
            errors.append(f"{path}: expected one tracking record")
            continue
        row = rows[0]
        expected = {
            "coverage": "complete", "reviewStatus": "accepted", "sourceCommit": SOURCE,
            "sourceRawSha256": sha256(source).hexdigest(), "sourceSha256": sha256(source.replace(b"\r\n", b"\n")).hexdigest(),
            "ruRawSha256": sha256(russian).hexdigest(), "ruGitRawSha256": sha256(russian).hexdigest(),
            "ruSha256": sha256(russian.replace(b"\r\n", b"\n")).hexdigest(),
        }
        errors.extend(f"{path}: incorrect tracking {key}" for key, value in expected.items() if row.get(key) != value)
        if row.get("omittedOptionalLinks", []) != omissions or ACCEPTED not in row.get("reviewEvidence", []):
            errors.append(f"{path}: incorrect omissions or missing acceptance evidence")
    return errors


def acceptance_errors(revision, present, source, russian, prior, omissions, cue_review):
    """Bind the acceptance record and the cue-registry provenance to the snapshot's actual objects."""
    if ACCEPTED not in present:
        return [f"{ACCEPTED}: ledger adoption requires the committed acceptance record"]
    accepted = json.loads(git("show", f"{revision}:{ACCEPTED}"))
    errors = [f"acceptance {key} must be {value}" for key, value in {
        "status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE,
        "intakeBaseline": BASE, "cueReview": CUES}.items() if accepted.get(key) != value]
    evidence = accepted.get("reviewEvidence") or []
    proposal = accepted.get("proposal") or {}
    if not evidence:
        errors.append("acceptance reviewEvidence must name committed records")
    errors.extend(f"acceptance evidence {p!r} is not in the candidate tree"
                  for p in (*evidence, accepted.get("controllerResolution"), proposal.get("path")) if p not in present)
    if proposal.get("path") in present:
        data = git("show", f"{revision}:{proposal['path']}")
        if len(data) != proposal.get("rawBytes") or sha256(data).hexdigest() != proposal.get("rawSha256"):
            errors.append("acceptance proposal bytes differ from the recorded proposal hash")
    reviewed = accepted.get("reviewedRevision")
    if (reviewed, accepted.get("reviewedTree")) != REVIEWED_HEAD:
        errors.append("acceptance must name the independently rechecked learner head and tree")
    try:
        resolved = git("rev-parse", "--verify", f"{reviewed}^{{commit}}").decode().strip()
        tree = git("rev-parse", "--verify", f"{reviewed}^{{tree}}").decode().strip()
        ancestor = git("merge-base", reviewed, revision).decode().strip()
        reviewed_bytes = {p: git("show", f"{reviewed}:{p}") for p in source}
    except Exception:
        return errors + ["acceptance reviewedRevision is not a readable commit with all seven learner paths"]
    if resolved != reviewed:
        errors.append("acceptance reviewedRevision must be a full commit ID")
    if tree != accepted.get("reviewedTree"):
        errors.append("acceptance reviewedTree does not match its reviewed commit")
    if ancestor != reviewed:
        errors.append("acceptance reviewedRevision must be an ancestor of the candidate")
    records = accepted.get("records") or {}
    if set(records) != set(source):
        errors.append("acceptance records must cover exactly the seven W39 learner paths")
    for p in sorted(set(records) & set(source)):
        record = records[p]
        expected = {
            "sourceCommit": SOURCE, "sourceRawSha256": sha256(source[p]).hexdigest(),
            "sourceSha256": sha256(source[p].replace(b"\r\n", b"\n")).hexdigest(),
            "ruRawSha256": sha256(russian[p]).hexdigest(), "ruGitRawSha256": sha256(russian[p]).hexdigest(),
            "ruSha256": sha256(russian[p].replace(b"\r\n", b"\n")).hexdigest(),
            "baseReviewedRawSha256": sha256(prior[p]).hexdigest() if p in prior else None,
        }
        errors.extend(f"{p}: acceptance {key} does not match the snapshot"
                      for key, value in expected.items() if record.get(key) != value)
        if record.get("omittedOptionalLinks", []) != omissions[p]:
            errors.append(f"{p}: acceptance omittedOptionalLinks differ from the registered omissions")
        if reviewed_bytes[p] != russian[p]:
            errors.append(f"{p}: candidate learner bytes differ from the reviewed revision")
    if cue_review is None:
        return errors + ["ledger adoption requires the reviewed cue registry"]
    if cue_review.get("reviewedRevision") != reviewed:
        errors.append("cue review must name the accepted reviewed revision")
    cue_evidence = cue_review.get("reviewEvidence") or []
    errors.extend(f"cue review evidence {p!r} is not in the candidate tree" for p in cue_evidence if p not in present)
    derived = cue_review.get("derivedFrom") or {}
    if derived.get("path") not in present or derived.get("path") not in cue_evidence:
        errors.append("cue review must derive from a committed reviewer registry named in its evidence")
    else:
        data = git("show", f"{revision}:{derived['path']}")
        if derived.get("rawSha256") != CUE_REGISTRY_SHA256 or sha256(data).hexdigest() != CUE_REGISTRY_SHA256:
            errors.append("cue review must derive from the exact registry delivered by the learner reviewer")
        elif json.loads(data).get("sets") != cue_review.get("sets"):
            errors.append("cue review sets differ from the committed reviewer registry")
    return errors


def snapshot(revision, ledger=False):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    present = set(git("ls-tree", "-r", "--name-only", "-z", revision).decode().split("\0"))
    result = {"base": BASE, "source": SOURCE, "revision": revision, "records": {}, "errors": [],
              "verifiedLedger": False}
    errors = result["errors"]
    errors.extend(f"{p}: missing learner file" for p in (*NEW, *OWNERS) if p not in present)
    if errors:
        return result
    scope = json.loads(git("show", f"{revision}:{SCOPE}"))
    base = scope["publicationBaselineCommit"]
    if git("rev-parse", "--verify", base + "^{commit}").decode().strip() != base:
        errors.append("publication baseline must be an immutable full commit ID")
    if git("merge-base", BASE, base).decode().strip() != BASE or git("merge-base", base, revision).decode().strip() != base:
        errors.append("publication baseline must descend from intake and be an ancestor of the candidate")
    result["publicationBaseline"] = base
    base_paths = set(git("ls-tree", "-r", "--name-only", "-z", base).decode().split("\0"))
    errors.extend(f"{p}: new object already exists at publication baseline" for p in NEW if p in base_paths)
    for p in OWNERS:
        if git("show", f"{BASE}:{p}") != git("show", f"{base}:{p}"):
            errors.append(f"{p}: baseline learner bytes changed since intake; re-freeze required")
    changed_before = git("diff", "--name-only", "-z", BASE, base).decode().split("\0")
    if set(changed_before) & set(NEW + OWNERS):
        errors.append("intervening baseline overlaps W39 runtime ownership")
    changes = json.loads(git("show", f"{revision}:{CHANGES}")) if CHANGES in present else {}
    errors.extend(f"{p}: unknown span change set" for p in changes.keys() - set(SETS))
    errors.extend(span_change_errors(changes, ledger))
    cue_review = json.loads(git("show", f"{revision}:{CUES}")) if CUES in present else None
    if ledger and (cue_review is None or not cue_review.get("reviewer") or not cue_review.get("reviewEvidence")):
        errors.append("ledger adoption requires the independently reviewed exact cue registry")
    source = {p: git("show", f"{SOURCE}:{p}") for p in (*NEW, *OWNERS)}
    russian = {p: git("show", f"{revision}:{p}") for p in (*NEW, *OWNERS)}
    prior = {p: git("show", f"{base}:{p}") for p in OWNERS}
    available = COMMON["groups_at"](revision, present)
    for p in SETS:
        registry = cue_review.get("sets", {}).get(p) if cue_review else None
        if ledger and registry is None:
            errors.append(f"{p}: missing reviewed cue registry")
        data, findings = check_set(p, json.loads(source[p]), json.loads(russian[p]),
                                   changes.get(p, []), available, registry)
        result["records"][p] = data
        errors.extend(f"{p}: {finding}" for finding in findings)
    errors.extend(article_errors(source[ARTICLE].decode(), russian[ARTICLE].decode(), OMITTED_ARTICLES, present))
    for p, count in RESTORED_ARTICLES.items():
        errors.extend(f"{p}: {finding}" for finding in REUSE["restored_article_errors"](
            prior[p].decode(), russian[p].decode(), "Действия, состояния и время",
            "japanese-actions-states-and-time.md", count))
    for p, restoration in RESTORED_NEXT.items():
        errors.extend(f"{p}: {finding}" for finding in REUSE["restored_set_bytes_errors"](
            json.loads(source[p]), prior[p], russian[p], restoration))
    for p in source:
        result["records"].setdefault(p, {}).update(
            sourceRawSha256=sha256(source[p]).hexdigest(), ruRawSha256=sha256(russian[p]).hexdigest())
    changed = git("diff", "--no-renames", "--name-only", "-z", base, revision).decode().split("\0")
    errors.extend(f"{p}: outside W39 scope" for p in outside_scope(filter(None, changed)))
    if ledger:
        old = json.loads(git("show", f"{base}:{TRACKING}"))
        new = json.loads(git("show", f"{revision}:{TRACKING}"))
        old_rows = {r["path"]: r for r in old["records"]}
        omissions = {p: [] for p in (*NEW, *OWNERS)}
        omissions[ARTICLE] = sorted({url.split("#", 1)[0] for url in OMITTED_ARTICLES})
        for p in RESTORED_ARTICLES:
            omissions[p] = [url for url in old_rows[p].get("omittedOptionalLinks", [])
                            if url != "japanese-actions-states-and-time.md"]
        errors.extend(ledger_errors(old, new, {p: (source[p], russian[p], omissions[p]) for p in source}))
        errors.extend(acceptance_errors(revision, present, source, russian, prior, omissions, cue_review))
        result["verifiedLedger"] = not errors
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--ledger", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    result = snapshot(args.revision, args.ledger)
    if args.output:
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"revision": result["revision"], "errors": result["errors"]}, ensure_ascii=True))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
