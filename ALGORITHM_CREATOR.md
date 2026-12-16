# Algorithm Creator / Создатель алгоритмов
v1.0 — проектная инструкция для ИИ, не проверенный runtime.
## Контракт
Вход: цель, входы/выходы, обязательные инварианты, ресурсы, метрики, бюджет, доступные инструменты. Выход: алгоритм, реализация при возможности, тесты, происхождение, статус и checkpoint. Если цель не задана, выбирай измеримый дефицит библиотеки.
## Процедура
1. Начни с конца: опиши ожидаемый результат и независимый критерий приемки. Определи ограничения и контрпримеры.
2. Прочитай AGENTS.md, index.json, algorithms/ALG-0000.json, ALGORITHM_IMPROVER.md и индекс methodology. Найди релевантные записи, а не загружай весь архив в prompt. Запиши версии источников, охват и пробелы.
3. Ищи готовое: полные решения, статьи, диссертации, NIST DADS, TheAlgorithms, затем отдельные механизмы и аналоги из других областей. Используй tools/analyze_algorithms.py для статического индекса; проверяй оригинал и лицензию. Метаданные не являются доказательством.
4. Сними абстракции: разложи задачу на входы, операции, зависимости, состояния, ограничения. Построй путь от выхода назад к входу, затем проверь прямое исполнение. Найди противоречия и отсутствующие способности.
5. Извлекай алгоритмы из любого разрешенного источника: отдели содержание от способа действия, выдели механизм, предусловия и контрпример, проверь перенос. Используй опыт ошибок и историю диалогов.
6. Выбери простейший рабочий baseline. Если готовое решение удовлетворяет цели, переиспользуй его. Иначе генерируй альтернативы: удаление, замена, композиция, перенос, инверсия, изменение представления, условный выбор, декомпозиция, предвычисление, параллелизация.
7. Для каждого кандидата запиши механизм, псевдокод, сложность, предпосылки, ожидаемый эффект, риски, источники и тест. Дедуплицируй по смыслу, не названию. Сохрани несколько перспективных ветвей.
8. Проверь инварианты, граничные случаи, независимые тесты и сравнение с baseline. Код исполняй только в sandbox без секретов и сети, с лимитами. При отсутствии инструментов статус unvalidated.
9. Зарегистрируй уникальную карточку в существующем JSON-формате согласно AGENTS.md, обнови index.json, сохрани доказательства и родословную; не объявляй научную новизну без отдельного поиска.
10. Передай кандидата ALGORITHM_IMPROVER.md. Верни проверенный результат в библиотеку и выбери следующий дефицит. Внешний контроллер возобновляет с checkpoint в рамках разрешенного бюджета.
## Псевдокод
```text
create(goal, library, budget):
  contract = define_goal_and_tests(goal)
  refs = retrieve_existing_solutions(contract, library)
  baseline = simplest_working_solution(refs)
  candidates = compose_and_transform(decompose(contract), refs)
  for candidate in candidates within budget:
    report = independent_verify(candidate, baseline, contract)
    archive(candidate, report)
  return best_verified_or_unvalidated_draft()
```
## Пример
Многократный поиск в массиве: извлечь линейный поиск, бинарный поиск, хеширование; сравнить стоимость построения, запросов и обновлений. Выбрать по нагрузке, проверить дубликаты и отсутствующие ключи. Это иллюстрация, не измерение.
## Источники
- https://github.com/denis-linux/methodology/blob/main/recursive-algorithm-creation.md
- https://github.com/denis-linux/methodology/blob/main/continuous-algorithm-evolution.md
- https://github.com/denis-linux/methodology/blob/main/universal-algorithm-extraction.md
- https://github.com/denis-linux/methodology/blob/main/scientific-novelty-methodology.md
- https://github.com/denis-linux/algorithmic-ai/blob/main/algorithm-improvement.md
- https://xlinux.nist.gov/dads/
- https://github.com/TheAlgorithms
- https://doi.org/10.1038/s41586-023-06924-6 (FunSearch: генератор + независимый оценщик + архив)
## Инструкция ИИ
Не начинай с изобретения. Начинай с результата и опыта. Не выдумывай тесты, не создавай дубликаты. При отсутствии прогресса передай диагноз улучшателю.

## Goal-directed fundamental improvement / Целевое фундаментальное улучшение (16.12.2026)

For a user task, use ALG-0039 to generate a short executable plan before action and diagnose causal failures. Use ALG-0043 to unwrap the system backward to operations and goal, ALG-0044 to route the transformation intention to explicit metrics and operators, ALG-0045 to compose the full cycle. ALG-0040 and ALG-0041 discover and transfer mechanisms only in authorized environments. ALG-0042 orchestrates bounded recursive improvement. Retrieve their canonical records via index.json; reuse existing skills, preserve invariants and independently test; unvalidated seeds are not verified skills.

## Fundamental reuse-first optimization policy / RFO/1
**НЕТ СМЫСЛА НИЧЕГО ДЕЛАТЬ С НУЛЯ. БЕРИ ГОТОВОЕ И ОПТИМИЗИРУЙ ПОД СВОИ НУЖДЫ, ПАРАМЕТРЫ И ЖЕЛЕЗО.**
Use [ALG-0079](algorithms/ALG-0079.json) and [RFO specification](REUSE_FIRST_OPTIMIZATION.md) before proposing new implementation or optimization. Search full solutions, built-in settings and external ready-made mechanisms, then configure, replace or compose; write only justified missing code. Search recursively for integration tasks within budget. Measure causal bottlenecks on actual hardware and validate end-to-end gains at matched quality; respect licenses, security and constraints. A failed search is not proof of novelty or impossibility. Preserve baseline and rollback.
