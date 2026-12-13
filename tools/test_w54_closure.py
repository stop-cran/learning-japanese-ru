"""W54 mutations: exact rebinds, the 訳 closure and the single 周囲 exception."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "docs/translation-batches/w54-closure-check.py"


def card(meta, body):
    return ("---\n" + "".join(f"{key}: {value}\n" for key, value in meta) + "---\n" + body).encode()


class W54Closure(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.is_file(), "missing W54 closure implementation")
        self.check = runpy.run_path(str(SCRIPT))

    def test_inbound_replay_restores_one_wrapper_and_ordered_guard_only(self):
        meta = (("kanji", "釈"), ("title", "interpret"), ("quiz_exclusions", "[解, 訳, 説, 允, 緩]"))
        source = card(meta, "- [説](説.md), [訳](訳.md): explanation.\n")
        base = card((("kanji", "釈"), ("title", "толковать"),
                     ("quiz_exclusions", "[解, 説]")), "- [説](説.md), 訳: объяснение.\n")
        line = "- [説](説.md), 訳: объяснение."
        record = {
            "class": "inbound-only",
            "wrapperSites": [{"baseLine": 6, "columnOneBased": 14, "text": "訳",
                              "href": "訳.md", "baseLineText": line}],
            "metadataEdits": [{"baseLine": 4, "before": "quiz_exclusions: [解, 説]",
                               "after": "quiz_exclusions: [解, 訳, 説]"}],
        }
        expected = base.replace("[解, 説]".encode(), "[解, 訳, 説]".encode()).replace(
            "訳:".encode(), "[訳](訳.md):".encode())
        present = {f"kanji/{char}.md" for char in "釈解訳説"}
        check = lambda raw: self.check["check_existing"](
            "kanji/釈.md", source, source, base, raw, present, record)
        errors, row = check(expected)
        self.assertEqual(errors, [])
        self.assertEqual(row["omittedQuizExclusions"], ["允", "緩"])
        self.assertEqual(row["omittedQuizReadings"], {})
        for bad in (base, expected.replace("[訳](訳.md)".encode(), "訳".encode()),
                    expected.replace("[解, 訳, 説]".encode(), "[解, 説, 訳]".encode()),
                    expected.replace("объяснение".encode(), "толкование".encode()),
                    expected.replace(b"\n", b"\r\n")):
            with self.subTest(raw=bad):
                self.assertTrue(check(bad)[0])
        bad_record = deepcopy(record)
        bad_record["metadataEdits"][0]["before"] = "quiz_exclusions: [説, 解]"
        with self.assertRaises(ValueError):
            self.check["mechanical_replay"]("kanji/釈.md", base, bad_record)

    def test_rebind_preserves_bytes_and_records_absent_optional_target(self):
        accepted = card((("word", "信仰"), ("title", "faith")), "仰 means look up.\n")
        source = accepted.replace("仰 means".encode(), "[仰](../kanji/仰.md) means".encode())
        base = card((("word", "信仰"), ("title", "вера")), "仰 — смотреть вверх.\n")
        record = {"class": "link-only", "wrapperSites": [], "metadataEdits": []}
        check = lambda raw: self.check["check_existing"](
            "words/信仰.md", accepted, source, base, raw, {"words/信仰.md"}, record)
        errors, row = check(base)
        self.assertEqual(errors, [])
        self.assertFalse(row["changed"])
        self.assertEqual(row["omittedOptionalLinks"], ["../kanji/仰.md"])
        for bad in (base + b"\n", base.replace("вверх".encode(), "наверх".encode()),
                    base.replace("仰 —".encode(), "[仰](../kanji/仰.md) —".encode())):
            self.assertTrue(check(bad)[0])

    def test_shuui_exception_keeps_both_links_and_all_accepted_bytes(self):
        intake = self.check["I"]
        path = "words/周囲.md"
        accepted = card((("word", "周囲"), ("title", "surroundings")), "[回り](回り.md) means surrounding space.\n")
        source = accepted.replace("[回り](回り.md)".encode(), "[周り](周り.md)".encode())
        base = card((("word", "周囲"), ("title", "окружение; периметр")),
                    "[周り](周り.md) — пространство вокруг.\n[回り](回り.md) — вращение; "
                    "для окружающего пространства обычно пишут 周り.\n[環境](環境.md) — условия.\n")
        exception = intake["PRESERVATION"][path]
        for key, value in zip(("acceptedRawSha256", "targetRawSha256", "baseRawSha256"), (accepted, source, base)):
            exception[key] = sha256(value).hexdigest()
        present = {path, "words/周り.md", "words/回り.md", "words/環境.md"}
        record = {"class": "prose", "wrapperSites": [], "metadataEdits": []}
        check = lambda raw, owner=path: self.check["check_existing"](
            owner, accepted, source, base, raw, present, record)
        self.assertEqual(check(base)[0], [])
        self.assertTrue(check(base, "words/別.md")[0])
        for before, after in (("[回り](回り.md)", "回り"), ("[周り](周り.md)", "周り"),
                              ("[環境](環境.md)", "環境"), ("обычно пишут", "часто пишут")):
            self.assertTrue(check(base.replace(before.encode(), after.encode()))[0])
        expected = intake["link_expectations"](path, accepted, source, base, present)
        self.assertEqual(expected["words/回り.md"]["expected"], 1)
        self.assertEqual(expected["words/周り.md"]["expected"], 1)
        with self.assertRaises(ValueError):
            intake["link_expectations"](path, accepted, source, base + b"\n", present)

    def test_existing_word_may_keep_absent_kanji_but_new_word_requires_closure(self):
        check = self.check["I"].get("required_target_errors")
        self.assertTrue(callable(check), "missing existing/new required-target distinction")
        self.assertEqual(check("words/信仰.md", {"kanji": ["信", "仰"]}, {"kanji/信.md"}), [])
        self.assertTrue(check("words/侮る.md", {"kanji": ["侮"]}, set()))
        self.assertEqual(check("words/侮る.md", {"kanji": ["侮"]}, {"kanji/侮.md"}), [])
        self.assertTrue(check("kanji/人.md", {"distractors": ["入", "大"]}, {"kanji/大.md"}))

    def test_wake_wrapper_keeps_four_russian_guards_and_formal_omission(self):
        source = card((("word", "訳"), ("title", "reason"), ("quiz_exclusions", "[理由, 翻訳, 原因, 意味]")),
                      "[訳](../kanji/訳.md). [comparison](../articles/koto-wake-and-formal-nouns.md).\n")
        base = card((("word", "訳"), ("title", "причина; смысл"),
                     ("quiz_exclusions", "[理由, 翻訳, 原因, 意味, 場合, 焼く, 都合, 説明]")),
                    "訳 — один знак. Сопоставление значений.\n")
        record = {"class": "inbound-only", "wrapperSites": [
            {"baseLine": 6, "columnOneBased": 1, "text": "訳", "href": "../kanji/訳.md",
             "baseLineText": "訳 — один знак. Сопоставление значений."}], "metadataEdits": []}
        good = base.replace("訳 —".encode(), "[訳](../kanji/訳.md) —".encode())
        present = {f"words/{word}.md" for word in "訳 理由 翻訳 原因 意味 場合 焼く 都合 説明".split()} | {"kanji/訳.md"}
        check = lambda raw: self.check["check_existing"]("words/訳.md", source, source, base, raw, present, record)
        self.assertEqual(check(good)[0], [])
        self.assertEqual(check(good)[1]["omittedOptionalLinks"], ["../articles/koto-wake-and-formal-nouns.md"])
        for value in ("場合", "焼く", "都合", "説明"):
            self.assertTrue(check(good.replace((", " + value).encode(), b"", 1))[0])
        self.assertTrue(check(good + b"[link](../articles/koto-wake-and-formal-nouns.md)\n")[0])

    def test_new_kanji_omits_only_absent_guards_and_rejects_unapproved_guard(self):
        self.check["GUARD_AMENDMENTS"].clear()
        source = card((("kanji", "侍"), ("title", "samurai"), ("quiz_exclusions", "[士, 仕, 武, 臣]"),
                       ("distractors", "[持, 待]")), "侍（さむらい）\n")
        good = source.replace(b"title: samurai", "title: самурай; вассал".encode()).replace(
            "[士, 仕, 武, 臣]".encode(), "[仕, 武, 臣]".encode())
        present = {f"kanji/{char}.md" for char in "侍仕武臣持待官"}
        check = lambda raw: self.check["new_card"]("kanji/侍.md", source, raw, present)
        self.assertEqual(check(good)[0], [])
        self.assertEqual(check(good)[1]["omittedQuizExclusions"], ["士"])
        for guards in ("[仕, 武, 臣, 官]", "[武, 臣]", "[武, 仕, 臣]", "[士, 仕, 武, 臣]"):
            self.assertTrue(check(good.replace("[仕, 武, 臣]".encode(), guards.encode()))[0])
        self.assertTrue(check(good.replace("侍（さむらい）".encode(), "侍（じ）".encode()))[0])

    def test_each_approved_guard_requires_its_own_registry_entry(self):
        cases = {
            "kanji/併.md": ("合 兼 結 並 共 協 接 括 統 斉", "組"),
            "kanji/侍.md": ("士 武 臣 仕 僕 兵", "奉 奴"),
            "kanji/俗.md": ("凡 卑", "慣"),
            "kanji/嘱.md": ("委 頼 任 預 請 求", "願"),
            "kanji/寡.md": ("少", "乏"),
            "kanji/岐.md": ("枝 分", "支"),
            "kanji/廃.md": ("止 捨 絶", "停"),
            "kanji/沼.md": ("池 沢 湖", "泥"),
            "kanji/爽.md": ("清 涼 明 晴 快 鮮 昭 朗", "冴"),
            "kanji/竜.md": ("辰", "蛇"),
            "kanji/訳.md": (None, "意 説 因 由"),
            "words/分岐.md": ("分かれる 分ける", "相違"),
            "words/委嘱.md": ("依頼 任せる", "頼む"),
            "words/指摘.md": ("指す 示す", "指定 注意"),
            "words/摘む.md": ("拾う 切る 取る", "採る"),
        }
        absent = {"士", "凡", "請", "沢"}
        listed = lambda values: "[" + ", ".join(values) + "]"
        registry = self.check["GUARD_AMENDMENTS"]
        for path, (source_guards, appended) in cases.items():
            group, owner = path[:-3].split("/")
            approved = appended.split()
            original = None if source_guards is None else source_guards.split()
            retained = [value for value in original or [] if value not in absent]
            meta = [("kanji", owner), ("title", "source")] if group == "kanji" else [
                ("word", owner), ("reading", "よみ"), ("title", "source"), ("kanji", listed(owner))]
            source = card(meta + ([] if original is None else [("quiz_exclusions", listed(original))]), "本文\n")
            russian = lambda values: card(
                [(key, "русский" if key == "title" else value) for key, value in meta]
                + [("quiz_exclusions", listed(values))], "本文\n")
            present = {path, f"{group}/別.md"} | {f"kanji/{char}.md" for char in owner} | {
                f"{group}/{value}.md" for value in retained + approved}
            check = lambda raw, inventory=present: self.check["new_card"](path, source, raw, inventory)
            final = retained + approved
            with self.subTest(path=path):
                errors, row = check(russian(final))
                self.assertEqual(errors, [])
                self.assertEqual(row["omittedQuizExclusions"], [v for v in original or [] if v in absent])
                for index, value in enumerate(approved):
                    with self.subTest(path=path, value=value):
                        entry = registry[path].pop(index)
                        try:
                            self.assertTrue(check(russian(final))[0])
                        finally:
                            registry[path].insert(index, entry)
                        self.assertTrue(check(russian([v for v in final if v != value]))[0])
                        self.assertTrue(check(russian(final), present - {f"{group}/{value}.md"})[0])
                for values in (final + ["別"], final + approved[-1:], approved + retained,
                               retained + approved[::-1]):
                    if values != final:
                        self.assertTrue(check(russian(values))[0])

    def test_guard_append_rejects_wrong_position_self_and_drawing_distractor(self):
        registry = self.check["GUARD_AMENDMENTS"]
        registry.clear()
        entry = {"value": "乙", "position": 1}
        registry["kanji/例.md"] = [entry]
        present = {f"kanji/{char}.md" for char in "例甲乙字"}

        def check(value="乙", distractor="字", inventory=present):
            source = card((("kanji", "例"), ("title", "source"), ("quiz_exclusions", "[甲, 未]"),
                           ("distractors", f"[{distractor}]")), "本文\n")
            raw = source.replace(b"title: source", "title: русский".encode()).replace(
                "[甲, 未]".encode(), f"[甲, {value}]".encode())
            return self.check["new_card"]("kanji/例.md", source, raw, inventory)[0]

        self.assertEqual(check(), [])
        for position in (0, 2):
            entry["position"] = position
            self.assertTrue(check())
        entry["position"] = 1
        self.assertTrue(check(inventory=present - {"kanji/乙.md"}))
        self.assertTrue(check(distractor="乙"))
        for value in ("例", "甲"):
            entry["value"] = value
            self.assertTrue(check(value=value))

    def test_guard_evidence_binds_each_independent_pair_and_confidence(self):
        evidence = self.check.get("guard_evidence_errors")
        findings = self.check.get("guard_finding_errors")
        self.assertTrue(callable(evidence), "missing exact guard evidence binding")
        self.assertTrue(callable(findings), "missing independent pair binding")
        path = "docs/translation-batches/w54-learner-result-001.json"
        raw = (ROOT / path).read_bytes()
        read = lambda requested: raw if requested == path else None
        self.assertEqual(evidence(read), [])
        self.assertEqual(findings(read), [])
        self.assertTrue(evidence(lambda requested: None))
        self.assertTrue(evidence(lambda requested: raw + b"\n"))
        self.assertEqual(len(findings(lambda requested: None)), 20)
        registry = self.check["GUARD_AMENDMENTS"]
        for owner, entries in registry.items():
            for index, entry in enumerate(entries):
                for key, value in (("findingIndex", -1), ("findingIndex", entry["findingIndex"] + 1),
                                   ("findingSection", "unknown"), ("confidence", "wrong"), ("value", "別")):
                    entries[index] = entry | {key: value}
                    try:
                        with self.subTest(owner=owner, value=entry["value"], mutation=key):
                            self.assertEqual(len(findings(read)), 1)
                    finally:
                        entries[index] = entry
        for key, value in (("owner", "kanji/別.md"), ("target", "kanji/別.md"),
                           ("confidence", "medium"), ("disposition", "reject")):
            changed = json.loads(raw)
            changed["pointers"][0][key] = value
            with self.subTest(field=key):
                self.assertEqual(len(findings(lambda requested: json.dumps(changed).encode())), 1)

    def test_owner_binding_distinguishes_each_accepted_pin_and_raw_lf_domains(self):
        intake = self.check["I"]
        source, base = b"source\r\n", "слово\n".encode()
        commit = "3196c3a273b9db8375bb79bede01ab8db5bce0d0"
        digest = lambda data: sha256(data).hexdigest()
        row = {"sourceCommit": commit, "sourceRawSha256": digest(source),
               "sourceSha256": digest(b"source\n"), "ruRawSha256": digest(base), "ruSha256": digest(base)}
        check = lambda value, data=base: intake["base_binding_errors"](
            "kanji/人.md", value, source, data, commit)
        self.assertEqual(check(row), [])
        for field in ("sourceCommit", "sourceRawSha256", "sourceSha256", "ruRawSha256", "ruSha256", "ruGitRawSha256"):
            self.assertTrue(check(row | {field: "wrong"}))
        self.assertTrue(check(row, base.replace(b"\n", b"\r\n")))

    def test_accounting_counts_blocked_drafts_and_rejects_unclassified_statuses(self):
        count = self.check["I"]["accounting"]
        statuses = {"kanji/訳.md": "reviewed-current", "words/周り.md": "source-changed",
                    "words/侍.md": "pending", "listening/one.json": "draft-reviewed-runtime-blocked",
                    "listening-tasks/two.json": "draft-reviewed-runtime-blocked"}
        with self.subTest(case="blocked drafts are counted"):
            self.assertEqual(count(statuses), {"adopted": 2, "reviewedCurrent": 1, "sourceChanged": 1,
                                              "pending": 1, "runtimeBlocked": 2})
        with self.subTest(case="unclassified status cannot silently disappear"), self.assertRaises(ValueError):
            count(statuses | {"words/別.md": "review-required"})

    def test_stale_git_raw_qualification_requires_exact_path_pair_and_current_raw(self):
        intake = self.check["I"]
        registry = intake.get("RAW_BINDING_QUALIFICATIONS")
        self.assertIsInstance(registry, dict, "missing exact stale-field qualification registry")
        accepted = b"accepted\n"
        old = "周 передаёт まわ.\n".encode()
        base = "[周](../kanji/周.md) передаёт まわ.\n".encode()
        current = sha256(base).hexdigest()
        stale = sha256(old).hexdigest()
        pin = intake["PRIOR"]
        registry["words/周り.md"] = {"currentRawSha256": current, "staleGitRawSha256": stale}
        record = {"sourceCommit": pin, "sourceRawSha256": sha256(accepted).hexdigest(),
                  "sourceSha256": sha256(accepted).hexdigest(), "ruRawSha256": current,
                  "ruSha256": current, "ruGitRawSha256": stale}
        check = lambda row, path="words/周り.md", raw=base: intake["base_binding_errors"](
            path, row, accepted, raw, pin)
        self.assertEqual(check(record), [])
        self.assertTrue(check(record, "words/周囲.md"))
        self.assertTrue(check(record, raw=base + b"\n"))
        for key in ("ruRawSha256", "ruGitRawSha256", "ruSha256", "sourceRawSha256", "sourceCommit"):
            self.assertTrue(check(record | {key: "wrong"}))
        non_link_delta = base.replace("передаёт".encode(), "не передаёт".encode())
        changed = sha256(non_link_delta).hexdigest()
        self.assertTrue(check(record | {"ruRawSha256": changed, "ruSha256": changed}, raw=non_link_delta))
        self.assertEqual(check(record | {"ruGitRawSha256": current}), [])

    def test_scoped_ledger_mutation_preserves_other_lanes_and_reading_values(self):
        base = {"records": [
            {"path": "kanji/浸.md", "omittedQuizReadings": {"quizKunyomi": ["ひた.す", "ひた.る"]}},
            {"path": "words/訳.md", "adaptations": ["old"], "reviewEvidence": ["old-review"]}]}
        row = dict(zip(self.check["HASHES"], ("source-raw", "source-lf", "ru-raw", "ru-lf")))
        row.update(omittedOptionalLinks=["../articles/koto-wake-and-formal-nouns.md"],
                   omittedQuizExclusions=[], omittedQuizReadings={})
        rows = {"words/訳.md": row}
        receipt = {"records": {"words/訳.md": {"adaptations": ["W54: restore kanji wrapper."]}},
                   "reviewEvidence": ["w54-review"]}
        expected = {"records": [deepcopy(base["records"][0]), {
            "path": "words/訳.md", "adaptations": ["old", "W54: restore kanji wrapper."],
            "reviewEvidence": ["old-review", "w54-review"], "sourceCommit": self.check["SOURCE"],
            "sourceRawSha256": "source-raw", "sourceSha256": "source-lf", "ruRawSha256": "ru-raw",
            "ruSha256": "ru-lf", "ruGitRawSha256": "ru-raw",
            "omittedOptionalLinks": ["../articles/koto-wake-and-formal-nouns.md"]}]}
        check = lambda current: self.check["ledger_errors"](base, current, rows, receipt)
        self.assertEqual(check(expected), [])
        for field, value in (("adaptations", []), ("reviewEvidence", ["w54-review"]),
                             ("omittedOptionalLinks", []), ("ruGitRawSha256", "wrong")):
            bad = deepcopy(expected)
            bad["records"][1][field] = value
            self.assertTrue(check(bad))
        bad = deepcopy(expected)
        bad["records"][0]["omittedQuizReadings"]["quizKunyomi"].pop()
        self.assertTrue(check(bad))

    def test_gate_requires_independent_acceptance_and_exact_allowed_inventory(self):
        self.assertTrue(self.check["acceptance_errors"]("baseline", {}, {}, {}, {}))
        allowed = self.check["allowed"]
        self.assertTrue(allowed("kanji/訳.md", False))
        for path in ("kanji/事.md", "words/こと.md", "articles/koto-wake-and-formal-nouns.md",
                     "grammar/hearsay-naming-frames.json", "docs/translation-batches/w54-unspecified.json"):
            self.assertFalse(allowed(path, True))
        self.assertFalse(allowed("docs/translation-tracking.json", False))
        self.assertTrue(allowed("docs/translation-tracking.json", True))

    def test_snapshot_binding_accepts_exact_tree_or_commit_and_rejects_alias_or_blob(self):
        snapshot = self.check.get("snapshot_object")
        self.assertTrue(callable(snapshot), "missing immutable staged-tree binding")
        git = self.check["git"]
        head = git("rev-parse", "HEAD").decode().strip()
        tree = git("rev-parse", "HEAD^{tree}").decode().strip()
        self.assertEqual(snapshot(head), {"oid": head, "type": "commit", "tree": tree})
        self.assertEqual(snapshot(tree), {"oid": tree, "type": "tree", "tree": tree})
        blob = git("ls-tree", "-r", "HEAD").splitlines()[0].split()[2].decode()
        for invalid in ("HEAD", head[:8], blob):
            with self.subTest(revision=invalid), self.assertRaises(ValueError):
                snapshot(invalid)


if __name__ == "__main__":
    unittest.main()
