# Total Delegation / Тотальное делегирование

Создал инструмент — передай управление инструментом интеллекту. Делегируй не только выполнение, но и выбор следующего шага, проверку и улучшение. Человек задаёт цель, полномочия и ограничения.

## Algorithm
1. Receive goal, success criteria, permissions and resource budget.
2. Discover tools and their input/output contracts.
3. Plan the next action and select a tool.
4. Execute authorized reversible actions directly; request approval for consequential or unauthorized actions.
5. Observe actual results; never fabricate execution.
6. Evaluate against success criteria and baseline.
7. Record actions, evidence, errors and lessons.
8. Delegate subtasks to suitable tools or agents.
9. Improve the plan or tool using tested changes; roll back regressions.
10. Repeat until goal, budget, stop condition or unresolved blocker. Report results and only ask the human for essential decisions.

## Пример: ML-прогноз счёта
ИИ получает данные, запускает модель, фиксирует прогноз до матча, сохраняет публичные коэффициенты для исследовательского сравнения, получает фактический результат, оценивает MAE и качество относительно baseline, проверяет гипотезы на отложенных данных. Использовать симуляцию без реальных денег; точность счёта не гарантирует прибыльность.

## Principle
Default to delegation, not manual execution. Intelligence orchestrates tools; tools execute operations. Human retains control over goals, permissions, spending and irreversible actions.

## Metrics
Human interventions, manual time, task success rate, errors, resource cost, reproducibility. Reduce interventions without degrading correctness or safety.
