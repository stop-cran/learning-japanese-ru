"""Print the W11 inbound closure proof for an immutable Russian revision."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from translation_progress import GitFiles

BASE = "d9381479af052f59cfc39da44b4c87484baa3412"
TARGET = "d63eadfadc0f2615c8266870c5c8a3d61ddf273f"
COHORT = {f"words/{w}.md" for w in """
お辞儀 ずらす せっかく ついで わざわざ ゴム 仲良し 催し 先々月 先々週 冷凍 制作 勝敗 各自 味わう 回数券 大阪
定期券 阪神 スライド きっかけ ガム コンクール 冷やす 勝負 回数 商業 図表 図形 あれこれ おはよう くしゃみ
くどい こないだ ともかく どうせ なにしろ 何分 はがす ひっくり返す ひっくり返る まとまる まとめる
もしかしたら もしかすると コンクリート セメント スカーフ センチ タイヤ ダイヤモンド テンポ バイバイ 売買
""".split()}
WHOLE = {"kanji/味.md", "kanji/辞.md", "words/わざと.md", "words/製作.md"}
EXCEPTIONS = {
    "kanji/阪.md": (("quizOnyomi", "quizKunyomi"),
                   "Вопросы на ハン и さか в русской редакции пока отключены: статей 阪神 и 大阪 здесь ещё нет.\n\n", ""),
    "kanji/催.md": (("quizKunyomi",),
                   "Для вопросов выбрано только サイ; полный список источника сохраняет также もよう.す и もよお.す. Вопросы на もよお.す в русской редакции пока отключены: статьи 催し здесь ещё нет.",
                   "Для вопросов выбраны サイ и もよお.す; в полном списке чтений есть также もよう.す."),
}
LINK = re.compile(rb"(?<!!)\[([^\[\]\r\n]+)\]\(([^()\r\n]+\.md)\)")


def tree(revision):
    source = GitFiles(ROOT, revision)
    try:
        return {p: source.read(p)[0] for p in source.files
                if p.endswith(".md") and p.split("/")[0] in
                {"words", "kanji", "articles", "reading", "grammar", "curriculum", "counters"}}
    finally:
        source.close()


def destination(path, match):
    return posixpath.normpath(posixpath.join(posixpath.dirname(path), match[2].decode()))


def references(path, data):
    return Counter(destination(path, m) for m in LINK.finditer(data) if b"://" not in m[2])


def allowed_base(path, original, en):
    if path not in EXCEPTIONS:
        return original
    fields, before, after = EXCEPTIONS[path]
    for key in fields:
        # Only field text is replaced; the Russian blob retains its own line endings.
        pattern = re.compile(rb"(?m)^" + key.encode() + rb": [^\r\n]*")
        source_line, = pattern.findall(en.split(b"---", 2)[1])
        original = pattern.sub(source_line, original, count=1)
    return original.replace(before.encode(), after.encode(), 1)


def audit(base, source, current, cohort):
    errors, inbound = [], {}
    for path in sorted(cohort):
        if path not in current:
            errors.append(f"{path}: cohort card missing")
        else:
            for missing in sorted(references(path, source[path]).keys() - current.keys()):
                errors.append(f"{path}: required source Markdown target absent: {missing}")
    for path in sorted(base.keys() & source.keys()):
        expected = {p: n for p, n in references(path, source[path]).items() if p in cohort}
        if not expected:
            continue
        if path not in current:
            errors.append(f"{path}: inbound card missing")
            continue
        data = current[path]
        actual = {p: n for p, n in references(path, data).items() if p in cohort}
        row = inbound[path] = {"target": expected, "actual": actual}
        if expected != actual:
            errors.append(f"{path}: link counts differ")
        if path in WHOLE:
            row["method"] = "whole-reconciliation; counts only"
            continue
        unwrapped = LINK.sub(lambda m: m[1] if destination(path, m) in cohort else m[0], data)
        allowed = allowed_base(path, base[path], source[path])
        row.update(method="wrappers + enumerated reading/status change" if path in EXCEPTIONS else "wrappers only",
                   baseSha256=sha256(base[path]).hexdigest(),
                   allowedBaseSha256=sha256(allowed).hexdigest(),
                   unwrappedSha256=sha256(unwrapped).hexdigest())
        if unwrapped != allowed:
            errors.append(f"{path}: bytes differ after removing wrappers and accounting for permitted edits")
    return {"errors": errors, "inbound": inbound}


def snapshot(revision):
    sha = subprocess.check_output(["git", "rev-parse", "--verify", revision + "^{commit}"], cwd=ROOT).decode().strip()
    return {"base": BASE, "source": TARGET, "revision": sha,
            **audit(tree(BASE), tree(TARGET), tree(sha), COHORT)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    args = parser.parse_args(argv)
    report = snapshot(args.revision)
    print(json.dumps(report, indent=1, ensure_ascii=False))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    raise SystemExit(main())
