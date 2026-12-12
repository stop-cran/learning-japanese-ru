"""Check W43 immutable projections and exact review bindings, not semantic acceptance."""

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


BASE = "7477aab2b4362e78b7e714c009432215469141bf"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
ARTICLE = "articles/ease-methods-and-descriptive-forms.md"
SETS = ("grammar/productive-descriptions.json", "grammar/descriptive-contexts.json")
NEW = (ARTICLE, *SETS)
OWNER = "articles/japanese-adjective-foundations.md"
OWNERS = (OWNER,)
TRACKING = "docs/translation-tracking.json"
SCOPE = "docs/translation-batches/w43-grammar-scope.json"
CHANGES = "docs/translation-batches/w43-span-changes.json"
CUES = "docs/translation-batches/w43-cue-review.json"
ACCEPTED = "docs/translation-batches/w43-grammar-reviewed-source.json"
DROPPED_NEXT = {
    SETS[0]: {
        "productive-descriptions-ease-suffixes": ("n5-comparisons-change-excess-formation",),
        "productive-descriptions-adverb-forms": ("transitivity-results-quality",),
    },
    SETS[1]: {},
}
OMITTED_ARTICLES = {
    "ability-and-perception.md": 1,
    "tendency-and-noun-suffixes.md#8-がたい-and-にくい": 1,
    "comparisons-change-and-degree.md#より-and-ほう-follow-the-property-not-the-word-order-alone": 1,
    "actions-events-and-results.md#2-make-something-different-or-describe-its-becoming-different": 1,
    "nouns-from-verbs-and-adjectives.md#2-adjective--さ-name-a-quality-or-degree": 1,
    "comparisons-change-and-degree.md#すぎる-too-much-for-a-relevant-standard": 1,
    "tendency-and-noun-suffixes.md#3-み-and-さ": 1,
    "pointing-and-asking-questions.md#asking-which-one-which-noun-or-where": 1,
}
ANCHORS = {
    "japanese-adjective-foundations.md#time-and-negation": "japanese-adjective-foundations.md",
    "japanese-adjective-foundations.md#two-basic-patterns": "japanese-adjective-foundations.md",
}
OPERATIONS = {
    SETS[0]: {
        "ease-suffixes": "Образуйте", "ease-context": "Выберите",
        "method-nouns": "Образуйте", "adverb-forms": "Образуйте",
        "quality-nouns": "Образуйте", "description-roles": "Определите",
    },
    SETS[1]: {
        "kind-forms": "Образуйте", "material-forms": "Образуйте", "feature-forms": "Образуйте",
        "kind-reading": "Определите", "material-reading": "Определите", "feature-reading": "Определите",
    },
}
SPAN_EXCEPTIONS = {
    SETS[1]: (
        ("descriptive-contexts-nonmetal-lid", "remove", 5, 7, "本体"),
        ("descriptive-contexts-nonmetal-lid", "remove", 13, 15, "ふた"),
        ("descriptive-contexts-nonmetal-lid", "remove", 16, 17, "木"),
        ("descriptive-contexts-reply-to-work-style-antecedent", "remove", 34, 38, "できます"),
        ("descriptive-contexts-reply-to-work-style-already-doing", "remove", 34, 38, "できます"),
        ("descriptive-contexts-lid-versus-body-lid", "remove", 26, 28, "不明"),
        ("descriptive-contexts-lid-versus-body-body-too", "remove", 26, 28, "不明"),
        ("descriptive-contexts-expression-not-motive-appearance", "remove", 23, 29, "分かりません"),
        ("descriptive-contexts-expression-not-motive-genuine-feeling", "remove", 23, 29, "分かりません"),
    ),
}
# Set only from the independently delivered acceptance, never from a self-declared receipt.
REVIEW_PIN = {
    "revision": "a5c6d8e56923da4c9a553a0d0cc311f9f2f2f02b",
    "tree": "ee27f08add95bcdbe9c36ee8037727c8f840ef10",
    "proposalSha256": "58674aa6ea5165944f02934a279374221be1415c498f47dfedd806687d2a1763",
    "cueRegistrySha256": "bcf88fb135e307bfce35cede72363fe39ab484319b14b07e802451e2c9f70f93",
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
        return adjusted, [f"{path}: unknown W43 set"]
    COMMON["apply_changes"](adjusted, changes, errors)
    groups = {g["id"]: g for g in adjusted.get("introductionGroups", [])}
    errors.extend(f"{identity}: registered next owner is missing"
                  for identity in DROPPED_NEXT[path] if identity not in groups)
    for group in groups.values():
        drops = DROPPED_NEXT[path].get(group["id"], ())
        targets = [n["groupId"] for n in group.get("next", [])]
        if [target for target in targets if target in drops] != list(drops):
            errors.append(f"{group['id']}: registered next omissions differ from source")
        errors.extend(f"{group['id']}: omitted target {target} is now available"
                      for target in drops if target in available)
        group["next"] = [n for n in group.get("next", []) if n["groupId"] not in drops]
        errors.extend(f"{group['id']}: kept target {n['groupId']} is unavailable"
                      for n in group["next"] if n["groupId"] not in available)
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
    operations = OPERATIONS.get(path, {})
    if not operations:
        errors.append(f"{path}: unknown cue set")
    for exercise in russian["exercises"]:
        identity, cue = exercise["id"], exercise["translation"]
        original = originals.get(identity)
        if original is None:
            errors.append(f"{identity}: unknown cue owner")
            continue
        relation, source_cue = original["relationship"], original["translation"]
        prefix = operations.get(relation)
        if prefix is None or not cue.startswith(prefix):
            errors.append(f"{identity}: cue changes its registered operation")
        if relation == "ease-context" and not re.search(r"\bобразуйте\b", cue, re.IGNORECASE):
            errors.append(f"{identity}: context selection must still require forming the answer")
        if JAPANESE.findall(source_cue) != JAPANESE.findall(cue):
            errors.append(f"{identity}: Japanese bases, readings, frames, labels or order differ")
        if prefix == "Определите" and any(o["label"] not in cue for o in original["options"]):
            errors.append(f"{identity}: interpretation/classification cue omits a response label")
        requirements = []
        if "affirmative plain" in source_cue:
            requirements.extend(("утвердительн", "прост"))
        if "affirmative plain nonpast" in source_cue or "ordinary polite nonpast" in source_cue:
            requirements.append("непрошед")
        if "affirmative plain past" in source_cue:
            requirements.append(r"\bпрошед")
        if "ordinary polite" in source_cue:
            requirements.append("вежлив")
        if re.search(r"\bNegate\b|ordinary polite negative|not wearing", source_cue):
            requirements.append("отрицательн")
        if "hiragana" in source_cue:
            requirements.append("хираган")
        if source_cue.startswith("Recover"):
            requirements.append("восстанов")
        errors.extend(f"{identity}: cue loses source operation constraint {term}"
                      for term in requirements if not re.search(term, cue, re.IGNORECASE))
    return errors


def article_errors(source, russian, omissions, present):
    errors, urls = [], LINK.findall(source)
    visible = lambda text: LINK.sub(lambda m: m.group(0).split("](", 1)[0][1:], text)
    if JAPANESE.findall(visible(source)) != JAPANESE.findall(visible(russian)):
        errors.append("article visible Japanese text differs")
    if not RUSSIAN.search(visible(russian)):
        errors.append("article has no Russian text")
    if re.findall(r"^(#+) ", source, re.MULTILINE) != re.findall(r"^(#+) ", russian, re.MULTILINE):
        errors.append("article heading hierarchy differs")
    if LINK.findall(russian) != [ANCHORS.get(url, url) for url in urls if url not in omissions]:
        errors.append("article ordered links differ after registered omissions and anchors")
    for url, count in omissions.items():
        if urls.count(url) != count:
            errors.append(f"{url}: omitted occurrence count differs")
        if posixpath.normpath("articles/" + url.split("#", 1)[0]) in present:
            errors.append(f"{url}: omitted target is available")
    for url in LINK.findall(russian):
        if not url.startswith(("https://", "#")) and posixpath.normpath("articles/" + url.split("#", 1)[0]) not in present:
            errors.append(f"{url}: retained target is unavailable")
    return errors


def owner_errors(path, base, final):
    if path != OWNER:
        return [f"{path}: unknown owner"]
    return REUSE["REUSE"]["REUSE"]["restored_article_errors"](
        base.decode(), final.decode(), "Лёгкость, способы и описательные формы",
        "ease-methods-and-descriptive-forms.md", 1)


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
            errors.append(f"{exercise['id']}: word link is outside W43")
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
               "docs/grammar-vocabulary-review.json", "tools/test_w43_closure.py"}
    return sorted(p for p in changed if p not in support
                  and not re.fullmatch(r"docs/translation-batches/w43-[a-z0-9-]+\.(?:py|json|md)", p))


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
        errors.append("acceptance does not exactly cover all four runtime files")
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
              "verifiedLedger": False}
    errors = result["errors"]
    errors.extend(f"{p}: missing W43 file" for p in (*NEW, *OWNERS, SCOPE, CHANGES) if p not in present)
    if errors:
        return result
    scope = json.loads(git("show", f"{revision}:{SCOPE}"))
    base = scope.get("publicationBaselineCommit") or BASE
    if ledger and not scope.get("publicationBaselineCommit"):
        errors.append("adoption requires an actual post-W41-merge publication baseline")
    if git("rev-parse", "--verify", base + "^{commit}").decode().strip() != base:
        errors.append("publication baseline must be an immutable full commit ID")
    if git("merge-base", BASE, base).decode().strip() != BASE or git("merge-base", base, revision).decode().strip() != base:
        errors.append("publication baseline must include W41 and be an ancestor of the candidate")
    if (scope.get("sourceCommit") != SOURCE or scope.get("authoringStackCommit") != BASE
            or scope.get("runtimePaths") != list(NEW + OWNERS)):
        errors.append("scope changed the fixed source, stack or runtime ownership")
    for field in ("w41RuntimePaths", "w42RuntimePaths"):
        if set(scope.get(field, [])) & set(NEW + OWNERS):
            errors.append(f"W43 scope overlaps {field}")
    result["publicationBaseline"] = base
    base_paths = set(git("ls-tree", "-r", "--name-only", "-z", base).decode().split("\0"))
    errors.extend(f"{p}: new object exists at baseline" for p in NEW if p in base_paths)
    source = {p: git("show", f"{SOURCE}:{p}") for p in NEW + OWNERS}
    russian = {p: git("show", f"{revision}:{p}") for p in NEW + OWNERS}
    prior = {p: git("show", f"{base}:{p}") for p in OWNERS}
    for p in NEW:
        binding = scope.get("sourceBindings", {}).get(p, {})
        if (binding.get("gitBlob") != git("rev-parse", f"{SOURCE}:{p}").decode().strip()
                or binding.get("rawSha256") != sha256(source[p]).hexdigest()
                or binding.get("lfSha256") != sha256(source[p].replace(b"\r\n", b"\n")).hexdigest()):
            errors.append(f"{p}: scope source blob/hash binding differs")
    for p in OWNERS:
        if scope.get("ownerBindings", {}).get(p, {}).get("ruRawSha256") != sha256(prior[p]).hexdigest():
            errors.append(f"{p}: publication baseline owner bytes changed; re-freeze required")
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
    errors.extend(article_errors(source[ARTICLE].decode(), russian[ARTICLE].decode(), OMITTED_ARTICLES, present))
    for p in OWNERS:
        errors.extend(f"{p}: {finding}" for finding in owner_errors(p, prior[p], russian[p]))
    for p in NEW + OWNERS:
        result["records"].setdefault(p, {}).update(
            sourceRawSha256=sha256(source[p]).hexdigest(), ruRawSha256=sha256(russian[p]).hexdigest())
    changed = git("diff", "--no-renames", "--name-only", "-z", base, revision).decode().split("\0")
    errors.extend(f"{p}: outside W43 scope" for p in outside_scope(filter(None, changed)))
    if ledger:
        old = json.loads(git("show", f"{base}:{TRACKING}"))
        new = json.loads(git("show", f"{revision}:{TRACKING}"))
        old_rows = {r["path"]: r for r in old["records"]}
        omissions = {p: [] for p in NEW}
        omissions[ARTICLE] = sorted({url.split("#", 1)[0] for url in OMITTED_ARTICLES})
        omissions[OWNER] = [url for url in old_rows[OWNER].get("omittedOptionalLinks", [])
                            if url != "ease-methods-and-descriptive-forms.md"]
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
    print(json.dumps({"revision": result["revision"], "errors": result["errors"]}, ensure_ascii=True))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
