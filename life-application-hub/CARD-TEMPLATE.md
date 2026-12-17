# Application card
id, canonical_algorithm_id/source, goal, situation, actor (human/AI/hybrid), available_resources, permissions, constraints, trigger, applicability, steps, alternative, contraindications, expected_effect, baseline, acceptance_test, evidence, status, date, next_step.
## Учебная задача
Вход: ситуация с ограничениями, доступные инструменты и цель. Выход: выбранный алгоритм/действие, краткое проверяемое обоснование, необходимые вопросы, условия остановки. Verifier: независимое правило или rubric, ошибки/контрпримеры. Train/test split by scenario family; never leak holdout. Не требовать скрытого рассуждения, не объявлять гипотетический результат фактом.
