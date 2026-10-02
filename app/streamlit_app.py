from pathlib import Path
import json
import sys

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from inference import load_model, predict_ticket
from routing import load_routing_rules, route_category
from guardrails import route_decision
from audit_logger import append_audit_record

MODEL_PATH = ROOT / "models" / "stage4_word_tfidf_logistic_v1.joblib"
ROUTING_PATH = ROOT / "config" / "routing_rules.json"
GUARDRAIL_PATH = ROOT / "config" / "guardrails_v1.json"
AUDIT_PATH = ROOT / "evaluation" / "stage5_audit_log.jsonl"

st.set_page_config(page_title="Vireo Support AI", layout="centered")
st.title("Vireo Support AI")
st.caption("Stage 5 — AI-assisted ticket classification and routing")

if not MODEL_PATH.exists():
    st.error(f"Selected model not found: {MODEL_PATH}")
    st.stop()

model = load_model(MODEL_PATH)
rules = load_routing_rules(ROUTING_PATH)
with open(GUARDRAIL_PATH, "r", encoding="utf-8") as f:
    guardrails = json.load(f)

channel = st.selectbox("Channel", ["chat", "email", "voice", "social"])
message = st.text_area(
    "Customer message",
    height=180,
    placeholder="Example: My order was supposed to arrive three days ago but tracking has not moved.",
)

if st.button("Classify Ticket", type="primary", use_container_width=True):
    if not message.strip():
        st.warning("Enter a customer message first.")
        st.stop()

    prediction = predict_ticket(model, message)
    category = prediction["category"]
    confidence = prediction["confidence"]
    team = route_category(category, channel, rules)
    decision, reason = route_decision(category, confidence, guardrails)

    c1, c2 = st.columns(2)
    c1.metric("Predicted category", category)
    c2.metric("Confidence", f"{confidence:.1%}" if confidence is not None else "N/A")

    st.subheader("Routing recommendation")
    st.write(f"**Team:** {team}")
    st.write(f"**Decision:** {decision.replace('_', ' ').title()}")
    st.caption(f"Reason: {reason.replace('_', ' ').title()}")

    if decision == "human_review":
        st.info("Human confirmation is required before operational routing.")
    else:
        st.success("Automatic routing is enabled by configuration.")

    st.caption("Model artifact: stage4_word_tfidf_logistic_v1.joblib")

    append_audit_record({
        "ticket_id": "DEMO",
        "channel": channel,
        "customer_message": message,
        "predicted_category": category,
        "prediction_confidence": confidence,
        "recommended_team": team,
        "routing_decision": decision,
        "decision_reason": reason,
        "model_version": "stage4_word_tfidf_logistic_v1",
    }, AUDIT_PATH)
