# algorithm-factory
алгоритмы

AI-readable library: [index](index.json), [agent protocol](AGENTS.md), [algorithm creator](algorithms/ALG-0000.json). 20 unvalidated seeds. JSON is canonical. External LLM runner required; translation deferred.


## FNA — постоянная функция, сменяемая рабочая память (16.12.2026)
[Каноническая спецификация FNA/1](https://github.com/denis-linux/AGI/blob/main/FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md). Нейропроцессор сохраняет основную функцию и проверенные базовые навыки, но получает новый доступный опыт. LLM2 управляет рабочей памятью: KEEP/EVICT/LOAD, выбор источников, детализация, поиск пробелов. Контроллер проверяет права, оригиналы, закреплённые факты и бюджет. EVICT исключает из prompt, не удаляет архив. Для недостатка информации — запрос памяти, для недостатка способности — обращение к специалисту. Простой поиск и проверенный алгоритм могут использовать программный fast path. Это способ снабжения текущих алгоритмов опытом, не изменение их назначения, не изменение весов и не новая реализация. Проверка кандидатов и ограничения остаются обязательными.

## External algorithm libraries
[Static extractor](tools/analyze_algorithms.py) | [TheAlgorithms/Python import](imports/thealgorithms-python/README.md). Imported metadata is not canonical verified knowledge.


## Recursive algorithm factory — entry points
- [ALGORITHM_CREATOR.md](ALGORITHM_CREATOR.md): goal, retrieval, composition, independent validation and registration.
- [ALGORITHM_IMPROVER.md](ALGORITHM_IMPROVER.md): iterative improvement, geometric compounding hypothesis, plateau escape and meta-improvement.
Read both before creating or improving algorithms. JSON remains canonical for algorithm records; these files specify the orchestration protocol. External bounded controller required.

- [ALGORITHM_ASSIMILATOR.md](ALGORITHM_ASSIMILATOR.md): read, normalize, rehearse, link, independently test and load algorithm skills. Use before creation or improvement; retain source records and load relevant skills on demand.

- [OPEN_ENDED_INTELLIGENCE_EVOLUTION.md](OPEN_ENDED_INTELLIGENCE_EVOLUTION.md): external experience extraction, skill composition and independently tested meta-evolution.

- [SCIENTIFIC_NOVELTY_ALGORITHM.md](SCIENTIFIC_NOVELTY_ALGORITHM.md): SNA/1 — diagnose limits, change perspectives, transfer mechanisms, search prior art and independently test research hypotheses. Canonical record: [ALG-0018](algorithms/ALG-0018.json). Unvalidated methodology.

- [INFINITE_RESPONSE_GENERATION.md](INFINITE_RESPONSE_GENERATION.md): IRG/1 — experience retrieval, response alternatives, intention-driven revision, bounded iteration and actual feedback. [ALG-0019](algorithms/ALG-0019.json). Unvalidated specification.

## Open-ended evolution operators
Use ALG-0031 as the bounded orchestration entry point, ALG-0030 for assimilation, ALG-0028 for budget allocation, ALG-0032 for grounded implicit implications and ALG-0033 for causal hypotheses. Discover other operators via index.json; all new seeds require independent validation. Preserve existing IDs.

- [Differential Algorithm Extraction](DIFFERENTIAL_ALGORITHM_EXTRACTION.md) — ALG-0034, learn from before/after transformations.

- [Cross-disciplinary Algorithm Mining](CROSS_DISCIPLINARY_ALGORITHM_MINING.md) — ALG-0036.

- [Impossibility-to-Possibility](IMPOSSIBILITY_TO_POSSIBILITY.md) — ALG-0037.

- [Goal Persistence and Execution Control (GPEC/1)](GOAL_PERSISTENCE_AND_EXECUTION_CONTROL.md): verified completion, bounded corrective feedback and authorized escalation. [ALG-0038](algorithms/ALG-0038.json). Unvalidated.
