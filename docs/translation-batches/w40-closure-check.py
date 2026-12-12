"""Verify the bounded W40 candidate against immutable inputs. No semantic or device verdict."""
import argparse
import json
from pathlib import Path
import re
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
I = runpy.run_path(str(HERE / "w40-intake.py"))
W38 = runpy.run_path(str(HERE / "w38-closure-check.py"))
W36 = W38["W36"]
BASE, SOURCE, PRIOR, CARDS, KANJI, STROKES, RUNTIME = (I[k] for k in (
    "BASE","SOURCE","PRIOR","CARDS","KANJI","STROKES","RUNTIME"))
git, digest, lf, load = (I[k] for k in ("git","digest","lf","load"))
INTAKE = "docs/translation-batches/w40-intake.json"
INTAKE_HASH = "9954380c27ecffce8b1d50e8adbb8db898d4fae5289adf9bdd6d020f608a60c5"
DECISIONS = "docs/translation-batches/w40-author-decisions.json"
RECEIPT = "docs/translation-batches/w40-reviewed-source.json"
ACCEPTANCE = "docs/translation-batches/w40-learner-acceptance.json"
REVIEW_REPORT_COMMIT = "b48d48a1aa7d6db62fe2ccd2b277e3766654c1ef"
WITHDRAWN_002_REVISION = "461c6129ad50d4c35315c298819c7b0b11658d98"
GUARD_AMENDMENTS = {
    "kanji/煮.md": {"value":"消","position":2,
                   "reason":"The bare Russian 消 option «тушить; стирать» includes cooking when 煮 is the prompt.",
                   "review":"docs/translation-batches/w40-learner-recheck-003-result.json",
                   "reviewRawSha256":"930d2d79c48b6f5a4c7f372b9e435e246d6914bb885202b768fe770af07d81bb"}
}
HASHES, expected_ledger = W38["HASHES"], W38["expected_ledger"]
JAPANESE = r"々ぁ-ヿ㐀-鿿"
PROTECTED = re.compile(r"!?\[[^\]\n]*\]\([^)\n]*\)|`[^`\n]*`")


def word_replay(path, base, sites):
    """Use only the approved lexical site; never wrap a title, compound, URL or earlier link."""
    text = base.decode()
    obsolete = I["ABSENCE"].get(path)
    if obsolete:
        if text.count(obsolete) != 1:
            raise ValueError(f"{path}: obsolete sentence not unique on this base")
        text = text.replace(obsolete,"")
    lines = text.splitlines(keepends=True)
    for line, char in sites:
        if not 1 <= line <= len(lines):
            raise ValueError(f"{path}:{line}: wrapper line missing")
        original = lines[line-1]
        protected = [m.span() for m in PROTECTED.finditer(original)]
        token = re.compile(rf"(?<![{JAPANESE}]){re.escape(char)}(?![{JAPANESE}])")
        hits = [m for m in token.finditer(original) if not any(a<=m.start()<b for a,b in protected)]
        if len(hits) != 1:
            raise ValueError(f"{path}:{line}: expected one bare {char}, found {len(hits)}")
        m = hits[0]
        lines[line-1] = original[:m.start()] + f"[{char}](../kanji/{char}.md)" + original[m.end():]
    return "".join(lines).encode()


def word_errors(path, base, data, sites):
    return [] if data == word_replay(path,base,sites) else [f"{path}: differs from exact lexical wrapper/status replay"]


def check_word(path, accepted, target, base, data, present, sites):
    errors = word_errors(path,base,data,sites)
    # W10's pair matcher expects indented continuation lines. Accepted RU also uses
    # a full-width opening parenthesis at column one (展覧会); only project for the matcher.
    projected = data.replace("\n（".encode(), "\n （".encode())
    checks,row = W36["check_card"](path,accepted,target,base,projected,present,{})
    row.update(ruRawSha256=digest(data),ruSha256=digest(lf(data)),changed=data!=base)
    return errors+checks,row


def new_card(path, source, data, present):
    errors,row = W36["check_markdown"](path,b"",source,b"",data,present,{})
    expected,actual = (I["metadata"](b).copy() for b in (source,data))
    expected.pop("title")
    title = actual.pop("title",None)
    if not isinstance(title,str) or not re.search(r"[А-Яа-яЁё]",title) or re.search(r"[A-Za-z]",title):
        errors.append(f"{path}: expected a Russian title")
    if "quiz_exclusions" in expected:
        expected["quiz_exclusions"] = [v for v in expected["quiz_exclusions"] if v not in row["omittedQuizExclusions"]]
    if path in GUARD_AMENDMENTS:
        amendment = GUARD_AMENDMENTS[path]
        guards = expected.get("quiz_exclusions",[])
        value = amendment["value"]
        if (len(guards)!=amendment["position"] or value in guards or f"kanji/{value}.md" not in present
            or value in expected.get("distractors",[])):
            errors.append(f"{path}: active Russian guard no longer fits the approved append position or target")
        else:
            expected["quiz_exclusions"] = [*guards,value]
        row["activeRussianGuardAmendment"] = amendment
    if actual != expected:
        errors.append(f"{path}: metadata differs from ordered presence-filtered target")
    if row["omittedQuizReadings"] or any(f"kanji/{v}.md" not in present for v in actual.get("distractors",[])):
        errors.append(f"{path}: selected reading or distractor without support")
    # Bounded regression alarm; review all semantic availability claims (including paraphrases).
    body = I["W36"]["body"](data).decode()
    if re.search(r"\b(?:this card|linked (?:above|below)|same batch)\b|карточк\w*[^\n.!?]{0,80}"
                 r"(?:пока нет|доступн|по ссылке|в этой партии)|(?:по ссылке|ссылк[аи]) (?:выше|ниже)",body,re.I):
        errors.append(f"{path}: presence-dependent learner wording")
    return errors,row


def stroke(path, source, data):
    row = {"decision":"byte-copy","sourceRawSha256":digest(source),"sourceSha256":digest(lf(source)),
           "ruRawSha256":digest(data),"ruSha256":digest(lf(data)),"changed":True,
           "omittedOptionalLinks":[],"omittedQuizExclusions":[],"omittedQuizReadings":{}}
    return ([] if source==data else [f"{path}: raw stroke differs"]),row


def ledger_errors(base,current,rows,receipt):
    for p in rows:
        notes = receipt.get("records",{}).get(p,{}).get("adaptations")
        if not isinstance(notes,list) or not notes or any(not isinstance(n,str) or not n.startswith("W40") for n in notes):
            return [f"{p}: missing W40 adaptation"]
    return [] if current==expected_ledger(base,rows,receipt) else ["tracking differs from exact W40-only history-preserving update"]


def acceptance_errors(base,rows,receipt,acc,independent=None):
    errors = []
    if independent is None:
        independent = load(REVIEW_REPORT_COMMIT,ACCEPTANCE)
    if acc!=independent:
        errors.append("final acceptance differs from independent recheck 004")
    if (receipt.get("reviewReportCommit")!=REVIEW_REPORT_COMMIT
        or receipt.get("decisionsRevision")!=independent["decisionsRevision"]
        or receipt.get("verdict")!=independent["verdict"]
        or receipt.get("learnerFacets")!=independent["verdicts"]
        or receipt.get("findingDispositions")!=independent["findingDispositions"]):
        errors.append("receipt contradicts the immutable independent review binding")
    authority = receipt.get("authority")
    if (not isinstance(authority,dict) or set(authority)!={"checkpointReady","checkpointAuthority","deviceMediaReleaseOrOrdinaryActivationApproval"}
        or authority["checkpointReady"] is not False or authority["checkpointAuthority"] is not None
        or authority["deviceMediaReleaseOrOrdinaryActivationApproval"] is not False):
        errors.append("W40 receipt must not grant checkpoint, device, media, release or activation authority")
    if receipt.get("sourceCommit")!=SOURCE or receipt.get("publishedBaseline")!=base or RECEIPT not in receipt.get("reviewEvidence",[]):
        errors.append("receipt base, source or self-reference differs")
    if ACCEPTANCE not in receipt.get("reviewEvidence",[]):
        errors.append("receipt does not cite independent learner acceptance")
    if not acc.get("reviewerSessionId") or receipt.get("reviewerSessionId")!=acc["reviewerSessionId"]:
        errors.append("reviewer identity differs")
    revision = acc.get("acceptedRevision","")
    if revision==WITHDRAWN_002_REVISION:
        errors.append("learner recheck 003 withdrew acceptance for this revision")
    if not re.fullmatch(r"[a-f0-9]{40}",revision) or receipt.get("acceptanceRevision")!=revision:
        errors.append("learner-accepted revision differs")
    if (acc.get("verdict") not in ("accepted","accepted-qualified")
        or sorted(acc.get("reviewedPaths",[]))!=sorted(p for p in rows if p.endswith(".md"))
        or acc.get("verifiedAssets")!={p:r["ruRawSha256"] for p,r in rows.items() if p.startswith("strokes/")}):
        errors.append("76-card review or exact mechanical asset coverage differs")
    records = receipt.get("records",{})
    if set(records)!=set(rows) or any(records.get(p,{}).get(k)!=r[k] for p,r in rows.items() for k in HASHES):
        errors.append("receipt runtime hashes or path set differ")
    return errors


def allowed(path,ledger):
    if path in RUNTIME or path=="tools/test_w40_closure.py" or path.startswith("docs/translation-batches/w40-"):
        return True
    return ledger and path in (I["TRACKING"],I["PROGRESS"],"manifest.json")


def audit(revision, decisions_revision, base=BASE, ledger=False):
    revision = git("rev-parse","--verify",revision+"^{commit}").decode().strip()
    I["full"](decisions_revision)
    I["full"](base)
    git("merge-base","--is-ancestor",base,revision)
    if ledger:
        if base==BASE:
            raise ValueError("adoption requires the actual merged publication base, not projected W38")
        # A feature head becomes reachable after its merge but is not the publication base.
        if base.encode() not in git("rev-list","--first-parent","origin/main").splitlines():
            raise ValueError("published baseline is not on main's first-parent history")
    frozen = git("cat-file","blob",revision+":"+INTAKE)
    if digest(frozen)!=INTAKE_HASH:
        raise ValueError("candidate intake differs from pinned W40 freeze")
    measured = I["build"](base)
    if measured["records"]!=json.loads(frozen)["records"]:
        raise ValueError("merged-base cohort hashes, guard/omission sets or link expectations changed; remeasure")
    decisions = load(decisions_revision,DECISIONS)
    if git("rev-parse",decisions_revision+":"+DECISIONS)!=git("rev-parse",revision+":"+DECISIONS):
        raise ValueError("candidate author decisions differ from bound bytes")
    if (decisions.get("batch"),decisions.get("base"),decisions.get("source"))!=("W40",BASE,SOURCE):
        raise ValueError("author decisions not bound to projected freeze")
    if set(decisions.get("cards",{}))!=CARDS:
        raise ValueError("author decisions must cover all 76 cards")
    orig,src,prior,now = (I["W13"]["tree"](r) for r in (base,SOURCE,PRIOR,revision))
    errors,rows = [],{}
    if now.keys()!=orig.keys()|KANJI|STROKES:
        errors.append("inventory differs from 24 kanji and 24 stroke additions")
    changed = set(git("diff","--name-only","--no-renames","-z",base,revision).decode().split("\0"))-{""}
    errors.extend(f"{p}: out of scope" for p in sorted(changed) if not allowed(p,ledger))
    if not RUNTIME<=changed:
        errors.append(f"missing W40 runtime deltas: {sorted(RUNTIME-changed)}")
    for p in sorted(RUNTIME):
        if p not in now:
            errors.append(f"{p}: candidate missing")
            continue
        if p in STROKES:
            errs,row = stroke(p,src[p],now[p])
        elif p in KANJI:
            errs,row = new_card(p,src[p],now[p],now.keys())
        else:
            errs,row = check_word(p,prior[p],src[p],orig[p],now[p],now.keys(),I["ANCHORS"][p])
        if p in CARDS:
            errs += W38["check_disposition"](p,measured["records"][p]["sourceHunks"],decisions["cards"][p],
                                             p in KANJI or p in I["ABSENCE"])
        rows[p]=row
        errors+=errs
    if ledger:
        receipt,acc = load(revision,RECEIPT),load(revision,ACCEPTANCE)
        for amendment in GUARD_AMENDMENTS.values():
            if digest(git("cat-file","blob",revision+":"+amendment["review"]))!=amendment["reviewRawSha256"]:
                errors.append("active Russian guard is not bound to the reviewed 003 evidence")
        independent = load(REVIEW_REPORT_COMMIT,ACCEPTANCE)
        errors+=acceptance_errors(base,rows,receipt,acc,independent)
        if decisions_revision!=independent["decisionsRevision"]:
            errors.append("supplied decisions revision differs from independent recheck 004")
        for p in (ACCEPTANCE, *(f"docs/translation-batches/{independent[k]}" for k in ("report","coverage","evidence"))):
            if p not in receipt.get("reviewEvidence",[]) or git("rev-parse",revision+":"+p)!=git("rev-parse",REVIEW_REPORT_COMMIT+":"+p):
                errors.append(f"{p}: missing or changed independent 004 artifact")
        accepted = I["full"](acc["acceptedRevision"])
        for p in sorted(RUNTIME|{DECISIONS}):
            if git("rev-parse",accepted+":"+p)!=git("rev-parse",revision+":"+p):
                errors.append(f"{p}: differs from independently accepted bytes")
        current = load(revision,I["TRACKING"])
        errors+=ledger_errors(load(base,I["TRACKING"]),current,rows,receipt)
        for k,counts in measured["omissions"].items():
            if counts["after"]!=I["totals"](current["records"],k):
                errors.append(f"whole-ledger {k} totals differ")
    return {"base":base,"revision":revision,"decisionsRevision":decisions_revision,"source":SOURCE,
            "records":rows,"omissions":measured["omissions"],"verifiedLedger":ledger and not errors,"errors":errors}


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision",default="HEAD")
    parser.add_argument("--base",default=BASE)
    parser.add_argument("--decisions-revision",required=True)
    parser.add_argument("--ledger",action="store_true")
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    try:
        result=audit(args.revision,args.decisions_revision,args.base,args.ledger)
    except (ValueError,KeyError,subprocess.CalledProcessError) as exc:
        parser.exit(2,f"W40 proof failed: {ascii(str(exc))}\n")
    if args.output:
        I["write"](args.output,result)
    print(json.dumps({k:v for k,v in result.items() if k!="records"} | {"objects":len(result["records"])}))
    raise SystemExit(int(bool(result["errors"])))
