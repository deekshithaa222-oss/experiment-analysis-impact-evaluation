# Experiment Analysis & Impact Evaluation

Python project for evaluating simulated product experiments with Pandas and Statsmodels. It estimates treatment impact, validates significance, reports confidence intervals, and applies multiple-testing correction.

## Resume Summary

- Evaluated simulated product changes by analyzing statistically significant differences between control and treatment groups.
- Reduced false-positive decisions by applying hypothesis testing and confidence intervals to validate experiment results.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m experiment_analysis.main
PYTHONPATH=src pytest
```

The run writes `outputs/experiment_results.csv`.
