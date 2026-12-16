# Universal Pattern Discovery (UPD)
Goal: infer reproducible conditional regularities from observations, not invent meaning. Inputs: authorized observations, provenance, units, sampling, target, budget. Output: rule, scope, support, uncertainty, counterexamples, predictive test, status.
## Creator trace
Gap: existing generalize ALG-0012, causal inference ALG-0033, differential extraction ALG-0034 and signal discovery ALG-0052 cover parts but not modality-independent discovery. Compose these with validation, calibration and transfer. Baseline: marginal frequency or persistence prediction; choose task-specific baseline before discovery.
## Procedure
1. Define observable question and unit of analysis; record sampling and missingness. Align observations and extract features without leaking outcomes.
2. Split discovery, validation and untouched test before searching; group or chronological split for dependent data. Freeze metrics, null models, minimum support and budget.
3. Search candidate families: repetition/frequency, association (Apriori/FP-growth), sequence (PrefixSpan), periodicity (autocorrelation/FFT), trend/change points, clusters, invariants, functional relations (regression/symbolic regression), graph motifs. Choose appropriate family rather than run all blindly.
4. Represent each candidate as conditions -> expected observation, with scope, support, effect size, uncertainty, complexity and alternatives. Rank by predictive gain and simplicity, not surprise alone.
5. Compare against appropriate null (permutation preserving dependencies, shuffled controls, persistence or base rate). Account for multiple comparisons, e.g. Benjamini-Hochberg under applicable assumptions. Reject leakage and confounding; seek counterexamples and negative controls.
6. Validate on untouched observations, repeat across contexts and report failure boundaries. Association is not causation; use ALG-0033 and interventions if causal claim needed. Return UNKNOWN if insufficient evidence.
7. Convert supported rule to a conditional algorithm only if actionable: trigger, operation, expected outcome, contraindications, test. Use ALG-0030 and ALG-0007; preserve provenance.
8. Send to ALGORITHM_IMPROVER.md and CAME for cross-domain transfer. Evaluate against baseline with equal budget; retain or revert.
9. Improve UPD on independent synthetic datasets with known rules and real holdouts; measure precision, recall, false discovery, predictive gain, cost. Checkpoint; stop at budget.
## Pseudocode
split = freeze_split(data)
for family in compatible_families(split.discovery):
  candidates += discover(family, split.discovery, budget)
selected = rank_and_correct(candidates, split.validation, null_models)
for rule in selected:
  report = independent_test(rule, split.test)
  archive(rule, report)
  if supported(report): assimilate_and_test_transfer(rule)
## Example and tests
Sequence 2,4,6,8 suggests +2 but many formulas fit; predict 10 on unseen data, retain alternative hypotheses. Synthetic tests: planted periodic signal; IID noise (false positives); spurious association from confounder; changing regime; missing values; leakage. Expected outcomes are test specifications, not executed results.
## Sources to investigate
Agrawal & Srikant (1994), Fast Algorithms for Mining Association Rules; Han et al. (2000), Mining Frequent Patterns without Candidate Generation; Pei et al. (2001), PrefixSpan; Benjamini & Hochberg (1995), Controlling the False Discovery Rate; Schmidt & Lipson (2009), Distilling Free-Form Natural Laws from Experimental Data. Bibliographic pointers, not freshly verified.
Status: seed_unvalidated.
