# Vireo Audio — Stage 5

Stage 5 turns the selected Stage 4 classifier into an AI-assisted support workflow with deterministic routing, confidence-based safeguards, audit logging, a Streamlit demo, and retrospective business-impact simulation.

## Stage 5 principle

The classifier predicts a category. A separate routing layer maps category + channel to an owning team. The current default is **assist-only**: the model recommends a category/team, but a human confirms routing. This is deliberate because Stage 4 benchmark performance was 76.31% overall and the confidence sweep did not demonstrate a high-accuracy, high-coverage automatic-routing regime on the current benchmark.

## Run

From the project root:

```bash
pip install -r requirements-stage5.txt
jupyter notebook
```

Run:

```text
notebooks/05_production_simulation_and_business_impact.ipynb
```

Then start the demo:

```bash
streamlit run app/streamlit_app.py
```

## Model

Stage 4 selected `word_tfidf_logistic_v1`. The Stage 5 production artifact is:

```text
models/stage4_word_tfidf_logistic_v1.joblib
```

The Stage 3 control artifact remains:

```text
models/tfidf_logistic_v1.joblib
```

## Important evaluation note

Use the human-reviewed/frozen benchmark for final submission metrics. The supplied benchmark file may still be marked as AI-assisted provisional in its metadata. Stage 5 outputs should be regenerated after label review if the labels changed.

## What Stage 5 does not claim

The business impact notebook is a retrospective simulation. It does not claim production savings or causality. Observed transfer and SLA costs are historical exposure signals; savings numbers are scenario calculations.
