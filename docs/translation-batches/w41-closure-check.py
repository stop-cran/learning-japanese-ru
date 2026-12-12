"""Check W41 immutable projections and exact adoption boundaries, not semantic acceptance."""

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


BASE = "979dab13303a2dffc2f42072e070d0ab2f8ca086"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
ARTICLE = "articles/japanese-conditionals.md"
SETS = ("grammar/conditionals-core.json", "grammar/conditionals-contexts.json")
NEW = (ARTICLE, *SETS)
WRAPPERS = {
    "articles/about-targets-and-perspectives.md": ("условных конструкциях", "japanese-conditionals.md"),
    "articles/japanese-listing-and-examples.md": ("условное と", "japanese-conditionals.md"),
    "words/場合.md": ("условными конструкциями たら, ば, なら и と", "../articles/japanese-conditionals.md"),
}
OLD_SET = "grammar/time-linking.json"
OWNERS = (*WRAPPERS, OLD_SET)
RESTORED_NEXT = {"time-linking-concession-messages": "conditionals-contexts-timing"}
TRACKING = "docs/translation-tracking.json"
SCOPE = "docs/translation-batches/w41-grammar-scope.json"
CHANGES = "docs/translation-batches/w41-span-changes.json"
WORDS = "docs/translation-batches/w41-word-omissions.json"
CUES = "docs/translation-batches/w41-cue-review.json"
ACCEPTED = "docs/translation-batches/w41-grammar-reviewed-source.json"
OMITTED_ARTICLES = {
    "koto-wake-and-formal-nouns.md": 3,
    "noni-and-concessive-contrasts.md": 1,
    "concession-and-supposition.md#1-three-roles-for-a-condition": 1,
    "necessity-advice-and-instructions.md": 1,
    "reasons-and-contrasts.md#ても-and-paired-alternatives": 1,
}
ANCHORS = {
    "japanese-actions-states-and-time.md#とき-and-relative-event-order": "japanese-actions-states-and-time.md",
}
OPERATIONS = {
    "Use ": "Образуйте", "Attach ": "Образуйте", "Put ": "Образуйте", "Complete ": "Образуйте",
    "Choose ": "Выберите", "Restate ": "Выберите", "Retell ": "Выберите",
}
SPAN_EXCEPTIONS = {}
WORD_EXCEPTIONS = {
    "grammar/conditionals-core.json": (
        ("cond-form-baai-rain", "remove-word", 11, 16, "中止します", "中止"),
        ("cond-premise-future-visit", "remove-word", 10, 12, "予定", "予定"),
    ),
    "grammar/conditionals-contexts.json": (
        ("cond2-trigger-arrival", "remove-word", 3, 5, "到着", "到着"),
        ("cond2-device-press", "remove-word", 7, 10, "ボタン", "ボタン"),
        ("cond2-device-press", "remove-word", 22, 25, "ボタン", "ボタン"),
        ("cond2-device-not-press", "remove-word", 20, 23, "ボタン", "ボタン"),
    ),
}
# Populated only from the independently delivered final learner acceptance.
REVIEW_PIN = {
    "revision": "d6bacdb1aafa9545d6d9fd6ce21861d9c7437470",
    "tree": "be2c0273c37795b370780bb5cabb35be865c83ea",
    "cueRegistrySha256": "3b2527e602fb23c7c6aa3960117ab4a6559d95bc71899c449b2bcb6e24aafd4b",
    "proposalSha256": "4ca04372b760ac41d785ec691370a75f95863ae5861000903e73bde36e37fbfe",
}
JAPANESE = re.compile(r"[ぁ-ゖァ-ヺ一-龯々〆ー]+")
RUSSIAN = re.compile("[А-Яа-яЁё]")
LINK = re.compile(r"(?<!!)\[[^]\n]*\]\(([^()\s]+)\)")

REUSE = runpy.run_path(str(Path(__file__).with_name("w39-closure-check.py")))
COMMON = REUSE["COMMON"]
git = REUSE["git"]
projection_errors = REUSE["projection_errors"]
accepted_cue_errors = REUSE["accepted_cue_errors"]


def adjusted_source(path, source, changes, word_omissions, available):
    adjusted, errors = deepcopy(source), []
    if path not in SETS:
        errors.append(f"{path}: unknown W41 set")
    COMMON["apply_changes"](adjusted, changes, errors)
    by_id = {e["id"]: e for e in adjusted["exercises"]}
    for change in word_omissions:
        identity, span = change.get("exerciseId"), change.get("span", {})
        if (identity not in by_id or not change.get("reason", "").strip()
                or not change.get("finding", "").strip() or "word" not in span):
            errors.append(f"{identity}: invalid word omission identity, source span or review finding")
            continue
        spans = by_id[identity].get("vocabulary", {}).get("spans", [])
        matches = [s for s in spans if s == span]
        if len(matches) != 1:
            errors.append(f"{identity}: word omission must match exactly one untouched source span")
        else:
            del matches[0]["word"]
    for group in adjusted.get("introductionGroups", []):
        errors.extend(f"{group['id']}: kept next {n['groupId']} is unavailable"
                      for n in group.get("next", []) if n["groupId"] not in available)
    return adjusted, errors


def exception_errors(changes, word_omissions, final):
    errors = []
    for kind, recorded, approved in (("span", changes, SPAN_EXCEPTIONS), ("word", word_omissions, WORD_EXCEPTIONS)):
        for path in sorted(set(recorded) | set(approved)):
            actual = Counter((c.get("exerciseId"), c.get("op", "remove-word"),
                              c.get("span", {}).get("start"), c.get("span", {}).get("end"),
                              c.get("span", {}).get("text"), c.get("span", {}).get("word"))
                             for c in recorded.get(path, []))
            expected = Counter(approved.get(path, ()))
            if path not in SETS or actual - expected:
                errors.append(f"{path}: unregistered {kind} exception")
            if final and actual != expected:
                errors.append(f"{path}: approved {kind} exceptions are not exactly recorded")
    return errors


def cue_problems(path, source, russian):
    errors, originals = [], {e["id"]: e for e in source["exercises"]}
    if path not in SETS:
        errors.append(f"{path}: unknown cue set")
    for exercise in russian["exercises"]:
        identity, cue = exercise["id"], exercise["translation"]
        original = originals.get(identity)
        if original is None:
            errors.append(f"{identity}: unknown cue owner")
            continue
        operations = [ru for en, ru in OPERATIONS.items() if original["translation"].startswith(en)]
        if len(operations) != 1 or not cue.startswith(operations[0]):
            errors.append(f"{identity}: cue changes its registered formation/selection operation")
        if JAPANESE.findall(original["translation"]) != JAPANESE.findall(cue):
            errors.append(f"{identity}: cue changes Japanese bases, readings, scaffolding, alternatives or order")
    return errors


def article_errors(source, russian, omissions, present):
    errors, urls = [], LINK.findall(source)
    visible = lambda text: LINK.sub(lambda m: m.group(0).split("](", 1)[0][1:], text)
    if JAPANESE.findall(visible(source)) != JAPANESE.findall(visible(russian)):
        errors.append("article visible Japanese text differs")
    if re.findall(r"^(#+) ", source, re.MULTILINE) != re.findall(r"^(#+) ", russian, re.MULTILINE):
        errors.append("article heading hierarchy differs")
    if LINK.findall(russian) != [ANCHORS.get(url, url) for url in urls if url not in omissions]:
        errors.append("article ordered links differ after registered omissions and anchor substitution")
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
        label, target = WRAPPERS[path]
        return REUSE["REUSE"]["restored_article_errors"](base.decode(), final.decode(), label, target, 1)
    if path == OLD_SET:
        return REUSE["REUSE"]["restored_set_bytes_errors"](json.loads(source), base, final, RESTORED_NEXT)
    return [f"{path}: unknown owner"]


def check_set(path, source, russian, changes, words, available, registry=None):
    adjusted, errors = adjusted_source(path, source, changes, words, available)
    errors.extend(projection_errors(adjusted, russian))
    errors.extend(cue_problems(path, source, russian))
    if registry is not None:
        errors.extend(accepted_cue_errors(russian, registry))
    for exercise in russian["exercises"]:
        errors.extend(f"{exercise['id']}: {p}" for p in COMMON["vocabulary_problems"](exercise, COMMON["ROOT"]))
    before = COMMON["canonical"](COMMON["projection"](adjusted, (), []))
    after = COMMON["canonical"](COMMON["projection"](russian, (), []))
    return {
        "sourceProjectionSha256": sha256(before).hexdigest(), "russianProjectionSha256": sha256(after).hexdigest(),
        "exercises": len(russian["exercises"]),
        "spans": sum(len(e["vocabulary"]["spans"]) for e in russian["exercises"]),
        "wordLinks": sum("word" in s for e in russian["exercises"] for s in e["vocabulary"]["spans"]),
        "acceptedAnswers": sum(len(e.get("acceptedAnswers", [])) for e in russian["exercises"]),
        "ordinaryOptions": sum(len(e["options"]) for e in russian["exercises"]),
        "extraCorrectOptions": sum(len(e.get("additionalCorrectOptions", [])) for e in russian["exercises"]),
        "cuePartitions": len(REUSE["partitions"](russian["exercises"])),
        "reviewedCueRegistryChecked": registry is not None,
        "keptNext": [f"{g['id']}->{n['groupId']}" for g in russian.get("introductionGroups", []) for n in g.get("next", [])],
    }, errors


def outside_scope(changed):
    support = {*NEW, *OWNERS, TRACKING, "manifest.json", "docs/translation-progress.json",
               "docs/grammar-vocabulary-review.json", "tools/test_w41_closure.py"}
    return sorted(p for p in changed if p not in support
                  and not re.fullmatch(r"docs/translation-batches/w41-[a-z0-9-]+\.(?:py|json|md)", p))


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
            mutable = {"adaptations", "reviewEvidence", "ruRawSha256", "ruGitRawSha256", "ruSha256"}
            if path.startswith("articles/"):
                mutable.add("omittedOptionalLinks")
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
        errors.append("acceptance does not exactly cover all seven runtime files")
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
            errors.append(f"acceptance {key} differs from the independently pinned delivery")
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
        else:
            registry = json.loads(raw)
            if registry.get("sets") != cue_review.get("sets"):
                errors.append("cue review partitions differ from the independent registry")
    return errors


def snapshot(revision, ledger=False):
    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    present = set(git("ls-tree", "-r", "--name-only", "-z", revision).decode().split("\0"))
    result = {"base": BASE, "source": SOURCE, "revision": revision, "records": {}, "errors": [],
              "verifiedLedger": False}
    errors = result["errors"]
    errors.extend(f"{p}: missing W41 file" for p in (*NEW, *OWNERS, SCOPE, CHANGES, WORDS) if p not in present)
    if errors:
        return result
    scope = json.loads(git("show", f"{revision}:{SCOPE}"))
    base = scope.get("publicationBaselineCommit") or BASE
    if ledger and not scope.get("publicationBaselineCommit"):
        errors.append("adoption requires an actual post-W39-merge publication baseline")
    if git("rev-parse", "--verify", base + "^{commit}").decode().strip() != base:
        errors.append("publication baseline must be an immutable full commit ID")
    if git("merge-base", BASE, base).decode().strip() != BASE or git("merge-base", base, revision).decode().strip() != base:
        errors.append("publication baseline must include the W39 stack and be an ancestor of the candidate")
    if scope.get("sourceCommit") != SOURCE or set(scope.get("runtimePaths", [])) != set(NEW + OWNERS):
        errors.append("scope changed the fixed source or runtime ownership")
    if set(scope.get("w40RuntimePaths", [])) & set(NEW + OWNERS):
        errors.append("W41 scope overlaps W40")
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
    if not scope.get("publicationBaselineCommit") and russian[OLD_SET] != prior[OLD_SET]:
        errors.append("time-linking must not change before W39 merges and baseline is recorded")
    changes = json.loads(git("show", f"{revision}:{CHANGES}"))
    words = json.loads(git("show", f"{revision}:{WORDS}"))
    errors.extend(exception_errors(changes, words, ledger))
    cue_review = json.loads(git("show", f"{revision}:{CUES}")) if CUES in present else None
    if ledger and (cue_review is None or not cue_review.get("reviewer") or not cue_review.get("reviewEvidence")):
        errors.append("adoption requires an independently reviewed exact cue registry")
    available = COMMON["groups_at"](revision, present)
    for p in SETS:
        registry = cue_review.get("sets", {}).get(p) if cue_review else None
        if ledger and registry is None:
            errors.append(f"{p}: missing reviewed cue registry")
        data, findings = check_set(p, json.loads(source[p]), json.loads(russian[p]),
                                   changes.get(p, []), words.get(p, []), available, registry)
        result["records"][p] = data
        errors.extend(f"{p}: {finding}" for finding in findings)
    errors.extend(article_errors(source[ARTICLE].decode(), russian[ARTICLE].decode(), OMITTED_ARTICLES, present))
    for p in OWNERS:
        errors.extend(f"{p}: {finding}" for finding in owner_errors(p, source[p], prior[p], russian[p]))
    for p in NEW + OWNERS:
        result["records"].setdefault(p, {}).update(
            sourceRawSha256=sha256(source[p]).hexdigest(), ruRawSha256=sha256(russian[p]).hexdigest())
    changed = git("diff", "--no-renames", "--name-only", "-z", base, revision).decode().split("\0")
    errors.extend(f"{p}: outside W41 scope" for p in outside_scope(filter(None, changed)))
    if ledger:
        old = json.loads(git("show", f"{base}:{TRACKING}"))
        new = json.loads(git("show", f"{revision}:{TRACKING}"))
        old_rows = {r["path"]: r for r in old["records"]}
        omissions = {p: old_rows[p].get("omittedOptionalLinks", []) for p in OWNERS}
        omissions.update({p: [] for p in NEW})
        omissions[ARTICLE] = sorted({url.split("#", 1)[0] for url in OMITTED_ARTICLES})
        for p in WRAPPERS:
            if p.startswith("articles/"):
                omissions[p] = [url for url in omissions[p] if url != "japanese-conditionals.md"]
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
