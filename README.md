# Vireo Audio — AI-Assisted Support Ticket Classification & Routing

An end-to-end prototype for **AI-assisted customer-support ticket classification and routing**.

The system reads a customer's opening message, predicts one of 11 support categories, recommends the owning team using deterministic routing rules, applies a confidence/guardrail layer, and records the decision for audit.

> **Operating mode:** assist-only / human-in-the-loop.  
> The current evaluation did not justify fully automatic routing.

---

## 1. The problem

Vireo Audio wanted to understand support volume by category and team and explore whether automation could improve the routing process.

The project focuses on one concrete workflow:

```text
Customer message
      ↓
Text classification
      ↓
Predicted category + confidence
      ↓
Guardrail
      ↓
Recommended team
      ↓
Human confirmation
      ↓
Audit log
```

The classifier uses the customer's **opening message only**. Post-resolution fields such as `agent_notes` are intentionally excluded from model input to avoid target leakage.

---

## 2. What was built

### Classification

A supervised text classifier predicts one of these 11 categories:

1. Billing & Payments
2. Delivery & Shipping
3. Returns & Refunds
4. Connectivity
5. Charging & Battery
6. App & Firmware
7. Product Enquiry
8. Audio Quality
9. Warranty & Repair
10. Account & Login
11. Other / General

### Routing

The ML model predicts the category.

A separate deterministic routing layer maps category + channel to the operational team.

This keeps business ownership rules outside the ML model, so routing rules can change without retraining the classifier.

### Guardrails

The prototype evaluates prediction confidence before deciding whether a ticket can be treated as an AI-assisted recommendation.

The current workflow is intentionally:

```text
AI recommendation
      ↓
Human confirmation
```

rather than forcing automatic routing.

### Audit logging

Predictions can be logged with fields such as:

- ticket identifier
- channel
- predicted category
- confidence
- routing decision
- recommended team
- model version

---

## 3. Business outcome and financial context

The historical analysis found:

| Signal | Historical value |
|---|---:|
| Known internal transfer events | **1,299** |
| Known transfer-cost exposure | **₹396,195** |
| SLA breaches | **1,292** |
| SLA-credit exposure | **₹452,200** |

These calculations use the policy rates of **₹305 per internal transfer** and **₹350 per SLA breach**.

These numbers are **historical operational exposure**, not claimed AI savings.

The project also contains retrospective scenario calculations. Those scenarios are intended for planning only; actual savings would need to be validated with production measurement or an experiment.

---

## 4. Model

The selected model is:

```text
Word TF-IDF
      +
Logistic Regression
```

Stage 4 compared three classical text-classification candidates using 3-fold stratified cross-validation:

| Candidate | Mean CV Accuracy | Mean Macro F1 | Mean Weighted F1 |
|---|---:|---:|---:|
| **Word TF-IDF + Logistic Regression** | **81.42%** | **82.09%** | **80.48%** |
| Word TF-IDF + Linear SVM | 81.19% | 81.97% | 80.24% |
| Character-word TF-IDF + Logistic Regression | 80.87% | 81.71% | 79.94% |

The Word TF-IDF + Logistic Regression model was retained because it had the strongest cross-validation results among the tested candidates.

---

## 5. How it was evaluated

The benchmark contained **325 tickets**:

- 250 representative cases
- 75 challenge cases

Final benchmark results:

| Evaluation set | Accuracy | Errors |
|---|---:|---:|
| Representative | **83.6%** | 41 |
| Challenge | **52.0%** | 36 |
| Overall | **76.31%** | 77 |

Overall benchmark error rate:

```text
77 / 325 = 23.69%
```

The largest observed failure pattern was **Delivery & Shipping** being confused with **Billing & Payments**, **Returns & Refunds**, and **Other / General**.

Challenge cases were intentionally harder and included noisy, indirect, and mixed-signal customer language.

The benchmark was reviewed before final use. The repository does not publish the underlying benchmark answer key or raw ticket messages.

---

## 6. Important scope decision

The original operational goal could be interpreted as automatic routing.

The project deliberately narrowed this to **AI-assisted routing with human confirmation**.

Why?

The model's overall benchmark accuracy was 76.31%, the challenge set was 52.0%, and confidence-threshold testing did not establish a sufficiently safe automatic-routing regime for the configured target.

Therefore:

```text
Current system:
AI suggests → Human confirms

Not:
AI decides → Automatically routes everything
```

This is a design decision based on the evaluation rather than an assumption that confidence alone guarantees correctness.

---

## 7. Cost

The classifier uses a local scikit-learn model and does not make paid LLM, embedding, or inference API calls.

### Per-ticket paid inference cost

```text
₹0 per ticket
```

### At Vireo's stated volume

Vireo's stated live volume is roughly 650 tickets/week.

```text
650 × 52 / 12
≈ 2,817 tickets/month
```

Therefore:

```text
2,817 × ₹0
= ₹0/month in paid model/API inference cost
```

This excludes future hosting, infrastructure, electricity, observability, and support-tool integration costs.

---

## 8. Project structure

```text
vireo-support/
│
├── app/
│   └── streamlit_app.py
│
├── config/
│   ├── taxonomy_v1.json
│   ├── model_v1.json
│   ├── model_v2_candidates.json
│   ├── routing_rules.json
│   └── guardrails_v1.json
│
├── data/
│   └── README.md
│
├── docs/
│   ├── labeling_guide.md
│   ├── stage4_plan.md
│   ├── stage5_plan.md
│   └── stage5_limitations.md
│
├── evaluation/
│   ├── aggregate model results
│   ├── model comparison results
│   ├── confidence analysis
│   └── business-impact outputs
│
├── models/
│   ├── tfidf_logistic_v1.joblib
│   └── stage4_word_tfidf_logistic_v1.joblib
│
├── notebooks/
│   ├── 01_data_audit_and_business_analysis.ipynb
│   ├── 02_taxonomy_and_evaluation.ipynb
│   ├── 03_baseline_classifier_and_evaluation.ipynb
│   ├── 04_error_analysis_and_model_improvement.ipynb
│   └── 05_production_simulation_and_business_impact.ipynb
│
├── src/
│   ├── text_classifier.py
│   ├── stage4_utils.py
│   ├── inference.py
│   ├── routing.py
│   ├── guardrails.py
│   └── audit_logger.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 9. Run the Streamlit demo

### Prerequisites

Python 3.10+ is recommended.

From the repository root:

```bash
pip install -r requirements.txt
```

Then:

```bash
streamlit run app/streamlit_app.py
```

The application loads:

```text
models/stage4_word_tfidf_logistic_v1.joblib
```

plus the routing and guardrail configuration under `config/`.

### Example inputs

Try:

```text
My order was supposed to arrive three days ago but tracking has not moved.
```

```text
I was charged twice for the same order. Please reverse one payment.
```

The UI should display a predicted category, confidence, recommended team, and the resulting guardrail/routing decision.

---

## 10. Reproducible workflow

The notebooks are ordered by stage:

```text
01_data_audit_and_business_analysis.ipynb
                ↓
02_taxonomy_and_evaluation.ipynb
                ↓
03_baseline_classifier_and_evaluation.ipynb
                ↓
04_error_analysis_and_model_improvement.ipynb
                ↓
05_production_simulation_and_business_impact.ipynb
```

For the public repository, the original Vireo source data is intentionally not included.

The notebooks can be inspected and rerun locally when the original task pack is available and placed under `data/`.

---

## 11. Limitations

The current system should be treated as a prototype.

Known limitations include:

- Overall benchmark accuracy is 76.31%.
- Challenge-set accuracy is 52.0%.
- Delivery-related messages are the main error area.
- Confidence is used as a decision signal, not as a formally calibrated probability.
- Automatic routing is not enabled.
- Historical routing simulation does not prove that a different route would have prevented a transfer.
- Legacy transfer records are incomplete because the older system did not record the transfer field.
- Business-impact scenarios are retrospective estimates, not measured production savings.
- The system has not been validated through a live production A/B test.
- The Streamlit application is a prototype and is not hardened for enterprise authentication, scaling, deployment security, or fault recovery.

---

## 12. What was deliberately left out

The project deliberately does not include:

### Fully automatic routing

The current evidence supports assistive use rather than unconditional automation.

### Customer-facing generative replies

The core task was classification and routing. Response generation was outside the minimum workflow and would introduce an additional evaluation/safety surface.

### LLM-based classification

A local classical NLP model was sufficient for the prototype and has no per-call API cost.

### `agent_notes` as model input

Those notes are generated after resolution and would expose information that would not exist at intake.

---

## 13. Additional findings

Beyond the requested classifier, the analysis surfaced:

- transfer-cost exposure
- SLA-credit exposure
- confidence/guardrail requirements
- historical routing divergence
- the distinction between Tier 1 and Tier 2 workloads
- limitations created by missing legacy transfer data

These findings are included as operational context rather than being presented as causal claims.

---

## 14. AI tools used

AI tools were used mainly for:

- project architecture and implementation assistance
- debugging
- documentation
- benchmark labeling support

**ChatGPT** was used for architectural reasoning, implementation support, debugging, analysis, and documentation.

**Gemini** was used for a first-pass labeling of the benchmark. The labels were subsequently reviewed rather than treated as unquestionable ground truth.

The production classifier itself is **not an LLM**. It is a scikit-learn TF-IDF + Logistic Regression model.

One implementation issue during development involved model-artifact naming; this was caught and corrected so the Stage 3 baseline and Stage 4 selected model are stored separately.

---

## 15. Handover — three things to know

1. Start the demo with:

```bash
streamlit run app/streamlit_app.py
```

2. The production prototype model is:

```text
models/stage4_word_tfidf_logistic_v1.joblib
```

The Stage 3 baseline remains separately stored as:

```text
models/tfidf_logistic_v1.joblib
```

3. The system is intentionally **assist-only**. It predicts a category and recommends a team; a human confirms the operational routing.

---

## 16. Public-repository data policy

The original Vireo task pack is not published here.

The private pack contains raw support tickets, customer/agent information, and internal support materials. The public repository therefore contains the implementation, model artifacts, configuration, aggregate evaluation results, and documentation needed to understand the solution without publishing the source dataset or benchmark answer key.

---

## 17. License / usage

This repository was created as a take-home project for evaluation.

The code in this repository is released under the [MIT License](LICENSE). The original Vireo task data and internal materials are not part of this public repository and are not covered by that license.

---

## Author

**Uday Vijay Diware** — [GitHub](https://github.com/DataScienceEnthusiastic) · [LinkedIn](https://www.linkedin.com/in/uday-diware) · udaydiware@gmail.com
