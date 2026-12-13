"""Check W51 immutable projections and exact review bindings, not semantic acceptance."""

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


INTAKE_BASE = "e799afccfcaac20945853488c94c740fd96cde6c"
BASE = "869779517ff6eb433f8f560312a35b9d6f725a37"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
ARTICLES = ("articles/honorifics-humble-and-polite-language.md", "articles/volition-plans-and-goals.md")
SETS = ("grammar/honorific-humble.json", "grammar/plans-goals.json")
NEW = ARTICLES + SETS
WRAPPERS = {
    "articles/benefactive-actions.md": (
        ("уважительной и скромной речи", "honorifics-humble-and-polite-language.md", 1),),
    "articles/japanese-requests-permission-and-rules.md": (
        ("уважительной и скромной речи", "honorifics-humble-and-polite-language.md", 1),),
    "articles/sentence-composition-and-text-grammar.md": (
        ("Намерение, планы и цели", "volition-plans-and-goals.md", 2),),
}
OWNERS = tuple(WRAPPERS)
POST_W49 = ("articles/sentence-composition-and-text-grammar.md",)
TRACKING = "docs/translation-tracking.json"
SCOPE = "docs/translation-batches/w51-grammar-scope.json"
CHANGES = "docs/translation-batches/w51-span-changes.json"
CUES = "docs/translation-batches/w51-cue-review.json"
ACCEPTED = "docs/translation-batches/w51-grammar-reviewed-source.json"
DROPPED_NEXT = {
    SETS[0]: {"honorific-humble-register-roles": ((0, "n5-giving-receiving-past-formation"),)},
    SETS[1]: {
        "plans-goals-plain-volition": ((1, "n5-wants-plans-polite-forms"),),
        "plans-goals-volitional-thought": ((1, "judgment-expectation-quoted-thought"),),
        "plans-goals-arrangements": (
            (0, "n5-existing-intentions"), (1, "n4-existing-you-goals"),
            (2, "n4-existing-ability-habit-change"), (3, "n4-existing-maintained-practice"),
            (4, "n4-existing-routine-perspectives"), (5, "desire-comparisons-wish-kind"),
            (6, "desire-comparisons-thing-outcome")),
    },
}
OMITTED_ARTICLES = {
    ARTICLES[0]: {
        "giving-receiving-and-viewpoint.md#form-the-requested-verb-then-keep-the-roles": 1,
        "written-register-and-casual-markers.md#1-である-the-plain-written-copula": 1,
    },
    ARTICLES[1]: {
        "wants-plans-and-invitations.md": 2,
        "thinking-possibility-and-expectation.md": 1,
        "explanations-quotations-and-endings.md#と-and-って-mark-quoted-content": 1,
        "koto-wake-and-formal-nouns.md": 2,
        "desire-actions-and-outcomes.md": 1,
        "attempts-compulsion-and-pretence.md": 1,
    },
}
ANCHORS = {"benefactive-actions.md#indirect-questions-locate-the-negative": "benefactive-actions.md"}
SOURCE_URLS = {
    f"https://github.com/stop-cran/learning-japanese/blob/main/docs/{name}":
    f"https://github.com/stop-cran/learning-japanese/blob/{SOURCE}/docs/{name}"
    for name in ("grammar-plans-goals-sources.json", "grammar-hopes-wishes-sources.json")
}
SPAN_EXCEPTIONS = {}
W49_REVIEWED = "ba51a7ca1f8d9a3a61d066e3a01f1524ce61dc4e"
REVIEW_PIN = {
    "revision": "45bdea08ed83cfe7a4a29add59c93e15759f9cf3",
    "tree": "951d17a54c083fef0fed1a0f3fc89ee6ec416d52",
    "reviewer": "d0c1d532-962d-4117-bfac-8686823e1309",
    "proposalSha256": "f1217c45e443b5704c167e64143ae4749addcd9bcedd86bd63d0c6720685a406",
    "cueRegistrySha256": "8957fc8fe3b46dd2ebc1e639c2eb470904f20b9b112bc2a2358b9a300a18da7e",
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
        return adjusted, [f"{path}: unknown W51 set"]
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
        return [f"{path}: unknown W51 cue set"]
    errors, originals = [], {e["id"]: e for e in source["exercises"]}
    kana = r"\bкан(?:а|ой|у|е|ы)\b"
    no_modal = r"(?:без|не добавля|не использу).*модаль"
    no_honorific = r"(?:без|не добавля|не использу).*(?:почтительн|уважительн)"
    for exercise in russian["exercises"]:
        identity, cue = exercise["id"], exercise["translation"]
        original = originals.get(identity)
        if original is None:
            errors.append(f"{identity}: unknown cue owner")
            continue
        relation, en = original["relationship"], original["translation"]
        interpretation = relation == "register-roles" if path == SETS[0] else en.startswith(("Classify", "Which presentation"))
        if not cue.startswith("Определите" if interpretation else "Образуйте"):
            errors.append(f"{identity}: cue changes its registered formation/interpretation operation")
        if JAPANESE.findall(en) != JAPANESE.findall(cue):
            errors.append(f"{identity}: Japanese bases, readings, frames, labels or order differ")
        if interpretation and any(o["label"] not in cue for o in original["options"] +
                                  original.get("additionalCorrectOptions", [])):
            errors.append(f"{identity}: interpretation cue omits a response label")
        requirements = []
        if path == SETS[0]:
            if relation == "register-roles":
                requirements.extend(("механизм", "сказуем", r"не (?:только|лишь|просто).*ます",
                                     r"могут.*(?:сочета|совмещ|сосуществ|вместе)", "чтени|кан"))
                labels = ("尊敬語", "謙譲語", "丁寧語")
                roles = ("исполнител|действующ|соверша", "адресат|цел[ьиь]|объект", "слушател|собеседник")
                for index, (label, role) in enumerate(zip(labels, roles)):
                    start = cue.find(label)
                    end = cue.find(labels[index + 1], start + len(label)) if index < 2 else len(cue)
                    if start < 0 or end < start or not re.search(role, cue[start:end], re.IGNORECASE):
                        errors.append(f"{identity}: {label} loses its actor/target/listener distinction")
                requirements.append(
                    r"\bне\s+(?:возвыша|повыша)[^.;]*(?:исполнител|деятел|действующ)"
                    r"[^.;]*(?:адресат|цел[ьиь]|объект)")
            elif relation in ("respect-forms", "humble-forms", "service-viewpoint"):
                requirements.extend(("прост", "вежлив", kana, "пристав|префикс", no_modal, no_honorific))
                requirements.append("непрошед" if "nonpast" in en else r"\bпрошед")
                if relation == "humble-forms":
                    requirements.append("скромн|самоуничиж")
                if relation == "respect-forms":
                    requirements.append("почтительн|уважительн")
                if relation == "service-viewpoint":
                    requirements.extend(("обычн", "обслужив", "выбер|выбор", "полн.*сказуем"))
                    if "not a quotation" in en or "or a quotation" in en:
                        requirements.append(r"\bне\s+(?:(?:в|как)\s+)?цитат|\bбез\s+цитат")
                    if "role-play" in en:
                        requirements.append(r"не.*ролев|без.*ролев")
                    if "own shop" in en or "own-shop" in en:
                        requirements.extend((r"сво(?:его|ей).*магазин|наш.*магазин",
                                             r"внешн.*клиент|сторонн.*клиент|клиент.*не.*сотруд"))
            elif relation == "special-respect":
                requirements.extend(("выбер|выбор", "только.*сказуем", no_modal, r"(?:без|не добавля).*поясн"))
                requirements.append("непрошед" if "nonpast" in en else r"\bпрошед")
                requirements.append("отрицательн" if "negative" in en else "утвердительн")
            elif relation == "formal-doing":
                requirements.extend(("прост", "вежлив", no_modal, no_honorific))
                requirements.append("непрошед" if "nonpast" in en else r"\bпрошед")
                if "without adding" in en:
                    requirements.extend((r"не добавля.*(?:пристав|префикс)|без.*(?:пристав|префикс)",
                                         "замен", "полн.*сказуем"))
                else:
                    requirements.extend(("пристав|префикс", "допустим|разрешен|можно"))
            elif relation == "formal-state":
                requirements.extend(("формальн", "вежлив", "только.*сказуем", no_modal,
                                     r"(?:без|не добавля).*поясн"))
                requirements.append("непрошед" if "nonpast" in en else r"\bпрошед")
                requirements.append("отрицательн" if "negative" in en else "утвердительн")
                requirements.append("связк" if "copula" in en else "налич|существ|отсутств")
            elif relation == "courteous-requests":
                if "negative-potential" in en:
                    requirements.extend(("отрицательн", "потенциал|возможност", "вопрос",
                                         "полн|всю|вс[её]", no_modal, kana, r"\bили\b|\bлибо\b"))
                else:
                    requirements.extend(("пристав|префикс", "основ|глагольн.*существ|отглагольн.*существ",
                                         "всю|полн", "допустим|разрешен|можно",
                                         r"не превращ.*вопрос|не.*делайте.*вопрос", no_honorific))
                    if "do not retain" in en:
                        requirements.append(r"не сохраня|не оставля")
            else:
                errors.append(f"{identity}: unknown honorific operation")
        elif relation == "plain-volition" or (relation == "volitional-thought" and not interpretation):
            requirements.extend(("полн", "прост", "утвердительн", "волитив|волев|форм.*намерен",
                                 "только.*глагол", r"не.*вежлив"))
            if relation == "plain-volition":
                requirements.extend(("современн", "сокращ", "частиц", "намерени", "приглашен",
                                     "не обяза|само.*не"))
            else:
                requirements.extend(("собственн|сво[её]", "намерен", "уже.*напечатан|уже.*рамк",
                                     "не повтор", "не добавля.*слов"))
        elif relation == "volitional-thought":
            requirements.extend(("явно|прямо", r"\bне\b[^.;]*мотив",
                                 r"\bне\s+(?:оценк|шкал|степен)[^.;]*уверен", kana))
        elif relation == "arrangements" and not interpretation:
            requirements.extend(("полн", "вежлив", "после", "существител", r"без.*слов|не добавля.*слов"))
            if "Base event predicate" in en:
                requirements.extend(("отдельн.*существ", r"не сложн|не составн", "не нов.*глагол",
                                     "сохран.*врем", "связк"))
            else:
                requirements.extend(("непрошед", "утвердительн", "не добавля.*поясн"))
        elif relation == "arrangements":
            requirements.append(kana)
            if identity == "transfer-weather-dependent-festival":
                requirements.extend(("перв.*предлож", r"\bа\s+не\s+втор"))
                if re.search(r"не\s+свидетельство[^.;]*ничего\s+не\s+запланировано", cue, re.IGNORECASE):
                    errors.append(f"{identity}: pre-answer cue supplies the weather-transfer conclusion")
            elif identity == "transfer-cancelled-tour-intention":
                requirements.extend(("последн.*предлож", r"\bне\s+(?:в\s+)?(?:отмен[её]нн|школьн)",
                                     "не делайте.*вывод", "брон|резерв", "уверен|гарант", "заверш|выполн|состоял"))
            else:
                requirements.extend(("оба.*описан|обе.*характерист|оба.*представ", "не делайте.*вывод",
                                     "брон|резерв", "уверен|гарант", "отсутств.*друг|исключ.*друг"))
                if "ONLY" in en:
                    requirements.extend((r"только.*「」|только.*цитат", r"не.*рассказчик"))
        else:
            errors.append(f"{identity}: unknown plans/goals operation")
        errors.extend(f"{identity}: cue loses source operation constraint {term}"
                      for term in requirements if not re.search(term, cue, re.IGNORECASE))
    if REUSE["partitions"](source["exercises"]) != REUSE["partitions"](russian["exercises"]):
        errors.append("cue partition membership differs from the source")
    return errors


def article_errors(path, source, russian, present):
    if path not in ARTICLES:
        return [f"{path}: unknown W51 article"]
    errors, urls = [], LINK.findall(source)
    visible = lambda text: LINK.sub(lambda m: m.group(0).split("](", 1)[0][1:], text)
    if JAPANESE.findall(visible(source)) != JAPANESE.findall(visible(russian)):
        errors.append("article visible Japanese text differs")
    if not RUSSIAN.search(visible(russian)):
        errors.append("article has no Russian text")
    if re.findall(r"^(#+) ", source, re.MULTILINE) != re.findall(r"^(#+) ", russian, re.MULTILINE):
        errors.append("article heading hierarchy differs")
    expected = [SOURCE_URLS.get(url, ANCHORS.get(url, url)) for url in urls if url not in OMITTED_ARTICLES[path]]
    if LINK.findall(russian) != expected:
        errors.append("article ordered links differ after registered omissions and rebindings")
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
    if path not in WRAPPERS:
        return [f"{path}: unknown W51 owner"]
    reversed_bytes, errors = final, []
    for label, target, count in WRAPPERS[path]:
        wrapper = f"[{label}]({target})".encode()
        if final.count(wrapper) != count:
            errors.append(f"{target}: restored wrapper count differs")
        reversed_bytes = reversed_bytes.replace(wrapper, label.encode())
    if reversed_bytes != base:
        errors.append("removing only the registered wrappers does not restore the exact prior bytes")
    return errors


def w49_baseline_comparison(accepted, prior):
    return {p: {"acceptedRawSha256": sha256(accepted[p]).hexdigest(),
                "baselineRawSha256": sha256(prior[p]).hexdigest(),
                "rawEqual": accepted[p] == prior[p]} for p in POST_W49}


def predecessor_review_errors(comparison, receipt, cue_review, artifacts, pin):
    changed = {p: row["baselineRawSha256"] for p, row in comparison.items() if not row["rawEqual"]}
    if not changed:
        return []
    if not pin or not pin.get("postW49OwnerReplay"):
        return ["changed published W49 owner requires an independently pinned same-reviewer recheck"]
    errors, replay = [], receipt.get("postW49OwnerReplay") or {}
    if replay != pin["postW49OwnerReplay"]:
        errors.append("W49 owner replay evidence differs from the independent delivery")
    if (not pin.get("reviewer") or replay.get("reviewer") != pin["reviewer"]
            or replay.get("reviewer") != (cue_review or {}).get("reviewer")
            or replay.get("reviewedRevision") != pin["revision"]):
        errors.append("W49 owner replay must use the same learner reviewer and accepted W51 revision")
    if replay.get("ownerRawSha256") != changed:
        errors.append("W49 owner replay does not cover exactly the changed published owner bytes")
    raw = artifacts.get(replay.get("reviewEvidence"))
    if raw is None or sha256(raw).hexdigest() != replay.get("reviewEvidenceRawSha256"):
        errors.append("W49 owner replay recheck is missing or differs from its committed bytes")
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
            errors.append(f"{exercise['id']}: word link is outside W51")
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
               "docs/grammar-vocabulary-review.json", "tools/test_w51_closure.py"}
    return sorted(p for p in changed if p not in support
                  and not re.fullmatch(r"docs/translation-batches/w51-[a-z0-9-]+\.(?:py|json|md)", p))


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
    if (not pin.get("reviewer") or cue_review.get("reviewer") != pin["reviewer"]
            or cue_review.get("reviewedRevision") != pin["revision"]):
        errors.append("cue review must name the independently pinned reviewer and accepted revision")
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
    errors.extend(f"{p}: missing W51 file" for p in (*NEW, *OWNERS, SCOPE, CHANGES) if p not in present)
    if errors:
        return result
    scope = json.loads(git("show", f"{revision}:{SCOPE}"))
    publication_base = scope.get("publicationBaselineCommit")
    result["publicationBaselineRecorded"] = bool(publication_base)
    if ledger and not publication_base:
        errors.append("adoption requires an actual post-W49-merge publication baseline")
        return result
    if W49_REVIEWED is None or scope.get("w49AcceptedRevision") != W49_REVIEWED:
        errors.append("authoring requires the independently accepted W49 revision")
        return result
    base = publication_base or scope.get("authoringStackCommit")
    if not base or git("rev-parse", "--verify", base + "^{commit}").decode().strip() != base:
        errors.append("baseline must be an immutable full commit ID")
        return result
    if (git("merge-base", BASE, base).decode().strip() != BASE
            or git("merge-base", W49_REVIEWED, base).decode().strip() != W49_REVIEWED
            or git("merge-base", base, revision).decode().strip() != base):
        errors.append("baseline must include published W47 and accepted W49 and be an ancestor of the candidate")
    if (scope.get("sourceCommit") != SOURCE or scope.get("intakeBaselineCommit") != INTAKE_BASE
            or scope.get("toolingBaselineCommit") != BASE
            or scope.get("runtimePaths") != list(NEW + OWNERS)):
        errors.append("scope changed the fixed source, intake/tooling baselines or runtime ownership")
    for field in ("w46RuntimePaths", "w48RuntimePaths"):
        paths = scope.get(field, [])
        if len(paths) != 100 or len(set(paths)) != 100 or set(paths) & set(NEW + OWNERS):
            errors.append(f"{field}: neighboring lane inventory is incomplete, duplicated or overlapping")
    for field, size, overlap in (("w47RuntimePaths", 9, set(OWNERS[:2])),
                                  ("w49RuntimePaths", 14, set(POST_W49)),
                                  ("formalNounCardReservation", 20, set())):
        paths = scope.get(field, [])
        if len(paths) != size or len(set(paths)) != size or set(paths) & set(NEW + OWNERS) != overlap:
            errors.append(f"{field}: captured lane intersection differs")
    result["publicationBaseline"] = base
    base_paths = set(git("ls-tree", "-r", "--name-only", "-z", base).decode().split("\0"))
    errors.extend(f"{p}: new object exists at baseline" for p in NEW if p in base_paths)
    source = {p: git("show", f"{SOURCE}:{p}") for p in NEW + OWNERS}
    russian = {p: git("show", f"{revision}:{p}") for p in NEW + OWNERS}
    prior = {p: git("show", f"{base}:{p}") for p in OWNERS}
    accepted_w49 = {p: git("show", f"{W49_REVIEWED}:{p}") for p in POST_W49}
    result["w49AcceptedRevision"] = W49_REVIEWED
    result["w49OwnerBaselineComparison"] = w49_baseline_comparison(accepted_w49, prior)
    changed_predecessors = [p for p, c in result["w49OwnerBaselineComparison"].items() if not c["rawEqual"]]
    result["postW49OwnerReplayRequired"] = changed_predecessors
    if changed_predecessors and not publication_base:
        errors.extend(f"{p}: draft baseline differs from the accepted W49 owner bytes"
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
    errors.extend(f"{p}: outside W51 scope" for p in outside_scope(filter(None, changed)))
    if ledger:
        old = json.loads(git("show", f"{base}:{TRACKING}"))
        new = json.loads(git("show", f"{revision}:{TRACKING}"))
        old_rows = {r["path"]: r for r in old["records"]}
        omissions = {p: [] for p in NEW + OWNERS}
        for p in ARTICLES:
            omissions[p] = sorted({url.split("#", 1)[0] for url in OMITTED_ARTICLES[p]})
        for p in OWNERS:
            restored = {target for _, target, _ in WRAPPERS[p]}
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
                        (receipt.get("postW49OwnerReplay") or {}).get("reviewEvidence")]
            if cue_review:
                evidence.extend(cue_review.get("reviewEvidence") or [])
                evidence.append((cue_review.get("derivedFrom") or {}).get("path"))
            artifacts = {p: git("show", f"{revision}:{p}") for p in evidence if p in present}
            errors.extend(predecessor_review_errors(result["w49OwnerBaselineComparison"], receipt,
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
