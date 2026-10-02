# Vireo Audio Support Ticket Classifier

Project status: through Stage 3.

## Pipeline
1. Stage 1 — data audit and business analysis.
2. Stage 2 — intake taxonomy and independent benchmark creation.
3. Stage 3 — leakage-safe TF-IDF + Logistic Regression baseline.

## Stage 3 design
- Input: `customer_message` only.
- Training labels: historical `category`, normalized `Other` → `Other / General`.
- Benchmark tickets: excluded from training.
- Evaluation: 325 benchmark tickets, with representative and challenge subsets reported separately.
- Post-resolution fields such as `agent_notes` are excluded from the classifier.

## Important benchmark note
`benchmark_sample_completed_gemini.csv` is an AI-assisted first-pass annotation. The final gold benchmark should be produced after human review of the flagged ambiguous cases.

## Run
Open `notebooks/03_baseline_classifier_and_evaluation.ipynb` and run all cells from the project root.

See `requirements-stage3.txt` for the minimum Python dependencies.
