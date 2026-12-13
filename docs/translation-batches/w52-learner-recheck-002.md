# W52: повторная проверка для учащихся 002

Повторная проверка тем же рецензентом; это не приёмка. Runtime-содержимое не изменялось, ничего не закоммичено и не проиндексировано.

## Snapshot

- Проверяемое дерево T1: `15dc63b13bda1ff2c88301e60072b92314755ce4` (раунд исправлений автора); предыдущее дерево ревью T0: `ea1d84c7f1fcc636ef2b4ad7a059f59d690ceaf4`; дерево решений: T1.
- Пул заголовков ревью 001: `e8ad3fc9cc5cc8bdcf84df90d1ca703784ed1550`; для повторного скрининга 購 использованы заголовки T1.
- Отчёт 001: sha256 `0d2f8d99…`; результат 001: `3c1542d5…` (совпадают с привязкой в w52-closure-check.py на T0).
- Рабочее дерево и индекс совпадают с T1 (`git diff --quiet` и `--cached --quiet` против T1 — код 0).
- Рецензент: w52-learner-reviewer subagent of controller 49e8122e-1958-4178-b5e9-46d54381189a; модель: Auto mode; concrete model not identified.

## Scope

- Только байты, изменённые между T0 и T1 (`git diff T0 T1`): 13 уроков (кандзи 圏 奉 庶 昭 朕 渉 渓 購 透 魔; слова 交渉 奉仕 欠如), `w52-author-decisions.json` (поля `adaptations` и одно `titleSelfCheck`), один абзац `w52-reconciliation.md`. `tools/` и `w52-closure-check.py` между T0 и T1 не менялись.
- Для каждого одобренного исключения: позиция, неизменность остального списка, единственная изменённая строка, отсутствие в distractors владельца, существование цели, отсутствие владельца в distractors цели.
- Неизменённое и проверенное в 001 остаётся в силе.

## Verdicts

- Итог: accepted-qualified (дальнейших правок автора не требуется; приёмка будет выдана только после подписанного коммита ровно T1).
- correctness: CLEAN; coverage: CLEAN; Russian comprehensibility: CLEAN; title pool answer safety: CLEAN (в границе одобренного решения).

## Findings

| Finding | Решение | Значение (позиция, с нуля) | Статус |
| --- | --- | --- | --- |
| F1 | 庶→ одобрено | 多 (2) | resolved |
| F2 | 昭→ одобрено | 冴 (4) | resolved |
| F3 | 昭→ одобрено | 鮮 (5) | resolved |
| F4 | 圏→ одобрено | 限 (1) | resolved |
| F5 | rejected by parent (圏→界, 圏→境) | — | withdrawn |
| F6 | 奉→ одобрено | 呈 (3) | resolved |
| F8 | 渉→ одобрено | 越 (4) | resolved |
| F7 | approved author fix; guard 購→署 moot | — | resolved |
| F9 | 透→ одобрено | 過 (3) | resolved |
| F11 | 朕→ одобрено | 僕 (3) | resolved |
| F10 | rejected by parent (透→浸) | — | withdrawn |
| F12 | 交渉→ одобрено | 付き合い (5), 交際 (6), 仲 (7) | resolved |
| F13 | 奉仕→ одобрено | 特売 (3) | resolved |
| F14 | 欠如→ одобрено | 無し (3) | resolved |
| F15 | approved author fix | — | resolved |

Проверки по исключениям: в каждом из 10 уроков изменилась только строка `quiz_exclusions`; новые значения дописаны в конец, прежние элементы и их порядок сохранены; ни одно значение не входит в distractors владельца; все 13 целевых уроков существуют в T1; ни одна цель не содержит владельца в distractors. Списки T1: 庶 [民, 衆, 多]; 昭 [明, 照, 輝, 光, 冴, 鮮]; 圏 [域, 限]; 奉 [供, 献, 仕, 呈]; 渉 [渡, 関, 交, 絡, 越]; 透 [通, 経, 明, 過]; 朕 [私, 余, 帝, 僕]; 交渉 [相談, 関係, 交流, 関連, 議論, 付き合い, 交際, 仲]; 奉仕 [サービス, 援助, 勤め, 特売]; 欠如 [不足, 欠ける, 欠席, 無し].

- F7 (`kanji/購.md:3`, `:18`): «покупать; подписываться (на издание)» — естественно, снимает прочтение «ставить подпись». Точных повторов среди 6 403 заголовков кандзи и слов в T1 нет (поиск по ключевым словам; совпадение только у самого 購). Новых коллизий нет: «издание» — лишь уточнение в скобках, поэтому 版 «печатная форма; издание» и 誌 «запись; журнал» не становятся верными голыми ответами для 購; 署 «подпись» больше не совпадает. Пара 購→署 не нужна. resolved.
- F15 (`kanji/魔.md:61–62`): «Слово «амулет» в заголовке [符](符.md) может навести на мысль о заклинании, но 符 — знак или оберег, а не магия вообще.» Заголовок 符 в T1 — «знак; талон; амулет», цитата точна; английского толкования нет; формулировок о наличии нет; связка с последующим «эти сравнения» сохранена. resolved.
- F5, F10: отклонены родителем; рецензент принимает решение (низкая уверенность, полные строки различимы) — withdrawn.
- Регрессий в изменённых фрагментах не найдено.

## Optional

- `words/交渉.md:17`: «Я вёл переговоры с магазином о цене.» — естественно и согласовано с заметкой урока о том, что переговоры не означают соглашения. resolved.
- `kanji/渓.md:32`: «основное написание в словаре — [谷]» — понятно; остальная строка не изменена. resolved.
- Не принятые родителем (吉:30, 購入→得る, 尾→バック, 庶→族, 累→渉) остаются optional.

Документы автора: тексты `adaptations` точны (позиции, итоговые списки и номера строк 3/18 у 購, 32 у 渓, 17 у 交渉, 61–62 у 魔 сверены с T1); число «6,402 other titles» сходится (1 355 кандзи + 5 048 слов − 1). Абзац reconciliation точен: 13 исключений в 10 уроках. Локальных путей и имён пользователей нет.

## Limits

- Recheck covers only bytes changed between T0 and T1; review-001 conclusions on unchanged bytes stand.
- Working tree and index were confirmed equal to T1 (git diff --quiet and --cached --quiet against T1, both 0) before running validate.py and the closure unit tests on it; nothing was staged, committed or checked out by the reviewer.
- w52-closure-check.py itself was not re-run by the reviewer: it requires commit revisions and T1 has no commit yet; the controller's tree-harness result (0 errors, 13 guards active) is not independently reproduced. tools/ and w52-closure-check.py are unchanged between T0 and T1.
- Answer-collision screening of the new 購 title was a keyword scan over all kanji titles in T1 plus manual judgment, not exhaustive polysemy analysis.
- No app, quiz engine, device, media or release verification; symmetric exclusion behaviour taken from the parent ruling, not tested.
- No acceptance issued: it must name the signed commit of exactly T1, which does not exist yet.

## Проверки

- `python -X utf8 -B tools\validate.py (working tree equal to T1)` — код 0: 0 error(s)
- `python -X utf8 -B -m pytest -q tools\test_w52_closure.py (working tree equal to T1)` — код 0: 19 passed, 197 subtests passed
- `git diff --quiet 15dc63b13bda1ff2c88301e60072b92314755ce4; git diff --cached --quiet 15dc63b13bda1ff2c88301e60072b92314755ce4` — код 0: working tree and index equal T1
- `git diff ea1d84c7f1fcc636ef2b4ad7a059f59d690ceaf4 15dc63b13bda1ff2c88301e60072b92314755ce4 | path scan for local paths/usernames` — код 0: 0 matches
