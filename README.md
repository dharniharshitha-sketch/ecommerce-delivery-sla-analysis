# E-Commerce Delivery Delay & SLA Performance Analyzer

A Python operations analytics script that evaluates 300 e-commerce shipments across four courier partners and three delivery zones to measure Service Level Agreement (SLA) compliance and flag delayed orders.

## Key Metrics & Business Logic
- **SLA Compliance Rate:** Compares `Actual_Days` against zone-specific `Promised_Days` (`Metro`: 2 days, `Tier-2 City`: 4 days, `Rural`: 6 days).
- **Courier Scorecard:** Ranks logistics partners by on-time delivery percentage and calculates average delay duration for late shipments.
- **Revenue at Risk:** Quantifies total order value tied up in delayed deliveries and exports `delayed_shipments_audit.csv` for vendor review.

## Tech Stack
- **Python 3** (Standard library only: `csv` and `random`)
- **Techniques:** Nested dictionary aggregation, custom lambda ranking, and automated CSV exception reporting

## How to Run
```bash
python delivery_analysis.py