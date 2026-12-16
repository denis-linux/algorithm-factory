# Algorithm: Research-to-Tool (R2T)

Inputs: research sources, target question, available data and execution environment.
Outputs: interactive tool, evidence manifest, validation report, experiment plan.

```text
goal = define_measurable_outputs(question)
sources = find_existing_research_and_code(goal)
evidence = extract_with_provenance(sources)
model = build_model(evidence, goal)
mark_unknowns_and_assumptions(model)
if missing_relationships(model):
    add_experiment_plan(model)
tool = implement_html_js(model, controls, plots, journal, export)
tests = reproduce_reference_points_and_check_units(tool, evidence)
if tests.fail:
    repair_or_mark_unsupported(tool, tests)
publish_version(tool, evidence, tests)
while new_experiment_results_available:
    compare_predictions_with_measurements()
    revise_model_and_validate()
    publish_version()
```

## Mandatory rules
- Preserve source URLs, units, experimental conditions and uncertainty.
- Separate measured, calculated, assumed and unknown values.
- Never present a scaling estimate as demonstrated performance.
- Use independent tests and compare with baseline when claiming improvement.
- Provide a usable offline HTML when practical; no decorative visualization without a functional purpose.
- Save artifacts and experimental history on GitHub; do not claim a run succeeded without evidence.

## Example
Language acquisition: inputs N books, W words/book, R tokens/word, E epochs, S tokens/sec. Output processed tokens N*W*R*E and estimated processing seconds N*W*R*E/S. Minimum data and time to a language-skill threshold require actual experiments, not this formula.

## Recursive application
Treat the resulting tool and its experiment logs as new experience. Extract failure patterns, improve the underlying algorithm and the tool-generation algorithm, validate, and repeat.

Методология: https://github.com/denis-linux/methodology/blob/main/research-to-tool.md
