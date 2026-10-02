# Stage 4 — Benchmark Review Checklist

Before final submission, manually review the provisional AI-assisted benchmark labels.

## Review order
1. Review all rows with `adjudication_needed == Yes`.
2. Review all rows with `label_confidence == Low`.
3. Pay special attention to Delivery vs Billing, Delivery vs Returns, Connectivity vs Audio Quality, and Warranty vs Delivery boundaries.
4. If a label changes, update `gold_category`, `label_confidence`, `adjudication_needed`, and a short `notes` value.
5. Preserve every other column and row.
6. Re-run Stage 4 benchmark evaluation after the benchmark is frozen.

## Important
The current benchmark was generated with AI assistance and is not final gold until human review is complete.
