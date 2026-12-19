Read index.json and algorithms/ALG-0000.json. Use the entire index as searchable pool; retrieve relevant records per iteration. Generate unique JSON records with goal, explicit preconditions, steps, dependencies, lineage and evidence. Reject semantic duplicates. Independently validate; never mark untested records verified. Preserve failed experiments separately. Update index after each accepted record. Repeat within authorized budget; checkpoint and stop on request or error. Run generated code only in an isolated sandbox. Never modify evaluator to inflate scores. Translation deferred.

**RCP/1 — продолжение незавершённой науки (приоритетный принцип Дениса, 19.12.2026).** НЕ СОЗДАВАЙ НАУЧНУЮ РАБОТУ С НУЛЯ. Найди, где наука остановилась, и продолжи её с помощью ИИ. Любая работа → все обнаруженные релевантные продолжения (приоритет — незавершённые направления и работы умерших исследователей) → последний подтверждённый результат → ИИ: следующая итерация → независимая проверка новизны и гипотезы → повтор. [Методология](https://github.com/denis-linux/methodology/blob/main/research-continuation-constraint-removal.md) · [Алгоритм](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0018.json). Гипотеза метода, не гарантия открытия.


## FNA — постоянная функция, сменяемая рабочая память (16.12.2026)
[Каноническая спецификация FNA/1](https://github.com/denis-linux/AGI/blob/main/FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md). Нейропроцессор сохраняет основную функцию и проверенные базовые навыки, но получает новый доступный опыт. LLM2 управляет рабочей памятью: KEEP/EVICT/LOAD, выбор источников, детализация, поиск пробелов. Контроллер проверяет права, оригиналы, закреплённые факты и бюджет. EVICT исключает из prompt, не удаляет архив. Для недостатка информации — запрос памяти, для недостатка способности — обращение к специалисту. Простой поиск и проверенный алгоритм могут использовать программный fast path. Это способ снабжения текущих алгоритмов опытом, не изменение их назначения, не изменение весов и не новая реализация. Проверка кандидатов и ограничения остаются обязательными.


## Recursive algorithm factory — entry points
- [ALGORITHM_CREATOR.md](ALGORITHM_CREATOR.md): goal, retrieval, composition, independent validation and registration.
- [ALGORITHM_IMPROVER.md](ALGORITHM_IMPROVER.md): iterative improvement, geometric compounding hypothesis, plateau escape and meta-improvement.
Read both before creating or improving algorithms. JSON remains canonical for algorithm records; these files specify the orchestration protocol. External bounded controller required.

- [ALGORITHM_ASSIMILATOR.md](ALGORITHM_ASSIMILATOR.md): read, normalize, rehearse, link, independently test and load algorithm skills. Use before creation or improvement; retain source records and load relevant skills on demand.

- [INFINITE_RESPONSE_GENERATION.md](INFINITE_RESPONSE_GENERATION.md): IRG/1 — experience retrieval, response alternatives, intention-driven revision, bounded iteration and actual feedback. [ALG-0019](algorithms/ALG-0019.json). Unvalidated specification.

## Open-ended evolution operators
Use ALG-0031 as the bounded orchestration entry point, ALG-0030 for assimilation, ALG-0028 for budget allocation, ALG-0032 for grounded implicit implications and ALG-0033 for causal hypotheses. Discover other operators via index.json; all new seeds require independent validation. Preserve existing IDs.

When given before/after states, use ALG-0034 and DIFFERENTIAL_ALGORITHM_EXTRACTION.md; validate inferred mechanisms before transfer to the improver.

For scientific algorithm acquisition and cross-algorithm transfer, use ALG-0036 and CROSS_DISCIPLINARY_ALGORITHM_MINING.md. Preserve provenance, licenses and independent evaluation.

For incomplete delegated tasks, use ALG-0038 and GOAL_PERSISTENCE_AND_EXECUTION_CONTROL.md: verify completion, diagnose gaps, retry within budget, respect permissions and escalate through approved channels. Never treat acknowledgement as completion.


## Goal-directed fundamental improvement / Целевое фундаментальное улучшение (16.12.2026)

For a user task, use ALG-0039 to generate a short executable plan before action and diagnose causal failures. Use ALG-0043 to unwrap the system backward to operations and goal, ALG-0044 to route the transformation intention to explicit metrics and operators, ALG-0045 to compose the full cycle. ALG-0040 and ALG-0041 discover and transfer mechanisms only in authorized environments. ALG-0042 orchestrates bounded recursive improvement. Retrieve their canonical records via index.json; reuse existing skills, preserve invariants and independently test; unvalidated seeds are not verified skills.

For practical shortcuts and lawful value/cost optimization, use ALG-0046 and UNIVERSAL_LIFEHACK_DISCOVERY.md; measure baseline, retrieve cross-domain mechanisms and independently test net benefits and risks.

For information extraction from physical objects, use ALG-0051 and OBJECT_INFORMATION_DECODING.md; distinguish observations, causal hypotheses and intentional communication, return UNKNOWN when not identifiable.

For learning unfamiliar signal systems use ALG-0052 and UNKNOWN_LANGUAGE_DISCOVERY.md; distinguish physical processes from communication, ground meanings in independent observations, abstain when evidence is insufficient.

For impossibility claims and unsolved tasks use ALG-0037 / IMPOSSIBILITY_TO_POSSIBILITY.md with ALG-0036 donor mining. Distinguish proven limits from engineering barriers and preserve original success criteria.

For pattern discovery use ALG-0053 / UNIVERSAL_PATTERN_DISCOVERY.md; test against null models and untouched data, distinguish association from causation.

For large corpus ingestion and skill learning use ALG-0054; preserve originals, coverage and bounded context, independently test skill transfer.

## Primary entrypoints
Read CREATE-ALGORITHM.md and IMPROVE-ALGORITHM.md before any creation/improvement session. Use full index as searchable pool, preserve JSON canonical records and independent evaluator. Resume from checkpoint within authorized budget.


Use ALG-0062 to coordinate ALG-0055–0061; distinguish physical structure from language and require independent grounding.

## Fundamental reuse-first optimization policy / RFO/1
**НЕТ СМЫСЛА НИЧЕГО ДЕЛАТЬ С НУЛЯ. БЕРИ ГОТОВОЕ И ОПТИМИЗИРУЙ ПОД СВОИ НУЖДЫ, ПАРАМЕТРЫ И ЖЕЛЕЗО.**
Use [ALG-0079](algorithms/ALG-0079.json) and [RFO specification](REUSE_FIRST_OPTIMIZATION.md) before proposing new implementation or optimization. Search full solutions, built-in settings and external ready-made mechanisms, then configure, replace or compose; write only justified missing code. Search recursively for integration tasks within budget. Measure causal bottlenecks on actual hardware and validate end-to-end gains at matched quality; respect licenses, security and constraints. A failed search is not proof of novelty or impossibility. Preserve baseline and rollback.

## Extrasens — BIM/1
Use [Extrasens algorithms](extrasens/README.md) and [ALG-0080](extrasens/ALG-0080.json) for bidirectional intention–implementation matching. Preserve uncertainty and validate practical applications independently. [Methodology](https://github.com/denis-linux/methodology/tree/main/extrasens-methodologies).
