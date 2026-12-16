# Recursive Prompt Engineering

Goal: improve human-AI interaction by extracting existing prompting algorithms and recursively optimizing them and their optimizer.

## Sources
- https://arxiv.org/abs/2406.06608 — Prompt Report, 58 text and 40 other-modality techniques.
- https://aclanthology.org/2025.emnlp-main.1681/ — automatic prompt optimization taxonomy.
- https://arxiv.org/abs/2502.11560 — optimization perspective.
- https://aclanthology.org/2025.findings-acl.1140/ — heuristic search survey.

## Seed registry (not exhaustive)
Direct instruction, zero-shot, one-shot, few-shot, exemplar selection and ordering, role prompting, style prompting, structured output, constraints, decomposition, least-to-most, plan-and-solve, step-back, self-ask, chain-of-thought, self-consistency, tree-of-thought, graph-of-thought, program-aided reasoning, ReAct, RAG, generated knowledge, query rewriting, context compression, prompt chaining, self-refine, Reflexion, chain-of-verification, debate, ensemble, APE, OPRO, ProTeGi, TextGrad, DSPy, MIPRO, PromptAgent, EvoPrompt, PromptBreeder, GEPA, soft prompt tuning, prefix tuning. Distinguish prompting, orchestration, and parameter-based methods.

## Extraction algorithm
1. Read source taxonomy and primary papers; enumerate every named technique and aliases.
2. Record source, prerequisites, inputs, steps, outputs, failure modes, costs, and test cases per technique.
3. Deduplicate and version registry; track coverage against each source. Do not claim universal completeness.
4. Implement executable adapters and baseline tests.

## Recursive optimization
1. Define representative tasks, metrics and resource budgets; split development, validation and untouched test sets.
2. Select baseline prompts and techniques; run repeated trials.
3. Analyze errors and generate candidates by rewriting, composing, removing steps, changing examples or routing.
4. Evaluate candidates with independent checks; retain only statistically supported improvements within constraints.
5. Store results and counterexamples; rollback regressions.
6. Optimize the candidate generator and selection algorithm itself against equal-budget baseline optimizers across tasks.
7. Repeat with bounded runs and resumable checkpoints; refresh holdouts when needed; never tune on final test data.
8. Delegate selection and execution to AI; ask human only for essential goals or permissions.

Metrics: task success, factual correctness, latency, token cost, human interventions, robustness, generalization. No guaranteed monotonic improvement; preserve best validated version. This is a specification and initial registry, not a completed benchmark or exhaustive implementation.
