# Stage 5 Limitations and Interpretation

- The benchmark contains 325 examples and should be treated as a holdout sample after labels are human-reviewed and frozen.
- The current benchmark was originally AI-assisted; the final submission should use the human-reviewed version.
- Confidence values from logistic regression are not treated as calibrated probabilities.
- Retrospective routing differences are not the same thing as avoidable transfers.
- Historical SLA and transfer costs describe exposure, not causal savings from the AI system.
- Live volume referenced in the client email is materially higher than the historical CSV volume; production forecasting must not silently substitute one for the other.
- Tier 2 warranty cases have different operating rules and are not comparable with Tier 1 on simple volume measures.
