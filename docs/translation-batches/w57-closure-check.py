"""Check W57's immutable source and review boundaries, not linguistic acceptance.

Tree snapshots support pre-adoption work while signing is unavailable. Ledger
acceptance still requires a commit; tree inspection does not establish ancestry.
"""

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
BASE = "b6329de4c0f024fee0f26ffdb5787c43ef8ae842"
SET = "grammar/hearsay-naming-frames.json"
ARTICLE = "articles/hearsay-naming-and-topic-frames.md"
OWNER = "articles/basis-field-and-viewpoint.md"
NEW = (ARTICLE, SET)
RUNTIME = (*NEW, OWNER)
TARGET = "hearsay-naming-and-topic-frames.md"
PHRASE = "Сведения с чужих слов, называние и рамки темы"
PREFIX = "hearsay-naming-frames-"
TRACKING = "docs/translation-tracking.json"
SCOPE = "docs/translation-batches/w57-grammar-scope.json"
CHANGES = "docs/translation-batches/w57-span-changes.json"
CUES = "docs/translation-batches/w57-cue-review.json"
ACCEPTED = "docs/translation-batches/w57-grammar-reviewed-source.json"
OMITTED_ARTICLES = {
    "embedded-questions-and-reports.md": 1,
    "appearance-resemblance-and-impressions.md": 1,
    "explanations-quotations-and-endings.md": 1,
    "advice-certainty-and-partial-denial.md": 1,
}
DROPPED_NEXT = {
    PREFIX + "source": {1: "reports-questions-reports"},
    PREFIX + "sou": {1: "appearance-impressions-appearance-forms", 2: "appearance-impressions-rashii-uses"},
    PREFIX + "endings": {1: "n5-explanations-endings-quotation-markers"},
    PREFIX + "datte": {1: "conversation-connectors-register"},
    PREFIX + "naming": {1: "n5-explanations-endings-quotation-markers"},
    PREFIX + "topic": {1: "conversation-connectors-discourse"},
    PREFIX + "kato": {1: "reports-questions-reports"},
    PREFIX + "cleft": {0: "reports-questions-content-noticing"},
}
SPAN_EXCEPTIONS = {SET: (
    (PREFIX + "three-hours", "remove", 25, 28, "じゃあ"),
    (PREFIX + "walked-home", "remove", 48, 52, "しまって"),
)}
REVIEW_PIN = {
    "reviewer": "w57-hearsay-learner",
    "revision": "6efb51a802d9a6ba7df2e496e0b6e7f4d906de9d",
    "tree": "db320d4d72e0b4c759ee6b6d76f8a12d433c173b",
    "proposalSha256": "32e546e52e0c2c6b77fa21e1b060281b7517e7c8231a46facec9b408d982224b",
    "cueRegistrySha256": "cb0b83a1b7ae3dbf75dae8fdd435fe0fe7670d2b1005637ef5d7d3d9f3701575",
}
JAPANESE = re.compile(r"[ぁ-ゖァ-ヺ一-龯々〆ー]+")
RUSSIAN = re.compile("[А-Яа-яЁё]")
KANA_WORD = r"\bкан(?:а|е|у|ой|ою)\b"
ACCEPTS = r"(?<!\bне )\b(?:принима|допуска|засчитыв)"
LINK = re.compile(r"(?<!!)\[([^]]*)\]\(([^()\s]+)\)")
FORMATION = {"sou-sense", "hearsay-endings"}
INTERPRETATION = {"tkd-sense", "datte-sense", "toiunowa-sense", "judgment-vs-saying"}
INSERTION = {"source-vs-topic", "naming-slot", "association-vs-topic", "kato-sense", "cleft-person"}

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
    return errors


def adjusted_source(path, source, changes, available):
    adjusted = deepcopy(source)
    if path != SET:
        return adjusted, [f"{path}: unknown W57 set"]
    errors = span_change_errors({path: changes}, False)
    if errors:
        return adjusted, errors
    COMMON["apply_changes"](adjusted, changes, errors)
    groups = {g["id"]: g for g in adjusted.get("introductionGroups", [])}
    for identity in DROPPED_NEXT:
        if identity not in groups:
            errors.append(f"{identity}: registered next owner missing")
    for identity, group in groups.items():
        entries, drops = group.get("next", []), DROPPED_NEXT.get(identity, {})
        for index, target in drops.items():
            if index >= len(entries) or entries[index]["groupId"] != target:
                errors.append(f"{identity}: registered next omission at source index {index} differs")
            if target in available:
                errors.append(f"{identity}: omitted target {target} is now available")
        group["next"] = [entry for index, entry in enumerate(entries) if index not in drops]
        errors.extend(f"{identity}: kept target {entry['groupId']} is not internal and available"
                      for entry in group["next"]
                      if entry["groupId"] not in groups or entry["groupId"] not in available)
    return adjusted, errors


def cue_problems(path, source, russian):
    if path != SET:
        return [f"{path}: unknown W57 cue set"]
    originals, errors = {e["id"]: e for e in source["exercises"]}, []
    for exercise in russian["exercises"]:
        identity, cue = exercise["id"], exercise["translation"]
        original = originals.get(identity)
        if original is None:
            errors.append(f"{identity}: unknown cue owner")
            continue
        relation, en = original["relationship"], original["translation"]
        if relation not in FORMATION | INTERPRETATION | INSERTION:
            errors.append(f"{identity}: unregistered cue operation")
            continue
        prefix = "Образуйте" if relation in FORMATION else "Определите" if relation in INTERPRETATION else "Вставьте"
        if not cue.startswith(prefix):
            errors.append(f"{identity}: cue changes its formation/insertion/interpretation operation")
        if JAPANESE.findall(en) != JAPANESE.findall(cue):
            errors.append(f"{identity}: Japanese bases, readings, alternatives or endings differ")
        if relation in FORMATION and any(answer in cue and answer not in en for answer in original["acceptedAnswers"]):
            errors.append(f"{identity}: formation cue adds a complete accepted answer")
        requirements, definitions = [], []
        if relation in FORMATION:
            requirements.extend(("прост", "врем", KANA_WORD, "кандзи", "чужих слов|передач|сообщен|пересказ"))
            if relation == "sou-sense":
                requirements.extend(("контекст", "внешн|выгляд|впечатлен"))
            else:
                requirements.extend(("сохран", "полярност|утвердительн.*отриц|отриц.*утвердительн"))
        elif relation == "source-vs-topic":
            requirements.extend(("только", r"перед\s+пропуск", "источник", "сведен|информац|сообщен", "действ",
                                 "вариант|написан", ACCEPTS))
        elif relation == "naming-slot":
            requirements.extend(("только", "назван|имя|имен", "существительн", "тем", "объясн|поясн",
                                 "оцен", ACCEPTS,
                                 r"(?:сокращ|стяж[её]н)[^.;]*не\s+(?:принима|допуска|засчитыв)"
                                 r"|не\s+(?:принима|допуска|засчитыв)[^.;]*(?:сокращ|стяж[её]н)"
                                 r"|(?:сокращ|стяж[её]н)[^.,;]*[—–-]\s*нет\b"))
        elif relation == "association-vs-topic":
            requirements.extend(("только", "ассоциац|вспом|напомин|напомн", "тем", "действ", ACCEPTS))
        elif relation == "kato-sense":
            requirements.extend(("только", "вопрос", "ответ|отвеч", "осторож|предварительн|скорее",
                                 "предпочт|оцен", ACCEPTS))
        elif relation == "cleft-person":
            requirements.extend(("выдел|подч[её]рк|выдвиг", "того|человек|участник|лиц",
                                 KANA_WORD, ACCEPTS))
        elif relation == "tkd-sense":
            definitions = [("伝聞", "結論", "услыш|прочита|чужих слов|сообщен"), ("結論", None, "факт")]
        elif relation == "datte-sense":
            definitions = [("伝聞", "理由", "чужих слов|говорят|сообщен"),
                           ("理由", "強調", "причин|оправдан"), ("強調", None, "даже")]
        elif relation == "toiunowa-sense":
            definitions = [("定義", "理由", "значен|означа|значит"),
                           ("理由", None, "причин"), ("理由", None, "только что|предшеств|сказан")]
        elif relation == "judgment-vs-saying":
            requirements.extend((r"чья|чь[её]|\bчью\b|кому", "напечатан|данн.*оконч"))
            definitions = [("話し手", "一般", "собствен|самого"), ("話し手", "一般", "говорящ"),
                           ("一般", None, "общ|передан|сообщ")]
        if relation in INTERPRETATION and any(option["label"] not in cue for option in original["options"]):
            errors.append(f"{identity}: category label missing")
        normalized_cue = re.sub(r"\s+", " ", cue)
        errors.extend(f"{identity}: cue loses source requirement {rule}"
                      for rule in requirements if not re.search(rule, normalized_cue, re.I))
        for left, right, rule in definitions:
            start, end = cue.find(left), cue.find(right) if right else len(cue)
            if start < 0 or end <= start or not re.search(rule, cue[start:end], re.I):
                errors.append(f"{identity}: category {left} loses its symmetric definition")
    if REUSE["partitions"](source["exercises"]) != REUSE["partitions"](russian["exercises"]):
        errors.append("cue partition membership differs from source")
    return errors


def article_errors(source, russian, present):
    source, russian = source.replace("\r\n", "\n"), russian.replace("\r\n", "\n")
    urls, actual = [url for _, url in LINK.findall(source)], [url for _, url in LINK.findall(russian)]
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
        return [f"{path}: unknown W57 owner"]
    phrase, wrapper = PHRASE.encode(), f"[{PHRASE}]({TARGET})".encode()
    errors = []
    if base.count(phrase) != 1 or final.count(wrapper) != 1:
        errors.append("expected one exact wrapper for the baseline phrase")
    for name, raw in (("source", source), ("Russian", final)):
        if sum(url.split("#", 1)[0] == TARGET for _, url in LINK.findall(raw.decode())) != 1:
            errors.append(f"{name}: expected exactly one target link")
    if final.replace(wrapper, phrase) != base:
        errors.append("removing only the wrapper does not restore the exact baseline bytes")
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
            errors.append(f"{exercise['id']}: word links are outside W57")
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
               "docs/grammar-vocabulary-review.json", "tools/test_w57_closure.py"}
    return sorted(path for path in changed if path not in support
                  and not re.fullmatch(r"docs/translation-batches/w57-[a-z0-9-]+\.(?:py|json|md)", path))


def binding_errors(binding, raw, blob):
    expected = {"gitBlob": blob, "rawSha256": sha256(raw).hexdigest(),
                "lfSha256": sha256(raw.replace(b"\r\n", b"\n")).hexdigest(),
                "rawBytes": len(raw), "lines": len(raw.splitlines()),
                "CRLF": raw.count(b"\r\n"), "bareLF": raw.count(b"\n") - raw.count(b"\r\n")}
    return [f"immutable binding {key} differs" for key, value in expected.items() if binding.get(key) != value]


def scope_errors(scope):
    errors = []
    expected = {"sourceCommit": SOURCE, "intakeBaselineCommit": BASE, "runtimePaths": list(RUNTIME),
                "newPaths": list(NEW), "ownerPaths": [OWNER], "postW55OwnerPaths": []}
    errors.extend(f"scope {key} differs from the approved boundary" for key, value in expected.items()
                  if scope.get(key) != value)
    for field, count in (("w50RuntimePaths", 100), ("w52RuntimePaths", 100),
                         ("w54PrecursorRuntimePaths", 9), ("w55RuntimePaths", 3),
                         ("formalNounCardReservation", 20)):
        values = scope.get(field, [])
        if len(values) != count or len(set(values)) != count or set(values) & set(RUNTIME):
            errors.append(f"{field}: captured lane inventory is incomplete, duplicated or overlapping")
    return errors


def phase_errors(scope, stage):
    technical = ("w55TechnicalClearedTree" if "w55TechnicalClearedTree" in scope
                 else "w55TechnicalClearedRevision")
    fields = {
        "preflight": (),
        "runtime": ("w55LearnerAcceptedRevision",),
        "learner": ("w55LearnerAcceptedRevision", technical),
        "ledger": ("w55LearnerAcceptedRevision", technical,
                   "w55MergeCommit", "publicationBaselineCommit"),
    }
    if stage not in fields:
        return [f"unknown W57 phase: {stage}"]
    return [f"{stage} requires the coordinator-confirmed immutable {field}"
            for field in fields[stage]
            if not isinstance(scope.get(field), str) or not re.fullmatch("[0-9a-f]{40}", scope[field])]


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
    if any(path in old_paths for path in NEW) or [r["path"] for r in new["records"]] != old_paths + list(NEW):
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
    errors.extend(f"{path}: acceptance {key} differs from current source/learner/baseline bytes"
                  for path, row in records.items() for key in fields
                  if key in row and accepted.get(path, {}).get(key) != row[key])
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
    errors.extend(f"acceptance evidence {path!r} is not committed"
                  for path in (*evidence, receipt.get("controllerResolution"), proposal.get("path")) if path not in artifacts)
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
    if not pin.get("reviewer") or any(cue_review.get(key) != value for key, value in attribution.items()):
        errors.append("cue review attribution differs from independent reviewer/revision/tree")
    cue_evidence = cue_review.get("reviewEvidence") or []
    errors.extend(f"cue review evidence {path!r} is not committed" for path in cue_evidence if path not in artifacts)
    derived = cue_review.get("derivedFrom") or {}
    path = derived.get("path")
    if path not in artifacts or path not in cue_evidence:
        return errors + ["cue review must derive from the committed reviewer registry in its evidence"]
    raw = artifacts[path]
    if derived.get("rawSha256") != pin["cueRegistrySha256"] or sha256(raw).hexdigest() != pin["cueRegistrySha256"]:
        errors.append("derived registry differs from independently delivered bytes")
    registry = json.loads(raw)
    if any(registry.get(key) != value for key, value in attribution.items()):
        errors.append("derived registry itself has incorrect reviewer/revision/tree attribution")
    if registry.get("sets") != cue_review.get("sets"):
        errors.append("cue partitions differ from independent registry")
    return errors


def source_counts(data):
    partitions = REUSE["partitions"](data["exercises"])
    return {
        "exercises": len(data["exercises"]),
        "spans": sum(len(e["vocabulary"]["spans"]) for e in data["exercises"]),
        "vocabularyObjects": sum("vocabulary" in e for e in data["exercises"]),
        "wordLinks": sum("word" in span for e in data["exercises"] for span in e["vocabulary"]["spans"]),
        "constructions": len(data["constructions"]), "relationships": len(data["relationships"]),
        "groups": len(data["introductionGroups"]), "cuePartitions": len(partitions),
        "singletons": sum(len(partition) == 1 for partition in partitions),
        "acceptedAnswers": sum(len(e["acceptedAnswers"]) for e in data["exercises"]),
        "distinctAcceptedAnswers": len({answer for e in data["exercises"] for answer in e["acceptedAnswers"]}),
        "ordinaryOptions": sum(len(e["options"]) for e in data["exercises"]),
        "extraCorrectOptions": sum(len(e.get("additionalCorrectOptions", [])) for e in data["exercises"]),
        "next": sum(len(g.get("next", [])) for g in data["introductionGroups"]),
    }


def scope_snapshot(revision, tree_only=False):
    revision = git("rev-parse", "--verify", revision + ("^{tree}" if tree_only else "^{commit}")).decode().strip()
    tree = revision if tree_only else git("rev-parse", "--verify", revision + "^{tree}").decode().strip()
    present = set(filter(None, git("ls-tree", "-r", "--name-only", "-z", revision).decode().split("\0")))
    result = {"snapshot": revision, "revision": None if tree_only else revision, "tree": tree,
              "snapshotKind": "tree" if tree_only else "commit", "candidateAncestryChecked": False,
              "source": SOURCE, "records": {}, "errors": [],
              "verifiedContract": False, "verifiedLedger": False}
    errors = result["errors"]
    if SCOPE not in present:
        errors.append("missing W57 scope")
        return result, None, present, {}, {}
    scope = json.loads(git("show", f"{revision}:{SCOPE}"))
    errors.extend(scope_errors(scope))
    base = scope.get("publicationBaselineCommit") or scope.get("authoringBaselineCommit")
    if not isinstance(base, str) or not re.fullmatch("[0-9a-f]{40}", base):
        errors.append("baseline must be an immutable full commit")
        return result, scope, present, {}, {}
    result.update(base=base, publicationBaselineRecorded=bool(scope.get("publicationBaselineCommit")))
    if git("merge-base", BASE, base).decode().strip() != BASE:
        errors.append("baseline must descend from intake main")
    if not tree_only:
        result["candidateAncestryChecked"] = True
        if git("merge-base", base, revision).decode().strip() != base:
            errors.append("baseline must be an ancestor of candidate")
    base_paths = set(git("ls-tree", "-r", "--name-only", "-z", base).decode().split("\0"))
    errors.extend(f"{path}: new object already exists at baseline" for path in NEW if path in base_paths)
    if OWNER not in base_paths:
        errors.append("baseline owner is missing")
        return result, scope, present, {}, {}
    source = {path: git("show", f"{SOURCE}:{path}") for path in RUNTIME}
    prior = {OWNER: git("show", f"{base}:{OWNER}")}
    for path, raw in source.items():
        binding = scope.get("sourceBindings", {}).get(path, {})
        if (binding.get("revision") != SOURCE or binding.get("path") != path
                or binding.get("repository") != "stop-cran/learning-japanese"):
            errors.append(f"{path}: source repository/revision/path binding differs")
        blob = git("rev-parse", f"{SOURCE}:{path}").decode().strip()
        errors.extend(f"{path}: {error}" for error in binding_errors(binding, raw, blob))
    binding = scope.get("ownerBindings", {}).get(OWNER, {})
    if binding.get("repository") != "stop-cran/learning-japanese-ru" or binding.get("path") != OWNER:
        errors.append("baseline owner repository/path binding differs")
    blob = git("rev-parse", f"{base}:{OWNER}").decode().strip()
    errors.extend(f"{OWNER}: {error}" for error in binding_errors(binding, prior[OWNER], blob))
    data = json.loads(source[SET])
    result["sourceCounts"] = source_counts(data)
    if scope.get("sourceCounts") != result["sourceCounts"]:
        errors.append("frozen source counts differ from immutable bytes")
    actual_cues = {}
    for exercise in data["exercises"]:
        actual_cues.setdefault(exercise["translation"], []).append(exercise["id"])
    if scope.get("cuePartitions") != [{"sourceCue": cue, "exerciseIds": ids} for cue, ids in actual_cues.items()]:
        errors.append("frozen exact source cue partitions differ")
    if scope.get("effectiveRequires") != {group["id"]: group.get("requires", []) for group in data["introductionGroups"]}:
        errors.append("frozen requires differ from immutable groups")
    available = COMMON["groups_at"](base, base_paths) | {group["id"] for group in data["introductionGroups"]}
    errors.extend(adjusted_source(SET, data, [], available)[1])
    urls = [url for _, url in LINK.findall(source[ARTICLE].decode())]
    if scope.get("articleLinks") != urls or scope.get("articleOmissions") != sorted(OMITTED_ARTICLES):
        errors.append("frozen article links or omissions differ")
    for url in OMITTED_ARTICLES:
        if "articles/" + url in base_paths:
            errors.append(f"{url}: omitted article is available on baseline")
    result["phaseBlocks"] = {phase: phase_errors(scope, phase) for phase in ("runtime", "learner", "ledger")}
    result["verifiedContract"] = not errors
    return result, scope, present, source, prior


def snapshot(revision, ledger=False, preflight=False, tree_only=False):
    if ledger and tree_only:
        raise ValueError("ledger acceptance requires a committed snapshot")
    result, scope, present, source, prior = scope_snapshot(revision, tree_only)
    errors = result["errors"]
    if errors or preflight:
        return result
    errors.extend(phase_errors(scope, "ledger" if ledger else "runtime"))
    revision, base = result["snapshot"], result["base"]
    if ledger and not errors and git("merge-base", scope["w55MergeCommit"], base).decode().strip() != scope["w55MergeCommit"]:
        errors.append("adoption baseline must contain the coordinator-confirmed W55 merge")
    errors.extend(f"{path}: missing W57 file" for path in (*RUNTIME, CHANGES) if path not in present)
    if errors:
        return result
    russian = {path: git("show", f"{revision}:{path}") for path in RUNTIME}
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
    errors.extend(f"{path}: outside W57 scope" for path in outside_scope(filter(None, changed)))
    if not ledger:
        return result
    old, new = (json.loads(git("show", f"{rev}:{TRACKING}")) for rev in (base, revision))
    before, after = omission_counts(old["records"]), omission_counts(new["records"])
    result["omissions"] = {
        field: {"before": before[field], "after": after[field], "delta": [a - b for a, b in zip(after[field], before[field])]}
        for field in before
    }
    old_rows = {row["path"]: row for row in old["records"]}
    omissions = {SET: [], ARTICLE: sorted(OMITTED_ARTICLES),
                 OWNER: [url for url in old_rows[OWNER].get("omittedOptionalLinks", []) if url != TARGET]}
    errors.extend(ledger_errors(old, new, {path: (source[path], russian[path], omissions[path]) for path in RUNTIME}))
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
    artifacts = {path: git("show", f"{revision}:{path}") for path in evidence if path in present}
    reviewed = {}
    if REVIEW_PIN:
        pin = REVIEW_PIN["revision"]
        try:
            reviewed = {"revision": git("rev-parse", "--verify", f"{pin}^{{commit}}").decode().strip(),
                        "tree": git("rev-parse", "--verify", f"{pin}^{{tree}}").decode().strip(),
                        "ancestor": git("merge-base", pin, revision).decode().strip() == pin,
                        "files": {path: git("show", f"{pin}:{path}") for path in RUNTIME}}
        except subprocess.CalledProcessError as exc:
            errors.append(f"independent review snapshot cannot be read: git exit {exc.returncode}")
    errors.extend(provenance_errors(receipt, cue_review, artifacts, reviewed, russian, REVIEW_PIN))
    result["verifiedLedger"] = not errors
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--revision", default="HEAD")
    target.add_argument("--tree", help="Signature-free pre-adoption snapshot; no commit ancestry or ledger acceptance")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--preflight", action="store_true")
    modes.add_argument("--ledger", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    if args.ledger and args.tree is not None:
        parser.error("--ledger requires a committed snapshot, not --tree")
    result = snapshot(args.tree if args.tree is not None else args.revision,
                      args.ledger, args.preflight, tree_only=args.tree is not None)
    if args.output:
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({key: result.get(key) for key in (
        "revision", "tree", "snapshotKind", "candidateAncestryChecked", "errors", "sourceCounts",
        "verifiedContract", "verifiedLedger", "phaseBlocks")}, ensure_ascii=False))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
