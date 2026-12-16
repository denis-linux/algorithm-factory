# IMPROVE ALGORITHM — рекурсивный улучшатель
Вход: алгоритм A, контракт, baseline, независимые тесты, бюджет. Выход: лучшая проверенная версия, журнал и checkpoint.
1. Зафиксируй цель, входы/выходы, корректность, среду, ограничения, метрики, минимальный значимый выигрыш и evaluator. Измерь baseline; если нет исполнения, не заявляй выигрыш.
2. Разложи A на операции и профилируй. Найди узкое место сквозной метрики, ошибки, лишние действия, зависимости.
3. Найди готовые аналоги целого и компонентов через index.json, imports, methodology и внешние источники. Построй матрицу донор→целевая операция с совместимостью.
4. Преобразования: удаление, замена, упрощение, кеширование, предвычисление, индексация, изменение структуры данных, порядка, параллелизм, специализация под железо, допустимое приближение, перенос, композиция. Используй CREATE-ALGORITHM.md для новых кандидатов; ограничивай глубину вложенности.
5. Проверяй минимальные изменения и альтернативы в sandbox. Функциональные/граничные тесты, контрпримеры, абляция, независимые нагрузки, одинаковые условия и повторы. Учитывай стоимость самого поиска. Сохраняй Парето-фронт; принимай только подтвержденный выигрыш без нарушения контракта. Иначе откат и журнал.
6. Принятая версия становится baseline. Повторно профилируй: узкое место могло переместиться. Checkpoint после каждой попытки.
7. При плато: новые источники, другой оператор, случайное исследование, изменение представления, виртуальное планирование, более сильный готовый baseline. Если бюджет исчерпан или нет перспективных кандидатов, сохрани состояние и останови текущую сессию.
## Вложенные циклы
L1 улучшает конкретный алгоритм. L2 улучшает CREATE и IMPROVE: измеряет число корректных полезных решений на единицу ресурсов, локализует сбои генератора, предлагает изменения, сравнивает старую и новую версии на независимом наборе задач при равном бюджете. L3 улучшает библиотеку, индекс, инструменты и распределение бюджета. Контроллер, права и независимый evaluator не могут самовольно изменяться оптимизируемым агентом. Изменения метрик — отдельный авторизованный эксперимент. Версии и rollback обязательны.
## Геометрический цикл
Если каждый подтвержденный шаг увеличивает положительную метрику Q на долю r_i, Q_n=Q_0*product(1+r_i). При постоянном r это геометрическая прогрессия. Для уменьшаемой задержки L_n=L_0*product(1-r_i). Это модель накопления измеренных улучшений, не обещание экспоненциального роста; пределы, шум и плато обязательны. Не считать объем кода или число алгоритмов качеством.
## Контроллер (псевдокод)
while authorized_budget_remaining and not external_stop:
  target = select_gap_or_meta_task()
  candidates = create_or_transform(target, library)
  for candidate in bounded(candidates):
    result = independent_verify_and_benchmark(candidate)
    accept_or_revert(result)
    checkpoint()
  if plateau: diversify_or_suspend()
return best_verified_and_resume_state
Состояние: goal, baseline_version, evaluator_version, corpus_hash, seed, attempts, accepted_versions, metrics, budget_remaining, next_action. Внешний runner возобновляет с checkpoint; обычный чат не работает бесконечно.
## Источники
ALG-0017, 0028, 0031, 0036, 0042, 0050, 0054; https://github.com/denis-linux/algorithmic-ai/blob/main/algorithm-improvement.md ; https://github.com/denis-linux/methodology/blob/main/recursive-incremental-development.md ; https://github.com/denis-linux/methodology/tree/main/algorithm-discovery-engine .
Статус: спецификация, не экспериментально подтвержденная автономная система.

## Fundamental reuse-first optimization policy / RFO/1
**НЕТ СМЫСЛА НИЧЕГО ДЕЛАТЬ С НУЛЯ. БЕРИ ГОТОВОЕ И ОПТИМИЗИРУЙ ПОД СВОИ НУЖДЫ, ПАРАМЕТРЫ И ЖЕЛЕЗО.**
Use [ALG-0079](algorithms/ALG-0079.json) and [RFO specification](REUSE_FIRST_OPTIMIZATION.md) before proposing new implementation or optimization. Search full solutions, built-in settings and external ready-made mechanisms, then configure, replace or compose; write only justified missing code. Search recursively for integration tasks within budget. Measure causal bottlenecks on actual hardware and validate end-to-end gains at matched quality; respect licenses, security and constraints. A failed search is not proof of novelty or impossibility. Preserve baseline and rollback.
