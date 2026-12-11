"""Verify the W30 candidate on immutable Git trees, optionally including accepted tracking."""

import argparse
from collections import Counter
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
W13 = runpy.run_path(str(HERE / "w13-closure-check.py"))
W10 = W13["W10"]
SOURCE = W10["SOURCE"]
BASE = "36126a0a916680b66a0ac5af48ab8b073ab915d1"
REGISTER = "docs/translation-batches/w30-existing-edits.json"
REGISTER_HASH = "5034b6c4239f73d7af2d1acb7a53d8ddd46e66d5d2d11225d4fc12aa78b5ec4a"
EVIDENCE = "docs/translation-batches/w30-reconciliation.md"
KANJI = "坊季底庫星替板柔栄武比毛汚清漁玉畜砂第策純績蒸虫補講軍香"
NEW_WORDS = "お代わり 休講 取り消す 四季".split()
COHORT = {f"kanji/{k}.md" for k in KANJI} | {f"words/{w}.md" for w in NEW_WORDS}
RECONCILED = {f"words/{w}.md" for w in """倉庫 功績 季節 寝坊 対策 徹底 柔道 栄養 次第 武器 比較 汚染 清潔 漁師 為替 牧畜
玉 看板 砂漠 砂糖 第一 純粋 羊毛 落第 蒸し暑い 虫 衛星 補う 講義 赤ん坊 軍隊 香り""".split()}
DEFERRED = {"words/澄む.md"}
# Russian-only quiz guards appended after the available source list; evidence is in w30-reconciliation.md.
GUARDS = {f"kanji/{key}.md": list(values) for key, values in {
    "底":"由根","替":"代換","柔":"優温軟","清":"純","玉":"球石宝王卵","純":"真","軍":"兵戦組団","畜":"牛","庫":"蔵",
    "毛":"髪","第":"番号","績":"成達","武":"軍兵","講":"団","補":"加","季":"時","板":"版","策":"案図計",
    "坊":"宅室寺"}.items()}
GUARDS.update({f"words/{key}.md": values.split() for key, values in {
    "寝坊":"寝る 休む","柔道":"スポーツ","栄養":"食料品","次第":"流れ 途端","武器":"道具","比較":"比べる",
    "為替":"通貨 翻訳","牧畜":"家畜","玉":"硬貨 レンズ 弾 卵 王","衛星":"友 連れ 月","講義":"授業 教室 説明",
    "お代わり":"皿","季節":"時"}.items()})
# Guards added to reconciled words in the review 001 fix round, after their accepted Russian lists.
REVIEW_ADDED = {"words/玉.md": "レンズ 弾 卵 王".split(), "words/季節.md": ["時"]}
# Selected readings whose only source example is absent; 坊っちゃん is outside the cohort.
NARROWED = {"kanji/坊.md": {"quizOnyomi": ["ボッ"]}}
# Source tokens written with the Russian spaced reading notation instead of the source's glued kanji+kana form.
NOTATION = {"kanji/香.md": {"香きょう": "香 きょう"}}
# Register lines that are not pure cohort-link wrappers: restored metadata, pre-ruled and review-fix learner lines.
NON_WRAPPER = {f"{group}/{name}.md": lines for group, rows in {
    "kanji": {"仮":(13,57),"卑":(14,45),"委":(11,),"旬":(13,14,51),"液":(11,),"準":(11,54),"爆":(11,),"畔":(13,),
              "皇":(13,),"磨":(11,),"練":(11,),"苗":(13,),"触":(11,),"鈍":(11,),"鑑":(14,47,51,56),"革":(11,)},
    "words": {"柔道":(35,),"玉":(9,36,45),"香り":(25,),"看板":(40,),"季節":(8,)}}.items() for name, lines in rows.items()}
digest, links, meta = (W10[k] for k in ("digest", "links", "metadata"))
JAPANESE = W13["JAPANESE"]


def example_readings(data):
    """Example sentences with their kana readings; the accepted Russian layout may use full-width brackets."""
    return [(sentence, reading[1:-1]) for sentence, _sep, reading in W13["fragments"](data)]


def missing_japanese(source_data, current_data, notation=None):
    text = W13["body"](current_data)
    notation = notation or {}
    return sorted({t for t in JAPANESE.findall(W13["body"](source_data))
                   if t not in text and notation.get(t, "\0") not in text})


def read_register(data, expected):
    if digest(data) != expected:
        raise ValueError("edit register differs from the pinned bytes")
    return json.loads(data)


def tracking_records(data):
    rows = json.loads(data)["records"]
    records = {r["path"]: r for r in rows}
    if len(records) != len(rows):
        raise ValueError("duplicate tracking path")
    return records


def outside_runtime(paths):
    protected = ("images/", "scenes/", "listening/", "audio/", "listening-tasks/",
                 "task-images/", "task-audio/", "reading-images/")
    return [p for p in paths if p == "content-language.json" or p.startswith(protected)]


def registered_bytes(data, edits):
    """Apply at original line positions; inserted lines follow their anchor with its line ending."""
    lines = data.splitlines(keepends=True)
    for key, entry in edits.items():
        i = int(key) - 1
        if not 0 <= i < len(lines) or lines[i].rstrip(b"\r\n") != entry["before"].encode():
            raise ValueError(f"register anchor differs at line {key}")
        old = lines[i]
        ending = old[len(old.rstrip(b"\r\n")):]
        after = entry["after"]
        lines[i] = (b"" if after is None else after.encode() + ending) + b"".join(
            extra.encode() + ending for extra in entry.get("insertAfter", []))
    return b"".join(lines)


def audit(base, source, current, cohort, reconciled, register, guards, narrowed, non_wrapper, deferred, notation,
          records=None, base_records=None, review_added=None):
    review_added = review_added or {}
    errors, rows = [], {}
    def need(condition, p, message):
        if not condition:
            errors.append(f"{p}: {message}")
        return condition

    def labelled(p, data):
        return Counter((W10["target"](p, m[2].decode()), m[1].decode()) for m in W10["LINK"].finditer(data)
                       if W10["target"](p, m[2].decode()) in cohort)

    def unwrap(p, data):
        return W10["LINK"].sub(lambda m: m[1] if W10["target"](p, m[2].decode()) in cohort else m[0], data)

    def omit(p, data):
        return {k:v for k,v in W13["reference_fields"](p,data,current).items() if v}

    def row(p, action, **attrs):
        rows[p] = dict(decision=action, sourceRaw=digest(source[p]), ruRaw=digest(current[p]), **attrs)

    def lf(data):
        return data.replace(b"\r\n", b"\n")

    def quiz_lists(p, group, en, ru):
        wanted = [v for v in en.get("quiz_exclusions", []) if f"{group}/{v}.md" in current]
        must = wanted + guards.get(p, [])
        need(ru.get("quiz_exclusions", []) == must and len(must) == len(set(must))
             and all(f"{group}/{v}.md" in current for v in must), p, "quiz_exclusions differ")
        return must

    for p in sorted(cohort):
        group, name = p.split("/")
        if group == "kanji":
            s = "strokes/" + name[:-3] + ".json"
            if need(s not in base and s in source and s in current and source[s] == current[s], s,
                    "stroke missing, already present at base or not raw-identical"):
                row(s, "copy-strokes")
        if not need(p not in base and p in source and p in current, p, "missing or pre-existing cohort card"):
            continue
        en, ru = meta(source[p]), meta(current[p])
        missing = omit(p, source[p])
        dropped = missing.get("omittedQuizReadings", {})
        need(dropped == narrowed.get(p, {}), p, "reading omissions differ from the declared narrowing")
        allowed = {"title", "quiz_exclusions", "distractors"} | set(dropped)
        if group == "words":
            allowed -= {"distractors"}
        need({k:v for k,v in en.items() if k not in allowed} == {k:v for k,v in ru.items() if k not in allowed},
             p, "metadata outside adaptations differs")
        for key, values in dropped.items():
            need(ru.get(key) == [v for v in en.get(key, []) if v not in values], p, f"narrowed {key} differs")
        must = quiz_lists(p, group, en, ru)
        if group == "kanji":
            foils = [v for v in en.get("distractors", []) if v not in guards.get(p, [])]
            need(ru.get("distractors", []) == foils and len(foils) == len(set(foils))
                 and all(f"kanji/{v}.md" in current and v not in must and v != name[:-3] for v in foils),
                 p, "distractors differ from the source or do not resolve")
        else:
            need(W13["fragments"](current[p]) == W13["fragments"](source[p]), p, "word example or reading differs")
        lost = missing_japanese(source[p], current[p], notation.get(p))
        need(not lost, p, f"source Japanese text missing: {lost}")
        need(Counter(links(p,current[p])) == Counter(q for q in links(p,source[p]) if q in current),
             p, "outbound source link counts differ")
        row(p, "author", omissions=missing, russianOnlyGuards=guards.get(p, []))

    for p in sorted(base.keys() | current.keys()):
        if p in rows or p in cohort:
            continue
        if p in deferred:
            if need(p in base and p in source and base[p] == current.get(p), p, "deferred card changed"):
                row(p, "defer", deferredLinks=dict(Counter(q for q in links(p,source[p]) if q in cohort)))
            continue
        if p in reconciled and not need(p in register, p, "reconciled card missing from register"):
            continue
        if p not in base or p not in source or not p.endswith(".md"):
            need(base.get(p) == current.get(p), p, "unexpected runtime change")
            continue
        directed = labelled(p,source[p])
        if p not in register:
            need(not directed, p, "inbound link missing from register")
            need(base[p] == current.get(p), p, "unexpected runtime change")
            continue
        if not need(p in current, p, "registered card missing"):
            continue
        try:
            expected = registered_bytes(base[p], register[p])
        except ValueError as exc:
            errors.append(f"{p}: {exc}")
            continue
        need(expected == current[p], p, "candidate differs from registered bytes")
        need(labelled(p,current[p]) == directed, p, "inbound wrapper count or label differs")
        marked = {int(k) for k in non_wrapper.get(p, ())}
        for key, entry in register[p].items():
            after = entry["after"]
            wrapper = (after is not None and not entry.get("insertAfter") and after != entry["before"]
                       and unwrap(p, after.encode()) == entry["before"].encode())
            need(wrapper != (int(key) in marked), p,
                 f"line {key} is {'a wrapper' if wrapper else 'not a wrapper'} against its declared class")
        need(marked <= {int(k) for k in register[p]}, p, "declared non-wrapper line not registered")
        if not marked:
            need(unwrap(p, current[p]) == base[p], p, "unwrapping does not reproduce base bytes")
        old, en, now = (meta(tree[p]) for tree in (base,source,current))
        group = p.split("/")[0]
        if p in reconciled:
            fixed = {"title", "quiz_exclusions"}
            need({k:v for k,v in en.items() if k not in fixed} == {k:v for k,v in now.items() if k not in fixed},
                 p, "reconciled metadata differs from the source")
            added = review_added.get(p, [])
            need(now.get("title") == old.get("title")
                 and now.get("quiz_exclusions", []) == old.get("quiz_exclusions", []) + added,
                 p, "reconciled Russian title or quiz decision changed")
            quiz_lists(p, group, en, now)
            need(example_readings(current[p]) == example_readings(source[p]) and example_readings(source[p]), p,
                 "word example or reading differs")
            lost = missing_japanese(source[p], current[p])
            need(not lost, p, f"source Japanese text missing: {lost}")
            need(Counter(links(p,current[p])) == Counter(q for q in links(p,source[p]) if q in current),
                 p, "reconciled link counts differ from the source")
            row(p, "reconcile", omissions=omit(p, source[p]), baseRaw=digest(base[p]),
                russianOnlyGuards=guards.get(p, []), reviewAddedGuards=added, nonWrapperLines=sorted(marked),
                inbound=dict(Counter(q for q in links(p,source[p]) if q in cohort)))
            continue
        restored = {}
        for key in ("quizOnyomi", "quizKunyomi", "distractors", "quiz_exclusions"):
            before, new = old.get(key, []), en.get(key, [])
            if key.startswith("quiz") and key.endswith("yomi"):
                gained = [v for v in new if v not in before and set(W10["reading_links"](p,source[p],v)) & cohort]
            else:
                gained = [v for v in new if v not in before and f"{group}/{v}.md" in cohort]
            if gained:
                if key == "distractors":
                    if not need(len(before) == len(new), p, "restored distractor positions differ in number"):
                        restored[key] = gained
                        continue
                    wanted = [v if f"kanji/{v}.md" in current else before[i] for i,v in enumerate(new)]
                elif key == "quiz_exclusions":
                    wanted = [v for v in new if f"{group}/{v}.md" in current]
                    wanted += [v for v in before if v not in new]
                else:
                    wanted = new
                need(now.get(key) == wanted, p, f"restored {key} differs from source order")
                restored[key] = gained
        need({k:v for k,v in old.items() if k not in restored} == {k:v for k,v in now.items() if k not in restored},
             p, "metadata outside the restorations changed")
        row(p, "restore" if restored else "wrap", restored=restored, baseRaw=digest(base[p]),
            nonWrapperLines=sorted(marked), inbound=dict(Counter(q for q in links(p,source[p]) if q in cohort)))

    need(set(register) <= rows.keys(), REGISTER, "registered paths missing")
    need(reconciled <= rows.keys(), EVIDENCE, "reconciled cards missing")
    if records is not None:
        if base_records is None:
            raise ValueError("baseline ledger required")
        for p in sorted(base_records.keys() | records.keys() | rows.keys()):
            old, rec = base_records.get(p), records.get(p)
            if p not in rows or rows[p]["decision"] == "defer":
                need(old == rec,p,"ledger outside scope changed")
                if rec is not None:
                    group = p.split("/")[0]
                    need(not any(W10["target"](p,v) in cohort for v in rec.get("omittedOptionalLinks",[]))
                         and not any(f"{group}/{v}.md" in cohort for v in rec.get("omittedQuizExclusions",[])),
                         p, "ledger omission names a cohort card" + (" (deferred)" if p in deferred else ""))
                continue
            if not need(rec is not None, p, "missing ledger record"):
                continue
            decision = rows[p]["decision"]
            if p not in base:
                need(old is None,p,"unexpected base ledger record")
            elif decision == "reconcile":
                need(old is not None and old.get("sourceCommit") != SOURCE
                     and old.get("sourceSha256") != digest(lf(source[p])),p,"base not source-changed")
            else:
                need(old is not None and old.get("sourceSha256") == digest(lf(source[p])),p,"base not reviewed-current")
            for key, val in dict(ruRawSha256=digest(current[p]),ruGitRawSha256=digest(current[p]),
                                 ruSha256=digest(lf(current[p])),sourceRawSha256=digest(source[p]),
                                 sourceSha256=digest(lf(source[p])),sourceCommit=SOURCE,
                                 reviewStatus="accepted",coverage="complete").items():
                need(rec.get(key)==val,p,f"ledger {key} differs")
            need(EVIDENCE in rec.get("reviewEvidence",[]) and any(a.startswith("W30") for a in rec.get("adaptations",[])),
                 p,"W30 review evidence or adaptation missing")
            if p in base:
                prior = old or {}
                editable = {"sourceCommit", "adaptations", "reviewEvidence", "ruGitRawSha256", "ruRawSha256", "ruSha256",
                            "omittedOptionalLinks", "omittedQuizReadings", "omittedQuizExclusions"}
                if decision == "reconcile":
                    editable |= {"sourceRawSha256", "sourceSha256"}
                need({k:v for k,v in prior.items() if k not in editable} ==
                     {k:v for k,v in rec.items() if k not in editable},p,"other ledger fields changed")
                for key in ("adaptations", "reviewEvidence"):
                    prior_list = prior.get(key, [])
                    need(rec.get(key, [])[:len(prior_list)] == prior_list,p,f"lost prior {key}")
            if p not in base or decision == "reconcile":
                missing = rows[p].get("omissions", {})
            else:
                group = p.split("/")[0]
                missing = {}
                for key in ("omittedOptionalLinks","omittedQuizExclusions"):
                    kept = [v for v in prior.get(key,[]) if (W10["target"](p,v) if key=="omittedOptionalLinks"
                            else f"{group}/{v}.md") not in cohort]
                    if kept: missing[key]=kept
                readings = {k:[v for v in vs if v not in rows[p]["restored"].get(k,[])]
                            for k,vs in prior.get("omittedQuizReadings",{}).items()}
                if any(readings.values()):
                    missing["omittedQuizReadings"]={k:v for k,v in readings.items() if v}
            for key in ("omittedOptionalLinks","omittedQuizExclusions","omittedQuizReadings"):
                need(rec.get(key) == missing.get(key),p,f"ledger {key} differs")
    return {"base":BASE,"source":SOURCE,"records":rows,"errors":errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--ledger", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    git, tree = W10["git"], W13["tree"]
    rev = git("rev-parse","--verify",args.revision+"^{commit}").decode().strip()
    edits = read_register(git("cat-file","blob",rev+":"+REGISTER),REGISTER_HASH)
    def tracking(ref):
        return tracking_records(git("cat-file","blob",ref+":docs/translation-tracking.json"))
    report = audit(tree(BASE),tree(SOURCE),tree(rev),COHORT,RECONCILED,edits,GUARDS,NARROWED,NON_WRAPPER,DEFERRED,NOTATION,
                   tracking(rev) if args.ledger else None,tracking(BASE) if args.ledger else None,REVIEW_ADDED)
    paths = git("diff","--name-only","--no-renames","-z",BASE,rev).decode().split("\0")
    report["errors"].extend(f"{p}: unexpected runtime change" for p in outside_runtime(paths))
    report.update(revision=rev,verifiedLedger=args.ledger and not report["errors"])
    if args.output:
        args.output.write_text(json.dumps(report,ensure_ascii=False,indent=1,sort_keys=True)+"\n",encoding="utf8",newline="\n")
    print(json.dumps({"revision":rev,"verifiedLedger":report["verifiedLedger"],"decisions":Counter(
        r["decision"] for r in report["records"].values()),"errors":report["errors"]},ensure_ascii=False))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
