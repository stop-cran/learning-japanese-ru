"""Reproduce the W34 intake from immutable Git objects (structural scope only, not semantic approval).

W34 reconciles 60 existing source-changed Russian cards with the fixed English target. It adds no
card, stroke or dependency. Every expectation is derived from three Git objects per path: the
accepted English source recorded in the ledger, the fixed target and the Russian base.
"""

import argparse
from collections import Counter
import json
from pathlib import Path
import posixpath
import runpy

HERE = Path(__file__).resolve().parent
W13 = runpy.run_path(str(HERE / "w13-closure-check.py"))
W10 = W13["W10"]
SOURCE = W10["SOURCE"]
BASE = "775636a72d2116492462b40579d37375ddbb0815"
TRACKING = "docs/translation-tracking.json"
PROGRESS = "docs/translation-progress.json"
LINK, links, meta, digest = W10["LINK"], W10["links"], W10["metadata"], W10["digest"]


def K(names):
    return [f"kanji/{n}.md" for n in names.split()]


def W(names):
    return [f"words/{n}.md" for n in names.split()]


TIERS = [
    ("A-w32-deferred", "Seven source-changed inbound cards deferred by W32.",
     K("停 探 料 真 約 金") + W("刑事")),
    ("B-earlier-deferred", "Remaining source-changed inbound cards deferred by W16-W30.",
     W("こぼす") + K("任 作 天 子 王 疲") + W("作る") + K("国 教") + W("また または 澄む")),
    ("C-coupled-partners", "Present destinations restored by the 子 cluster and the 事/百/科 unit.",
     W("いす 帽子 ガラス") + K("事 百 科")),
    ("D-thematic-units", "Target contrast units reconciled together; includes W8-deferred 暖まる/暖める.",
     K("番 号 目 回 度 道 途 路 式 礼 行 候 定 非") + W("ぜひ 勘 勘定") + K("除") + W("削る 削除") + K("談")
     + W("冗談") + K("言 付") + W("暖まる 暖める") + K("全 平")),
    ("C2-ko-terminology-unit", "Remaining cards of the target's uniform 子 nominal-ending terminology.",
     W("様子 冊子 調子 障子 柚")),
    ("E-quiz-guard-fill", "Self-contained card restoring one target exclusion.", W("刈る")),
]
HISTORICAL_DEFERRALS = {
    "W8": (W("暖まる 暖める"), "docs/translation-batches/w8-kanji-reconciliation.md"),
    "W16": (K("疲") + W("作る"), "docs/translation-batches/w16-kanji-reconciliation.md"),
    "W18": (W("こぼす"), "docs/translation-batches/w18-author-validation-002.json"),
    "W24": (K("任 作 天 子 王") + W("作る"), "docs/translation-batches/w24-mixed-intake.json"),
    "W28": (K("国 教") + W("また または"), "docs/translation-batches/w28-intake.json"),
    "W30": (W("澄む"), "docs/translation-batches/w30-intake.json"),
    "W32": (K("停 探 料 真 約 金") + W("刑事"), "docs/translation-batches/w32-intake.json"),
}
COUNTER_UNIT = K("個 十 問 数 本 歳") + ["articles/numbers-and-counters.md", "counters/age.json"]


def lf(data):
    return data.replace(b"\r\n", b"\n")


def unwrapped_body(data):
    return LINK.sub(lambda m: m[1], lf(data)).decode("utf-8").split("---", 2)[2]


def counts(path, data):
    return Counter(links(path, data))


def expected_links(path, accepted, target, base, present):
    """Per destination: target count plus Russian excess not already explained by target growth."""
    a, t, r = counts(path, accepted), counts(path, target), counts(path, base)
    rows = {}
    for d in sorted(a.keys() | t.keys() | r.keys()):
        excess = max(0, (r[d] - a[d]) - max(0, t[d] - a[d]))
        e = t[d] + excess if d in present else 0
        rows[d] = {"accepted": a[d], "target": t[d], "base": r[d], "expected": e}
    return rows


def expected_metadata(accepted, target, base):
    """Three-way merge: target changes win; unchanged keys keep Russian adaptations."""
    result, conflicts = {}, []
    for key in sorted(set(accepted) | set(target) | set(base)):
        a, t, b = accepted.get(key), target.get(key), base.get(key)
        if key == "title":
            value = b
        elif key == "quiz_exclusions":
            extra = [v for v in (b or []) if v not in (a or []) and v not in (t or [])]
            value = list(t or []) + extra or None
        elif b == a:
            value = t
        elif t == a:
            value = b
        else:
            conflicts.append(key)
            value = b
        if value is not None:
            result[key] = value
    return result, conflicts


def runs(data):
    return set(W13["JAPANESE"].findall(unwrapped_body(data)))


def missing_runs(source, current):
    """Japanese runs of `source` that do not occur anywhere in the unwrapped body of `current`."""
    text = unwrapped_body(current)
    return {t for t in runs(source) if t not in text}


def card(path, record, accepted, target, base, present):
    a_meta, t_meta, b_meta = meta(accepted), meta(target), meta(base)
    expected, conflicts = expected_metadata(a_meta, t_meta, b_meta)
    rows = expected_links(path, accepted, target, base, present)
    absent = {d for d in counts(path, target) if d not in present}
    old_omitted = record.get("omittedOptionalLinks") or []
    meta_changed = sorted(k for k in set(a_meta) | set(t_meta) if a_meta.get(k) != t_meta.get(k))
    legacy = missing_runs(accepted, base)
    fields = W13["reference_fields"](path, target, dict.fromkeys(present))
    return {
        "class": ("link-only" if unwrapped_body(accepted) == unwrapped_body(target) else "content")
                 + ("+meta" if meta_changed else ""),
        "metadataChanged": meta_changed,
        "titles": {"target": t_meta.get("title"), "russian": b_meta.get("title")},
        "accepted": {"commit": record["sourceCommit"], "rawSha256": digest(accepted),
                     "sha256": digest(lf(accepted))},
        "target": {"rawSha256": digest(target), "sha256": digest(lf(target)), "crlf": b"\r\n" in target},
        "base": {"rawSha256": digest(base), "sha256": digest(lf(base))},
        "links": {d: v for d, v in rows.items() if len(set(v.values())) > 1},
        "restore": {d: v["expected"] - v["base"] for d, v in rows.items() if v["expected"] > v["base"]},
        "remove": {d: v["base"] - v["expected"] for d, v in rows.items() if v["expected"] < v["base"]},
        "preservedRussianExcess": {d: v["base"] - v["accepted"] for d, v in rows.items()
                                   if v["base"] > v["accepted"] and v["expected"] == v["base"]},
        "expectedOmittedOptionalLinks": W10["relative"](path, absent),
        "expectedOmittedQuizExclusions": fields["omittedQuizExclusions"],
        "expectedOmittedQuizReadings": fields["omittedQuizReadings"],
        "currentOmittedOptionalLinks": old_omitted,
        "staleOmittedOptionalLinks": [v for v in old_omitted if W10["target"](path, v) in present],
        "metadata": {"expected": expected, "conflicts": conflicts,
                     "distractors": {k: m.get("distractors") for k, m in
                                     (("accepted", a_meta), ("target", t_meta), ("base", b_meta))},
                     "quizExclusions": {k: m.get("quiz_exclusions") for k, m in
                                        (("accepted", a_meta), ("target", t_meta), ("base", b_meta))}},
        "newTargetExclusions": [v for v in t_meta.get("quiz_exclusions") or []
                                if v not in (b_meta.get("quiz_exclusions") or [])],
        "russianOnlyExclusions": [v for v in b_meta.get("quiz_exclusions") or []
                                  if v not in (a_meta.get("quiz_exclusions") or [])
                                  and v not in (t_meta.get("quiz_exclusions") or [])],
        "newJapanese": sorted(missing_runs(target, base) - legacy),
        "legacyJapaneseAbsentFromBase": sorted(legacy & missing_runs(target, base)),
    }


def debt(path, record, accepted, target, base, present):
    if not path.endswith(".md"):
        return False
    rows = expected_links(path, accepted, target, base, present)
    group = path.split("/")[0]
    new_excl = [v for v in meta(target).get("quiz_exclusions") or []
                if v not in (meta(base).get("quiz_exclusions") or []) and f"{group}/{v}.md" in present]
    return any(v["expected"] > v["base"] for v in rows.values()) or bool(new_excl)


def build():
    git = W10["git"]
    base_rev = git("rev-parse", "--verify", BASE + "^{commit}").decode().strip()
    trees = {SOURCE: W13["tree"](SOURCE), BASE: W13["tree"](BASE)}
    tracking_raw, progress_raw = (git("cat-file", "blob", f"{BASE}:{p}") for p in (TRACKING, PROGRESS))
    records = {r["path"]: r for r in json.loads(tracking_raw)["records"]}
    entries = json.loads(progress_raw)["entries"]
    status = {e["path"]: e["status"] for e in entries} if isinstance(entries, list) else {
        p: e["status"] for p, e in entries.items()}
    base, target = trees[BASE], trees[SOURCE]
    present = set(base)
    for commit in {r["sourceCommit"] for p, r in records.items() if status.get(p) == "source-changed"}:
        if commit not in trees:
            trees[commit] = W13["tree"](commit)

    cohort = [p for _, _, paths in TIERS for p in paths]
    errors = []
    if len(cohort) != len(set(cohort)):
        errors.append("duplicate cohort path")
    cards = {}
    for tier, _, paths in TIERS:
        for p in paths:
            r = records.get(p)
            if status.get(p) != "source-changed" or r is None or p not in base or p not in target:
                errors.append(f"{p}: not a present source-changed record")
                continue
            accepted = trees[r["sourceCommit"]][p]
            if digest(accepted) != r["sourceRawSha256"] or digest(lf(accepted)) != r["sourceSha256"]:
                errors.append(f"{p}: accepted source object differs from its record")
            if digest(lf(base[p])) != r["ruSha256"]:
                errors.append(f"{p}: Russian base differs from its record")
            cards[p] = {"tier": tier, **card(p, r, accepted, target[p], base[p], present)}
            if cards[p]["metadata"]["conflicts"]:
                errors.append(f"{p}: unresolved metadata conflict {cards[p]['metadata']['conflicts']}")
            if cards[p]["expectedOmittedQuizExclusions"] or cards[p]["expectedOmittedQuizReadings"]:
                errors.append(f"{p}: quiz omission not covered by the W34 rules")

    changed = [p for p, s in status.items() if s == "source-changed"]
    pool = sorted(p for p in changed if p.startswith(("kanji/", "words/"))
                  and debt(p, records[p], trees[records[p]["sourceCommit"]][p], target[p], base[p], present))
    link_only_absent = sorted(
        p for p in changed if p.startswith(("kanji/", "words/")) and p not in pool and p not in cohort
        and unwrapped_body(trees[records[p]["sourceCommit"]][p]) == unwrapped_body(target[p])
        and meta(trees[records[p]["sourceCommit"]][p]) == meta(target[p])
        and not (counts(p, trees[records[p]["sourceCommit"]][p]) - counts(p, target[p])))
    deferred = sorted({p for paths, _ in HISTORICAL_DEFERRALS.values() for p in paths})
    for p in deferred:
        if p not in cohort and status.get(p) == "source-changed":
            errors.append(f"{p}: historical deferral still source-changed but outside the cohort")
    if set(cohort) & set(COUNTER_UNIT):
        errors.append("counter unit overlaps the cohort")

    def total(key):
        return sum(sum(c[key].values()) for c in cards.values())
    pairs = [(p, d) for p, c in cards.items() for d in c["restore"]]
    omitted = [(p, v) for p, c in cards.items() for v in c["expectedOmittedOptionalLinks"]]
    old_values = sum(len(c["currentOmittedOptionalLinks"]) for c in cards.values())
    old_records = sum(1 for c in cards.values() if c["currentOmittedOptionalLinks"])
    ledger_values = sum(len(r.get("omittedOptionalLinks") or []) for r in records.values())
    ledger_records = sum(1 for r in records.values() if r.get("omittedOptionalLinks"))
    new_records = len({p for p, _ in omitted})
    summary = {
        "cohort": dict(Counter(p.split("/")[0] for p in cohort)),
        "restoreLinkOccurrences": total("restore"),
        "restoreSourceDestinationPairs": len(pairs),
        "restoreGlobalDestinations": len({d for _, d in pairs}),
        "restoreSelfPairs": sorted(p for p, d in pairs if p == d),
        "removeLinkOccurrences": total("remove"),
        "preservedRussianExcessOccurrences": total("preservedRussianExcess"),
        "absentTargetLinkOccurrences": sum(c["links"].get(d, {}).get("target", 0)
                                           for p, c in cards.items() for d in c["links"] if d not in present),
        "expectedOmittedOptionalLinkValues": len(omitted),
        "expectedOmittedOptionalLinkRecords": new_records,
        "expectedOmittedGlobalDestinations": len({W10["target"](p, v) for p, v in omitted}),
        "currentCohortOmittedOptionalLinkValues": old_values,
        "staleCohortOmittedOptionalLinkValues": sum(len(c["staleOmittedOptionalLinks"]) for c in cards.values()),
        "ledgerOmittedOptionalLinks": {"base": [ledger_values, ledger_records],
                                       "projected": [ledger_values - old_values + len(omitted),
                                                     ledger_records - old_records + new_records]},
        "newTargetExclusions": [sum(len(c["newTargetExclusions"]) for c in cards.values()),
                                sum(1 for c in cards.values() if c["newTargetExclusions"])],
        "russianOnlyExclusions": [sum(len(c["russianOnlyExclusions"]) for c in cards.values()),
                                  sum(1 for c in cards.values() if c["russianOnlyExclusions"])],
        "distractorChanges": sorted(p for p, c in cards.items()
                                    if c["metadata"]["expected"].get("distractors")
                                    != c["metadata"]["distractors"]["base"]),
        "crlfTargets": sorted(p for p, c in cards.items() if c["target"]["crlf"]),
        "newJapaneseRuns": sum(len(c["newJapanese"]) for c in cards.values()),
        "legacyJapaneseRuns": sum(len(c["legacyJapaneseAbsentFromBase"]) for c in cards.values()),
        "newCards": 0, "newStrokes": 0,
    }
    return {
        "schemaVersion": 1,
        "batch": "W34",
        "decision": "structural intake: whole-card reconciliation of existing source-changed cards; not authoring, review or acceptance",
        "base": base_rev,
        "source": SOURCE,
        "trackingSha256": digest(tracking_raw),
        "progressSha256": digest(progress_raw),
        "inventory": {"present": dict(Counter(p.split("/")[0] for p in base if p.split("/")[0] in ("kanji", "words", "strokes"))),
                      "status": dict(sorted(Counter(status.values()).items())),
                      "sourceChanged": dict(sorted(Counter(p.split("/")[0] for p in changed).items()))},
        "rules": {
            "links": "Per present destination: target count plus any Russian excess over the accepted source that target growth does not already explain; absent destinations stay plain text and become omittedOptionalLinks.",
            "metadata": "Target changes win; keys the target left unchanged keep the Russian base value; titles stay Russian.",
            "quizExclusions": "Target order, then Russian-only base guards in base order.",
            "japanese": "Japanese runs of the target body (link wrappers removed) must occur in the Russian body; runs of the accepted source that the Russian base already lacked are legacy, not new obligations.",
            "omissions": "Target destinations without a present card become omittedOptionalLinks; a quiz exclusion or quiz reading that would need a W13 omission is an intake error.",
        },
        "tiers": [{"tier": t, "reason": why, "paths": paths} for t, why, paths in TIERS],
        "historicalDeferrals": {w: {"paths": paths, "record": rec} for w, (paths, rec) in HISTORICAL_DEFERRALS.items()},
        "cards": cards,
        "summary": summary,
        "outOfScope": {
            "counterUnit": COUNTER_UNIT,
            "remainingDebtPool": [p for p in pool if p not in cohort and p not in COUNTER_UNIT],
            "linkOnlyAbsentCandidates": len(link_only_absent),
            "closureLeads": "Reviewed-current ledger debt measured by the controller intake (269 stale optional-link values on 189 records; 30 missing target link occurrences on 23 records); not reproduced here and not W34 scope.",
            "w32Qualified": "冴/凍 and 冴/晴 remain UNVERIFIED W32 leads, untouched.",
        },
        "errors": errors,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = build()
    text = json.dumps(report, ensure_ascii=False, sort_keys=True, indent=1) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8", newline="\n")
    print(json.dumps({"base": report["base"], "summary": report["summary"], "errors": report["errors"]},
                     ensure_ascii=True))
    raise SystemExit(int(bool(report["errors"])))


if __name__ == "__main__":
    main()
