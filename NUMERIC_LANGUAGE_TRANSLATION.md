# Universal decoder generator and numeric translation / Перевод цифровой информации
ALG-0073 and ALG-0074. Design seeds, not a proven universal translator.
Goal: raw observations -> candidate mechanisms -> grounded semantic claims -> Russian explanation. Reuse ALG-0052/0059 rather than duplicate them.
## Procedure
1. Preserve original bytes, digit strings, boundaries, units, provenance.
2. Route competing hypotheses: text encoding, mathematical recurrence, physical time series, protocol, arbitrary labels, ciphertext, noise. Never assume intentional language.
3. Retrieve existing solutions first: Unicode/ASCII, CyberChef, OEIS, LODA, PySR, AI Feynman, Netzob. Fit only appropriate candidates. Compare with simple null models.
4. Infer structure using segmentation, frequency, recurrence, grammar, symbolic regression. Separate predictive fit from meaning.
5. Ground meanings in independently known codebooks, paired observations, units or controlled interventions. If no grounding, report conditional interpretations.
6. Verify on unseen samples, negative controls and alternative interpretations. Use independent evaluator and bounded search. Prefer simpler mechanisms only as a prior, not proof.
7. Render Russian report: observations, candidate rule, meaning, assumptions, verification, alternatives, UNKNOWN. Round-trip checks for encodings; prediction checks for processes; semantic checks for translation.
8. Save candidates and failures; use ALG-0073 to improve weakest stage, then continue within authorized budget without waiting for user.
## Worked examples (illustrative, not benchmark)
72 101 108 108 111 -> ASCII Hello -> «Привет» conditional on ASCII.
2 4 8 16 32 -> candidate doubling, predicts 64; finite prefix admits other rules.
36.6 37.2 38.1 -> increasing values; body temperature only if units and source establish it.
01000001 -> binary ASCII A or integer 65; ambiguous without context.
Random or perfectly secret ciphertext -> UNKNOWN; no universal guarantee.
## Research
- https://doi.org/10.1126/sciadv.aay2631 AI Feynman (100/100 Feynman equations; 90% harder set in paper).
- https://loda-lang.org/ program mining for integer sequences.
- https://ai.meta.com/research/publications/deep-symbolic-regression-for-recurrent-sequences/ recurrence inference.
- https://oeis.org/ sequence retrieval.
- https://github.com/MilesCranmer/PySR symbolic regression.
- https://github.com/gchq/CyberChef encoding toolkit.
- https://github.com/netzob/netzob protocol inference.
- Shannon 1949 Communication Theory of Secrecy Systems: perfect secrecy prevents unique decoding without key.
## Next checkpoint
Implement CPU baseline with encoding, arithmetic/geometric and abstention routes; compare with single-route baseline on independently generated held-out cases, then add grounded sensor and protocol tasks. Measure exact decoding, rule prediction, semantic accuracy, abstention and false confident interpretations. No claim of scientific novelty until prior-art search and comparative validation.
