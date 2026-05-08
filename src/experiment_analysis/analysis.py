from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import proportions_ztest

@dataclass(frozen=True)
class ExperimentReport:
    control_conversion: float
    treatment_conversion: float
    conversion_lift_pct: float
    conversion_p_value: float
    revenue_lift: float
    revenue_ci_low: float
    revenue_ci_high: float
    revenue_p_value: float
    significant_metrics: int

def generate_experiment_data(n_users: int = 10000, seed: int = 7) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    variant = rng.choice(['control', 'treatment'], size=n_users)
    treatment = variant == 'treatment'
    converted = rng.binomial(1, 0.105 + treatment * 0.018)
    visits = rng.poisson(4.2 + treatment * 0.35, size=n_users)
    revenue = converted * rng.gamma(4.0, 9.0, size=n_users) + treatment * converted * 3.2
    return pd.DataFrame({'user_id': np.arange(1, n_users + 1), 'variant': variant, 'converted': converted, 'visits': visits, 'revenue': revenue.round(2)})

def analyze_experiment(df: pd.DataFrame) -> tuple[ExperimentReport, pd.DataFrame]:
    data = df.copy()
    data['treatment'] = (data['variant'] == 'treatment').astype(int)
    grouped = data.groupby('variant')['converted']
    conversions = grouped.sum().reindex(['control', 'treatment'])
    sizes = grouped.count().reindex(['control', 'treatment'])
    _, conversion_p = proportions_ztest(conversions.to_numpy()[::-1], sizes.to_numpy()[::-1])
    control_rate = conversions['control'] / sizes['control']
    treatment_rate = conversions['treatment'] / sizes['treatment']
    x = sm.add_constant(data['treatment'])
    revenue_model = sm.OLS(data['revenue'], x).fit(cov_type='HC3')
    ci = revenue_model.conf_int().loc['treatment']
    rows = []
    for metric in ['converted', 'visits', 'revenue']:
        model = sm.OLS(data[metric], x).fit(cov_type='HC3')
        rows.append({'metric': metric, 'control_mean': data.loc[data.variant == 'control', metric].mean(), 'treatment_mean': data.loc[data.variant == 'treatment', metric].mean(), 'effect': model.params['treatment'], 'p_value': model.pvalues['treatment']})
    metrics = pd.DataFrame(rows)
    metrics['adjusted_p_value'] = multipletests(metrics['p_value'], method='holm')[1]
    metrics['significant'] = metrics['adjusted_p_value'] < 0.05
    report = ExperimentReport(float(control_rate), float(treatment_rate), float((treatment_rate - control_rate) / control_rate * 100), float(conversion_p), float(revenue_model.params['treatment']), float(ci[0]), float(ci[1]), float(revenue_model.pvalues['treatment']), int(metrics['significant'].sum()))
    return report, metrics

def save_outputs(metrics: pd.DataFrame, output_dir: str | Path = 'outputs') -> Path:
    path = Path(output_dir); path.mkdir(parents=True, exist_ok=True)
    out = path / 'experiment_results.csv'
    metrics.to_csv(out, index=False)
    return out
