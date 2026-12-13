"""Check W55's three-file source/review boundary, not linguistic acceptance."""

import argparse
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import runpy
import subprocess


SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
BASE = "89d2d3992c8d819f88fc499d391eee00b786cff3"
SET = "grammar/tendency-noun-suffixes.json"
ARTICLE = "articles/tendency-and-noun-suffixes.md"
OWNER = "articles/ease-methods-and-descriptive-forms.md"
NEW = (ARTICLE, SET)
RUNTIME = (*NEW, OWNER)
TARGET = "tendency-and-noun-suffixes.md"
PHRASES = ("склонности, состоянии\nи суффиксах, образующих существительные",
           "склонности, состоянии и суффиксах, образующих существительные")
OMITTED_ARTICLES = {
    "nouns-from-verbs-and-adjectives.md": 2,
    "noun-descriptions-and-activities.md": 1,
    "occupation-and-role-endings.md": 1,
    "degree-excess-and-addition.md": 1,
    "change-phases-and-trends.md": 1,
    "compound-verb-endings.md": 1,
}
TRACKING = "docs/translation-tracking.json"
SCOPE = "docs/translation-batches/w55-grammar-scope.json"
CHANGES = "docs/translation-batches/w55-span-changes.json"
CUES = "docs/translation-batches/w55-cue-review.json"
ACCEPTED = "docs/translation-batches/w55-grammar-reviewed-source.json"
SPAN_EXCEPTIONS = {
    SET: (
        ("tendency-noun-suffixes-gachi-sickly-child", "remove", 12, 14, "よく"),
        ("tendency-noun-suffixes-gachi-father-away", "remove", 5, 8, "多くて"),
        ("tendency-noun-suffixes-gimi-hoarse", "remove", 4, 6, "少し"),
        ("tendency-noun-suffixes-gimi-tired", "remove", 15, 17, "少し"),
        ("tendency-noun-suffixes-gimi-weight", "remove", 13, 15, "少し"),
        ("tendency-noun-suffixes-gimi-nervous", "remove", 14, 16, "少し"),
        ("tendency-noun-suffixes-ppanashi-standing", "remove", 12, 15, "ずっと"),
        ("tendency-noun-suffixes-sa-lake-depth", "remove", 17, 19, "ある"),
        ("tendency-noun-suffixes-sa-parcel-weight", "remove", 8, 11, "量って"),
        ("tendency-noun-suffixes-teki-japanese-style", "remove", 5, 8, "とても"),
        ("tendency-noun-suffixes-muke-kids-show", "remove", 9, 13, "作られた"),
        ("tendency-noun-suffixes-muke-export", "remove", 21, 26, "輸出される"),
        ("tendency-noun-suffixes-muke-overseas-subtitles", "remove", 14, 16, "字幕"),
        ("tendency-noun-suffixes-muke-overseas-subtitles", "remove", 17, 20, "付けて"),
        ("tendency-noun-suffixes-muke-briefing", "remove", 22, 29, "参加できません"),
        ("tendency-noun-suffixes-gatai-undeniable-fact", "add", 16, 18, "いた"),
    ),
}
ADDED_SPAN = {"start": 16, "end": 18, "text": "いた", "reading": "いた",
              "headword": "いる", "gloss": "находиться (здесь — прошедшее время)"}
GLOSS_SPANS = {
    "tendency-noun-suffixes-gata-blood-type": {
        "start": 8, "end": 12, "text": "もらった", "reading": "もらった", "headword": "もらう",
        "gloss": "получать (услугу); здесь — прошедшее время",
    },
    "tendency-noun-suffixes-mi-painkiller": {
        "start": 14, "end": 18, "text": "もらった", "reading": "もらった", "headword": "もらう",
        "gloss": "получить",
    },
    "tendency-noun-suffixes-gatai-undeniable-fact": ADDED_SPAN,
}
REVIEW_PIN = {
    "reviewer": "dcaab69a-82ec-4bf6-9d2d-eaf9d809163a",
    "revision": "ffc8a04eb027f6f712aaa34214aa3f0387dbffad",
    "tree": "23f8a636340c85d9f1a596a3e2f62f89856b2bf0",
    "proposalSha256": "9bf5612e222d2c6f39386603581315e2fea63e193617e96ef39f1663b335f7a7",
    "cueRegistrySha256": "d17d43c1192765d6f5182ffd6342fa7afe2d81b7e036250b7fb8976a3b2d2580",
}
JAPANESE = re.compile(r"[ぁ-ゖァ-ヺ一-龯々〆ー]+")
RUSSIAN = re.compile("[А-Яа-яЁё]")
LINK = re.compile(r"(?<!!)\[([^]]*)\]\(([^()\s]+)\)")

REUSE = runpy.run_path(str(Path(__file__).with_name("w39-closure-check.py")))
COMMON = REUSE["COMMON"]
git = REUSE["git"]


def span_change_errors(changes, final):
    errors = []
    for path in sorted(set(changes) | set(SPAN_EXCEPTIONS)):
        actual = Counter((c.get("exerciseId"), c.get("op"), c.get("span", {}).get("start"),
                          c.get("span", {}).get("end"), c.get("span", {}).get("text"))
                         for c in changes.get(path, []))
        allowed = Counter(SPAN_EXCEPTIONS.get(path, ()))
        if path != SET or actual - allowed:
            errors.append(f"{path}: unregistered span change")
        if final and actual != allowed:
            errors.append(f"{path}: reviewed span exceptions are not exactly recorded")
        errors.extend(f"{change.get('exerciseId')}: added lexical span fields differ from the approved occurrence"
                      for change in changes.get(path, [])
                      if change.get("op") == "add" and change.get("span") != ADDED_SPAN)
    return errors


def adjusted_source(path, source, changes, available):
    adjusted = deepcopy(source)
    if path != SET:
        return adjusted, [f"{path}: unknown W55 set"]
    errors = span_change_errors({path: changes}, False)
    COMMON["apply_changes"](adjusted, changes, errors)
    internal = {g["id"] for g in adjusted.get("introductionGroups", [])}
    for group in adjusted.get("introductionGroups", []):
        errors.extend(f"{group['id']}: next target {entry['groupId']} is not internal and available"
                      for entry in group.get("next", [])
                      if entry["groupId"] not in internal or entry["groupId"] not in available)
    return adjusted, errors


def cue_problems(path, source, russian):
    if path != SET:
        return [f"{path}: unknown W55 cue set"]
    errors, originals = [], {e["id"]: e for e in source["exercises"]}
    for exercise in russian["exercises"]:
        identity, cue = exercise["id"], exercise["translation"]
        original = originals.get(identity)
        if original is None:
            errors.append(f"{identity}: unknown cue owner")
            continue
        en = original["translation"]
        interpretation = original["relationship"] == "atari-meaning"
        if not cue.startswith("Определите" if interpretation else "Образуйте"):
            errors.append(f"{identity}: cue changes its formation/interpretation operation")
        if JAPANESE.findall(en) != JAPANESE.findall(cue):
            errors.append(f"{identity}: Japanese bases, readings, alternatives or endings differ")
        requirements = []
        if interpretation:
            labels = [o["label"] for o in original["options"]]
            if any(label not in cue for label in labels):
                errors.append(f"{identity}: category label missing")
            rate, around = cue.find("割合"), cue.find("近く")
            if (rate < 0 or around <= rate or not re.search(r"единиц", cue[rate:around], re.I)
                    or not re.search(r"приблиз|около|рядом|близ", cue[around:], re.I)):
                errors.append(f"{identity}: category definitions lose rate versus approximation")
        else:
            if any(answer in cue for answer in original.get("acceptedAnswers", [])):
                errors.append(f"{identity}: formation cue discloses a complete accepted answer")
            if "plain past" in en:
                requirements.extend(("прост", r"\bпрошедш"))
                if re.search("непрошедш", cue, re.I):
                    errors.append(f"{identity}: plain past became nonpast")
            if "Make a noun" in en:
                requirements.append("существительн")
            if "fixed phrase used to condemn" in en:
                requirements.extend(("устойчив|фиксир|закрепл", "осужд"))
        errors.extend(f"{identity}: cue loses source requirement {rule}"
                      for rule in requirements if not re.search(rule, cue, re.I))
    if REUSE["partitions"](source["exercises"]) != REUSE["partitions"](russian["exercises"]):
        errors.append("cue partition membership differs from source")
    return errors


def article_errors(source, russian, present):
    source, russian = source.replace("\r\n", "\n"), russian.replace("\r\n", "\n")
    urls = [match[1] for match in LINK.findall(source)]
    actual = [match[1] for match in LINK.findall(russian)]
    errors = []
    visible = lambda text: LINK.sub(lambda match: match[1], text)
    if JAPANESE.findall(visible(source)) != JAPANESE.findall(visible(russian)):
        errors.append("article visible Japanese text differs")
    if not RUSSIAN.search(visible(russian)):
        errors.append("article has no Russian text")
    if re.findall(r"^(#+) ", source, re.M) != re.findall(r"^(#+) ", russian, re.M):
        errors.append("article heading hierarchy differs")
    if actual != [url for url in urls if url not in OMITTED_ARTICLES]:
        errors.append("article ordered links differ after registered omissions")
    for url, count in OMITTED_ARTICLES.items():
        if urls.count(url) != count:
            errors.append(f"{url}: omitted occurrence count differs")
        if posixpath.normpath("articles/" + url) in present:
            errors.append(f"{url}: omitted target is now available")
    for url in actual:
        if not url.startswith(("https://", "#")) and posixpath.normpath("articles/" + url.split("#", 1)[0]) not in present:
            errors.append(f"{url}: retained target is unavailable")
    return errors


def owner_errors(path, source, base, final):
    if path != OWNER:
        return [f"{path}: unknown W55 owner"]
    errors, reversed_bytes = [], final
    for phrase in PHRASES:
        wrapper = f"[{phrase}]({TARGET})".encode()
        if base.count(phrase.encode()) != 1 or final.count(wrapper) != 1:
            errors.append("expected one exact wrapper for each baseline phrase")
        reversed_bytes = reversed_bytes.replace(wrapper, phrase.encode())
    for name, raw in (("source", source), ("Russian", final)):
        if sum(url.split("#", 1)[0] == TARGET for _, url in LINK.findall(raw.decode())) != 2:
            errors.append(f"{name}: expected exactly two target links, including the multiline label")
    if reversed_bytes != base:
        errors.append("removing only the two wrappers does not restore the exact baseline bytes")
    return errors


def check_set(path, source, russian, changes, available, registry=None):
    adjusted, errors = adjusted_source(path, source, changes, available)
    errors.extend(REUSE["projection_errors"](adjusted, russian))
    errors.extend(cue_problems(path, source, russian))
    if registry is not None:
        errors.extend(REUSE["accepted_cue_errors"](russian, registry))
    for exercise in russian["exercises"]:
        errors.extend(f"{exercise['id']}: {problem}"
                      for problem in COMMON["vocabulary_problems"](exercise, COMMON["ROOT"]))
        if any("word" in span for span in exercise.get("vocabulary", {}).get("spans", [])):
            errors.append(f"{exercise['id']}: word links are outside W55")
        expected = GLOSS_SPANS.get(exercise["id"])
        if expected is not None and expected not in exercise.get("vocabulary", {}).get("spans", []):
            errors.append(f"{exercise['id']}: occurrence-specific reviewed gloss or retained span differs")
    before = COMMON["canonical"](COMMON["projection"](adjusted, (), []))
    after = COMMON["canonical"](COMMON["projection"](russian, (), []))
    partitions = REUSE["partitions"](russian["exercises"])
    return {
        "sourceProjectionSha256": sha256(before).hexdigest(),
        "russianProjectionSha256": sha256(after).hexdigest(),
        "exercises": len(russian["exercises"]),
        "spans": sum(len(e.get("vocabulary", {}).get("spans", [])) for e in russian["exercises"]),
        "wordLinks": sum("word" in span for e in russian["exercises"]
                         for span in e.get("vocabulary", {}).get("spans", [])),
        "acceptedAnswers": sum(len(e["acceptedAnswers"]) for e in russian["exercises"]),
        "ordinaryOptions": sum(len(e["options"]) for e in russian["exercises"]),
        "extraCorrectOptions": sum(len(e.get("additionalCorrectOptions", [])) for e in russian["exercises"]),
        "cuePartitions": len(partitions), "singletons": sorted(next(iter(p)) for p in partitions if len(p) == 1),
        "reviewedCueRegistryChecked": registry is not None,
        "keptNext": [f"{g['id']}->{n['groupId']}" for g in russian["introductionGroups"] for n in g.get("next", [])],
    }, errors


def outside_scope(changed):
    support = {*RUNTIME, TRACKING, "manifest.json", "docs/translation-progress.json",
               "docs/grammar-vocabulary-review.json", "tools/test_w55_closure.py"}
    return sorted(p for p in changed if p not in support
                  and not re.fullmatch(r"docs/translation-batches/w55-[a-z0-9-]+\.(?:py|json|md)", p))


def omission_counts(records):
    result = {}
    for field in ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings"):
        sizes = [sum(len(values) for values in row.get(field, {}).values())
                 if field == "omittedQuizReadings" else len(row.get(field, []))
                 for row in records]
        result[field] = [sum(sizes), sum(size > 0 for size in sizes)]
    return result


def ledger_errors(old, new, inputs):
    errors = []
    old_paths = [row["path"] for row in old["records"]]
    if any(p in old_paths for p in NEW) or [r["path"] for r in new["records"]] != old_paths + list(NEW):
        errors.append("tracking must retain row order and append only the two new objects")
    else:
        for prior, current in zip(old["records"], new["records"]):
            path = prior["path"]
            if path != OWNER:
                if prior != current:
                    errors.append(f"{path}: unrelated tracking record changed")
                continue
            mutable = {"adaptations", "reviewEvidence", "omittedOptionalLinks",
                       "ruRawSha256", "ruGitRawSha256", "ruSha256"}
            if {k: v for k, v in prior.items() if k not in mutable} != {
                    k: v for k, v in current.items() if k not in mutable}:
                errors.append(f"{path}: prior source binding or metadata changed")
            for field in ("adaptations", "reviewEvidence"):
                before, after = prior.get(field, []), current.get(field, [])
                if after[:len(before)] != before or len(after) <= len(before):
                    errors.append(f"{path}: historical {field} must be preserved and extended")
    if {k: v for k, v in old.items() if k != "records"} != {k: v for k, v in new.items() if k != "records"}:
        errors.append("tracking envelope changed")
    for path, (source, russian, omissions) in inputs.items():
        rows = [row for row in new["records"] if row["path"] == path]
        if len(rows) != 1:
            errors.append(f"{path}: expected one tracking record")
            continue
        row = rows[0]
        expected = {"coverage": "complete", "reviewStatus": "accepted",
                    "ruRawSha256": sha256(russian).hexdigest(), "ruGitRawSha256": sha256(russian).hexdigest(),
                    "ruSha256": sha256(russian.replace(b"\r\n", b"\n")).hexdigest()}
        if path in NEW:
            expected.update(sourceCommit=SOURCE, sourceRawSha256=sha256(source).hexdigest(),
                            sourceSha256=sha256(source.replace(b"\r\n", b"\n")).hexdigest())
        errors.extend(f"{path}: incorrect tracking {key}" for key, value in expected.items() if row.get(key) != value)
        if row.get("omittedOptionalLinks", []) != omissions or ACCEPTED not in row.get("reviewEvidence", []):
            errors.append(f"{path}: incorrect omissions or missing acceptance evidence")
    return errors


def acceptance_errors(receipt, records):
    errors, accepted = [], receipt.get("records", {})
    if set(accepted) != set(records):
        errors.append("acceptance must cover exactly the three runtime files")
    fields = ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruRawSha256", "ruGitRawSha256",
              "ruSha256", "baseReviewedRawSha256", "omittedOptionalLinks")
    errors.extend(f"{p}: acceptance {key} differs from current source/learner/baseline bytes"
                  for p, row in records.items() for key in fields
                  if key in row and accepted.get(p, {}).get(key) != row[key])
    return errors


def provenance_errors(receipt, cue_review, artifacts, reviewed, russian, pin):
    if pin is None:
        return ["independent learner delivery has not yet been pinned for adoption"]
    errors = []
    for key, value in {"status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE,
                       "cueReview": CUES, "reviewedRevision": pin["revision"], "reviewedTree": pin["tree"]}.items():
        if receipt.get(key) != value:
            errors.append(f"acceptance {key} differs from independent delivery")
    evidence, proposal = receipt.get("reviewEvidence") or [], receipt.get("proposal") or {}
    if not evidence:
        errors.append("acceptance requires committed review evidence")
    errors.extend(f"acceptance evidence {p!r} is not committed"
                  for p in (*evidence, receipt.get("controllerResolution"), proposal.get("path")) if p not in artifacts)
    raw = artifacts.get(proposal.get("path"))
    if raw is not None:
        if len(raw) != proposal.get("rawBytes") or sha256(raw).hexdigest() != proposal.get("rawSha256"):
            errors.append("acceptance proposal bytes differ from its size/hash")
        if sha256(raw).hexdigest() != pin.get("proposalSha256") or json.loads(raw).get("reviewer") != pin.get("reviewer"):
            errors.append("proposal differs from independently delivered bytes or reviewer")
    if (reviewed.get("revision") != pin["revision"] or reviewed.get("tree") != pin["tree"]
            or not reviewed.get("ancestor")):
        errors.append("reviewed commit/tree must match the independent pin and be an ancestor")
    if reviewed.get("files") != russian:
        errors.append("candidate learner bytes differ from the review snapshot")
    if cue_review is None:
        return errors + ["missing independent cue registry provenance"]
    attribution = {"reviewer": pin["reviewer"], "reviewedRevision": pin["revision"], "reviewedTree": pin["tree"]}
    if not pin.get("reviewer") or any(cue_review.get(k) != v for k, v in attribution.items()):
        errors.append("cue review attribution differs from independent reviewer/revision/tree")
    cue_evidence = cue_review.get("reviewEvidence") or []
    errors.extend(f"cue review evidence {p!r} is not committed" for p in cue_evidence if p not in artifacts)
    derived = cue_review.get("derivedFrom") or {}
    path = derived.get("path")
    if path not in artifacts or path not in cue_evidence:
        return errors + ["cue review must derive from the committed reviewer registry in its evidence"]
    raw = artifacts[path]
    if derived.get("rawSha256") != pin["cueRegistrySha256"] or sha256(raw).hexdigest() != pin["cueRegistrySha256"]:
        errors.append("derived registry differs from independently delivered bytes")
    registry = json.loads(raw)
    if any(registry.get(k) != v for k, v in attribution.items()):
        errors.append("derived registry itself has incorrect reviewer/revision/tree attribution")
    if registry.get("sets") != cue_review.get("sets"):
        errors.append("cue partitions differ from independent registry")
    return errors


def scope_snapshot(revision):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    present = set(filter(None, git("ls-tree", "-r", "--name-only", "-z", revision).decode().split("\0")))
    result = {"revision": revision, "source": SOURCE, "records": {}, "errors": [], "verifiedLedger": False}
    errors = result["errors"]
    if SCOPE not in present:
        errors.append("missing W55 scope")
        return result, None, present, {}, {}
    scope = json.loads(git("show", f"{revision}:{SCOPE}"))
    base = scope.get("publicationBaselineCommit") or scope.get("authoringBaselineCommit")
    if not base or git("rev-parse", "--verify", base + "^{commit}").decode().strip() != base:
        errors.append("baseline must be an immutable full commit")
        return result, scope, present, {}, {}
    result.update(base=base, publicationBaselineRecorded=bool(scope.get("publicationBaselineCommit")))
    if (git("merge-base", BASE, base).decode().strip() != BASE
            or git("merge-base", base, revision).decode().strip() != base):
        errors.append("baseline must descend from intake main and be an ancestor of candidate")
    if scope.get("sourceCommit") != SOURCE or scope.get("intakeBaselineCommit") != BASE or scope.get("runtimePaths") != list(RUNTIME):
        errors.append("scope changed source, intake baseline or three-path ownership")
    for field, count in (("w50RuntimePaths", 100), ("w52RuntimePaths", 100),
                         ("w53RuntimePaths", 7), ("formalNounCardReservation", 20)):
        values = scope.get(field, [])
        if len(values) != count or len(set(values)) != count or set(values) & set(RUNTIME):
            errors.append(f"{field}: captured lane inventory is incomplete, duplicated or overlapping")
    base_paths = set(git("ls-tree", "-r", "--name-only", "-z", base).decode().split("\0"))
    errors.extend(f"{p}: new object already exists at baseline" for p in NEW if p in base_paths)
    if OWNER not in base_paths:
        errors.append("baseline owner is missing")
        return result, scope, present, {}, {}
    source = {p: git("show", f"{SOURCE}:{p}") for p in RUNTIME}
    prior = {OWNER: git("show", f"{base}:{OWNER}")}
    for path, raw in source.items():
        binding = scope.get("sourceBindings", {}).get(path, {})
        if (binding.get("gitBlob") != git("rev-parse", f"{SOURCE}:{path}").decode().strip()
                or binding.get("rawSha256") != sha256(raw).hexdigest()
                or binding.get("lfSha256") != sha256(raw.replace(b"\r\n", b"\n")).hexdigest()):
            errors.append(f"{path}: immutable source binding differs")
    if scope.get("ownerBindings", {}).get(OWNER, {}).get("ruRawSha256") != sha256(prior[OWNER]).hexdigest():
        errors.append("baseline owner bytes changed; re-freeze and review needed")
    data = json.loads(source[SET])
    partitions = REUSE["partitions"](data["exercises"])
    counts = {
        "exercises": len(data["exercises"]),
        "spans": sum(len(e["vocabulary"]["spans"]) for e in data["exercises"]),
        "constructions": len(data["constructions"]), "relationships": len(data["relationships"]),
        "groups": len(data["introductionGroups"]), "cuePartitions": len(partitions),
        "singletons": sum(len(p) == 1 for p in partitions),
        "acceptedAnswers": sum(len(e["acceptedAnswers"]) for e in data["exercises"]),
        "ordinaryOptions": sum(len(e["options"]) for e in data["exercises"]),
        "extraCorrectOptions": sum(len(e.get("additionalCorrectOptions", [])) for e in data["exercises"]),
        "next": sum(len(g.get("next", [])) for g in data["introductionGroups"]),
    }
    result["sourceCounts"] = counts
    if scope.get("sourceCounts") != counts:
        errors.append("frozen source counts differ from immutable bytes")
    actual_cues = {}
    for exercise in data["exercises"]:
        actual_cues.setdefault(exercise["translation"], []).append(exercise["id"])
    if scope.get("cuePartitions") != [{"sourceCue": cue, "exerciseIds": ids} for cue, ids in actual_cues.items()]:
        errors.append("frozen exact source cue partitions differ")
    return result, scope, present, source, prior


def snapshot(revision, ledger=False, preflight=False):
    result, scope, present, source, prior = scope_snapshot(revision)
    errors = result["errors"]
    if errors or preflight:
        return result
    revision, base = result["revision"], result["base"]
    errors.extend(f"{p}: missing W55 file" for p in (*RUNTIME, CHANGES) if p not in present)
    if errors:
        return result
    russian = {p: git("show", f"{revision}:{p}") for p in RUNTIME}
    changes = json.loads(git("show", f"{revision}:{CHANGES}"))
    errors.extend(span_change_errors(changes, ledger))
    cue_review = json.loads(git("show", f"{revision}:{CUES}")) if CUES in present else None
    registry = cue_review.get("sets", {}).get(SET) if cue_review else None
    if ledger and registry is None:
        errors.append("adoption requires the independently reviewed exact cue registry")
    available = COMMON["groups_at"](revision, present)
    record, findings = check_set(SET, json.loads(source[SET]), json.loads(russian[SET]),
                                 changes.get(SET, []), available, registry)
    result["records"][SET] = record
    errors.extend(findings)
    errors.extend(article_errors(source[ARTICLE].decode(), russian[ARTICLE].decode(), present))
    errors.extend(owner_errors(OWNER, source[OWNER], prior[OWNER], russian[OWNER]))
    for path in RUNTIME:
        result["records"].setdefault(path, {}).update(
            sourceRawSha256=sha256(source[path]).hexdigest(), ruRawSha256=sha256(russian[path]).hexdigest())
    changed = git("diff", "--no-renames", "--name-only", "-z", base, revision).decode().split("\0")
    errors.extend(f"{p}: outside W55 scope" for p in outside_scope(filter(None, changed)))
    if not ledger:
        return result
    if not result["publicationBaselineRecorded"]:
        errors.append("adoption requires the actual main publication baseline")
        return result
    old = json.loads(git("show", f"{base}:{TRACKING}"))
    new = json.loads(git("show", f"{revision}:{TRACKING}"))
    before, after = omission_counts(old["records"]), omission_counts(new["records"])
    result["omissions"] = {
        field: {"before": before[field], "after": after[field],
                "delta": [a - b for a, b in zip(after[field], before[field])]}
        for field in before
    }
    old_rows = {row["path"]: row for row in old["records"]}
    omissions = {SET: [], ARTICLE: sorted(OMITTED_ARTICLES),
                 OWNER: [url for url in old_rows[OWNER].get("omittedOptionalLinks", []) if url != TARGET]}
    errors.extend(ledger_errors(old, new, {p: (source[p], russian[p], omissions[p]) for p in RUNTIME}))
    if ACCEPTED not in present:
        errors.append("missing learner acceptance receipt")
        return result
    receipt = json.loads(git("show", f"{revision}:{ACCEPTED}"))
    bindings = {}
    for path in RUNTIME:
        previous_source = ({key: old_rows[path][key] for key in ("sourceCommit", "sourceRawSha256", "sourceSha256")}
                           if path == OWNER else {
                               "sourceCommit": SOURCE, "sourceRawSha256": sha256(source[path]).hexdigest(),
                               "sourceSha256": sha256(source[path].replace(b"\r\n", b"\n")).hexdigest()})
        bindings[path] = {
            **previous_source, "ruRawSha256": sha256(russian[path]).hexdigest(),
            "ruGitRawSha256": sha256(russian[path]).hexdigest(),
            "ruSha256": sha256(russian[path].replace(b"\r\n", b"\n")).hexdigest(),
            "baseReviewedRawSha256": sha256(prior[path]).hexdigest() if path in prior else None,
            "omittedOptionalLinks": omissions[path],
        }
    errors.extend(acceptance_errors(receipt, bindings))
    evidence = [*(receipt.get("reviewEvidence") or []), receipt.get("controllerResolution"),
                (receipt.get("proposal") or {}).get("path")]
    if cue_review:
        evidence.extend(cue_review.get("reviewEvidence") or [])
        evidence.append((cue_review.get("derivedFrom") or {}).get("path"))
    artifacts = {p: git("show", f"{revision}:{p}") for p in evidence if p in present}
    reviewed = {}
    if REVIEW_PIN:
        pin = REVIEW_PIN["revision"]
        try:
            reviewed = {"revision": git("rev-parse", "--verify", f"{pin}^{{commit}}").decode().strip(),
                        "tree": git("rev-parse", "--verify", f"{pin}^{{tree}}").decode().strip(),
                        "ancestor": git("merge-base", pin, revision).decode().strip() == pin,
                        "files": {p: git("show", f"{pin}:{p}") for p in RUNTIME}}
        except subprocess.CalledProcessError as exc:
            errors.append(f"independent review snapshot cannot be read: git exit {exc.returncode}")
    errors.extend(provenance_errors(receipt, cue_review, artifacts, reviewed, russian, REVIEW_PIN))
    result["verifiedLedger"] = not errors
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--preflight", action="store_true")
    modes.add_argument("--ledger", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    result = snapshot(args.revision, args.ledger, args.preflight)
    if args.output:
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"revision": result["revision"], "errors": result["errors"],
                      "sourceCounts": result.get("sourceCounts"), "verifiedLedger": result["verifiedLedger"]},
                     ensure_ascii=False))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
