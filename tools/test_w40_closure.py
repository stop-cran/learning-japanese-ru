"""W40 controls use small independent fixtures (no upstream checkout required)."""
from copy import deepcopy
import json
from pathlib import Path
import runpy
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "docs/translation-batches/w40-closure-check.py"


class W40Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "missing W40 closure implementation")
        self.check = runpy.run_path(str(SCRIPT))

    def test_exact_word_replay_preserves_other_links_and_chooses_explanation(self):
        base = "## Как сочетаются кандзи\nВ записи 眺める знак 眺 читается なが. [вид](вид.md)\n".encode()
        good = "## Как сочетаются кандзи\nВ записи 眺める знак [眺](../kanji/眺.md) читается なが. [вид](вид.md)\n".encode()
        expected = self.check["word_replay"]("words/眺める.md", base, [(2, "眺")])
        self.assertEqual(expected, good)
        validate = lambda b: self.check["word_errors"]("words/眺める.md", base, b, [(2, "眺")])
        self.assertEqual(validate(good), [])
        for bad in (base, good.replace(b"\n", b"\r\n"), good.replace("[вид](вид.md)".encode(), "вид".encode()),
                    good.replace("眺める знак [眺](../kanji/眺.md)".encode(), "[眺](../kanji/眺.md)める знак 眺".encode()),
                    good + "[眺](../kanji/眺.md)\n".encode()):
            self.assertTrue(validate(bad))

    def test_status_deletion_is_exact_including_adjacent_qualifications(self):
        base = "崩 и окончание. Карточки кандзи 崩 в коллекции пока нет.\nНе обобщайте.\n".encode()
        good = "[崩](../kanji/崩.md) и окончание.\nНе обобщайте.\n".encode()
        check = lambda b: self.check["word_errors"]("words/崩れる.md", base, b, [(1, "崩")])
        self.assertEqual(check(good), [])
        self.assertTrue(check(good.replace(b".\n", ". Карточки кандзи 崩 в коллекции пока нет.\n".encode(), 1)))
        self.assertTrue(check(good.replace("Не обобщайте.".encode(), b"")))

    def test_existing_unindented_reading_is_checked_without_changing_accepted_bytes(self):
        path = "words/展覧会.md"
        head = b"---\nword: x\n---\n"
        en = head + "写真へ行きます。 (しゃしんへいきます。) — I go.\n展\n".encode()
        base = head + "写真へ行きます。\n（しゃしんへいきます。）— Я иду.\n展\n".encode()
        link = "[展](../kanji/展.md)".encode()
        src, ru = (s.replace("展\n".encode(),link+b"\n") for s in (en,base))
        self.assertTrue("check_word" in self.check, "missing existing-word checker")
        check = lambda candidate:self.check["check_word"](path,en,src,base,candidate,{"kanji/展.md"},[(6,"展")])
        errors,row = check(ru)
        self.assertEqual(errors,[])
        self.assertEqual(row["examplePairs"],1)
        self.assertEqual(row["ruRawSha256"],self.check["digest"](ru))
        self.assertTrue(check(ru.replace("いきます".encode(),"ゆきます".encode()))[0])

    def test_new_card_filters_only_absent_guards_without_reordering(self):
        target = ("---\nkanji: 砕\ntitle: crush\nquiz_exclusions: [壊, 崩, 滅]\n"
                  "distractors: [砂, 究]\ntags: [jlpt-n1, grade-8]\nquizKunyomi: [くだ.く]\n---\n"
                  "砕 [崩](崩.md) [壊](壊.md)。\n").encode()
        good = target.replace(b"title: crush", "title: дробить".encode()).replace(
            "[壊, 崩, 滅]".encode(), "[崩, 滅]".encode()).replace("[壊](壊.md)".encode(), "壊".encode())
        present = {f"kanji/{k}.md" for k in "砕崩滅砂究"}
        check = lambda b: self.check["new_card"]("kanji/砕.md", target, b, present)
        errors, row = check(good)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["壊"])
        self.assertEqual(row["omittedOptionalLinks"], ["壊.md"])
        for a,b in [("[崩, 滅]","[壊, 崩, 滅]"),("[崩, 滅]","[崩]"),("[崩, 滅]","[滅, 崩]"),
                    ("[砂, 究]","[究, 砂]"),("[砂, 究]","[砂]"),("[jlpt-n1, grade-8]","[grade-8, jlpt-n1]"),
                    ("[くだ.く]","[]"),("дробить","crush")]:
            self.assertTrue(check(good.replace(a.encode(),b.encode()))[0], a)
        self.assertTrue(check(good + "Карточка 壊 доступна по ссылке выше.\n".encode())[0])
        self.assertTrue(check(good.replace(b"\n",b"\r\n"))[0])

    def test_raw_copy_does_not_accept_equivalent_json_or_crlf(self):
        check = self.check["stroke"]
        target = b'{"a": 1}\n'
        self.assertEqual(check("strokes/井.json", target, target)[0], [])
        for bad in (b'{"a":1}\n',target.replace(b"\n",b"\r\n"),b""):
            self.assertTrue(check("strokes/井.json", target, bad)[0])

    def test_only_the_authorized_active_russian_guard_is_appended(self):
        source="---\nkanji: 煮\ntitle: simmer\nquiz_exclusions: [沸, 炊, 熟]\n---\n煮。\n".encode()
        present={"kanji/"+k+".md" for k in "煮沸炊消火"}
        def verify(path, guards, inventory=present):
            candidate=source.replace(b"simmer","тушить продукты".encode()).replace("[沸, 炊, 熟]".encode(),guards.encode())
            return self.check["new_card"](path,source,candidate,inventory)
        errors,row=verify("kanji/煮.md","[沸, 炊, 消]")
        self.assertEqual(errors,[])
        self.assertEqual(row["omittedQuizExclusions"],["熟"])
        for bad in ("[沸, 炊]","[沸, 消, 炊]","[炊, 沸, 消]","[沸, 炊, 消, 消]","[沸, 炊, 消, 火]","[沸, 炊, 熟, 消]"):
            with self.subTest(guards=bad):
                self.assertTrue(verify("kanji/煮.md",bad)[0])
        self.assertTrue(verify("kanji/消.md","[沸, 炊, 煮]")[0])
        self.assertTrue(verify("kanji/煮.md","[沸, 炊, 消]",present-{"kanji/消.md"})[0])

    def test_adoption_changes_only_exact_rows_and_preserves_omission_history(self):
        proof = self.check
        path = "kanji/砕.md"
        hashes = {k:"h" for k in proof["HASHES"]}
        rows = {path: hashes | {"omittedOptionalLinks":["壊.md"],"omittedQuizExclusions":["壊"],"omittedQuizReadings":{}}}
        base = {"records":[{"path":"kanji/甲.md","adaptations":["previous"]}]}
        receipt = {"reviewEvidence":["review"],"records":{path:{"adaptations":["W40: new"]}}}
        current = proof["expected_ledger"](base,rows,receipt)
        audit = lambda c: proof["ledger_errors"](base,c,rows,receipt)
        self.assertEqual(audit(current), [])
        self.assertEqual(current["records"][1]["omittedQuizExclusions"], ["壊"])
        for idx,key in [(0,"adaptations"),(1,"omittedQuizExclusions"),(1,"omittedOptionalLinks")]:
            bad=deepcopy(current)
            bad["records"][idx][key]=[]
            self.assertTrue(audit(bad))

    def test_scope_and_acceptance_require_the_approved_assets_and_decisions(self):
        self.assertFalse(self.check["allowed"]("grammar/time-linking.json",True))
        self.assertFalse(self.check["allowed"]("docs/translation-batches/w38-closure-check.py",True))
        self.assertFalse(self.check["allowed"]("manifest.json",False))
        path,asset="kanji/井.md","strokes/井.json"
        rows={p:{k:"h" for k in self.check["HASHES"]} for p in (path,asset)}
        acc={"acceptedRevision":"a"*40,"reviewerSessionId":"reviewer","reviewedPaths":[path],
             "verifiedAssets":{asset:"h"},"verdict":"accepted-qualified","decisionsRevision":"d"*40,
             "verdicts":{"coverage":"CLEAN"},"findingDispositions":[]}
        receipt={"acceptanceRevision":"a"*40,"reviewerSessionId":"reviewer","sourceCommit":self.check["SOURCE"],
                 "publishedBaseline":"b"*40,"records":rows,
                 "authority":{"checkpointReady":False,"checkpointAuthority":None,"deviceMediaReleaseOrOrdinaryActivationApproval":False},
                 "reviewReportCommit":self.check["REVIEW_REPORT_COMMIT"],"decisionsRevision":"d"*40,
                 "verdict":"accepted-qualified","learnerFacets":acc["verdicts"],"findingDispositions":[],
                 "reviewEvidence":[self.check["RECEIPT"],self.check["ACCEPTANCE"]]}
        check=lambda a:self.check["acceptance_errors"]("b"*40,rows,receipt,a,acc)
        self.assertEqual(check(acc),[])
        for bad in (acc|{"verifiedAssets":{}},acc|{"reviewedPaths":[]},acc|{"acceptedRevision":"c"*40}):
            self.assertTrue(check(bad))
        receipt["reviewEvidence"].remove(self.check["ACCEPTANCE"])
        self.assertIn("receipt does not cite independent learner acceptance",check(acc))

    def test_withdrawn_002_cannot_be_reused_as_final_acceptance(self):
        acc=json.loads((SCRIPT.parent/"w40-learner-recheck-002-acceptance.json").read_bytes())
        rows={p:{k:"test" for k in self.check["HASHES"]} for p in acc["reviewedPaths"]+list(acc["verifiedAssets"])}
        for p,h in acc["verifiedAssets"].items():
            rows[p]["ruRawSha256"]=h
        receipt={"acceptanceRevision":acc["acceptedRevision"],"reviewerSessionId":acc["reviewerSessionId"],
                 "sourceCommit":self.check["SOURCE"],"publishedBaseline":"b"*40,"records":rows,
                 "reviewEvidence":[self.check["RECEIPT"],self.check["ACCEPTANCE"]]}
        errors=self.check["acceptance_errors"]("b"*40,rows,receipt,acc,acc)
        self.assertIn("learner recheck 003 withdrew acceptance for this revision",errors)

    def test_adoption_rejects_rewritten_review_004_or_its_evidence_commit(self):
        acc=json.loads((SCRIPT.parent/"w40-learner-acceptance.json").read_bytes())
        receipt=json.loads((SCRIPT.parent/"w40-reviewed-source.json").read_bytes())
        check=lambda r,a:self.check["acceptance_errors"](receipt["publishedBaseline"],receipt["records"],r,a,acc)
        self.assertEqual(check(receipt,acc),[])
        for change in ({"decisionsRevision":"0"*40},{"verdict":"accepted","qualifications":[]},
                       {"report":"w40-learner-recheck-002-report.md"}):
            with self.subTest(change=change):
                self.assertTrue(check(receipt,acc|change))
        for change in ({"reviewReportCommit":"0"*40},{"decisionsRevision":"0"*40},{"verdict":"accepted"}):
            with self.subTest(change=change):
                self.assertTrue(check(receipt|change,acc))

    def test_receipt_cannot_confer_release_or_checkpoint_authority(self):
        acc=json.loads((SCRIPT.parent/"w40-learner-acceptance.json").read_bytes())
        receipt=json.loads((SCRIPT.parent/"w40-reviewed-source.json").read_bytes())
        for changed in ({"deviceMediaReleaseOrOrdinaryActivationApproval":True},
                        {"checkpointReady":True},{"checkpointAuthority":"approved"}):
            with self.subTest(change=changed):
                candidate=receipt|{"authority":receipt["authority"]|changed}
                self.assertTrue(self.check["acceptance_errors"](
                    receipt["publishedBaseline"],receipt["records"],candidate,acc,acc))
