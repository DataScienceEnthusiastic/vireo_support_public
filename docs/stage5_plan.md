# Stage 5 Plan — AI-Assisted Support Workflow

## Objectives

1. Freeze the selected Stage 4 classifier as an inference artifact.
2. Add a deterministic routing layer separate from the ML model.
3. Add human-in-the-loop safeguards.
4. Log every prediction and routing decision for audit.
5. Simulate the workflow on benchmark and historical tickets.
6. Quantify scenario-based cost exposure using documented Vireo cost rules.
7. Provide a local Streamlit demo for the 3-minute recording.

## Guardrail decision

Stage 4 overall benchmark accuracy is 76.31%. A confidence-threshold sweep is used to test selective automatic routing. If no threshold reaches the configured target accuracy with meaningful coverage, Stage 5 remains assist-only rather than claiming safe automation.

## Data discipline

The model consumes `customer_message` only. `agent_notes` and other post-resolution fields are not inference inputs.

## Business metrics

The policy defines a ₹305 internal transfer cost and ₹350 SLA breach credit. These are used as historical exposure and scenario inputs, not as proven savings.
