"""Check W47 immutable projections and exact review bindings, not semantic acceptance."""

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


BASE = "b52f7cf29d4d0683980011c385aaad55db207c97"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
W45_REVIEWED = "e5443e42fa3193b6b44cd7ed3ed70bc1377fb2b9"
ARTICLES = ("articles/japanese-requests-permission-and-rules.md", "articles/ability-and-perception.md")
SETS = ("grammar/n5-requests-rules.json", "grammar/ability-perception.json")
NEW = ARTICLES + SETS
WRAPPERS = {
    "articles/benefactive-actions.md": (
        ("просьб и правил", "japanese-requests-permission-and-rules.md", 1),
        ("способности и возможности", "ability-and-perception.md", 1),
    ),
    "articles/japanese-actions-states-and-time.md": (
        ("Отрицательные просьбы", "japanese-requests-permission-and-rules.md", 1),
    ),
    "articles/ease-methods-and-descriptive-forms.md": (
        ("способности и восприятия", "ability-and-perception.md", 1),
    ),
    "articles/japanese-verb-foundations.md": (
        ("Просьбы, разрешение и правила", "japanese-requests-permission-and-rules.md", 1),
        ("Возможность, доступность и восприятие", "ability-and-perception.md", 1),
    ),
}
POST_W45 = ("articles/benefactive-actions.md", "articles/japanese-actions-states-and-time.md")
OLD_SET = "grammar/n5-adjective-foundations.json"
OWNERS = (*WRAPPERS, OLD_SET)
RESTORED_NEXT = {"n5-adjective-foundations-forms": "n5-requests-rules-acceptability"}
TRACKING = "docs/translation-tracking.json"
SCOPE = "docs/translation-batches/w47-grammar-scope.json"
CHANGES = "docs/translation-batches/w47-span-changes.json"
CUES = "docs/translation-batches/w47-cue-review.json"
ACCEPTED = "docs/translation-batches/w47-grammar-reviewed-source.json"
DROPPED_NEXT = {
    SETS[0]: {"n5-requests-rules-messages": ((0, "n5-existing-advice"),)},
    SETS[1]: {
        "ability-perception-polarity": ((1, "n4-existing-ability-habit-change"), (2, "n4-existing-you-goals")),
        "ability-perception-basis": ((0, "n4-existing-ability-experience"),),
    },
}
OMITTED_ARTICLES = {
    ARTICLES[0]: {
        "honorifics-humble-and-polite-language.md#courteous-requests-who-will-do-the-action": 1,
        "only-and-unexpected-inclusion.md": 1,
        "koto-wake-and-formal-nouns.md#ほうがいい-recommend-doing-or-not-doing": 1,
        "necessity-advice-and-instructions.md": 1,
        "koto-wake-and-formal-nouns.md#ほか-exclusion-and-no-other-option": 1,
    },
    ARTICLES[1]: {
        "passive-and-affected-participants.md#shared-られる-passive-or-potential": 1,
        "adverbs-with-negative-endings.md#とてもない-there-is-no-way": 1,
        "koto-wake-and-formal-nouns.md": 2,
        "desire-actions-and-outcomes.md": 1,
    },
}
SPAN_EXCEPTIONS = {
    SETS[1]: (
        ("ability-perception-swim-training", "remove", 5, 8, "習った"),
        ("ability-perception-play-training", "remove", 4, 6, "練習"),
        ("ability-perception-room-reservation", "remove", 2, 4, "予約"),
        ("ability-perception-airport-ticket", "remove", 2, 4, "切符"),
        ("ability-perception-recording-machine", "remove", 2, 4, "機械"),
        ("transfer-piano-training", "remove", 14, 16, "練習"),
        ("transfer-piano-training", "remove", 17, 20, "続けた"),
        ("transfer-road-access", "remove", 12, 15, "新しい"),
        ("transfer-road-access", "remove", 15, 16, "道"),
        ("transfer-road-access", "remove", 17, 20, "できた"),
    ),
}
# Pin only independently delivered acceptance; intake pointers authorize no exceptions.
REVIEW_PIN = {
    "revision": "d96a019756ffe154d33a52aa62ef58977ebdd6f1",
    "tree": "5a4175854b534a1544b430741ae75ded04002493",
    "proposalSha256": "98aa86bb3e4f153833c4f78893b10c776785e686b05855c9d56f124fd02785f0",
    "cueRegistrySha256": "82c777a1c2453477e0e32b1240c0bb4425b90f5ce6357d2feee225e4ae136101",
}
JAPANESE = re.compile(r"[ぁ-ゖァ-ヺ一-龯々〆ー]+")
RUSSIAN = re.compile("[А-Яа-яЁё]")
LINK = re.compile(r"(?<!!)\[[^]\n]*\]\(([^()\s]+)\)")

REUSE = runpy.run_path(str(Path(__file__).with_name("w39-closure-check.py")))
COMMON = REUSE["COMMON"]
git = REUSE["git"]
projection_errors = REUSE["projection_errors"]
accepted_cue_errors = REUSE["accepted_cue_errors"]


def adjusted_source(path, source, changes, available):
    adjusted, errors = deepcopy(source), []
    if path not in SETS:
        return adjusted, [f"{path}: unknown W47 set"]
    COMMON["apply_changes"](adjusted, changes, errors)
    groups = {g["id"]: g for g in adjusted.get("introductionGroups", [])}
    errors.extend(f"{identity}: registered next owner is missing"
                  for identity in DROPPED_NEXT[path] if identity not in groups)
    for group in groups.values():
        drops = DROPPED_NEXT[path].get(group["id"], ())
        targets = {target for _, target in drops}
        entries = group.get("next", [])
        if [(i, n["groupId"]) for i, n in enumerate(entries) if n["groupId"] in targets] != list(drops):
            errors.append(f"{group['id']}: registered next omissions differ in source index or target")
        errors.extend(f"{group['id']}: omitted target {target} is now available"
                      for target in targets if target in available)
        kept = [n for n in entries if n["groupId"] not in targets]
        if "next" in group:
            group["next"] = kept
        errors.extend(f"{group['id']}: kept target {n['groupId']} is unavailable"
                      for n in kept if n["groupId"] not in available)
    return adjusted, errors


def span_change_errors(changes, final):
    errors = []
    for path in sorted(set(changes) | set(SPAN_EXCEPTIONS)):
        actual = Counter((c.get("exerciseId"), c.get("op"), c.get("span", {}).get("start"),
                          c.get("span", {}).get("end"), c.get("span", {}).get("text"))
                         for c in changes.get(path, []))
        allowed = Counter(SPAN_EXCEPTIONS.get(path, ()))
        if path not in SETS or actual - allowed:
            errors.append(f"{path}: unregistered span change")
        if final and actual != allowed:
            errors.append(f"{path}: reviewed span exceptions are not exactly recorded")
    return errors


def cue_problems(path, source, russian):
    errors, originals = [], {e["id"]: e for e in source["exercises"]}
    if path not in SETS:
        return [f"{path}: unknown cue set"]
    for exercise in russian["exercises"]:
        identity, cue = exercise["id"], exercise["translation"]
        original = originals.get(identity)
        if original is None:
            errors.append(f"{identity}: unknown cue owner")
            continue
        relation, en = original["relationship"], original["translation"]
        reverse = en.startswith("Recover the underlying")
        if path == SETS[0]:
            prefix = {"messages": "Образуйте", "acceptability": "Образуйте",
                      "contractions": "Определите", "register": "Определите"}.get(relation)
        else:
            prefix = {"formation": "Восстановите" if reverse else "Образуйте", "polarity": "Образуйте",
                      "basis": "Определите", "perception": "Определите", "sensory": "Соберите"}.get(relation)
        if prefix is None or not cue.startswith(prefix):
            errors.append(f"{identity}: cue changes its registered formation/recovery/interpretation/assembly operation")
        if JAPANESE.findall(en) != JAPANESE.findall(cue):
            errors.append(f"{identity}: Japanese bases, readings, frames, labels or order differ")
        if prefix == "Определите" and any(o["label"] not in cue for o in original["options"]):
            errors.append(f"{identity}: interpretation cue omits a response label")
        requirements = []
        if path == SETS[0]:
            if relation in ("messages", "acceptability"):
                requirements.append(r"вс[юёе].*(?:групп|фраз|сказуем)|цел.*(?:групп|фраз|сказуем)|полност")
            if relation == "acceptability":
                requirements.extend((r"\bпрост", r"(?:без|не добавля|не став).*です"))
            if relation == "contractions":
                requirements.append(r"полн|целик|целое")
                if "standalone" in en:
                    requirements.append("самостоятельн")
            if relation == "register":
                requirements.append(r"не (?:рекомендац|совет|призыв)")
        elif reverse:
            requirements.extend(("словарн", "исходн|основн",
                                 r"(?:убер|убра|сним|удал).*(?:возможност|потенциал)",
                                 "вежлив", "недостаточно|не только|не просто"))
        elif relation in ("formation", "polarity", "sensory"):
            if "affirmative" in en:
                requirements.append("утвердительн")
            if "negative" in en:
                requirements.append("отрицательн")
            requirements.append("непрошед" if "nonpast" in en else r"\bпрошед")
            if relation == "sensory":
                requirements.extend(("частиц", "вежлив", r"не замен"))
            else:
                requirements.extend((r"\bпрост", "несокращ|полную|полной", "стандартн|нормативн",
                                     r"(?:без|не добавля).*частиц", r"(?:без|не добавля).*объяснен"))
        elif relation == "basis":
            requirements.append("сосуществ|сочета|одноврем|также|тоже")
            if "FINAL" in en:
                requirements.append("последн")
        elif relation == "perception":
            requirements.extend(("указанн|названн|данн", r"не вс[её]|не.*вс[её].*ситуац"))
        errors.extend(f"{identity}: cue loses source operation constraint {term}"
                      for term in requirements if not re.search(term, cue, re.IGNORECASE))
    return errors


def article_errors(path, source, russian, present):
    if path not in ARTICLES:
        return [f"{path}: unknown W47 article"]
    errors, urls = [], LINK.findall(source)
    omissions = OMITTED_ARTICLES[path]
    visible = lambda text: LINK.sub(lambda m: m.group(0).split("](", 1)[0][1:], text)
    if JAPANESE.findall(visible(source)) != JAPANESE.findall(visible(russian)):
        errors.append("article visible Japanese text differs")
    if not RUSSIAN.search(visible(russian)):
        errors.append("article has no Russian text")
    if re.findall(r"^(#+) ", source, re.MULTILINE) != re.findall(r"^(#+) ", russian, re.MULTILINE):
        errors.append("article heading hierarchy differs")
    if LINK.findall(russian) != [url for url in urls if url not in omissions]:
        errors.append("article ordered links differ after registered omissions")
    for url, count in omissions.items():
        if urls.count(url) != count:
            errors.append(f"{url}: omitted occurrence count differs")
        if posixpath.normpath("articles/" + url.split("#", 1)[0]) in present:
            errors.append(f"{url}: omitted target is available")
    for url in LINK.findall(russian):
        if not url.startswith(("https://", "#")) and posixpath.normpath("articles/" + url.split("#", 1)[0]) not in present:
            errors.append(f"{url}: retained target is unavailable")
    return errors


def owner_errors(path, source, base, final):
    if path in WRAPPERS:
        reversed_bytes, errors = final, []
        for label, target, count in WRAPPERS[path]:
            wrapper = f"[{label}]({target})".encode()
            if final.count(wrapper) != count:
                errors.append(f"{target}: restored wrapper count differs")
            reversed_bytes = reversed_bytes.replace(wrapper, label.encode())
        if reversed_bytes != base:
            errors.append("removing only the registered wrappers does not restore the exact prior bytes")
        return errors
    if path == OLD_SET:
        return REUSE["REUSE"]["restored_set_bytes_errors"](json.loads(source), base, final, RESTORED_NEXT)
    return [f"{path}: unknown owner"]


def post_w45_errors(prior, russian, publication_baseline):
    stage = "published W45 baseline" if publication_baseline else "accepted W45 authoring baseline"
    return [f"{p}: {stage}: {problem}" for p in POST_W45
            for problem in owner_errors(p, b"", prior[p], russian[p])]


def w45_baseline_comparison(accepted, prior):
    return {p: {
        "acceptedRawSha256": sha256(accepted[p]).hexdigest(),
        "baselineRawSha256": sha256(prior[p]).hexdigest(),
        "rawEqual": accepted[p] == prior[p],
    } for p in POST_W45}


def check_set(path, source, russian, changes, available, registry=None):
    adjusted, errors = adjusted_source(path, source, changes, available)
    errors.extend(projection_errors(adjusted, russian))
    errors.extend(cue_problems(path, source, russian))
    if registry is not None:
        errors.extend(accepted_cue_errors(russian, registry))
    for exercise in russian["exercises"]:
        errors.extend(f"{exercise['id']}: {problem}"
                      for problem in COMMON["vocabulary_problems"](exercise, COMMON["ROOT"]))
        if any("word" in span for span in exercise["vocabulary"]["spans"]):
            errors.append(f"{exercise['id']}: word link is outside W47")
    before = COMMON["canonical"](COMMON["projection"](adjusted, (), []))
    after = COMMON["canonical"](COMMON["projection"](russian, (), []))
    partitions = REUSE["partitions"](russian["exercises"])
    return {
        "sourceProjectionSha256": sha256(before).hexdigest(), "russianProjectionSha256": sha256(after).hexdigest(),
        "exercises": len(russian["exercises"]),
        "spans": sum(len(e["vocabulary"]["spans"]) for e in russian["exercises"]),
        "wordLinks": sum("word" in s for e in russian["exercises"] for s in e["vocabulary"]["spans"]),
        "acceptedAnswers": sum(len(e["acceptedAnswers"]) for e in russian["exercises"]),
        "ordinaryOptions": sum(len(e["options"]) for e in russian["exercises"]),
        "extraCorrectOptions": sum(len(e.get("additionalCorrectOptions", [])) for e in russian["exercises"]),
        "cuePartitions": len(partitions),
        "singletons": sorted(next(iter(p)) for p in partitions if len(p) == 1),
        "reviewedCueRegistryChecked": registry is not None,
        "keptNext": [f"{g['id']}->{n['groupId']}" for g in russian["introductionGroups"] for n in g.get("next", [])],
    }, errors


def outside_scope(changed):
    support = {*NEW, *OWNERS, TRACKING, "manifest.json", "docs/translation-progress.json",
               "docs/grammar-vocabulary-review.json", "tools/test_w47_closure.py"}
    return sorted(p for p in changed if p not in support
                  and not re.fullmatch(r"docs/translation-batches/w47-[a-z0-9-]+\.(?:py|json|md)", p))


def ledger_errors(old, new, inputs):
    errors = []
    old_paths = [r["path"] for r in old["records"]]
    if any(p in old_paths for p in NEW) or [r["path"] for r in new["records"]] != old_paths + list(NEW):
        errors.append("tracking must retain row order and append only the four new objects")
    else:
        for prior, current in zip(old["records"], new["records"]):
            path = prior["path"]
            if path not in OWNERS:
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
        rows = [r for r in new["records"] if r["path"] == path]
        if len(rows) != 1:
            errors.append(f"{path}: expected one tracking record")
            continue
        row = rows[0]
        expected = {
            "coverage": "complete", "reviewStatus": "accepted",
            "ruRawSha256": sha256(russian).hexdigest(), "ruGitRawSha256": sha256(russian).hexdigest(),
            "ruSha256": sha256(russian.replace(b"\r\n", b"\n")).hexdigest(),
        }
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
        errors.append("acceptance does not exactly cover all nine runtime files")
    fields = ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruRawSha256", "ruGitRawSha256",
              "ruSha256", "baseReviewedRawSha256", "omittedOptionalLinks")
    errors.extend(f"{p}: acceptance {key} differs from the current source/learner/baseline binding"
                  for p, row in records.items() for key in fields
                  if key in row and accepted.get(p, {}).get(key) != row[key])
    return errors


def provenance_errors(receipt, cue_review, artifacts, reviewed, russian, pin):
    errors = []
    if pin is None:
        return ["independent learner delivery has not yet been pinned for adoption"]
    for key, value in {"status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE,
                       "cueReview": CUES, "reviewedRevision": pin["revision"], "reviewedTree": pin["tree"]}.items():
        if receipt.get(key) != value:
            errors.append(f"acceptance {key} differs from the independent delivery")
    evidence = receipt.get("reviewEvidence") or []
    proposal = receipt.get("proposal") or {}
    if not evidence:
        errors.append("acceptance requires committed review evidence")
    errors.extend(f"acceptance evidence {p!r} is not committed"
                  for p in (*evidence, receipt.get("controllerResolution"), proposal.get("path")) if p not in artifacts)
    raw = artifacts.get(proposal.get("path"))
    if raw is not None and (len(raw) != proposal.get("rawBytes") or sha256(raw).hexdigest() != proposal.get("rawSha256")):
        errors.append("acceptance proposal bytes differ from its recorded size/hash")
    if raw is not None and sha256(raw).hexdigest() != pin.get("proposalSha256"):
        errors.append("acceptance proposal differs from the independently delivered proposal")
    if (reviewed.get("revision") != pin["revision"] or reviewed.get("tree") != pin["tree"]
            or not reviewed.get("ancestor")):
        errors.append("reviewed commit/tree must match the independent pin and be an ancestor of the candidate")
    if reviewed.get("files") != russian:
        errors.append("candidate learner bytes differ from the independent review snapshot")
    if cue_review is None:
        return errors + ["missing independent cue registry provenance"]
    if not cue_review.get("reviewer") or cue_review.get("reviewedRevision") != pin["revision"]:
        errors.append("cue review must name the independent reviewer and accepted revision")
    cue_evidence = cue_review.get("reviewEvidence") or []
    errors.extend(f"cue review evidence {p!r} is not committed" for p in cue_evidence if p not in artifacts)
    derived = cue_review.get("derivedFrom") or {}
    path = derived.get("path")
    if path not in artifacts or path not in cue_evidence:
        errors.append("cue review must derive from the committed reviewer registry named in its evidence")
    else:
        raw = artifacts[path]
        if derived.get("rawSha256") != pin["cueRegistrySha256"] or sha256(raw).hexdigest() != pin["cueRegistrySha256"]:
            errors.append("cue review does not derive from the exact independently delivered registry")
        elif json.loads(raw).get("sets") != cue_review.get("sets"):
            errors.append("cue review partitions differ from the independent registry")
    return errors


def snapshot(revision, ledger=False):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    present = set(filter(None, git("ls-tree", "-r", "--name-only", "-z", revision).decode().split("\0")))
    result = {"base": BASE, "source": SOURCE, "revision": revision, "records": {}, "errors": [],
              "verifiedLedger": False, "pendingPostW45Restorations": []}
    errors = result["errors"]
    errors.extend(f"{p}: missing W47 file" for p in (*NEW, *OWNERS, SCOPE, CHANGES) if p not in present)
    if errors:
        return result
    scope = json.loads(git("show", f"{revision}:{SCOPE}"))
    publication_base = scope.get("publicationBaselineCommit")
    base = publication_base or BASE
    result["publicationBaselineRecorded"] = bool(publication_base)
    if ledger and not publication_base:
        errors.append("adoption requires an actual post-W45-merge publication baseline")
        return result
    if git("rev-parse", "--verify", base + "^{commit}").decode().strip() != base:
        errors.append("publication baseline must be an immutable full commit ID")
    if git("merge-base", BASE, base).decode().strip() != BASE or git("merge-base", base, revision).decode().strip() != base:
        errors.append("publication baseline must include the W45 stack and be an ancestor of the candidate")
    if (scope.get("sourceCommit") != SOURCE or scope.get("authoringStackCommit") != BASE
            or scope.get("w45AcceptedRevision") != W45_REVIEWED
            or scope.get("runtimePaths") != list(NEW + OWNERS)):
        errors.append("scope changed the fixed source, stack, accepted W45 revision or runtime ownership")
    w44_paths = scope.get("w44RuntimePaths", [])
    if len(w44_paths) != 100 or len(set(w44_paths)) != 100 or set(w44_paths) & set(NEW + OWNERS):
        errors.append("W44 runtime inventory is incomplete, duplicated or overlapping")
    w45_paths = scope.get("w45RuntimePaths", [])
    if len(w45_paths) != 7 or len(set(w45_paths)) != 7 or set(w45_paths) & set(NEW + OWNERS) != set(POST_W45):
        errors.append("W45 intersection must be exactly the two sequential owner restorations")
    result["publicationBaseline"] = base
    base_paths = set(git("ls-tree", "-r", "--name-only", "-z", base).decode().split("\0"))
    errors.extend(f"{p}: new object exists at baseline" for p in NEW if p in base_paths)
    source = {p: git("show", f"{SOURCE}:{p}") for p in NEW + OWNERS}
    russian = {p: git("show", f"{revision}:{p}") for p in NEW + OWNERS}
    prior = {p: git("show", f"{base}:{p}") for p in OWNERS}
    accepted_w45 = {p: git("show", f"{W45_REVIEWED}:{p}") for p in POST_W45}
    result["w45AcceptedRevision"] = W45_REVIEWED
    result["w45OwnerBaselineComparison"] = w45_baseline_comparison(accepted_w45, prior)
    if not publication_base:
        errors.extend(f"{p}: authoring baseline differs from W45's accepted owner bytes"
                      for p, comparison in result["w45OwnerBaselineComparison"].items()
                      if not comparison["rawEqual"])
    for p in NEW + OWNERS:
        binding = scope.get("sourceBindings", {}).get(p, {})
        if (binding.get("gitBlob") != git("rev-parse", f"{SOURCE}:{p}").decode().strip()
                or binding.get("rawSha256") != sha256(source[p]).hexdigest()
                or binding.get("lfSha256") != sha256(source[p].replace(b"\r\n", b"\n")).hexdigest()):
            errors.append(f"{p}: scope source blob/hash binding differs")
    for p in OWNERS:
        if scope.get("ownerBindings", {}).get(p, {}).get("ruRawSha256") != sha256(prior[p]).hexdigest():
            errors.append(f"{p}: publication baseline owner bytes changed; re-freeze required")
    errors.extend(post_w45_errors(prior, russian, publication_base))
    changes = json.loads(git("show", f"{revision}:{CHANGES}"))
    errors.extend(span_change_errors(changes, ledger))
    cue_review = json.loads(git("show", f"{revision}:{CUES}")) if CUES in present else None
    if ledger and (cue_review is None or not cue_review.get("reviewer") or not cue_review.get("reviewEvidence")):
        errors.append("adoption requires an independently reviewed exact cue registry")
    available = COMMON["groups_at"](revision, present)
    for p in SETS:
        registry = cue_review.get("sets", {}).get(p) if cue_review else None
        if ledger and registry is None:
            errors.append(f"{p}: missing reviewed cue registry")
        data, findings = check_set(p, json.loads(source[p]), json.loads(russian[p]),
                                   changes.get(p, []), available, registry)
        result["records"][p] = data
        errors.extend(f"{p}: {finding}" for finding in findings)
    for p in ARTICLES:
        errors.extend(f"{p}: {finding}" for finding in article_errors(p, source[p].decode(), russian[p].decode(), present))
    for p in OWNERS:
        if p not in POST_W45:
            errors.extend(f"{p}: {finding}" for finding in owner_errors(p, source[p], prior[p], russian[p]))
    for p in NEW + OWNERS:
        result["records"].setdefault(p, {}).update(
            sourceRawSha256=sha256(source[p]).hexdigest(), ruRawSha256=sha256(russian[p]).hexdigest())
    changed = git("diff", "--no-renames", "--name-only", "-z", base, revision).decode().split("\0")
    errors.extend(f"{p}: outside W47 scope" for p in outside_scope(filter(None, changed)))
    if ledger:
        old = json.loads(git("show", f"{base}:{TRACKING}"))
        new = json.loads(git("show", f"{revision}:{TRACKING}"))
        old_rows = {r["path"]: r for r in old["records"]}
        omissions = {p: [] for p in NEW + OWNERS}
        for p in ARTICLES:
            omissions[p] = sorted({url.split("#", 1)[0] for url in OMITTED_ARTICLES[p]})
        for p in OWNERS:
            restored = {target for _, target, _ in WRAPPERS[p]} if p in WRAPPERS else set()
            omissions[p] = [url for url in old_rows[p].get("omittedOptionalLinks", []) if url not in restored]
        errors.extend(ledger_errors(old, new, {p: (source[p], russian[p], omissions[p]) for p in NEW + OWNERS}))
        if ACCEPTED not in present:
            errors.append("missing learner acceptance receipt")
        else:
            receipt = json.loads(git("show", f"{revision}:{ACCEPTED}"))
            bindings = {}
            for p in NEW + OWNERS:
                old_source = {key: old_rows[p][key] for key in ("sourceCommit", "sourceRawSha256", "sourceSha256")} if p in OWNERS else {
                    "sourceCommit": SOURCE, "sourceRawSha256": sha256(source[p]).hexdigest(),
                    "sourceSha256": sha256(source[p].replace(b"\r\n", b"\n")).hexdigest(),
                }
                bindings[p] = {
                    **old_source, "ruRawSha256": sha256(russian[p]).hexdigest(),
                    "ruGitRawSha256": sha256(russian[p]).hexdigest(),
                    "ruSha256": sha256(russian[p].replace(b"\r\n", b"\n")).hexdigest(),
                    "baseReviewedRawSha256": sha256(prior[p]).hexdigest() if p in prior else None,
                    "omittedOptionalLinks": omissions[p],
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
                    reviewed = {
                        "revision": git("rev-parse", "--verify", f"{pin}^{{commit}}").decode().strip(),
                        "tree": git("rev-parse", "--verify", f"{pin}^{{tree}}").decode().strip(),
                        "ancestor": git("merge-base", pin, revision).decode().strip() == pin,
                        "files": {p: git("show", f"{pin}:{p}") for p in NEW + OWNERS},
                    }
                except subprocess.CalledProcessError as exc:
                    errors.append(f"independent review snapshot cannot be read: git exit {exc.returncode}")
            errors.extend(provenance_errors(receipt, cue_review, artifacts, reviewed, russian, REVIEW_PIN))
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
    print(json.dumps({"revision": result["revision"], "errors": result["errors"],
                      "publicationBaselineRecorded": result.get("publicationBaselineRecorded", False),
                      "pendingPostW45Restorations": result["pendingPostW45Restorations"]}, ensure_ascii=True))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
