"""Check W49 immutable projections and exact review bindings, not semantic acceptance."""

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


INTAKE_BASE = "93e063d80c29da1523ad7c098b8875df232c0192"
BASE = "e799afccfcaac20945853488c94c740fd96cde6c"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
ARTICLES = ("articles/actions-events-and-results.md", "articles/passive-and-affected-participants.md")
SETS = ("grammar/passive-participants.json", "grammar/transitivity-results.json")
NEW = ARTICLES + SETS
WRAPPERS = {
    "articles/ability-and-perception.md": (
        ("страдательного залога и затронутых участников", "passive-and-affected-participants.md", 1),),
    "articles/ease-methods-and-descriptive-forms.md": (
        ("о действиях, событиях и результатах", "actions-events-and-results.md", 1),),
    "articles/japanese-actions-states-and-time.md": (
        ("действий, событий и результатов", "actions-events-and-results.md", 1),),
    "articles/japanese-nouns-and-basic-particles.md": (
        ("Страдательный залог и затронутые участники", "passive-and-affected-participants.md", 1),),
    "articles/japanese-verb-foundations.md": (
        ("Страдательный залог и затронутые участники", "passive-and-affected-participants.md", 1),),
    "articles/sentence-composition-and-text-grammar.md": (
        ("Страдательный залог и затронутые участники", "passive-and-affected-participants.md", 1),
        ("Действия, события и оставшееся состояние", "actions-events-and-results.md", 1)),
    "articles/trying-preparing-and-finishing.md": (
        ("действий, событий и результатов", "actions-events-and-results.md", 2),),
}
RESTORED_NEXT = {
    "grammar/connected-text-grammar-intermediate.json": {
        "connected-text-grammar-intermediate-voice-in-text": "passive-participants-roles",
        "connected-text-grammar-intermediate-state-in-narration": "transitivity-results-context"},
    "grammar/productive-descriptions.json": {
        "productive-descriptions-adverb-forms": "transitivity-results-quality"},
    "grammar/try-prepare-complete.json": {
        "try-prepare-complete-preparation": "transitivity-results-context"},
}
OWNERS = (*WRAPPERS, *RESTORED_NEXT)
POST_W47 = ("articles/ability-and-perception.md", "articles/ease-methods-and-descriptive-forms.md",
            "articles/japanese-actions-states-and-time.md", "articles/japanese-verb-foundations.md")
TRACKING = "docs/translation-tracking.json"
SCOPE = "docs/translation-batches/w49-grammar-scope.json"
CHANGES = "docs/translation-batches/w49-span-changes.json"
CUES = "docs/translation-batches/w49-cue-review.json"
ACCEPTED = "docs/translation-batches/w49-grammar-reviewed-source.json"
DROPPED_NEXT = {
    SETS[0]: {},
    SETS[1]: {"transitivity-results-quality": (
        (0, "n5-comparisons-change-change-formation"), (1, "n5-comparisons-change-change-meaning"))},
}
OMITTED_ARTICLES = {
    ARTICLES[0]: {
        "compound-verb-endings.md#5-finished-上がる-against-上げる": 1,
        "wants-plans-and-invitations.md": 1,
        "comparisons-change-and-degree.md": 1,
        "verb-extensions-direction-and-aspect.md#4-doing-it-beforehand-and-leaving-it-that-way": 1,
        "koto-wake-and-formal-nouns.md#まま-a-state-remains-unchanged": 1,
    },
    ARTICLES[1]: {"making-letting-and-being-made-to-act.md": 1},
}
ANCHORS = {
    "ease-methods-and-descriptive-forms.md#3-く-and-に-describe-an-action": "ease-methods-and-descriptive-forms.md",
    "japanese-nouns-and-basic-particles.md#が-and-を-who-or-what-has-which-role": "japanese-nouns-and-basic-particles.md",
    "ability-and-perception.md#form-an-ordinary-potential-verb": "ability-and-perception.md",
}
# F1 permits only these four removals; learner acceptance is separately pinned.
SPAN_EXCEPTIONS = {
    SETS[1]: (
        ("transfer-meeting-chairs", "remove", 18, 20, "もう"),
        ("transfer-meeting-chairs", "remove", 34, 36, "まだ"),
        ("transfer-meeting-spares", "remove", 18, 20, "もう"),
        ("transfer-meeting-spares", "remove", 34, 36, "まだ"),
    ),
}
W47_REVIEWED = "d96a019756ffe154d33a52aa62ef58977ebdd6f1"
REVIEW_PIN = {
    "revision": "ba51a7ca1f8d9a3a61d066e3a01f1524ce61dc4e",
    "tree": "728977276a71b0c29276a876a79817587e3e2578",
    "reviewer": "366acb7a-6464-4557-92c3-450fa210d33c",
    "proposalSha256": "f51d008e81eb227ed81ac273340fddac7532b212459592734e778db112773c6c",
    "cueRegistrySha256": "434e2713bcb7140e39d8ce92e8801ddab1f049ae44f4c40cbb9a67c0df464253",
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
            errors.append(f"{path}: reviewed span exceptions are not exactly recorded")
    return errors


def adjusted_source(path, source, changes, available):
    adjusted = deepcopy(source)
    if path not in SETS:
        return adjusted, [f"{path}: unknown W49 set"]
    errors = span_change_errors({path: changes}, False)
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
        if "next" in group:
            group["next"] = [n for n in entries if n["groupId"] not in targets]
        errors.extend(f"{group['id']}: kept target {n['groupId']} is unavailable"
                      for n in group.get("next", []) if n["groupId"] not in available)
    return adjusted, errors


def cue_problems(path, source, russian):
    if path not in SETS:
        return [f"{path}: unknown W49 cue set"]
    errors, originals = [], {e["id"]: e for e in source["exercises"]}
    for exercise in russian["exercises"]:
        identity, cue = exercise["id"], exercise["translation"]
        original = originals.get(identity)
        if original is None:
            errors.append(f"{identity}: unknown cue owner")
            continue
        relation, en = original["relationship"], original["translation"]
        interpretation = (path == SETS[0] and relation != "formation") or (
            path == SETS[1] and relation == "context" and en.startswith(("Which presentation", "Classify")))
        prefix = "Определите" if interpretation else "Образуйте"
        if not cue.startswith(prefix):
            errors.append(f"{identity}: cue changes its registered formation/interpretation operation")
        if JAPANESE.findall(en) != JAPANESE.findall(cue):
            errors.append(f"{identity}: Japanese bases, readings, frames, labels or order differ")
        if interpretation and any(o["label"] not in cue for o in original["options"] +
                                  original.get("additionalCorrectOptions", [])):
            errors.append(f"{identity}: interpretation cue omits a response label")
        requirements = []
        if path == SETS[0]:
            if relation == "formation":
                requirements.extend((r"\bпрост", r"\bпрошед", "страдательн",
                                     "рамк|данн.*конструкц", r"(?:не добавля|без дополн)"))
                requirements.append("утвердительн" if "plain affirmative" in en else "отрицательн")
                if "no aspect" in en:
                    requirements.extend(("аспект|видов", "частиц", "част[ьиь]|предложен"))
                if "inconvenient" in en:
                    requirements.append("неудоб|неприятн|затруднен")
            elif relation == "roles":
                requirements.extend(("перв", "втор", r"\bкан(?:а|ой|у|е|ы)\b"))
                requirements.append("выполн|соверша" if "performs" in en else "направлен|объект|прям.*цел")
            elif relation == "frames":
                requirements.extend(("локальн|местн|в этом задании", r"не универсальн|не.*общепринят",
                                     r"\bкан(?:а|ой|у|е|ы)\b"))
            elif relation == "shared-forms":
                requirements.extend(("последн|конечн|в конце",
                                     r"\b(?:без|не)\b.*(?:почтительн|уважительн)", r"\bкан(?:а|ой|у|е|ы)\b"))
            else:
                errors.append(f"{identity}: unknown passive operation")
        elif relation in ("roles", "quality"):
            requirements.extend(("вежлив", r"\bпрошед", r"\bкан(?:а|ой|у|е|ы)\b",
                                 r"не добавля.*(?:поясн|объясн)", "существительн"))
            if relation == "roles":
                requirements.append("частиц")
            else:
                requirements.append("рол")
                requirements.append("сделал|сделан|превратил|назначил" if "you made" in en else "стал|станов")
        elif relation == "frames" or (relation == "context" and not interpretation):
            requirements.extend(("утвердительн", "непрошед", "вежлив", r"\bкан(?:а|ой|у|е|ы)\b"))
            if relation == "context" or "supplied particle" in en:
                requirements.append("частиц")
            if "add no" in en or "do not add" in en:
                requirements.append(r"не добавля.*(?:поясн|объясн)")
            if "do not know its cause" in en:
                requirements.extend((r"причин.*неизвест|не зна(?:ем|ете).*причин",
                                     r"не (?:утвержда|счита).*причин|не делайте вывод.*причин"))
            if "already been done" in en:
                requirements.extend((r"уже.*(?:выполн|сделан|соверш)", "сохраня|оста[её]тся|налицо"))
            if "not yet" in en:
                requirements.extend((r"ещ[её] не", r"не (?:представля|сообща|описыва|показыва).*уже"))
        elif relation == "context":
            requirements.extend((r"\bкан(?:а|ой|у|е|ы)\b", "метк"))
            if "referenced item's stage" in en:
                requirements.extend(("стади|этап", "указанн.*(?:предмет|вещ|объект|пункт)"))
            elif "door statement itself" in en:
                requirements.append("высказыван|сообщен|предложен")
            elif "name-card statement" in en:
                requirements.append("карточ|им[её]н|таблич")
        else:
            errors.append(f"{identity}: unknown result operation")
        errors.extend(f"{identity}: cue loses source operation constraint {term}"
                      for term in requirements if not re.search(term, cue, re.IGNORECASE))
    if REUSE["partitions"](source["exercises"]) != REUSE["partitions"](russian["exercises"]):
        errors.append("cue partition membership differs from the source")
    return errors


def article_errors(path, source, russian, present):
    if path not in ARTICLES:
        return [f"{path}: unknown W49 article"]
    errors, urls = [], LINK.findall(source)
    visible = lambda text: LINK.sub(lambda m: m.group(0).split("](", 1)[0][1:], text)
    if JAPANESE.findall(visible(source)) != JAPANESE.findall(visible(russian)):
        errors.append("article visible Japanese text differs")
    if not RUSSIAN.search(visible(russian)):
        errors.append("article has no Russian text")
    if re.findall(r"^(#+) ", source, re.MULTILINE) != re.findall(r"^(#+) ", russian, re.MULTILINE):
        errors.append("article heading hierarchy differs")
    expected = [ANCHORS.get(url, url) for url in urls if url not in OMITTED_ARTICLES[path]]
    if LINK.findall(russian) != expected:
        errors.append("article ordered links differ after registered omissions and anchor rebindings")
    for url, count in OMITTED_ARTICLES[path].items():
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
    if path in RESTORED_NEXT:
        return REUSE["REUSE"]["restored_set_bytes_errors"](json.loads(source), base, final, RESTORED_NEXT[path])
    return [f"{path}: unknown W49 owner"]


def w47_baseline_comparison(accepted, prior):
    return {p: {"acceptedRawSha256": sha256(accepted[p]).hexdigest(),
                "baselineRawSha256": sha256(prior[p]).hexdigest(),
                "rawEqual": accepted[p] == prior[p]} for p in POST_W47}


def predecessor_review_errors(comparison, receipt, cue_review, artifacts, pin):
    changed = {p: row["baselineRawSha256"] for p, row in comparison.items() if not row["rawEqual"]}
    if not changed:
        return []
    if not pin or not pin.get("postW47OwnerReplay"):
        return ["changed published W47 owners require an independently pinned same-reviewer recheck"]
    errors, replay = [], receipt.get("postW47OwnerReplay") or {}
    if replay != pin["postW47OwnerReplay"]:
        errors.append("W47 owner replay evidence differs from the independent delivery")
    if (not pin.get("reviewer") or replay.get("reviewer") != pin["reviewer"]
            or replay.get("reviewer") != (cue_review or {}).get("reviewer")
            or replay.get("reviewedRevision") != pin["revision"]):
        errors.append("W47 owner replay must use the same learner reviewer and accepted W49 revision")
    if replay.get("ownerRawSha256") != changed:
        errors.append("W47 owner replay does not cover exactly the changed published owner bytes")
    raw = artifacts.get(replay.get("reviewEvidence"))
    if raw is None or sha256(raw).hexdigest() != replay.get("reviewEvidenceRawSha256"):
        errors.append("W47 owner replay recheck is missing or differs from its committed bytes")
    return errors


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
            errors.append(f"{exercise['id']}: word link is outside W49")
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
        "cuePartitions": len(partitions), "singletons": sorted(next(iter(p)) for p in partitions if len(p) == 1),
        "reviewedCueRegistryChecked": registry is not None,
        "keptNext": [f"{g['id']}->{n['groupId']}" for g in russian["introductionGroups"] for n in g.get("next", [])],
    }, errors


def outside_scope(changed):
    support = {*NEW, *OWNERS, TRACKING, "manifest.json", "docs/translation-progress.json",
               "docs/grammar-vocabulary-review.json", "tools/test_w49_closure.py"}
    return sorted(p for p in changed if p not in support
                  and not re.fullmatch(r"docs/translation-batches/w49-[a-z0-9-]+\.(?:py|json|md)", p))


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
        errors.append("acceptance does not exactly cover all fourteen runtime files")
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
    evidence, proposal = receipt.get("reviewEvidence") or [], receipt.get("proposal") or {}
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
    if (cue_review.get("reviewer") != pin["reviewer"]
            or cue_review.get("reviewedRevision") != pin["revision"]
            or cue_review.get("reviewedTree") != pin["tree"]):
        errors.append("cue review must match the independent reviewer, accepted revision and tree")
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
    result = {"base": BASE, "intakeBase": INTAKE_BASE, "source": SOURCE, "revision": revision, "records": {}, "errors": [],
              "verifiedLedger": False}
    errors = result["errors"]
    errors.extend(f"{p}: missing W49 file" for p in (*NEW, *OWNERS, SCOPE, CHANGES) if p not in present)
    if errors:
        return result
    scope = json.loads(git("show", f"{revision}:{SCOPE}"))
    publication_base = scope.get("publicationBaselineCommit")
    result["publicationBaselineRecorded"] = bool(publication_base)
    if ledger and not publication_base:
        errors.append("adoption requires an actual post-W47-merge publication baseline")
        return result
    if W47_REVIEWED is None or scope.get("w47AcceptedRevision") != W47_REVIEWED:
        errors.append("authoring requires the independently accepted W47 revision")
        return result
    base = publication_base or scope.get("authoringStackCommit")
    if not base or git("rev-parse", "--verify", base + "^{commit}").decode().strip() != base:
        errors.append("baseline must be an immutable full commit ID")
        return result
    if (git("merge-base", BASE, base).decode().strip() != BASE
            or git("merge-base", W47_REVIEWED, base).decode().strip() != W47_REVIEWED
            or git("merge-base", base, revision).decode().strip() != base):
        errors.append("baseline must include published W44/W45 and accepted W47 and be an ancestor of the candidate")
    if (scope.get("sourceCommit") != SOURCE or scope.get("intakeBaselineCommit") != INTAKE_BASE
            or scope.get("toolingBaselineCommit") != BASE
            or scope.get("runtimePaths") != list(NEW + OWNERS)):
        errors.append("scope changed the fixed source, intake/tooling baselines or runtime ownership")
    for field in ("w44RuntimePaths", "w46RuntimePaths"):
        paths = scope.get(field, [])
        if len(paths) != 100 or len(set(paths)) != 100 or set(paths) & set(NEW + OWNERS):
            errors.append(f"{field}: neighboring lane inventory is incomplete, duplicated or overlapping")
    w47_paths = scope.get("w47RuntimePaths", [])
    if len(w47_paths) != 9 or len(set(w47_paths)) != 9 or set(w47_paths) & set(NEW + OWNERS) != set(POST_W47):
        errors.append("W47 intersection must be exactly the four sequential owner restorations")
    result["publicationBaseline"] = base
    base_paths = set(git("ls-tree", "-r", "--name-only", "-z", base).decode().split("\0"))
    errors.extend(f"{p}: new object exists at baseline" for p in NEW if p in base_paths)
    source = {p: git("show", f"{SOURCE}:{p}") for p in NEW + OWNERS}
    russian = {p: git("show", f"{revision}:{p}") for p in NEW + OWNERS}
    prior = {p: git("show", f"{base}:{p}") for p in OWNERS}
    accepted_w47 = {p: git("show", f"{W47_REVIEWED}:{p}") for p in POST_W47}
    result["w47AcceptedRevision"] = W47_REVIEWED
    result["w47OwnerBaselineComparison"] = w47_baseline_comparison(accepted_w47, prior)
    changed_predecessors = [p for p, c in result["w47OwnerBaselineComparison"].items() if not c["rawEqual"]]
    result["postW47OwnerReplayRequired"] = changed_predecessors
    if changed_predecessors and not publication_base:
        errors.extend(f"{p}: draft baseline differs from the accepted W47 owner bytes"
                      for p in changed_predecessors)
    for p in NEW + OWNERS:
        binding = scope.get("sourceBindings", {}).get(p, {})
        if (binding.get("gitBlob") != git("rev-parse", f"{SOURCE}:{p}").decode().strip()
                or binding.get("rawSha256") != sha256(source[p]).hexdigest()
                or binding.get("lfSha256") != sha256(source[p].replace(b"\r\n", b"\n")).hexdigest()):
            errors.append(f"{p}: scope source blob/hash binding differs")
    for p in OWNERS:
        if scope.get("ownerBindings", {}).get(p, {}).get("ruRawSha256") != sha256(prior[p]).hexdigest():
            errors.append(f"{p}: baseline owner bytes changed; re-freeze required")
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
        errors.extend(f"{p}: {finding}" for finding in owner_errors(p, source[p], prior[p], russian[p]))
    for p in NEW + OWNERS:
        result["records"].setdefault(p, {}).update(
            sourceRawSha256=sha256(source[p]).hexdigest(), ruRawSha256=sha256(russian[p]).hexdigest())
    changed = git("diff", "--no-renames", "--name-only", "-z", base, revision).decode().split("\0")
    errors.extend(f"{p}: outside W49 scope" for p in outside_scope(filter(None, changed)))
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
                    "sourceSha256": sha256(source[p].replace(b"\r\n", b"\n")).hexdigest()}
                bindings[p] = {
                    **old_source, "ruRawSha256": sha256(russian[p]).hexdigest(),
                    "ruGitRawSha256": sha256(russian[p]).hexdigest(),
                    "ruSha256": sha256(russian[p].replace(b"\r\n", b"\n")).hexdigest(),
                    "baseReviewedRawSha256": sha256(prior[p]).hexdigest() if p in prior else None,
                    "omittedOptionalLinks": omissions[p]}
            errors.extend(acceptance_errors(receipt, bindings))
            evidence = [*(receipt.get("reviewEvidence") or []), receipt.get("controllerResolution"),
                        (receipt.get("proposal") or {}).get("path"),
                        (receipt.get("postW47OwnerReplay") or {}).get("reviewEvidence")]
            if cue_review:
                evidence.extend(cue_review.get("reviewEvidence") or [])
                evidence.append((cue_review.get("derivedFrom") or {}).get("path"))
            artifacts = {p: git("show", f"{revision}:{p}") for p in evidence if p in present}
            errors.extend(predecessor_review_errors(result["w47OwnerBaselineComparison"], receipt,
                                                    cue_review, artifacts, REVIEW_PIN))
            reviewed = {}
            if REVIEW_PIN:
                pin = REVIEW_PIN["revision"]
                try:
                    reviewed = {
                        "revision": git("rev-parse", "--verify", f"{pin}^{{commit}}").decode().strip(),
                        "tree": git("rev-parse", "--verify", f"{pin}^{{tree}}").decode().strip(),
                        "ancestor": git("merge-base", pin, revision).decode().strip() == pin,
                        "files": {p: git("show", f"{pin}:{p}") for p in NEW + OWNERS}}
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
                      "publicationBaselineRecorded": result.get("publicationBaselineRecorded", False)}, ensure_ascii=True))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
