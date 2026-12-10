"""Exercise the wave proof with real Markdown and deliberately bad candidates."""

import copy
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w28-closure-check.py"
K, W, S = "kanji/帝.md", "words/皇帝.md", "strokes/帝.json"
OLD, DEFER, OTHER = "kanji/皇.md", "kanji/国.md", "words/他.md"
COHORT = {K, W}


def md(front, body):
    return f"---\n{front}\n---\n{body}\n".encode()


def raw(text):
    return text.encode()


class W28Proof(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "W28 proof is not implemented")
        self.proof = runpy.run_path(str(SCRIPT))
        p = "quizOnyomi: [オウ]\nquiz_exclusions: [国]\ndistractors: [国]"
        q = "quizOnyomi: [コウ, オウ]\nquiz_exclusions: [帝, 国]\ndistractors: [帝]"
        self.base = {OLD: md(p, "帝\nПрежняя практика.\n\nПример."), DEFER: md("title: страна", "帝"),
                     OTHER: md("title: другое", "другое")}
        self.en = {K: md("title: emperor\ndistractors: [無]", "[無](無.md)"),
                   S: b"stroke\r\n", W: md("title: emperor\nkanji: [皇, 帝]", "[帝](../kanji/帝.md) [皇](../kanji/皇.md)\n- 皇帝です。 (こうていです。)"),
                   OLD: md(q, "[帝](帝.md)\n| コウ | on | [皇帝](../words/皇帝.md) |"), DEFER: md("title: country", "[帝](帝.md)"),
                   OTHER: md("title: other", "other")}
        self.ru = {**self.base, K: md("title: император\ndistractors: [国]\nquiz_exclusions: [皇]", "無"),
                   W: md("title: император\nkanji: [皇, 帝]", "[帝](../kanji/帝.md) и [皇](../kanji/皇.md)\n- 皇帝です。 (こうていです。) — Это император."),
                   S: b"stroke\r\n", OLD: md(q, "[帝](帝.md)\n[皇帝](../words/皇帝.md).")}
        self.register = {OLD: {str(n): {"before": a, "after": b} for n,a,b in (
            (2, "quizOnyomi: [オウ]", "quizOnyomi: [コウ, オウ]"), (3, "quiz_exclusions: [国]", "quiz_exclusions: [帝, 国]"),
            (4, "distractors: [国]", "distractors: [帝]"), (6, "帝", "[帝](帝.md)"),
            (7, "Прежняя практика.", None), (8, "", None), (9, "Пример.", "[皇帝](../words/皇帝.md)."))}}
        self.guards, self.subs = {K: ["皇"]}, {K: {"無": "国"}}

    def audit(self, **kw):
        return self.proof["audit"](self.base, self.en, self.ru, COHORT, self.register,
                                   self.guards, self.subs, {DEFER}, **kw)["errors"]

    def test_exact_candidate_and_blank_line_deletion(self):
        self.assertEqual([], self.audit())
        self.register[OLD]["8"]["before"] = "Прежняя практика."
        self.assertTrue(any("anchor" in e for e in self.audit()))
        with self.assertRaisesRegex(ValueError, "anchor"):
            self.proof["registered_bytes"](self.base[OLD], {"0": {"before": "Пример.", "after": "другое"}})

    def test_unregistered_bytes_and_wrapper_count(self):
        self.ru[OLD] += b"\n"
        self.assertTrue(any("registered bytes" in e for e in self.audit()))
        self.ru[OLD] = self.ru[OLD].replace(raw("[帝](帝.md)"), raw("帝"))
        self.assertTrue(any("inbound" in e for e in self.audit()))

    def test_register_cannot_authorize_wrong_restored_lists(self):
        for key, n, wrong in (("quizOnyomi", "2", "quizOnyomi: [オウ, コウ]"),
                              ("quiz_exclusions", "3", "quiz_exclusions: [国, 帝]"),
                              ("distractors", "4", "distractors: [国]")):
            with self.subTest(key=key):
                row=self.register[OLD][n]; before=row["after"]; data=self.ru[OLD]
                self.ru[OLD]=data.replace(raw(before),raw(wrong)); row["after"]=wrong
                self.assertTrue(any(key in e for e in self.audit()))
                self.ru[OLD]=data;row["after"]=before

    def test_scope_and_raw_stroke_bytes(self):
        self.ru[S]=b"stroke\n"
        self.ru.pop(W)
        self.ru[DEFER]+=b"!"
        self.ru[OTHER]+=b"!"
        errors=self.audit()
        for p in (S,W,DEFER,OTHER):
            with self.subTest(path=p):
                self.assertTrue(any(e.startswith(p+":") for e in errors))

    def test_new_card_contract_and_word_examples(self):
        self.ru[K]=self.ru[K].replace(raw("distractors: [国]"),raw("distractors: [皇]")).replace(raw("[皇]"+'\n---'),raw("[]"+'\n---'))
        self.ru[W]=self.ru[W].replace(raw("kanji: [皇, 帝]"),raw("kanji: [皇]")).replace(raw(" (こうていです。)"),raw("（こうていです。）")).replace(raw("[帝](../kanji/帝.md)"),raw("帝"))
        errors=self.audit()
        for term in ("distractors","quiz_exclusions","metadata","example","outbound"):
            with self.subTest(guard=term):
                self.assertTrue(any(term in e for e in errors),errors)

    def test_selected_reading_needs_an_available_example(self):
        source_row = "| テイ | on | [帝位](../words/帝位.md) |"
        self.en[K] = md("title: emperor\ndistractors: [無]\nquizOnyomi: [テイ]",
                        "[無](無.md)\n" + source_row)
        self.ru[K] = md("title: император\ndistractors: [国]\nquiz_exclusions: [皇]\nquizOnyomi: [テイ]",
                        "無\n| テイ | онное | 帝位 |")
        self.assertIn(f"{K}: new reading lacks an available example", self.audit())

    def test_only_the_semantically_guarded_source_foil_is_removed(self):
        self.en[K] = self.en[K].replace(raw("distractors: [無]"), raw("distractors: [皇, 無]"))
        self.assertEqual([], self.audit())
        self.ru[K] = self.ru[K].replace(raw("distractors: [国]"), raw("distractors: []"))
        self.assertTrue(any("distractors" in error for error in self.audit()))

    def test_unregistered_inbound_and_out_of_scope_addition(self):
        self.en[OTHER] = md("title: other", "[帝](../kanji/帝.md)")
        self.ru["words/余計.md"] = md("title: лишний", "вне партии")
        self.register["words/不明.md"] = {}
        errors = self.audit()
        self.assertIn(f"{OTHER}: inbound link missing from register", errors)
        self.assertIn("words/余計.md: unexpected runtime change", errors)
        self.assertIn(f"{self.proof['REGISTER']}: registered paths missing", errors)

    def test_registered_card_cannot_disappear(self):
        del self.ru[OLD]
        self.assertIn(f"{OLD}: registered card missing", self.audit())

    def test_register_does_not_authorize_prose_on_a_wrapper_only_card(self):
        self.en[OTHER]=md("title: other","[帝](../kanji/帝.md)")
        self.base[OTHER]=md("title: другое","帝 и далее.")
        self.ru[OTHER]=md("title: другое","[帝](../kanji/帝.md) и далее.")
        self.register[OTHER]={"4":{"before":"帝 и далее.","after":"[帝](../kanji/帝.md) и далее."}}
        self.assertEqual([],self.audit())
        self.register[OTHER]["4"]["after"]="[帝](../kanji/帝.md) и ещё."
        self.ru[OTHER]=md("title: другое","[帝](../kanji/帝.md) и ещё.")
        self.assertTrue(any("unwrapping" in e for e in self.audit()))

    def test_other_runtime_namespaces_cannot_escape_the_revision_proof(self):
        self.assertIn("outside_runtime", self.proof, "out-of-scope runtime changes must be rejected")
        self.assertEqual([],self.proof["outside_runtime"](["manifest.json","docs/note.md","kanji/帝.md"]))
        self.assertEqual(["images/extra.webp","content-language.json"],
                         self.proof["outside_runtime"](["images/extra.webp","content-language.json"]))

    def ledgers(self):
        def rec(p,ru):
            h=lambda b:hashlib.sha256(b).hexdigest()
            return dict(path=p,reviewStatus="accepted",coverage="complete",sourceCommit=self.proof["SOURCE"],
                        sourceRawSha256=h(self.en[p]),sourceSha256=h(self.en[p].replace(b"\r\n",b"\n")),
                        ruGitRawSha256=h(ru),ruRawSha256=h(ru),ruSha256=h(ru.replace(b"\r\n",b"\n")),
                        reviewEvidence=[self.proof["EVIDENCE"]],adaptations=["W28: fixture"])
        baseline={p:rec(p,b) for p,b in self.base.items()}
        baseline[OLD].update(omittedOptionalLinks=["帝.md","../words/皇帝.md"],omittedQuizReadings={"quizOnyomi":["コウ"]},omittedQuizExclusions=["帝"])
        baseline[DEFER]["sourceSha256"]="older"
        records={**copy.deepcopy(baseline),**{p:rec(p,self.ru[p]) for p in (K,W,OLD,S)}}
        records[K]["omittedOptionalLinks"]=["無.md"]
        return baseline, records

    def test_ledger_binds_bytes_and_accounts_for_omissions_both_ways(self):
        baseline, records = self.ledgers()
        self.assertEqual([],self.audit(records=records,base_records=baseline))
        del records[K]["omittedOptionalLinks"]
        records[OLD]["omittedQuizReadings"]={"quizOnyomi":["コウ"]}
        records[S]["ruRawSha256"]="wrong"
        records[OTHER]["coverage"]="partial"
        baseline[OLD]["originalClaim"]="preserve"
        errors=self.audit(records=records,base_records=baseline)
        for token in ("omittedOptionalLinks","omittedQuizReadings","ruRawSha256","other ledger fields",OTHER):
            self.assertTrue(any(token in e for e in errors),errors)

    def test_ledger_distinguishes_new_from_previously_reviewed_paths(self):
        baseline, records = self.ledgers()
        baseline[S] = copy.deepcopy(records[S])
        baseline[OLD]["sourceSha256"] = "previous-source"
        del records[W]
        errors = self.audit(records=records, base_records=baseline)
        self.assertIn(f"{S}: unexpected base ledger record", errors)
        self.assertIn(f"{OLD}: base not reviewed-current", errors)
        self.assertIn(f"{W}: missing ledger record", errors)

    def test_unchanged_source_bytes_can_be_rebound_only_to_the_reviewed_target(self):
        baseline, records = self.ledgers()
        baseline[OLD]["sourceCommit"] = "6af98cb717755690a9ca793e5454a96ebd7a8f9f"
        self.assertEqual([], self.audit(records=records, base_records=baseline))
        records[OLD]["sourceCommit"] = baseline[OLD]["sourceCommit"]
        self.assertIn(f"{OLD}: ledger sourceCommit differs", self.audit(records=records, base_records=baseline))

    def test_ledger_requires_new_evidence_without_erasing_prior_history(self):
        baseline, records = self.ledgers()
        records[S]["reviewEvidence"] = ["other-receipt"]
        records[K]["adaptations"] = ["older adaptation"]
        baseline[OLD]["reviewEvidence"].insert(0, "earlier-receipt")
        baseline[OLD]["adaptations"].insert(0, "earlier adaptation")
        errors = self.audit(records=records, base_records=baseline)
        self.assertIn(f"{S}: W28 review evidence or adaptation missing", errors)
        self.assertIn(f"{K}: W28 review evidence or adaptation missing", errors)
        self.assertIn(f"{OLD}: lost prior reviewEvidence", errors)
        self.assertIn(f"{OLD}: lost prior adaptations", errors)

    def test_duplicate_ledger_paths_do_not_silently_replace_a_review(self):
        first = {"path": K, "reviewStatus": "pending"}
        last = {"path": K, "reviewStatus": "accepted"}
        data = json.dumps({"records": [first, last]}).encode()
        with self.assertRaisesRegex(ValueError, "duplicate tracking path"):
            self.proof["tracking_records"](data)
        self.assertEqual({K: last}, self.proof["tracking_records"](json.dumps({"records": [last]}).encode()))

    def test_audited_revision_cannot_extend_edit_register(self):
        register=json.dumps(self.register,ensure_ascii=False).encode()
        with self.assertRaisesRegex(ValueError,"register"):
            self.proof["read_register"](register,hashlib.sha256(register+b"\n").hexdigest())

    def test_command_distinguishes_candidate_from_verified_tracking(self):
        baseline, records = self.ledgers()
        register = json.dumps(self.register).encode()
        main = self.proof["main"]
        refs = {self.proof["BASE"]: self.base, self.proof["SOURCE"]: self.en, "resolved": self.ru}
        objects = {"resolved:" + self.proof["REGISTER"]: register}

        def run(*options, diff=b""):
            def git(*args):
                if args == ("rev-parse", "--verify", "candidate^{commit}"):
                    return b"resolved\n"
                if args[:2] == ("cat-file", "blob"):
                    return objects[args[2]]
                self.assertEqual(("diff", "--name-only", "--no-renames", "-z", self.proof["BASE"], "resolved"), args)
                return diff

            with patch.dict(main.__globals__, COHORT=COHORT, GUARDS=self.guards, SUBSTITUTES=self.subs,
                            DEFERRED={DEFER}, REGISTER_HASH=hashlib.sha256(register).hexdigest()), \
                 patch.dict(self.proof["W10"], git=git), patch.dict(self.proof["W13"], tree=refs.__getitem__), \
                 patch("sys.argv", [str(SCRIPT), "--revision", "candidate", *options]), redirect_stdout(io.StringIO()) as out:
                status = main()
            result = json.loads(out.getvalue())
            self.assertEqual("resolved", result["revision"])
            return status, result["verifiedLedger"], result["errors"]

        self.assertEqual((0, False, []), run())
        tracking = ":docs/translation-tracking.json"
        objects[self.proof["BASE"] + tracking] = json.dumps({"records": list(baseline.values())}).encode()
        objects["resolved" + tracking] = json.dumps({"records": list(records.values())}).encode()
        self.assertEqual((0, True, []), run("--ledger"))
        self.assertEqual((1, False, ["content-language.json: unexpected runtime change"]),
                         run("--ledger", diff=b"content-language.json\0"))
        del records[S]
        objects["resolved" + tracking] = json.dumps({"records": list(records.values())}).encode()
        self.assertEqual((1, False, [f"{S}: missing ledger record"]), run("--ledger"))

    def test_script_propagates_failure_on_an_empty_revision(self):
        def git(command, **_):
            if command[1:3] == ["rev-parse", "--verify"]:
                return b"resolved\n"
            if command[1:3] == ["cat-file", "blob"]:
                self.assertEqual("resolved:" + self.proof["REGISTER"], command[3])
                return SCRIPT.with_name("w28-existing-edits.json").read_bytes()
            self.assertIn(command[1:3], (["ls-tree", "-r"], ["cat-file", "--batch"], ["diff", "--name-only"]))
            return b""

        with patch("subprocess.check_output", git), patch("sys.argv", [str(SCRIPT)]), \
             redirect_stdout(io.StringIO()) as out, self.assertRaises(SystemExit) as caught:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(1, caught.exception.code)
        self.assertIn(f"{W}: missing or pre-existing cohort card", json.loads(out.getvalue())["errors"])
