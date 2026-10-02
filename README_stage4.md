# Vireo Audio Support — Stage 4

Stage 4 performs error analysis and targeted model improvement on top of the Stage 3 baseline.

## Run
From the project root:

```bash
pip install -r requirements-stage4.txt
```

Then open and run:

`notebooks/04_error_analysis_and_model_improvement.ipynb`

## Evaluation discipline
- Benchmark ticket IDs are excluded from training.
- Candidate selection uses cross-validation on the remaining historical tickets.
- The benchmark is evaluated only after selecting a candidate.
- The benchmark labels are currently AI-assisted provisional labels and should be human-reviewed before the final submission.

## Stage 4 output files
The notebook creates:
- `evaluation/stage4_error_analysis.csv`
- `evaluation/stage4_error_summary.csv`
- `evaluation/stage4_confidence_analysis.csv`
- `evaluation/stage4_candidate_cv_results.csv`
- `evaluation/stage4_candidate_comparison.csv`
- `evaluation/stage4_candidate_predictions.csv`
- `evaluation/stage4_verification.json`
- selected model under `models/` after candidate selection

Do not delete Stage 3 artifacts; they are the baseline needed for comparison.
