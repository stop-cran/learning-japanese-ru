# W16 independent recheck 002 — 2026-12-07 UTC

**Snapshot:** records commit `398a434523adabab6d654903688d70893093d476`, learner commit `c8b70c9c652fee94435c04fa213608f2770ae50b`, compared with the previously reviewed `3a57a7f0d9142b79cdcf5de8f90d9269e85fa27c`. Base `e050b0a70668a03d048521506613af7f7b25ed3f`; English target `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`.

The same read-only native reviewer session that wrote the [initial review and its replacement](w16-kanji-independent-review-001.md) did this recheck in Auto mode; no model or model family is attributed. Its scope is the delta from `3a57a7f0` to `398a4345`: the learner fixes in [resolution 001](w16-kanji-review-resolution-001.md), the four exclusion lines approved by the [coordinator](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7474455727), and the records, checker pin and manifest. It found no learner defect. Its one finding, F6, concerns the records only.

## Author disposition

**F6 (minor; records): accepted and fixed.** The reviewed records stay as the reviewer read them at `398a4345`; the next commit corrects them:

- [Reconciliation](w16-kanji-reconciliation.md) line 107 now says that review 001 first reported F1, that the replacement report withdrew it, and that the four exclusion lines are not in the class the coordinator pre-ruled. They are kept as a separately approved synchronization with the target.
- [Review 001 summary](w16-kanji-independent-review-001.md): the heading at line 40 now reads "Limits stated in the first report". Lines 85–92 separate the limits of the replacement report from the three first-report limits its added scope replaced: readings resting only on the live dictionary file, whole-word prose, and raw stroke identity. Two first-report limits still stand: wrap-card prose was verified only as base bytes plus links, and quiz-pool behaviour was inferred from the format reference.

**Optional title quotation: applied.** Reconciliation line 209 quotes 毒 «яд; отрава», the title in the tree.

**Limit on the 44 lines: withdrawn.** The reviewer could not reproduce the count, and neither could the author. The body lines of the 22 restore cards matching the listed substrings case-insensitively are 24 at `c8b70c9c` and 28 at the base. The body lines naming each card's own restored kanji are 27. Reconciliation line 126 now gives these counts and withdraws 44.

**Limit on the global search: recorded.** The earlier record named three hits without its filter. Reconciliation line 134 now states the filter: every `kanji/` and `words/` Markdown file at `c8b70c9c` (5,647 files), with a line containing a cohort character and, case-insensitively, «отсутств», «пока нет» or «нет в этом». It gives all 8 hits and the 5 more that «вместо» adds. None claims that a cohort kanji is absent.

O4 and O5 stay optional, and no learner line changes in this correction.

The report follows verbatim. It has no Markdown headings, so none are demoted.

Snapshot: RU head `398a434523adabab6d654903688d70893093d476`; learner revision `c8b70c9c652fee94435c04fa213608f2770ae50b`; previous review `3a57a7f0d9142b79cdcf5de8f90d9269e85fa27c`; base `e050b0a70668a03d048521506613af7f7b25ed3f`; EN `d63eadfadc0f2615c8266870c5c8a3d61ddf273f`. Незакоммиченных изменений нет.

Scope: полный delta previous→head, 15 файлов. Прочитаны все изменения восьми learner-карточек (張 括 製 索 掃 毒 章, word 結ぶ), checker, register и manifest; полностью новые independent-review-001 и review-resolution-001; полный delta reconciliation. У candidate-002 сравнены все поля всех 217 записей с 001: изменены только восемь ruRaw, два ruOnlyExclusions и верхнеуровневая revision; 209 записей неизменны. Все 577 raw digest-полей независимо сверены с Git-объектами, весь JSON совпал с заново вычисленным результатом checker.

Все десять register edits сверены с base/head; прежние пять сохранены. Четыре строки сопоставлены с quiz_exclusions, EN и разрешающим их [комментарием координатора](https://github.com/stop-cran/learning-japanese-ru/issues/7#issuecomment-7474455727). Checker меняет только pin и RU_ONLY; pin совпадает с register. Tests и исторические candidate/validation-001 неизменны.

Для нового class-scan утверждения проверены ключевые слова, упоминания восстановленных знаков и названные исключения на 22 restore-карточках. Дополнительных ложных строк не обнаружено. 納:40 / 不幸:19 / 結論:21 не утверждают отсутствия cohort-кандзи. Это не полное повторное ревью карточек.

Повторён title scan всех 885 kanji titles против 37 cohort titles: те же 12 защищённых пар, без distractor-конфликта; новое «глава (текста); значок» согласуется с заголовком и телом 章, EN и words/章. Подтверждены 44 RU-only exclusions на 24 карточках. Восемь изменённых manifest-хешей и contentVersion `3941c195d01f1e1a` пересчитаны независимо. Learner-байты c8b70c9c и head совпадают.

Reproduction: на чистом detached checkout точного head выполнены:
- `python -X utf8 -B docs/translation-batches/w16-closure-check.py --revision c8b70c9c652fee94435c04fa213608f2770ae50b` — exit 0; `errors: []`; author 37 / copy-strokes 37 / whole 23 / wrap 96 / restore 22 / defer 2; `verifiedLedger: false`.
- `python -X utf8 -B -m unittest tools.test_w16_closure` — exit 0; `Ran 19 tests in 0.903s`; `OK`.
- `python -X utf8 -B tools/validate.py` — exit 0; `0 error(s)`.
Временное worktree удалено после проверки чистоты; моё рабочее дерево чистое. Tracked files/GitHub не изменял.

Verdicts: correctness CLEAN; coverage CLEAN в указанном delta; Russian comprehensibility CLEAN; records NEEDS FIX (F6). Регрессии learner-текста в изменённых строках не обнаружены. Это не одобрение публикации или приложения.

Findings — dispositions:

- **F1 — withdrawn.** Четыре сохранённые правки принимаю: они истинны и верны источнику. 張:61 перечисляет именно пять текущих exclusions; 括:49 — 結/束/包/囲, подтверждённые EN metadata и двумя соседними сравнениями; 製:51 — семь доступных exclusions, без отсутствующего 創; 索:47 верно называет 査/究, не меняя предложения о 糸. Их прямо разрешил координатор. Возражений против сохранения нет; прежние формулировки при этом не становятся ложными задним числом.
- **F2 — resolved.** Reconciliation:209–212 теперь правильно помещает пересечение 造/製 и plain-text 創 в 製:51; отсутствие карточки и deferred exclusion не смешаны с отсутствием упоминания.
- **F3 — resolved.** `words/結ぶ.md:38–40`: «Какое действие имеется в виду, зависит от дополнения» устраняет обратное прочтение и сохраняет смысл EN. Японские примеры и остальная фраза не изменены; edit 10 точно учитывает замену.
- **F4 / прежний O2 — resolved.** `kanji/毒.md:12,42`: прямая защита [害] и пояснение самостоятельного значения «вред; дурное влияние» соответствуют ранее прочитанным JMdict/Daijisen; различие вреда и ядовитого вещества сохранено. Другой стороны пары и транзитивных exclusions не добавлено.
- **F5 — resolved через явный erratum.** Resolution:24 корректирует смысл поля исторической validation-001: 118 reviewed-current карточек, 116 с новыми wrappers, всего 123 wrappers. Исторический файл сохранён неизменным, а запись прямо определяет приоритет уточнения.
- **O1 — optional, принято и проверено.** `掃:12,48` добавляет только 払 к прежнему 除. Заново прочитана полная [JMdict/Jisho запись 払う](https://jisho.org/api/v1/search/words?keyword=払う): формы 払う/掃う с чтением はらう и sense 2 подтверждают «смахивать; расчищать». Примечание не объявляет 払 синонимом всего 掃, не меняет чтение 掃く и не строит транзитивных пар.
- **O3 — optional, принято и проверено.** `章:3,14`: «глава (текста); значок» — допустимая передача chapter; badge. Неизменённое «знак отличия» в сравнении 童 не стало ложным и не требует правки.
- **O4, O5 — optional.** Обоснованный отказ от расширения принимаю; не открываю их заново.

**F6 — unresolved; minor; records.** Новая текущая запись снова утверждает отозванное основание F1: `w16-kanji-reconciliation.md:107–108` говорит, что восстановление сделало четыре предложения ложными; строка 125 относит их к этому классу. Это противоречит replacement report и собственной resolution:18: прежние неполные перечисления не отрицали остальные exclusions. Дополнительно `w16-kanji-independent-review-001.md:85` называет текущие ограничения «added to those above», хотя старые ограничения 42–44 (32 знака только по live capture, непрочитанная целиком word-проза, raw strokes только по checker) были заменены дополнительной проверкой, а не сохранены.

Исправление редакционное: назвать F1 отозванным выводом, четыре edits — отдельно одобренной синхронизацией; в summary отделить действующие ограничения от снятых. Исторический отчёт, комментарий координатора и learner-правки не переписывать. В остальном пересказ отчётов, verdicts и dispositions соответствует моим сообщениям. Evidence: [reconciliation:107–125](https://github.com/stop-cran/learning-japanese-ru/blob/398a434523adabab6d654903688d70893093d476/docs/translation-batches/w16-kanji-reconciliation.md#L107-L125), [summary:42–87](https://github.com/stop-cran/learning-japanese-ru/blob/398a434523adabab6d654903688d70893093d476/docs/translation-batches/w16-kanji-independent-review-001.md#L42-L87), resolution:18. Confidence high; дефект отчёта, не карточек.

Optional: в новой таблице reconciliation:197 сокращено `毒 «яд»`, хотя строки 178–179 обещают titles as in the tree; точный title — «яд; отрава». Исправление цитаты полезно для точности provenance, вывод по паре не меняется.

Limits: не воспроизведено число «44 lines» из reconciliation:124 именно по перечисленным там русским подстрокам: на 22 head-карточках получается 22 совпавшие строки case-sensitive, 24 case-insensitive. Если 44 включает metadata или иной фильтр, нужен точный запрос/граница; это не свидетельство пропущенного learner-дефекта. Точный фильтр глобального поиска трёх совпадений не записан; проверены названные строки, не удостоверяю уникальность hits. Новую кампанию 103 mutants не повторял. App/device/native/media не проверялись. Неизменённые области сохраняют прежние verdicts и ограничения; этот отчёт проверяет delta, не заменяет полное ревью 001.

English observations: новых нет; прежнее наблюдение 毒/害 относится к неизменённому EN target. Ничего в EN не менялось и issue не создавался.

Model: Auto mode selects the model; I cannot determine which underlying model produced this report.
