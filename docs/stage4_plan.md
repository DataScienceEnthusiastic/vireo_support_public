# Stage 4 — Error Analysis & Targeted Model Improvement

## Objective
Use the Stage 3 baseline failures to identify concrete error patterns, test a small set of justified classical NLP improvements, and select a candidate model using cross-validation without training on benchmark tickets.

## What stays fixed
- Input: `customer_message` only.
- Benchmark ticket IDs remain excluded from training.
- Historical `category` is weak supervision, not gold truth.
- `agent_notes` and post-resolution fields are not classifier inputs.
- The 11-category taxonomy from Stage 2 remains unchanged unless a later human review explicitly changes it.

## Stage 4 sequence
1. Load Stage 3 predictions and errors.
2. Quantify errors by actual/predicted category, benchmark subset, and confidence.
3. Inspect representative failure patterns and form hypotheses.
4. Run cross-validation on the non-benchmark training data.
5. Compare the Stage 3 word TF-IDF + Logistic Regression baseline with targeted alternatives: character-word-boundary TF-IDF + Logistic Regression and word TF-IDF + Linear SVM.
6. Select the candidate using macro-F1, with accuracy as the tie-breaker.
7. Fit the selected model on the complete non-benchmark training set.
8. Evaluate it once on the benchmark and compare it with Stage 3.
9. Analyze confidence and define a possible human-review fallback; do not assume confidence equals correctness.

## Important evaluation note
The benchmark was already inspected in Stage 3 and its labels are AI-assisted provisional labels pending human review. Stage 4 therefore documents benchmark results transparently rather than claiming an untouched scientific test set. Candidate selection itself is performed using cross-validation on the historical training data.
