# Procurement Spend and Supplier Risk Analytics

Synthetic learning project for Air Liquide Data and AI Specialist in Procurement Intern. No real employer data.

## Architecture

```mermaid
flowchart LR
 A[Synthetic data] --> B[Validation and cleaning]
 B --> C[Modelling and scoring]
 C --> D[Evaluation and monitoring]
 D --> E[Review dashboard and alerts]
```

## What it does

- Consolidated synthetic supplier spend, contract and delivery records into governed categories, flagging price variance, duplicate suppliers and concentration risk for procurement review.
- Built anomaly scores with explainable drivers and review queues, separating data errors from genuine commercial signals before any buyer action is recommended.
- Produced category dashboards with savings, risk and data completeness indicators, documented definitions and caveats for head office stakeholders.

## Run

`python3 main.py` and `python3 -m pytest -q`

## Metrics and monitoring

Data completeness, score distribution, alert rate, segment error, drift and human review outcomes are tracked. Limitations and failure modes are documented before any operational use.
