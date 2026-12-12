"""Reproduce the W40 projected freeze or measure it against a later publication base."""
import argparse
from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
W36 = runpy.run_path(str(HERE / "w36-intake.py"))
W13, W10 = W36["W13"], W36["W10"]
git, digest, lf = W36["git"], W36["digest"], W36["lf"]
BASE = "189360b894a2237d611d6c6e5854603886f31ee1"
SOURCE = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
PRIOR = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
TRACKING, PROGRESS = "docs/translation-tracking.json", "docs/translation-progress.json"
KANJI = {f"kanji/{k}.md" for k in "井妨嫁嫌展崩怠態救敵棚滅災炊煮異盛眺瞬砕覧診輩駄"}
STROKES = {f"strokes/{Path(p).stem}.json" for p in KANJI}
W39 = set("""grammar/time-linking.json grammar/n5-actions-time.json articles/japanese-actions-states-and-time.md
articles/japanese-verb-foundations.md articles/sentence-composition-and-text-grammar.md
grammar/n5-verb-foundations.json grammar/result-topic-connectives.json""".split())
# One-based RU line and the standalone explanatory character, not a component inside the word.
ANCHORS = {}
for entry in """
一瞬:25:瞬 下駄:26:駄 事態:25:態 井戸:26:井 先輩:31:輩 匹敵:24:敵 妨げる:23:妨 嫁:26:嫁
嫌:29:嫌 嫌い:27:嫌 嫌う:26:嫌 展覧会:28:展 展覧会:29:覧 展開:25:展 崩す:30:崩 崩れる:29:崩
後輩:27:輩 御覧:28:覧 怠ける:29:怠 怠る:28:怠 態度:28:態 戸棚:28:棚 救う:28:救 救助:29:救
敵:28:敵 本棚:24:棚 棚:29:棚 機嫌:25:嫌 滅多に:25:滅 火災:25:災 災難:27:災 炊く:27:炊
炊事:28:炊 無駄:27:駄 煮える:29:煮 煮る:29:煮 状態:26:態 異なる:25:異 異常:24:異 発展:28:展
盛り:26:盛 盛る:29:盛 盛ん:30:盛 眺め:26:眺 眺める:28:眺 瞬間:28:瞬 砕く:30:砕 砕ける:29:砕
絶滅:26:滅 花嫁:24:嫁 診る:28:診 診察:28:診 診断:29:診
""".split():
    name, line, char = entry.split(":")
    ANCHORS.setdefault(f"words/{name}.md", []).append((int(line), char))
ABSENCE = {f"words/{word}.md": sentence for word, sentence in (
    ("崩す", " Карточки кандзи 崩 в коллекции пока нет."), ("崩れる", " Карточки кандзи 崩 в коллекции пока нет."),
    ("砕く", " Карточки кандзи 砕 в коллекции пока нет."), ("砕ける", " Карточки кандзи 砕 пока нет."))}
CARDS = KANJI | ANCHORS.keys()
RUNTIME = CARDS | STROKES


def load(rev, path):
    return json.loads(git("cat-file", "blob", f"{rev}:{path}"))


def full(rev):
    resolved = git("rev-parse", "--verify", rev + "^{commit}").decode().strip()
    if rev != resolved:
        raise ValueError(f"full immutable commit required: {rev}")
    return resolved


def identity(data):
    return {"gitBlob": hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest(),
            "rawSha256": digest(data), "sha256": digest(lf(data)), "crlf": b"\r\n" in data}


def totals(records, key):
    return [sum(len(r.get(key, [])) for r in records), sum(bool(r.get(key)) for r in records)]


def build(rev=BASE):
    full(rev)
    orig, src, old = (W13["tree"](r) for r in (rev, SOURCE, PRIOR))
    present = orig.keys() | KANJI | STROKES
    tracking = load(rev, TRACKING)
    records = {r["path"]:r for r in tracking["records"]}
    progress = load(rev, PROGRESS)
    status = {e["path"]:e["status"] for e in progress["entries"]}
    if progress["targetCommit"] != SOURCE:
        raise ValueError("fixed-source binding changed")
    w38 = load(BASE, "docs/translation-batches/w38-intake.json")
    reserved = set(w38["records"]) | set(w38["assets"])
    if RUNTIME & (reserved | W39) or len(RUNTIME) != 100:
        raise ValueError("runtime freeze or lane intersection changed")
    if rev != BASE:
        projected = W13["tree"](BASE)
        if any(orig.get(p) != projected[p] for p in reserved):
            raise ValueError("actual base differs in W38 runtime bytes: remeasure")
    rows = {}
    for p in sorted(RUNTIME):
        exists = p in ANCHORS
        if (p in orig, p in records, status[p]) != (exists, exists, "source-changed" if exists else "pending"):
            raise ValueError(f"{p}: unexpected base presence or status")
        t = src[p]
        a, b = (old[p], orig[p]) if exists else (b"", b"")
        row = rows[p] = {"class": "copy" if p in STROKES else "new" if p in KANJI else
                         "presence-edit" if p in ABSENCE else "link-only",
                         "target": identity(t), "accepted": identity(a) if exists else None,
                         "base": identity(b) if exists else None}
        if p in STROKES:
            continue
        if exists:
            rec = records[p]
            if (rec["sourceCommit"], rec["sourceRawSha256"], rec["sourceSha256"], rec["ruSha256"],
                rec.get("ruGitRawSha256", rec["ruRawSha256"])) != (PRIOR, digest(a), digest(lf(a)), digest(lf(b)), digest(b)):
                raise ValueError(f"{p}: prior provenance differs")
            if (W36["W34"]["unwrapped_body"](t) == W36["W34"]["unwrapped_body"](a)) != (p not in ABSENCE):
                raise ValueError(f"{p}: wrong source-delta class")
        links = W36["expected_links"](p, a, t, b, present)
        row.update(links=links, sourceHunks=W36["source_hunks"](a,t), **W36["reference_fields"](p,t,present))
        if exists:
            restores = Counter({d:v["expected"]-v["base"] for d,v in links.items() if v["expected"]!=v["base"]})
            if restores != Counter(f"kanji/{k}.md" for _,k in ANCHORS[p]):
                raise ValueError(f"{p}: inbound occurrence delta differs")
            row["wrapperSites"] = [{"baseLine":i,"character":k} for i,k in ANCHORS[p]]
        if row["omittedQuizReadings"]:
            raise ValueError(f"{p}: unexpected reading omission")

    inbound = set()
    # Scan present Markdown, not just ledger deferrals. Also check the projected W39 article.
    for p in orig.keys() | W39:
        if p not in src or not p.endswith(".md"):
            continue
        if {W36["destination"](d) for d in W36["links"](p, src[p])} & KANJI:
            inbound.add(p)
        if p.startswith(("words/","kanji/")) and p in orig:
            group = p.split("/")[0]
            target_meta = metadata(src[p])
            if any(f"{group}/{v}.md" in KANJI for k in ("quiz_exclusions","distractors","quiz_distractors")
                   for v in target_meta.get(k, [])):
                raise ValueError(f"{p}: unplanned inbound guard")
            if group=="words" and {f"kanji/{v}.md" for v in metadata(orig[p]).get("kanji",[])} & KANJI:
                inbound.add(p)
    if inbound != ANCHORS.keys():
        raise ValueError(f"inbound owner difference: {sorted(inbound ^ ANCHORS.keys())}")
    if any(w10_target in KANJI for p,r in records.items()
           for w10_target in ([W10["target"](p,v) for v in r.get("omittedOptionalLinks",[])] +
                              [f"{p.split('/')[0]}/{v}.md" for v in r.get("omittedQuizExclusions",[])])):
        raise ValueError("unexpected historical omission points to a new target")
    counts = {}
    for k, expected in (("omittedOptionalLinks", [38,20]), ("omittedQuizExclusions", [29,18])):
        before = totals(records.values(),k)
        old_cohort = totals([records[p] for p in ANCHORS],k)
        new_cohort = totals(rows.values(),k)
        if old_cohort != [0,0] or new_cohort != expected:
            raise ValueError(f"{k}: cohort omission counts differ")
        counts[k] = {"before":before, "cohort":new_cohort, "after":[x+y for x,y in zip(before,new_cohort)]}
    return {"batch":"W40", "base":rev,"source":SOURCE,"acceptedSource":PRIOR,
            "decision":"structural expectations; not acceptance","records":rows,"omissions":counts}


@lru_cache(maxsize=256)
def metadata(data):
    return W10["metadata"](data)


def write(path, obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=1)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base",default=BASE)
    parser.add_argument("--output",type=Path)
    args = parser.parse_args()
    result = build(args.base)
    if args.output:
        write(args.output,result)
    print(json.dumps({"base":args.base,"paths":len(result["records"]),"omissions":result["omissions"]}))
