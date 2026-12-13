"""Check W53 immutable source, seven writes and unchanged W51 companion; not semantic acceptance."""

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
BASE = "e7f354f4b0458f535427ba46d25d01d0c92ed4f7"
PROJECTED_W51 = "45bdea08ed83cfe7a4a29add59c93e15759f9cf3"
ARTICLE = "articles/making-letting-and-being-made-to-act.md"
REUSED = "articles/volition-plans-and-goals.md"
SETS = ("grammar/causative-perspective.json", "grammar/hopes-wishes.json")
NEW = (ARTICLE, *SETS)
WRAPPERS = (
    "articles/japanese-verb-foundations.md",
    "articles/passive-and-affected-participants.md",
    "articles/sentence-composition-and-text-grammar.md",
)
NEXT_OWNER = "grammar/connected-text-grammar-intermediate.json"
OWNERS = (*WRAPPERS, NEXT_OWNER)
RUNTIME = NEW + OWNERS
REVIEWED_PATHS = (*RUNTIME, REUSED)
LABEL = "Заставить, позволить и быть вынужденным действовать"
RESTORED_NEXT = {"connected-text-grammar-intermediate-voice-in-text": "causative-perspective-causative-roles"}
DROPPED_NEXT = {SETS[0]: {"causative-perspective-causative-roles": ((1, "desire-comparisons-participants"),)}, SETS[1]: {}}
OMITTED_ARTICLES = ("desire-actions-and-outcomes.md", "giving-receiving-and-viewpoint.md", "attempts-compulsion-and-pretence.md")
TRACKING = "docs/translation-tracking.json"
SCOPE = "docs/translation-batches/w53-grammar-scope.json"
CHANGES = "docs/translation-batches/w53-span-changes.json"
CUES = "docs/translation-batches/w53-cue-review.json"
ACCEPTED = "docs/translation-batches/w53-grammar-reviewed-source.json"
SPAN_EXCEPTIONS = {
    SETS[0]: (
        ("transfer-photo-permission", "remove", 33, 37, "撮りたい"),
        ("transfer-photo-permission", "remove", 57, 59, "いい"),
    ),
}
W51_REVIEWED = "45bdea08ed83cfe7a4a29add59c93e15759f9cf3"
REVIEW_PIN = {
    "reviewer": "0c51e03c-bffe-468c-8430-e989f71fa496",
    "revision": "a302ea44983425549719ecf3bba3c460446cc161",
    "tree": "fccd8504135f9676d579299536a1195a3476ff19",
    "proposalSha256": "2cdd0cadf687138fde18e1fa8fe44fb2e54d2678e41be5617edb980f56a19ae1",
    "cueRegistrySha256": "0ecd889f7bfd085f757d6fba29017f4e5d4347d796a497f6573edd7b17aade43",
}
JAPANESE = re.compile(r"[ぁ-ゖァ-ヺ一-龯々〆ー]+")
RUSSIAN = re.compile("[А-Яа-яЁё]")
LINK = re.compile(r"(?<!!)\[[^]\n]*\]\(([^()\s]+)\)")

REUSE = runpy.run_path(str(Path(__file__).with_name("w39-closure-check.py")))
COMMON = REUSE["COMMON"]
git = REUSE["git"]
projection_errors = REUSE["projection_errors"]
accepted_cue_errors = REUSE["accepted_cue_errors"]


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
            errors.append(f"{path}: reviewed exceptions are not exactly recorded")
    return errors


def adjusted_source(path, source, changes, available):
    adjusted = deepcopy(source)
    if path not in SETS:
        return adjusted, [f"{path}: unknown W53 set"]
    errors = span_change_errors({path: changes}, False)
    COMMON["apply_changes"](adjusted, changes, errors)
    groups = {g["id"]: g for g in adjusted.get("introductionGroups", [])}
    errors.extend(f"{g}: registered next owner is missing" for g in DROPPED_NEXT[path] if g not in groups)
    for group in groups.values():
        drops = DROPPED_NEXT[path].get(group["id"], ())
        targets = {target for _, target in drops}
        entries = group.get("next", [])
        if [(i, n["groupId"]) for i, n in enumerate(entries) if n["groupId"] in targets] != list(drops):
            errors.append(f"{group['id']}: omitted next source position or target differs")
        errors.extend(f"{group['id']}: omitted target {target} is now available" for target in targets if target in available)
        if "next" in group:
            group["next"] = [n for n in entries if n["groupId"] not in targets]
        errors.extend(f"{group['id']}: kept target {n['groupId']} is unavailable"
                      for n in group.get("next", []) if n["groupId"] not in available)
    return adjusted, errors


def cue_problems(path, source, russian):
    if path not in SETS:
        return [f"{path}: unknown W53 cue set"]
    errors, originals = [], {e["id"]: e for e in source["exercises"]}
    for exercise in russian["exercises"]:
        identity, cue = exercise["id"], exercise["translation"]
        original = originals.get(identity)
        if original is None:
            errors.append(f"{identity}: unknown cue owner")
            continue
        en, relation = original["translation"], original["relationship"]
        interpretation = relation in ("causative-roles", "cp-roles", "make-let", "interpretation")
        prefix = "Определите" if interpretation else (
            "Сократите" if en.startswith("Shorten") else "Разверните" if en.startswith("Expand") else "Образуйте")
        if not cue.startswith(prefix):
            errors.append(f"{identity}: cue changes its formation/interpretation/conversion operation")
        if JAPANESE.findall(en) != JAPANESE.findall(cue):
            errors.append(f"{identity}: Japanese bases, readings, printed frames or label order differ")
        if interpretation and any(o["label"] not in cue for o in original["options"] + original.get("additionalCorrectOptions", [])):
            errors.append(f"{identity}: response label is missing")
        requirements = []
        if path == SETS[0]:
            if relation in ("causative-formation", "cp-formation"):
                requirements += [r"\bполн", "прост", r"(?<!не)прошедш", r"сохран.*рамк",
                                 r"не добавля.*аспект", "част", "частиц"]
                requirements += ["побудительно-страдатель" if relation == "cp-formation" else "побудитель"]
                requirements += ["отрицательн" if "plain negative past" in en else "утвердительн"]
            elif relation in ("causative-roles", "cp-roles"):
                requirements += ["перв", "втор", "кан"]
                if "causes or arranges" in en:
                    requirements += [r"вызыва|организ|побужда|заставля"]
                elif "performs" in en:
                    requirements += [r"выполня|соверша"]
                elif "object of" in en:
                    requirements += [r"объект|направлен"]
                if "not button order" in en:
                    requirements += [r"не .*поряд.*кноп"]
                if "FIRST introduction" in en:
                    requirements += [r"перв.*упомин", r"не[^.!?;]*последн"]
            elif relation == "make-let":
                requirements += ["вопреки", "желан", "разреш", r"запрош|прос"]
                if "physical force or anger" in en:
                    requirements += [r"не (?:утвержда|означа|подразумева)", "физическ", r"гнев|злост"]
                if "TODAY'S" in en:
                    requirements += ["сегодня", "исключен", r"не общ"]
            elif relation == "short-forms":
                requirements += ["утвердительн", "прост", r"(?<!не)прошедш", "участник",
                                 "побудительно-страдатель", r"не повтор"]
        elif relation == "hope-forms":
            requirements += ["прост", "непрошедш", "кандзи", "кан", r"окончан.*кан", r"не включ.*ответ|вне ответа"]
            if "supplied noun predicate" in en:
                requirements += ["именн", "сказуем"]
            for meaning, target in (("not rainy", "дожд"), ("not complicated", "сложн"),
                                    ("not expensive", "дорог"), ("does not oversleep", "просп")):
                if meaning in en:
                    requirements += [rf"\bне\s[^.!?;]*{target}"]
        elif relation == "prayer-forms":
            requirements += ["кандзи", "кан", r"окончан.*кан", r"сохран.*に", r"не добавля.*сказуем", "модаль"]
            if "plain nonpast" in en:
                requirements += ["прост", "непрошедш", r"перед.*напечатан"]
            if "affirmative" in en:
                requirements += ["утвердительн"]
            if "negative" in en:
                requirements += ["отрицательн"]
            if "final wish" in en:
                requirements += ["конечн"]
            if "potential is already supplied" in en:
                requirements += [r"потенциальн.*уже дан"]
        elif relation == "interpretation":
            requirements += [r"только из данн", r"не предполаг", r"не счита.*неподтвержд.*ложн"]
        errors.extend(f"{identity}: cue loses source operation constraint {term}" for term in requirements
                      if not re.search(term, cue, re.IGNORECASE))
    if REUSE["partitions"](source["exercises"]) != REUSE["partitions"](russian["exercises"]):
        errors.append("cue partition membership differs from the source")
    return errors


def article_errors(path, source, russian, present):
    if path != ARTICLE:
        return [f"{path}: unknown W53 article"]
    errors, urls = [], LINK.findall(source)
    visible = lambda text: LINK.sub(lambda m: m.group(0).split("](", 1)[0][1:], text)
    if JAPANESE.findall(visible(source)) != JAPANESE.findall(visible(russian)):
        errors.append("article visible Japanese text differs")
    if not RUSSIAN.search(visible(russian)):
        errors.append("article has no Russian text")
    if re.findall(r"^(#+) ", source, re.MULTILINE) != re.findall(r"^(#+) ", russian, re.MULTILINE):
        errors.append("article heading hierarchy differs")
    if LINK.findall(russian) != [url for url in urls if url not in OMITTED_ARTICLES]:
        errors.append("article ordered links differ after three registered omissions")
    for url in OMITTED_ARTICLES:
        if urls.count(url) != 1:
            errors.append(f"{url}: omitted occurrence count differs")
        if posixpath.normpath("articles/" + url) in present:
            errors.append(f"{url}: omitted target is available")
    for url in LINK.findall(russian):
        if not url.startswith(("https://", "#")) and posixpath.normpath("articles/" + url.split("#", 1)[0]) not in present:
            errors.append(f"{url}: retained target is unavailable")
    return errors


def owner_errors(path, source, base, final):
    if path in WRAPPERS:
        wrapper = f"[{LABEL}](making-letting-and-being-made-to-act.md)".encode()
        errors = [] if final.count(wrapper) == 1 else ["restored wrapper count differs"]
        if final.replace(wrapper, LABEL.encode()) != base:
            errors.append("removing only the wrapper does not restore the exact prior bytes")
        return errors
    if path == NEXT_OWNER:
        return REUSE["REUSE"]["restored_set_bytes_errors"](json.loads(source), base, final, RESTORED_NEXT)
    return [f"{path}: unknown W53 owner"]


def reuse_errors(accepted, baseline, candidate):
    errors = []
    if baseline != accepted:
        errors.append("published/draft companion differs from accepted W51 bytes; rebind and rereview required")
    if candidate != baseline:
        errors.append("read-only volition companion changed; optional eighth owner is not authorized")
    return errors


def outside_scope(changed):
    support = {*RUNTIME, TRACKING, "manifest.json", "docs/translation-progress.json",
               "docs/grammar-vocabulary-review.json", "tools/test_w53_closure.py"}
    return sorted(p for p in changed if p not in support
                  and not re.fullmatch(r"docs/translation-batches/w53-[a-z0-9-]+\.(?:py|json|md)", p))


def ledger_errors(old, new, inputs):
    errors = []
    old_paths = [r["path"] for r in old["records"]]
    if any(p in old_paths for p in NEW) or [r["path"] for r in new["records"]] != old_paths + list(NEW):
        errors.append("tracking must retain row order and append only the three new objects")
    else:
        for prior, current in zip(old["records"], new["records"]):
            path = prior["path"]
            if path not in OWNERS:
                if prior != current:
                    errors.append(f"{path}: unrelated or reused tracking record changed")
                continue
            mutable = {"adaptations", "reviewEvidence", "omittedOptionalLinks", "ruRawSha256", "ruGitRawSha256", "ruSha256"}
            if {k: v for k, v in prior.items() if k not in mutable} != {k: v for k, v in current.items() if k not in mutable}:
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
        errors.append("acceptance must bind seven writes and the unchanged reused companion")
    fields = ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruRawSha256", "ruGitRawSha256",
              "ruSha256", "baseReviewedRawSha256", "omittedOptionalLinks")
    errors.extend(f"{p}: acceptance {key} differs from current binding" for p, row in records.items() for key in fields
                  if key in row and accepted.get(p, {}).get(key) != row[key])
    return errors


def provenance_errors(receipt, cue_review, artifacts, reviewed, russian, pin):
    if not pin or not pin.get("reviewer"):
        return ["independent learner delivery has not yet been pinned"]
    errors = []
    for key, value in {"status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE,
                       "cueReview": CUES, "reviewedRevision": pin["revision"], "reviewedTree": pin["tree"]}.items():
        if receipt.get(key) != value:
            errors.append(f"acceptance {key} differs from the independent delivery")
    evidence, proposal = receipt.get("reviewEvidence") or [], receipt.get("proposal") or {}
    if not evidence:
        errors.append("acceptance requires committed review evidence")
    errors.extend(f"acceptance evidence {p!r} is not committed"
                  for p in (*evidence, receipt.get("controllerResolution"), proposal.get("path")) if p not in artifacts)
    raw = artifacts.get(proposal.get("path"))
    if raw is not None and (len(raw) != proposal.get("rawBytes") or sha256(raw).hexdigest() != proposal.get("rawSha256")
                            or sha256(raw).hexdigest() != pin.get("proposalSha256")):
        errors.append("proposal bytes differ from the independent delivery")
    if (reviewed.get("revision") != pin["revision"] or reviewed.get("tree") != pin["tree"]
            or not reviewed.get("ancestor")):
        errors.append("reviewed commit/tree must match the independent pin and be an ancestor")
    if reviewed.get("files") != russian:
        errors.append("candidate learner/reuse bytes differ from independent review")
    if cue_review is None:
        return errors + ["missing independent cue registry provenance"]
    identity = {"reviewer": pin["reviewer"], "reviewedRevision": pin["revision"], "reviewedTree": pin["tree"]}
    if any(cue_review.get(k) != v for k, v in identity.items()):
        errors.append("cue reviewer/revision/tree differs from independent pin")
    cue_evidence = cue_review.get("reviewEvidence") or []
    errors.extend(f"cue evidence {p!r} is not committed" for p in cue_evidence if p not in artifacts)
    derived = cue_review.get("derivedFrom") or {}
    path = derived.get("path")
    if path not in artifacts or path not in cue_evidence:
        return errors + ["cue registry must derive from committed independent evidence"]
    raw = artifacts[path]
    if derived.get("rawSha256") != pin.get("cueRegistrySha256") or sha256(raw).hexdigest() != pin.get("cueRegistrySha256"):
        errors.append("cue registry bytes differ from independent delivery")
    else:
        original = json.loads(raw)
        if original.get("sets") != cue_review.get("sets"):
            errors.append("cue partitions differ from independent registry")
        if any(original.get(k) != v for k, v in identity.items()):
            errors.append("independent registry's actual reviewer/revision/tree differs from pin")
    return errors


def binding_errors(binding, raw, blob):
    expected = {"gitBlob": blob, "rawSha256": sha256(raw).hexdigest(),
                "lfSha256": sha256(raw.replace(b"\r\n", b"\n")).hexdigest(), "rawBytes": len(raw),
                "lines": len(raw.splitlines()), "CRLF": raw.count(b"\r\n"),
                "bareLF": raw.count(b"\n") - raw.count(b"\r\n")}
    return [f"immutable binding {key} differs" for key, value in expected.items() if binding.get(key) != value]


def scope_errors(scope):
    errors = []
    for key, expected in {"sourceCommit": SOURCE, "toolingBaselineCommit": BASE,
                          "runtimePaths": list(RUNTIME), "newPaths": list(NEW), "ownerPaths": list(OWNERS),
                          "reusePaths": [REUSED], "postW51OwnerPaths": [WRAPPERS[-1]]}.items():
        if scope.get(key) != expected:
            errors.append(f"scope {key} differs from the authorized boundary")
    for key, count, intersection in (("w48RuntimePaths", 100, set()), ("w50RuntimePaths", 100, set()),
                                      ("formalNounCardReservation", 20, set()),
                                      ("w51RuntimePaths", 7, {WRAPPERS[-1]})):
        paths = scope.get(key, [])
        if len(paths) != count or len(set(paths)) != count or set(paths) & set(RUNTIME) != intersection:
            errors.append(f"{key}: inventory is incomplete, duplicated or overlapping")
    if REUSED not in scope.get("w51RuntimePaths", []):
        errors.append("W51 inventory omits the read-only companion")
    return errors


def contract_snapshot(revision):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    scope = json.loads(git("show", f"{revision}:{SCOPE}"))
    result = {"revision": revision, "mode": "contract-only", "errors": scope_errors(scope),
              "verifiedContract": False, "verifiedLedger": False}
    errors = result["errors"]
    source_bindings = scope.get("sourceBindings", {})
    if set(source_bindings) != set(REVIEWED_PATHS):
        errors.append("source bindings must cover exactly seven writes and the reuse source")
    for path in REVIEWED_PATHS:
        raw = git("show", f"{SOURCE}:{path}")
        blob = git("rev-parse", f"{SOURCE}:{path}").decode().strip()
        errors.extend(f"{path}: {e}" for e in binding_errors(source_bindings.get(path, {}), raw, blob))
    owners = scope.get("ownerBindings", {})
    if set(owners) != set(OWNERS):
        errors.append("owner bindings must cover exactly the four restoration baselines")
    for path in (*OWNERS, REUSED):
        record = scope.get("reuseBinding", {}) if path == REUSED else owners.get(path, {})
        baseline = record.get("revision")
        if not isinstance(baseline, str) or not re.fullmatch("[0-9a-f]{40}", baseline):
            errors.append(f"{path}: immutable baseline revision missing")
            continue
        raw = git("show", f"{baseline}:{path}")
        blob = git("rev-parse", f"{baseline}:{path}").decode().strip()
        errors.extend(f"{path}: {e}" for e in binding_errors(record, raw, blob))
    base_paths = set(git("ls-tree", "-r", "--name-only", "-z", BASE).decode().split("\0"))
    errors.extend(f"{path}: new object exists on tooling baseline" for path in NEW if path in base_paths)
    result["verifiedContract"] = not errors
    return result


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
            errors.append(f"{exercise['id']}: word buttons are outside W53")
    before = COMMON["canonical"](COMMON["projection"](adjusted, (), []))
    after = COMMON["canonical"](COMMON["projection"](russian, (), []))
    partitions = REUSE["partitions"](russian["exercises"])
    return {
        "sourceProjectionSha256": sha256(before).hexdigest(), "russianProjectionSha256": sha256(after).hexdigest(),
        "exercises": len(russian["exercises"]), "spans": sum(len(e["vocabulary"]["spans"]) for e in russian["exercises"]),
        "acceptedAnswers": sum(len(e["acceptedAnswers"]) for e in russian["exercises"]),
        "ordinaryOptions": sum(len(e["options"]) for e in russian["exercises"]),
        "extraCorrectOptions": sum(len(e.get("additionalCorrectOptions", [])) for e in russian["exercises"]),
        "cuePartitions": len(partitions), "singletons": sorted(next(iter(p)) for p in partitions if len(p) == 1),
        "reviewedCueRegistryChecked": registry is not None,
        "keptNext": [f"{g['id']}->{n['groupId']}" for g in russian["introductionGroups"] for n in g.get("next", [])],
    }, errors


def snapshot(revision, ledger=False):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    scope = json.loads(git("show", f"{revision}:{SCOPE}"))
    result = {"revision": revision, "source": SOURCE, "errors": [], "records": {}, "verifiedLedger": False}
    errors = result["errors"]
    publication_base = scope.get("publicationBaselineCommit")
    if ledger and not publication_base:
        errors.append("adoption requires an actual post-W51-merge publication baseline")
        return result
    if W51_REVIEWED is None or scope.get("w51AcceptedRevision") != W51_REVIEWED:
        errors.append("authoring requires the independently accepted W51 revision")
        return result
    base = publication_base or scope.get("authoringStackCommit")
    if not isinstance(base, str) or not re.fullmatch("[0-9a-f]{40}", base):
        errors.append("baseline must be an immutable full commit ID")
        return result
    if (git("merge-base", BASE, base).decode().strip() != BASE
            or git("merge-base", W51_REVIEWED, base).decode().strip() != W51_REVIEWED
            or git("merge-base", base, revision).decode().strip() != base):
        errors.append("baseline must contain accepted W51 and be an ancestor of the candidate")
    errors.extend(contract_snapshot(revision)["errors"])
    present = set(git("ls-tree", "-r", "--name-only", "-z", revision).decode().split("\0"))
    missing = [p for p in (*REVIEWED_PATHS, CHANGES) if p not in present]
    if missing:
        errors.extend(f"{p}: missing W53 file or reused companion" for p in missing)
        return result
    base_paths = set(git("ls-tree", "-r", "--name-only", "-z", base).decode().split("\0"))
    errors.extend(f"{p}: new object exists at authoring/publication baseline" for p in NEW if p in base_paths)
    source = {p: git("show", f"{SOURCE}:{p}") for p in REVIEWED_PATHS}
    russian = {p: git("show", f"{revision}:{p}") for p in REVIEWED_PATHS}
    prior = {p: git("show", f"{base}:{p}") for p in (*OWNERS, REUSED)}
    for path in OWNERS:
        if scope.get("ownerBindings", {}).get(path, {}).get("rawSha256") != sha256(prior[path]).hexdigest():
            errors.append(f"{path}: baseline owner changed; re-freeze and same-reviewer replay required")
    accepted_reuse = git("show", f"{W51_REVIEWED}:{REUSED}")
    errors.extend(reuse_errors(accepted_reuse, prior[REUSED], russian[REUSED]))
    if scope.get("reuseBinding", {}).get("rawSha256") != sha256(accepted_reuse).hexdigest():
        errors.append("read-only companion binding differs from accepted W51")
    if prior[WRAPPERS[-1]] != git("show", f"{W51_REVIEWED}:{WRAPPERS[-1]}"):
        errors.append("sentence-composition baseline differs from accepted W51; rebind and same-reviewer replay required")
    changes = json.loads(git("show", f"{revision}:{CHANGES}"))
    errors.extend(span_change_errors(changes, ledger))
    cue_review = json.loads(git("show", f"{revision}:{CUES}")) if CUES in present else None
    available = COMMON["groups_at"](revision, present)
    for path in SETS:
        registry = cue_review.get("sets", {}).get(path) if cue_review else None
        if ledger and registry is None:
            errors.append(f"{path}: adoption requires an independent complete cue registry")
        data, findings = check_set(path, json.loads(source[path]), json.loads(russian[path]),
                                   changes.get(path, []), available, registry)
        result["records"][path] = data
        errors.extend(f"{path}: {e}" for e in findings)
    errors.extend(f"{ARTICLE}: {e}" for e in article_errors(ARTICLE, source[ARTICLE].decode(), russian[ARTICLE].decode(), present))
    for path in OWNERS:
        errors.extend(f"{path}: {e}" for e in owner_errors(path, source[path], prior[path], russian[path]))
    for path in REVIEWED_PATHS:
        result["records"].setdefault(path, {}).update(
            sourceRawSha256=sha256(source[path]).hexdigest(), ruRawSha256=sha256(russian[path]).hexdigest())
    changed = git("diff", "--no-renames", "--name-only", "-z", base, revision).decode().split("\0")
    errors.extend(f"{p}: outside W53 write scope" for p in outside_scope(filter(None, changed)))
    if ledger:
        old = json.loads(git("show", f"{base}:{TRACKING}"))
        new = json.loads(git("show", f"{revision}:{TRACKING}"))
        old_rows = {r["path"]: r for r in old["records"]}
        omissions = {p: [] for p in REVIEWED_PATHS}
        omissions[ARTICLE] = sorted(OMITTED_ARTICLES)
        for path in (*OWNERS, REUSED):
            omissions[path] = [url for url in old_rows[path].get("omittedOptionalLinks", [])
                               if path not in WRAPPERS or url != "making-letting-and-being-made-to-act.md"]
        errors.extend(ledger_errors(old, new, {p: (source[p], russian[p], omissions[p]) for p in RUNTIME}))
        if ACCEPTED not in present:
            errors.append("missing learner acceptance receipt")
        else:
            receipt = json.loads(git("show", f"{revision}:{ACCEPTED}"))
            bindings = {}
            for path in REVIEWED_PATHS:
                source_fields = {key: old_rows[path][key] for key in ("sourceCommit", "sourceRawSha256", "sourceSha256")} if path not in NEW else {
                    "sourceCommit": SOURCE, "sourceRawSha256": sha256(source[path]).hexdigest(),
                    "sourceSha256": sha256(source[path].replace(b"\r\n", b"\n")).hexdigest()}
                bindings[path] = {
                    **source_fields, "ruRawSha256": sha256(russian[path]).hexdigest(),
                    "ruGitRawSha256": sha256(russian[path]).hexdigest(),
                    "ruSha256": sha256(russian[path].replace(b"\r\n", b"\n")).hexdigest(),
                    "baseReviewedRawSha256": sha256(prior[path]).hexdigest() if path in prior else None,
                    "omittedOptionalLinks": omissions[path]}
            errors.extend(acceptance_errors(receipt, bindings))
            paths = [*(receipt.get("reviewEvidence") or []), receipt.get("controllerResolution"),
                     (receipt.get("proposal") or {}).get("path")]
            if cue_review:
                paths.extend(cue_review.get("reviewEvidence") or [])
                paths.append((cue_review.get("derivedFrom") or {}).get("path"))
            artifacts = {p: git("show", f"{revision}:{p}") for p in paths if p in present}
            reviewed = {}
            if REVIEW_PIN:
                pin = REVIEW_PIN["revision"]
                try:
                    reviewed = {"revision": git("rev-parse", "--verify", f"{pin}^{{commit}}").decode().strip(),
                                "tree": git("rev-parse", "--verify", f"{pin}^{{tree}}").decode().strip(),
                                "ancestor": git("merge-base", pin, revision).decode().strip() == pin,
                                "files": {p: git("show", f"{pin}:{p}") for p in REVIEWED_PATHS}}
                except subprocess.CalledProcessError as exc:
                    errors.append(f"independent snapshot cannot be read: git exit {exc.returncode}")
            errors.extend(provenance_errors(receipt, cue_review, artifacts, reviewed, russian, REVIEW_PIN))
        result["verifiedLedger"] = not errors
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--contract-only", action="store_true")
    mode.add_argument("--ledger", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    result = contract_snapshot(args.revision) if args.contract_only else snapshot(args.revision, args.ledger)
    if args.output:
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"revision": result["revision"], "mode": result.get("mode", "runtime"),
                      "errors": result["errors"], "verifiedLedger": result["verifiedLedger"]}, ensure_ascii=True))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
