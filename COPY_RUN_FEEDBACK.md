# Copy–Run–Feedback / Исследование с минимальным участием оператора

Человек задаёт цель, копирует команду, выполняет и возвращает вывод. ИИ проектирует эксперимент, проверяет результаты и сохраняет опыт. GitHub — обязательный проверяемый архив. Не считать итерацию завершённой до чтения коммита. Сохранять человеческий контроль важных решений.

## Новые операторы
- ALG-0063 resource_inventory: Inventory reusable resources. List data, models, code and access; Check schema, coverage, timestamps and versions; Identify gaps and reuse candidates.
- ALG-0064 model_smoke_test: Verify existing model executes. Load checkpoint without mutation; Run known input; Check output shape and finite values; do not infer accuracy.
- ALG-0065 baseline_statistical_analysis: Establish measurable baseline. Define target and benchmark; Compute MAE RMSE bias and distribution; Report coverage and temporal strata.
- ALG-0066 chronological_rolling_forecast: Construct past-only rolling forecasts. Sort by event date; Build features using strictly earlier groups; Predict before appending current group; Compare windows on identical events.
- ALG-0067 checkpoint_regression_comparison: Compare existing regression checkpoints. Load each checkpoint; Construct identical past-only features; Predict and aggregate outputs; Report matched errors and training overlap.
- ALG-0068 batch_execution: Replace repetitive manual input. Collect validated input pairs; Generate one non-destructive command; Batch model calls; Emit structured output and useful errors.
- ALG-0069 prospective_prediction_freeze: Freeze prospective predictions. Verify event identity and start time; Record model and data versions and cutoff; Save timestamped predictions without overwrite; Hash exact bytes; hash alone does not prove timestamp.
- ALG-0070 git_verified_research_memory: Persist verified experiment records. Record inputs outputs failures provenance and limitations; Commit date-based records without secrets; Read back committed files; Append outcomes separately; preserve original forecasts.
- ALG-0071 copy_run_feedback: Minimize operator effort in research. Define measurable goal and budget; Inventory and reuse resources; AI generates one safe command; Operator copies runs and returns stdout; AI validates and chooses next step; Commit and read back results; Repeat until acceptance or stop condition.
- ALG-0072 prospective_forecast_evaluation: Evaluate unseen forecast outcomes. Verify schedule and actual outcomes independently; Join frozen predictions to matched events; Compute MAE RMSE bias and winner accuracy; Report missing data and uncertainty; Do not claim profitability from prediction accuracy.

## Повторное использование существующих алгоритмов
Начинай с конца ALG-0005; поиск готового ALG-0011; декомпозиция ALG-0001; выбор ALG-0006; проверка ALG-0008; обратная связь ALG-0010; автоматизация ALG-0026; итеративное улучшение ALG-0042; контроль завершения ALG-0038. Агрегация счёта входит в ALG-0067, SHA-256 в ALG-0069. Все 20 практик покрыты новыми и существующими операторами без дублирования. Residual learning, quantile regression и ensemble пока только планы. Хронологические признаки не устраняют утечку из ранее обученного checkpoint. Результаты NBA — диагностический пример, не независимое доказательство или финансовая рекомендация.

Источник: https://github.com/denis-linux/forecaster/blob/main/research/protocols/copy-run-feedback.md
