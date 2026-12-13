"""Check W59's immutable scope and Russian adaptation, not semantic or device acceptance."""

import argparse
from collections import Counter, defaultdict
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import runpy
import subprocess


SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
BASE = "1e036f0c95f55d5ebec6dffeece0ee0459e23f30"
DEGREE = "grammar/degree-and-polarity.json"
MEANS = "grammar/means-and-scope.json"
ZUTSU = "grammar/quantity-zutsu.json"
SETS = (DEGREE, MEANS, ZUTSU)
ARTICLE = "articles/quantity-ranges-and-frequency.md"
LISTING = "articles/japanese-listing-and-examples.md"
NUMBERS = "articles/numbers-and-counters.md"
NEW = (ARTICLE, *SETS)
OWNERS = (LISTING, NUMBERS)
RUNTIME = (*NEW, *OWNERS)
TARGET = "quantity-ranges-and-frequency.md"
SCOPE = "docs/translation-batches/w59-grammar-scope.json"
CHANGES = "docs/translation-batches/w59-span-changes.json"
CUES = "docs/translation-batches/w59-cue-review.json"
ACCEPTED = "docs/translation-batches/w59-grammar-reviewed-source.json"
TRACKING = "docs/translation-tracking.json"
READONLY = ("words/あまり.md", "words/全然.md", "words/ほとんど.md", "words/以内.md")
SPAN_EXCEPTIONS = {path: () for path in SETS}
REVIEW_PIN = None
JAPANESE = re.compile(r"[ぁ-ゖァ-ヺ一-龯々〆ー]+")
RUSSIAN = re.compile("[А-Яа-яЁё]")
LINK = re.compile(r"(?<!!)\[([^]\n]*)\]\(([^()\s]+)\)")
OMISSIONS = {
    "comparisons-change-and-degree.md": 1,
    "only-and-unexpected-inclusion.md": 1,
    "koto-wake-and-formal-nouns.md#practicing-quantities-and-action-patterns": 2,
    "koto-wake-and-formal-nouns.md#common-formal-nouns-and-close-grammatical-neighbors": 1,
    "noun-descriptions-and-activities.md": 1,
    "noni-and-concessive-contrasts.md": 1,
    "comparisons-change-and-degree.md#一番-identify-the-set-before-choosing-its-maximum": 1,
    "focus-limits-and-intervals.md": 1,
    "adverbs-with-negative-endings.md": 1,
}
SOURCE_ANCHORS = {
    7: "7-distribution-and-increments",
    8: "8-degree-and-polarity-in-context",
    9: "9-a-part-and-the-amount-left",
    13: "13-returning-after-a-gap",
}
NUMBERS_SOURCE_ANCHOR = "intermediate-quantities-grouping-fractions-and-uncertain-amounts"
NUMBERS_HEADING = "## Следующий этап: группы разрядов, дроби и неточные количества"
WRAPPERS = {
    LISTING: (("Тема количества, диапазонов и частотности", None),),
    NUMBERS: (
        ("отдельный грамматический разбор", None),
        ("разбора распределения и постепенного изменения", 7),
        ("самостоятельного определения этой величины", 9),
        ("Возвращение после перерыва", 13),
    ),
}

REUSE = runpy.run_path(str(Path(__file__).with_name("w39-closure-check.py")))
COMMON = REUSE["COMMON"]
git = REUSE["git"]
projection_errors = REUSE["projection_errors"]
accepted_cue_errors = REUSE["accepted_cue_errors"]
slug = runpy.run_path(str(Path(__file__).with_name("w29-closure-check.py")))["slug"]
binding_errors = runpy.run_path(str(Path(__file__).with_name("w53-closure-check.py")))["binding_errors"]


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


def effective_requires(data):
    foundation = data.get("foundationRequirements", {}).get("requires", {})
    return {g["id"]: sorted(set(g.get("requires", [])) | set(foundation.get(g["id"], [])))
            for g in data.get("introductionGroups", [])}


def adjusted_source(path, source, changes, available):
    adjusted = deepcopy(source)
    errors = span_change_errors({path: changes}, False)
    if errors:
        return adjusted, errors
    COMMON["apply_changes"](adjusted, changes, errors)
    for group in adjusted.get("introductionGroups", []):
        if group.get("next"):
            errors.append(f"{group['id']}: W59 source has no next entries to restore or omit")
    errors.extend(f"{identity}: W59 effective requires must remain empty"
                  for identity, requires in effective_requires(adjusted).items() if requires)
    return adjusted, errors


def cue_partition_errors(source, russian):
    def membership(sets):
        partitions = defaultdict(set)
        for path, data in sets.items():
            for e in data["exercises"]:
                partitions[e["translation"]].add((path, e["id"]))
        return {frozenset(ids) for ids in partitions.values()}

    errors = []
    if set(source) != set(russian) or membership(source) != membership(russian):
        errors.append("global cue membership differs from source, including cross-set shared cues")
    for path in set(source) & set(russian):
        if REUSE["partitions"](source[path]["exercises"]) != REUSE["partitions"](russian[path]["exercises"]):
            errors.append(f"{path}: per-set cue membership differs from source")
    return errors


def source_counts(sets):
    exercises = [e for data in sets.values() for e in data["exercises"]]
    partitions = [REUSE["partitions"](data["exercises"]) for data in sets.values()]
    return {
        "sets": len(sets), "exercises": len(exercises),
        "spans": sum(len(e["vocabulary"]["spans"]) for e in exercises),
        "vocabularyObjects": sum("vocabulary" in e for e in exercises),
        "wordLinks": sum("word" in s for e in exercises for s in e["vocabulary"]["spans"]),
        "constructions": sum(len(d["constructions"]) for d in sets.values()),
        "relationships": sum(len(d["relationships"]) for d in sets.values()),
        "groups": sum(len(d["introductionGroups"]) for d in sets.values()),
        "ordinaryOptions": sum(len(e["options"]) for e in exercises),
        "extraCorrectBranches": sum(len(e.get("additionalCorrectOptions", [])) for e in exercises),
        "acceptedOccurrences": sum(len(e["acceptedAnswers"]) for e in exercises),
        "sumPerSetDistinctAccepted": sum(len({a for e in d["exercises"] for a in e["acceptedAnswers"]})
                                         for d in sets.values()),
        "globalDistinctAccepted": len({a for e in exercises for a in e["acceptedAnswers"]}),
        "sumPerSetCuePartitions": sum(len(p) for p in partitions),
        "globalDistinctCues": len({e["translation"] for e in exercises}),
        "singletonCues": sum(len(ids) == 1 for p in partitions for ids in p),
        "next": sum(len(g.get("next", [])) for d in sets.values() for g in d["introductionGroups"]),
    }


NUMERIC_QUESTIONS = {
    "stickers-unit": (r"накле", r"(?:один|одному|1)\s+(?:реб[её]нок|реб[её]нку)"),
    "stickers-total": (r"накле", r"(?:тро[её]|тр[еи]|3)", r"(?:в\s+сумме|всего|суммар|общ)"),
    "containers-unit": (r"миллилитр", r"(?:одн|1\s).*(?:[её]мкост|контейнер)"),
    "containers-total": (r"миллилитр", r"(?:дв[ае]|двух|2)\s+(?:[её]мкост|контейнер)", r"(?:всего|сумме|общ)"),
    "reading-days-unit": (r"новых\s+страниц", r"(?:один\s+день|одн[оу].*дн|1\s+день)"),
    "reading-days-total": (r"новых\s+страниц", r"(?:четыре|четыр[её]х|4)\s+(?:дня|дней)"),
    "entry-groups-unit": (r"кажд", r"ровно\s+один\s+раз", r"сколько\s+(?:студент|ученик|учащ)", r"групп"),
    "entry-groups-total": (r"кажд", r"ровно\s+один\s+раз", r"сколько\s+(?:входящих\s+)?групп",
                           r"(?:десять|десят[ьи]|10)\s+(?:студент|ученик|учащ)"),
}
CLAIMS = {
    "stickers-follows": (r"кажд", r"получ", r"(?:дв[ае]|2)\s+накле"),
    "stickers-not-established": (r"доказ|следует|означ", r"(?:трое|тр[еи]|3)", r"получ",
                                r"одновременн|од(?:ин|но).*(?:момент|мгновен)"),
    "spring-warming-follows": (r"потепл|тепл", r"постепен|небольш.*(?:шаг|приращ|прибав)"),
    "spring-warming-not-established": (r"общ|суммар", r"потепл|тепл", r"обязательн|долж",
                                       r"небольш|малым|мал[ао]"),
    "finished-photos-follows": (r"фотограф", r"понемногу|небольш", r"вся\s+работ|всю\s+работ|полностью",
                                r"закон|заверш", r"вчера"),
    "finished-photos-not-established": (r"работ", r"обязательн|долж", r"вс[её]\s+ещ[её]|до\s+сих\s+пор",
                                       r"не\s+(?:закон|заверш)", r"ずつ"),
    "timer-increments-follows": (r"таймер", r"увелич|прибав|продл", r"(?:шесть|6)\s+минут",
                                 r"сумме|общ|всего"),
    "timer-increments-not-established": (r"общ|суммар|всего", r"(?:шесть|6)\s+минут",
                                        r"означ|след|знач", r"од(?:ин|но|ну)\s+(?:раз|измен|настрой|установ)"),
}


def cue_problems(path, source, russian):
    if path not in SETS:
        return [f"{path}: unknown W59 cue set"]
    errors, originals = [], {e["id"]: e for e in source["exercises"]}
    for e in russian["exercises"]:
        identity, cue = e["id"], e["translation"]
        original = originals.get(identity)
        if original is None:
            errors.append(f"{identity}: unknown cue owner")
            continue
        en = original["translation"]

        def require(pattern, meaning, text=cue):
            if not re.search(pattern, text, re.IGNORECASE):
                errors.append(f"{identity}: cue must retain {meaning}")

        if JAPANESE.findall(en) != JAPANESE.findall(cue):
            errors.append(f"{identity}: cue Japanese bases, readings, labels or order differ")
        if en.startswith("Insert only "):
            require(r"вставьте\s+только", "insertion of only the requested expression")
            require(r"нул|ноль|равн\w*\s+0", "literal zero")
            require(r"полн\w*\s+отрица", "explicit complete denial")
            require(r"не\s+преуменьш", "no understatement")
            require(r"(?:принима|допуска|засчитыва).*(?:вариант|написан)", "recognized spellings")
        elif en.startswith("Complete the statement using "):
            require(r"скопируйте", "copying a supplied completion rather than forming another")
            require(r"хираган", "hiragana acceptance")
            require(r"только\s+пропущенн\w*\s+глагол", "only the missing verb")
            require(r"не\s+повторяйте\s+ほとんど", "no repetition of hotondo")
        elif en.startswith(("From the Japanese text alone,", "Does the stated claim necessarily follow")):
            require(r"определите|оцените|проверьте", "interpretation rather than form production")
            require(r"японск\w*\s+(?:текст|сообщен)", "the Japanese text as evidence")
            positive, separator, negative = cue.partition("言えない")
            if not separator or not re.search(r"\b(?:подтвержд|след)", positive, re.IGNORECASE):
                errors.append(f"{identity}: supported label definition is missing")
            require(r"не\s+(?:подтвержд|установл|доказан)", "not-established label, not a false verdict", negative)
            if en.startswith("From the Japanese text alone,"):
                require(r"только\s+по|исключительно\s+по|лишь\s+по", "text-only judgment")
                require(r"не\s+(?:обязательно|означает)[^.!?;]*(?:ложн|неверн)", "unestablished need not be false")
            else:
                require(r"(?:принима|допуска|засчитыва).*\bкан[аыуе]?\b", "kana acceptance")
                require(r"не\s+означает[^.!?;]*(?:противоположн|обратн)", "no automatic opposite conclusion")
                claim = re.split(r"\bУтверждение\s*:\s*", cue, flags=re.IGNORECASE)
                suffix = identity.removeprefix("quantity-zutsu-")
                if len(claim) != 2 or suffix not in CLAIMS:
                    errors.append(f"{identity}: one registered claim-to-judge must remain")
                else:
                    for pattern in CLAIMS[suffix]:
                        require(pattern, "the particular claim to judge, without announcing its verdict", claim[1])
        elif en.startswith("Interpret the Japanese report;"):
            require(r"только\s+(?:для\s+)?описан", "counting only the described activity")
            require(r"только\s+арабск\w*\s+цифр", "Arabic digits only")
            require(r"без\s+единиц", "no unit in the answer")
            suffix = identity.removeprefix("quantity-zutsu-")
            if suffix not in NUMERIC_QUESTIONS:
                errors.append(f"{identity}: unregistered numeric operation")
            else:
                for pattern in NUMERIC_QUESTIONS[suffix]:
                    require(pattern, "the requested unit/total and counted object")
        else:
            errors.append(f"{identity}: unknown source operation")
    return errors


def headings(text):
    result, fence = [], None
    for line in text.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            if fence is None:
                fence = marker[1][0]
            elif marker[1][0] == fence:
                fence = None
        elif fence is None and re.match(r"^#{1,6} ", line):
            result.append(line)
    return result


def article_anchors(russian):
    found, errors, all_headings = {}, [], headings(russian)
    for number in SOURCE_ANCHORS:
        matches = [h for h in all_headings if re.match(rf"^## {number}\. ", h)]
        if len(matches) != 1 or not RUSSIAN.search(matches[0]):
            errors.append(f"section {number}: expected one Russian heading")
            continue
        anchor = slug(matches[0])
        if sum(slug(h) == anchor for h in all_headings) != 1:
            errors.append(f"section {number}: ambiguous Russian heading slug")
        found[number] = anchor
    return found, errors


def owner_errors(path, source, base, final, article):
    if path not in OWNERS:
        return [f"{path}: unknown W59 owner"]
    anchors, errors = article_anchors(article)
    expected, reversed_bytes = base, final
    source_urls = [url for _, url in LINK.findall(source.decode()) if url.split("#", 1)[0] == TARGET]
    approved_urls = [TARGET + ("#" + SOURCE_ANCHORS[section] if section else "")
                     for _, section in WRAPPERS[path]]
    if source_urls != approved_urls:
        errors.append(f"{path}: source owner restoration targets or order differ")
    for phrase, section in WRAPPERS[path]:
        if section and section not in anchors:
            continue
        url = TARGET + ("#" + anchors[section] if section else "")
        plain, wrapper = phrase.encode(), f"[{phrase}]({url})".encode()
        if base.count(plain) != 1 or final.count(wrapper) != 1:
            errors.append(f"{path}: expected one exact wrapper for {phrase}")
        expected = expected.replace(plain, wrapper)
        reversed_bytes = reversed_bytes.replace(wrapper, plain)
    if final != expected or reversed_bytes != base:
        errors.append(f"{path}: wrapper reversal does not reproduce exact owner bytes")
    return errors


def local_target(owner, url):
    path = url.split("#", 1)[0]
    return posixpath.normpath(posixpath.join(posixpath.dirname(owner), path)) if path else owner


def article_errors(source, russian, present, numbers):
    anchors, errors = article_anchors(russian)
    urls = [url for _, url in LINK.findall(source)]
    visible = lambda text: LINK.sub(lambda m: m[1], text)
    if JAPANESE.findall(visible(source)) != JAPANESE.findall(visible(russian)):
        errors.append("article Japanese text or order differs")
    if [len(h.split(" ", 1)[0]) for h in headings(source)] != [len(h.split(" ", 1)[0]) for h in headings(russian)]:
        errors.append("article heading hierarchy differs")
    number_headings = headings(numbers)
    number_slug = slug(NUMBERS_HEADING)
    if NUMBERS_HEADING not in number_headings or sum(slug(h) == number_slug for h in number_headings) != 1:
        errors.append("Numbers target must resolve uniquely to its existing Russian heading")
    replacements = {"#" + SOURCE_ANCHORS[n]: "#" + anchors[n] for n in (7, 8) if n in anchors}
    replacements["numbers-and-counters.md#" + NUMBERS_SOURCE_ANCHOR] = "numbers-and-counters.md#" + number_slug
    expected = [replacements.get(url, url) for url in urls if url not in OMISSIONS]
    current = [url for _, url in LINK.findall(russian)]
    if current != expected:
        errors.append("article ordered links differ after approved omissions and Russian fragment rebinding")
    for url, count in OMISSIONS.items():
        if urls.count(url) != count:
            errors.append(f"{url}: source omission occurrence count differs")
        if local_target(ARTICLE, url) in present:
            errors.append(f"{url}: omitted article is now available; reseal required")
    documents = {ARTICLE: russian, NUMBERS: numbers}
    for url in current:
        if url.startswith(("https://", "http://")):
            continue
        target = local_target(ARTICLE, url)
        if target not in present:
            errors.append(f"{url}: retained local target is absent")
        if "#" in url:
            fragment = url.split("#", 1)[1]
            matching = [h for h in headings(documents.get(target, "")) if slug(h) == fragment]
            if len(matching) != 1 or not RUSSIAN.search(matching[0]):
                errors.append(f"{url}: fragment must resolve uniquely to a Russian heading")
    return errors


def outside_scope(paths):
    support = {TRACKING, "docs/translation-progress.json", "docs/grammar-vocabulary-review.json",
               "manifest.json", "tools/test_w59_closure.py"}
    return sorted(path for path in paths if path not in RUNTIME and path not in support
                  and not re.fullmatch(r"docs/translation-batches/w59-[a-z0-9-]+\.(?:py|json|md)", path))


def phase_errors(scope, phase):
    required = {
        "preflight": (),
        "runtime": ("w57LearnerAcceptedTree",),
        "learner": ("w57LearnerAcceptedTree", "w57TechnicalClearedTree"),
        "ledger": ("w57LearnerAcceptedTree", "w57TechnicalClearedTree",
                   "w55MergeCommit", "w57MergeCommit", "publicationBaselineCommit"),
    }
    if phase not in required:
        return [f"unknown W59 phase: {phase}"]
    return [f"{phase} requires the coordinator-confirmed immutable {key}" for key in required[phase]
            if not isinstance(scope.get(key), str) or not re.fullmatch("[0-9a-f]{40}", scope[key])]


def scope_errors(scope):
    expected = {"sourceCommit": SOURCE, "intakeBaselineCommit": BASE, "runtimePaths": list(RUNTIME),
                "newPaths": list(NEW), "ownerPaths": list(OWNERS), "postW55W57OwnerPaths": []}
    errors = [f"scope {key} differs from the approved boundary"
              for key, value in expected.items() if scope.get(key) != value]
    for field, count in (("w52RuntimePaths", 100), ("w54RuntimePaths", 100),
                         ("w55RuntimePaths", 3), ("w57RuntimePaths", 3), ("formalNounCardReservation", 19)):
        values = scope.get(field, [])
        if len(values) != count or len(set(values)) != count or set(values) & set(RUNTIME):
            errors.append(f"{field}: captured lane inventory is incomplete, duplicated or overlapping")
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
        if any("word" in s for s in exercise.get("vocabulary", {}).get("spans", [])):
            errors.append(f"{exercise['id']}: adding a word button is outside W59")
    before = COMMON["canonical"](COMMON["projection"](adjusted, (), []))
    after = COMMON["canonical"](COMMON["projection"](russian, (), []))
    return {
        "sourceProjectionSha256": sha256(before).hexdigest(),
        "russianProjectionSha256": sha256(after).hexdigest(),
        "counts": source_counts({path: russian}),
        "reviewedCueRegistryChecked": registry is not None,
    }, errors


def omission_counts(records):
    result = {}
    for field in ("omittedOptionalLinks", "omittedQuizExclusions", "omittedQuizReadings"):
        sizes = [sum(len(values) for values in row.get(field, {}).values())
                 if field == "omittedQuizReadings" else len(row.get(field, [])) for row in records]
        result[field] = [sum(sizes), sum(size > 0 for size in sizes)]
    return result


def ledger_errors(old, new, inputs):
    errors, old_rows = [], {r["path"]: r for r in old["records"]}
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
    for path in OWNERS:
        old_omissions = old_rows.get(path, {}).get("omittedOptionalLinks", [])
        if old_omissions.count(TARGET) != 1:
            errors.append(f"{path}: baseline must contain exactly one restored article omission")
        expected = [url for url in old_omissions if url != TARGET]
        if path not in inputs or inputs[path][2] != expected:
            errors.append(f"{path}: remove only the single restored omission")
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
        errors.append("acceptance must cover exactly the six runtime files")
    fields = ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruRawSha256", "ruGitRawSha256",
              "ruSha256", "baseReviewedRawSha256", "omittedOptionalLinks")
    errors.extend(f"{path}: acceptance {key} differs from current source/learner/baseline bytes"
                  for path, row in records.items() for key in fields
                  if key in row and accepted.get(path, {}).get(key) != row[key])
    return errors


def provenance_errors(receipt, cues, artifacts, reviewed, russian, pin):
    if pin is None:
        return ["independent learner delivery has not yet been pinned for adoption"]
    errors, kind = [], pin.get("snapshotKind")
    if kind not in ("tree", "commit") or not re.fullmatch("[0-9a-f]{40}", pin.get("tree") or ""):
        errors.append("independent review pin needs an explicit snapshot kind and full tree")
    if ((kind == "tree" and ("revision" not in pin or pin["revision"] is not None))
            or (kind == "commit" and not re.fullmatch("[0-9a-f]{40}", pin.get("revision") or ""))):
        errors.append("independent review pin revision is incompatible with its snapshot kind")
    attribution = {"reviewer": pin.get("reviewer"), "reviewedRevision": pin.get("revision"),
                   "reviewedTree": pin.get("tree"), "reviewedSnapshotKind": kind}
    expected = {"status": "accepted-for-qualified-source-progress", "sourceCommit": SOURCE, "cueReview": CUES,
                **{k: v for k, v in attribution.items() if k != "reviewer"}}
    errors.extend(f"acceptance {key} differs from independent delivery"
                  for key, value in expected.items() if key not in receipt or receipt[key] != value)
    evidence, proposal = receipt.get("reviewEvidence") or [], receipt.get("proposal") or {}
    if not evidence:
        errors.append("acceptance requires committed review evidence")
    errors.extend(f"acceptance evidence {path!r} is not committed"
                  for path in (*evidence, receipt.get("controllerResolution"), proposal.get("path"))
                  if path not in artifacts)
    raw = artifacts.get(proposal.get("path"))
    if raw is not None:
        if len(raw) != proposal.get("rawBytes") or sha256(raw).hexdigest() != proposal.get("rawSha256"):
            errors.append("acceptance proposal bytes differ from its size/hash")
        if sha256(raw).hexdigest() != pin.get("proposalSha256") or json.loads(raw).get("reviewer") != pin.get("reviewer"):
            errors.append("proposal differs from independently delivered bytes or reviewer")
    if any(key not in reviewed or reviewed[key] != pin.get(key) for key in ("revision", "tree", "snapshotKind")):
        errors.append("reviewed snapshot identity differs from the independent pin")
    if reviewed.get("ancestor") is not (kind == "commit"):
        errors.append("only a reviewed commit can establish ancestry; a tree must not claim it")
    if reviewed.get("files") != russian:
        errors.append("candidate learner bytes differ from the review snapshot")
    if cues is None:
        return errors + ["missing independent cue registry provenance"]
    if not pin.get("reviewer") or any(k not in cues or cues[k] != v for k, v in attribution.items()):
        errors.append("cue attribution differs from independent reviewer/revision/tree/kind")
    cue_evidence = cues.get("reviewEvidence") or []
    errors.extend(f"cue evidence {path!r} is not committed" for path in cue_evidence if path not in artifacts)
    derived = cues.get("derivedFrom") or {}
    path = derived.get("path")
    if path not in artifacts or path not in cue_evidence:
        return errors + ["cue review must derive from the committed independent registry in its evidence"]
    raw = artifacts[path]
    if derived.get("rawSha256") != pin.get("cueRegistrySha256") or sha256(raw).hexdigest() != pin.get("cueRegistrySha256"):
        errors.append("derived registry differs from independently delivered bytes")
    registry = json.loads(raw)
    if any(k not in registry or registry[k] != v for k, v in attribution.items()):
        errors.append("derived registry itself has incorrect reviewer/revision/tree/kind attribution")
    if registry.get("sets") != cues.get("sets") or set(registry.get("sets", {})) != set(SETS):
        errors.append("cue sets or partitions differ from independent registry")
    return errors


def scope_snapshot(reference, tree_only=False):
    resolved = git("rev-parse", "--verify", reference + ("^{tree}" if tree_only else "^{commit}")).decode().strip()
    tree = resolved if tree_only else git("rev-parse", "--verify", resolved + "^{tree}").decode().strip()
    present = set(filter(None, git("ls-tree", "-r", "--name-only", "-z", resolved).decode().split("\0")))
    result = {"snapshot": resolved, "revision": None if tree_only else resolved, "tree": tree,
              "snapshotKind": "tree" if tree_only else "commit", "candidateAncestryChecked": False,
              "source": SOURCE, "records": {}, "errors": [], "verifiedContract": False, "verifiedLedger": False}
    errors = result["errors"]
    if SCOPE not in present:
        errors.append("missing W59 scope")
        return result, None, present, {}, {}
    scope = json.loads(git("show", f"{resolved}:{SCOPE}"))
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
        if git("merge-base", base, resolved).decode().strip() != base:
            errors.append("baseline must be an ancestor of candidate")
    base_paths = set(filter(None, git("ls-tree", "-r", "--name-only", "-z", base).decode().split("\0")))
    errors.extend(f"{p}: new object already exists at baseline" for p in NEW if p in base_paths)
    errors.extend(f"{p}: baseline owner or read-only card is absent" for p in (*OWNERS, *READONLY) if p not in base_paths)
    if any(p not in base_paths for p in (*OWNERS, *READONLY)):
        return result, scope, present, {}, {}
    source = {p: git("show", f"{SOURCE}:{p}") for p in RUNTIME}
    prior = {p: git("show", f"{base}:{p}") for p in OWNERS}
    if set(scope.get("sourceBindings", {})) != set(RUNTIME):
        errors.append("sourceBindings must cover exactly the six approved runtime paths")
    for path, raw in source.items():
        binding = scope.get("sourceBindings", {}).get(path, {})
        if (binding.get("revision") != SOURCE or binding.get("path") != path
                or binding.get("repository") != "stop-cran/learning-japanese"):
            errors.append(f"{path}: source repository/revision/path binding differs")
        errors.extend(f"{path}: {error}" for error in
                      binding_errors(binding, raw, git("rev-parse", f"{SOURCE}:{path}").decode().strip()))
    for field, paths in (("ownerBindings", OWNERS), ("readOnlyBindings", READONLY)):
        if set(scope.get(field, {})) != set(paths):
            errors.append(f"{field}: captured paths differ")
        for path in paths:
            binding = scope.get(field, {}).get(path, {})
            if (binding.get("repository") != "stop-cran/learning-japanese-ru"
                    or binding.get("path") != path or binding.get("revision") != BASE):
                errors.append(f"{path}: intake RU repository/revision/path binding differs")
            raw = prior[path] if path in prior else git("show", f"{base}:{path}")
            errors.extend(f"{path}: {error}" for error in
                          binding_errors(binding, raw, git("rev-parse", f"{base}:{path}").decode().strip()))
    data = {p: json.loads(source[p]) for p in SETS}
    result["sourceCounts"] = source_counts(data)
    if scope.get("sourceCounts") != result["sourceCounts"]:
        errors.append("frozen source counts differ from immutable bytes")
    actual_cues = {}
    for path, value in data.items():
        partition = {}
        for exercise in value["exercises"]:
            partition.setdefault(exercise["translation"], []).append(exercise["id"])
        actual_cues[path] = [{"sourceCue": cue, "exerciseIds": ids} for cue, ids in partition.items()]
        errors.extend(adjusted_source(path, value, [], set())[1])
    if scope.get("cuePartitions") != actual_cues:
        errors.append("frozen exact source cue partitions differ")
    if scope.get("effectiveRequires") != {p: effective_requires(d) for p, d in data.items()}:
        errors.append("frozen effective requires differ from immutable groups")
    urls = [url for _, url in LINK.findall(source[ARTICLE].decode())]
    omitted = sorted({url.split("#", 1)[0] for url in OMISSIONS})
    if scope.get("articleLinks") != urls or scope.get("articleOmissions") != omitted:
        errors.append("frozen article links or omissions differ")
    for url in omitted:
        if local_target(ARTICLE, url) in base_paths:
            errors.append(f"{url}: omitted article is available on baseline; reseal required")
    changed = list(filter(None, git("diff", "--no-renames", "--name-only", "-z", base, resolved).decode().split("\0")))
    errors.extend(f"{p}: outside W59 scope" for p in outside_scope(changed))
    if set(changed) & set(RUNTIME):
        errors.extend(phase_errors(scope, "runtime"))
    result["phaseBlocks"] = {phase: phase_errors(scope, phase) for phase in ("runtime", "learner", "ledger")}
    result["verifiedContract"] = not errors
    return result, scope, present, source, prior


def snapshot(reference, ledger=False, preflight=False, tree_only=False):
    if ledger and tree_only:
        raise ValueError("ledger acceptance requires a committed snapshot")
    result, scope, present, source, prior = scope_snapshot(reference, tree_only)
    errors = result["errors"]
    if errors or preflight:
        return result
    errors.extend(phase_errors(scope, "ledger" if ledger else "runtime"))
    if errors:
        return result
    reference, base = result["snapshot"], result["base"]
    if ledger:
        if git("merge-base", scope["w55MergeCommit"], scope["w57MergeCommit"]).decode().strip() != scope["w55MergeCommit"]:
            errors.append("adoption requires W55 before W57 in ancestry")
        if git("merge-base", scope["w57MergeCommit"], base).decode().strip() != scope["w57MergeCommit"]:
            errors.append("adoption baseline must contain the coordinator-confirmed W57 merge")
    required = (*RUNTIME, CHANGES, *((TRACKING, CUES, ACCEPTED) if ledger else ()))
    errors.extend(f"{p}: missing W59 file" for p in required if p not in present)
    if errors:
        return result
    russian = {p: git("show", f"{reference}:{p}") for p in RUNTIME}
    changes = json.loads(git("show", f"{reference}:{CHANGES}"))
    if set(changes) != set(SETS):
        errors.append("span registry must name exactly the three W59 sets")
    errors.extend(span_change_errors(changes, ledger))
    cues = json.loads(git("show", f"{reference}:{CUES}")) if CUES in present else None
    ru_sets, en_sets = ({p: json.loads(files[p]) for p in SETS} for files in (russian, source))
    available = {g["id"] for d in ru_sets.values() for g in d["introductionGroups"]}
    for path in SETS:
        registry = cues.get("sets", {}).get(path) if cues else None
        if ledger and registry is None:
            errors.append(f"{path}: adoption requires the independently reviewed exact cue registry")
        record, findings = check_set(path, en_sets[path], ru_sets[path], changes.get(path, []), available, registry)
        result["records"][path] = record
        errors.extend(findings)
    errors.extend(cue_partition_errors(en_sets, ru_sets))
    errors.extend(article_errors(source[ARTICLE].decode(), russian[ARTICLE].decode(), present, russian[NUMBERS].decode()))
    for path in OWNERS:
        errors.extend(owner_errors(path, source[path], prior[path], russian[path], russian[ARTICLE].decode()))
    for path in RUNTIME:
        result["records"].setdefault(path, {}).update(
            sourceRawSha256=sha256(source[path]).hexdigest(), ruRawSha256=sha256(russian[path]).hexdigest())
    if not ledger:
        return result
    old, new = (json.loads(git("show", f"{ref}:{TRACKING}")) for ref in (base, reference))
    before, after = omission_counts(old["records"]), omission_counts(new["records"])
    result["omissions"] = {field: {"before": before[field], "after": after[field],
                                 "delta": [a - b for a, b in zip(after[field], before[field])]} for field in before}
    old_rows = {r["path"]: r for r in old["records"]}
    omissions = {p: [] for p in SETS}
    omissions[ARTICLE] = sorted({url.split("#", 1)[0] for url in OMISSIONS})
    for path in OWNERS:
        omissions[path] = [url for url in old_rows[path].get("omittedOptionalLinks", []) if url != TARGET]
    errors.extend(ledger_errors(old, new, {p: (source[p], russian[p], omissions[p]) for p in RUNTIME}))
    receipt = json.loads(git("show", f"{reference}:{ACCEPTED}"))
    bindings = {}
    for path in RUNTIME:
        previous_source = ({k: old_rows[path][k] for k in ("sourceCommit", "sourceRawSha256", "sourceSha256")}
                           if path in OWNERS else {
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
    if cues:
        evidence.extend(cues.get("reviewEvidence") or [])
        evidence.append((cues.get("derivedFrom") or {}).get("path"))
    artifacts = {p: git("show", f"{reference}:{p}") for p in evidence if p in present}
    reviewed = {}
    if REVIEW_PIN:
        kind = REVIEW_PIN.get("snapshotKind")
        pin = REVIEW_PIN.get("tree") if kind == "tree" else REVIEW_PIN.get("revision")
        try:
            reviewed = {"revision": None if kind == "tree" else git("rev-parse", "--verify", f"{pin}^{{commit}}").decode().strip(),
                        "tree": git("rev-parse", "--verify", f"{pin}^{{tree}}").decode().strip(),
                        "snapshotKind": kind,
                        "ancestor": kind == "commit" and git("merge-base", pin, reference).decode().strip() == pin,
                        "files": {p: git("show", f"{pin}:{p}") for p in RUNTIME}}
        except subprocess.CalledProcessError as exc:
            errors.append(f"independent review snapshot cannot be read: git exit {exc.returncode}")
    errors.extend(provenance_errors(receipt, cues, artifacts, reviewed, russian, REVIEW_PIN))
    result["verifiedLedger"] = not errors
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--revision", default="HEAD")
    target.add_argument("--tree", help="Pre-adoption tree; no candidate commit ancestry or ledger acceptance")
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
