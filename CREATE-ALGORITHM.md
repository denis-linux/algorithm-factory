# CREATE ALGORITHM — универсальный создатель
Вход: цель или дефицит способности, данные, ресурсы, ограничения, бюджет. Выход: алгоритм с контрактом, реализацией/псевдокодом, источниками, тестами и статусом.
1. Прочитай AGENTS.md, index.json, ALG-0000 и IMPROVE-ALGORITHM.md. Индекс целиком — пул поиска; записи загружай порциями по релевантности. Используй все доступные источники, фиксируй покрытие.
2. Начни с конца: определи проверяемый результат, входы/выходы, инварианты, независимый evaluator и baseline. Если цель не задана, найди дефицит по измеренным ошибкам, не выдумывай метрики.
3. Найди готовый полный алгоритм, затем компоненты: локальная библиотека, imports, methodology, algorithmic-ai, статьи, код. Сопоставляй функции и ограничения, не только названия. Если готовое решает задачу — используй его.
4. Разложи задачу на операции и зависимости; обратное планирование от результата; выбери совместимые операторы. Извлекай механизмы из опыта, графов ассоциаций, внимания, предпочтений, сравнений до/после; это гипотезы, не доказательства.
5. Генерируй альтернативы: композиция, перенос, декомпозиция, удаление ограничений, контрфактуалы, изменение представления, случайное исследование, эволюционный поиск. Проверяй типы, предусловия, причинный механизм, стоимость. Не ограничивайся одной веткой.
6. Удали точные и семантические дубликаты с проверкой эквивалентности. Ранжируй по ожидаемой пользе и стоимости, сохраняй разнообразие.
7. Реализуй минимальный кандидат в sandbox; тесты, контрпримеры, инварианты, независимые задачи, сравнение с готовыми эталонами. Не меняй evaluator ради результата. Если исполнение невозможно, статус seed_unvalidated.
8. Передай кандидата в IMPROVE-ALGORITHM.md. Сохрани лучший проверенный результат либо явно непроверенный проект, журнал отказов, lineage, источники, версии, условия применения. JSON canonical; уникальный ID, goal, preconditions, steps, uses, evidence, status, provenance; обнови index после записи.
9. Следующая задача: выяви новый дефицит либо новую комбинацию, используй обновленный индекс. При плато расширь область поиска, создай тестовые задачи, смени представление. Checkpoint после каждой попытки. Возобновляй в рамках разрешенного бюджета.
## Маршрутизация
ALG-0001..0016 базовые операторы; 0018 научная новизна; 0020..0027 противоречия, абляция, контрпримеры, задачи, опыт, компрессия, автоматизация, калибровка; 0030 ассимиляция; 0034 дифференциальное извлечение; 0036 междисциплинарный перенос; 0053 закономерности; 0054 обработка больших корпусов. Остальные записи доступны через index, список не ограничивает поиск.
## Источники
https://github.com/denis-linux/methodology/tree/main/algorithm-discovery-engine
https://github.com/denis-linux/methodology/blob/main/recursive-incremental-development.md
https://github.com/denis-linux/algorithmic-ai/blob/main/algorithm-improvement.md
FunSearch https://www.nature.com/articles/s41586-023-06924-6 ; AlphaDev https://www.nature.com/articles/s41586-023-06004-9 ; TheAlgorithms/Python — внешний каталог, не проверенная библиотека.
Статус: спецификация, не работающий автономный контроллер.

## Fundamental reuse-first optimization policy / RFO/1
**НЕТ СМЫСЛА НИЧЕГО ДЕЛАТЬ С НУЛЯ. БЕРИ ГОТОВОЕ И ОПТИМИЗИРУЙ ПОД СВОИ НУЖДЫ, ПАРАМЕТРЫ И ЖЕЛЕЗО.**
Use [ALG-0079](algorithms/ALG-0079.json) and [RFO specification](REUSE_FIRST_OPTIMIZATION.md) before proposing new implementation or optimization. Search full solutions, built-in settings and external ready-made mechanisms, then configure, replace or compose; write only justified missing code. Search recursively for integration tasks within budget. Measure causal bottlenecks on actual hardware and validate end-to-end gains at matched quality; respect licenses, security and constraints. A failed search is not proof of novelty or impossibility. Preserve baseline and rollback.
