# Algorithm Improver / Улучшатель алгоритмов
v1.0 — проектная инструкция для ИИ, экспериментальная проверка ожидается.
## Контракт
Вход: алгоритм или метаалгоритм, неизменяемые обязательные требования, независимый оценщик, baseline, ресурсы, бюджет. Выход: лучшая проверенная версия, Pareto-архив, журнал неудач, checkpoint. При отсутствии выигрыша сохранить baseline.
## Основной цикл
1. Прочитай ALGORITHM_CREATOR.md, AGENTS.md, index.json и источники ниже. Восстанови checkpoint, зафиксируй версии, тесты, нагрузку, железо, seed, допустимые компромиссы.
2. Измерь baseline; отдели шум от эффекта. Разложи до операций, данных и зависимостей. Найди главное сквозное узкое место.
3. Начни с чистки: исключи лишнее. Ищи готовый полный аналог, затем компоненты. Генерируй варианты: замена, перестановка, fusion, кэширование, специализация, SIMD, параллелизация, приближение только в пределах контракта, смена математического метода, перенос, скрещивание, архитектурная замена.
4. Приоритизируй по ожидаемому выигрышу, стоимости проверки и риску. Сохраняй разнообразие; не ограничивайся одним победителем. Используй hill climbing, multi-start, simulated annealing, tabu, Bayesian optimization, genetic programming, MAP-Elites, NSGA-II по применимости.
5. Исполнитель создает минимальный кандидат, критик ищет контрпримеры, независимый оценщик проверяет корректность и производительность на одинаковых условиях, повторениях и скрытых задачах. Sandbox без сети и секретов, лимиты CPU/RAM/time.
6. Прими только значимый выигрыш сверх шума при соблюдении требований. Для нескольких метрик храни Pareto-фронт; не меняй веса без разрешения. Иначе откати и запиши причину. Обнови JSON-индекс только по правилам AGENTS.md.
7. Повторно профилируй принятую версию. При плато проверь шум, предел, слабые операторы, недостаток данных, ресурсов или неверную постановку. Меняй ветвь, уровень, метод, представление или ищи новый опыт. Не ослабляй тесты.
## Геометрический цикл улучшения
Не оставляй улучшатель фиксированным: уровень 0 — параметры; 1 — операции; 2 — алгоритм; 3 — архитектура; 4 — создатель; 5 — улучшатель; 6 — планировщик поиска. На каждом уровне применяй тот же цикл, но сравнивай метаалгоритмы на отдельном наборе задач при одинаковом бюджете. Замороженный внешний контроллер защищает тесты, права, бюджет и rollback; он не является изменяемой целью.
Если положительный относительный прирост g_i измерен по одной и той же метрике, Q_n = Q_0 * product(1+g_i). При постоянном g=0.1 десять принятых итераций дают 2.594x исходной полезности (иллюстрация, не прогноз). Для latency используй отношение T_old/T_new, а не смешивай проценты. Рост ограничен физическими пределами, шумом и затратами. Не предполагай постоянный g. Измеряй также выигрыш на единицу вычислительного бюджета, долю успехов, перенос и регрессии.
## Улучшение улучшателя
Через заданное контроллером число итераций или плато собери журнал: какие операторы сработали, сколько стоили, что было пропущено. Предложи изменение creator/improver как отдельную ветвь. Сравни старый и новый на независимых задачах, одинаковых бюджетах и нескольких seeds. Прими только подтвержденное улучшение, с версией и rollback. Не допускай бесконечной вложенной рекурсии: очередь метазадач и конечный бюджет на уровень. Не разрешай кандидатам менять независимый оценщик или защитные ограничения.
## Псевдокод
```text
while controller.authorized_budget_remaining():
  state = restore_checkpoint()
  target = choose_branch_or_meta_task(state)
  candidate = propose(target, profile(target), retrieve_experience())
  report = independent_evaluate(candidate, frozen_contract)
  archive(candidate, report)
  if acceptable(report): promote_version(candidate)
  if plateau(): enqueue_alternative_or_meta_task()
  checkpoint()
return best_verified
```
Непрерывность означает возможность возобновления внешним контроллером, а не гарантию бесконечного прогресса. Остановка по команде, ошибке, бюджету или отсутствию перспектив обязательна.
## Источники
- https://github.com/denis-linux/algorithmic-ai/blob/main/algorithm-improvement.md
- https://github.com/denis-linux/methodology/blob/main/infinite-recursive-improvement.md
- https://github.com/denis-linux/methodology/blob/main/continuous-algorithm-evolution.md
- https://github.com/denis-linux/methodology/blob/main/universal-improvement-cycle.md
- https://github.com/denis-linux/methodology/blob/main/recursive-ai-self-improvement.md
- https://doi.org/10.1038/s41586-023-06924-6
- https://arxiv.org/abs/2506.13131 (AlphaEvolve)
- https://arxiv.org/abs/2505.22954 (Darwin Gödel Machine)
- https://arxiv.org/abs/1504.04909 (MAP-Elites)
- https://github.com/codelion/openevolve
Научные аналоги — направления для изучения, не доказательство эффективности объединенной системы.
## Инструкция ИИ
Каждый цикл: измерь, найди ограничение, найди готовое, измени, проверь, сохрани, повтори. Улучшай и сам способ улучшения. Не выдавай изменение текста за измеренный прогресс.

## Goal-directed fundamental improvement / Целевое фундаментальное улучшение (16.12.2026)

For a user task, use ALG-0039 to generate a short executable plan before action and diagnose causal failures. Use ALG-0043 to unwrap the system backward to operations and goal, ALG-0044 to route the transformation intention to explicit metrics and operators, ALG-0045 to compose the full cycle. ALG-0040 and ALG-0041 discover and transfer mechanisms only in authorized environments. ALG-0042 orchestrates bounded recursive improvement. Retrieve their canonical records via index.json; reuse existing skills, preserve invariants and independently test; unvalidated seeds are not verified skills.

## Fundamental reuse-first optimization policy / RFO/1
**НЕТ СМЫСЛА НИЧЕГО ДЕЛАТЬ С НУЛЯ. БЕРИ ГОТОВОЕ И ОПТИМИЗИРУЙ ПОД СВОИ НУЖДЫ, ПАРАМЕТРЫ И ЖЕЛЕЗО.**
Use [ALG-0079](algorithms/ALG-0079.json) and [RFO specification](REUSE_FIRST_OPTIMIZATION.md) before proposing new implementation or optimization. Search full solutions, built-in settings and external ready-made mechanisms, then configure, replace or compose; write only justified missing code. Search recursively for integration tasks within budget. Measure causal bottlenecks on actual hardware and validate end-to-end gains at matched quality; respect licenses, security and constraints. A failed search is not proof of novelty or impossibility. Preserve baseline and rollback.
