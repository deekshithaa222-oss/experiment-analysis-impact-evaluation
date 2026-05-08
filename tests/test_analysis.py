from experiment_analysis.analysis import analyze_experiment, generate_experiment_data

def test_generate_experiment_data_balances_variants_reasonably():
    df = generate_experiment_data(n_users=1000)
    counts = df['variant'].value_counts(normalize=True)
    assert set(counts.index) == {'control', 'treatment'}
    assert counts.min() > 0.40

def test_analyze_experiment_returns_metrics():
    report, metrics = analyze_experiment(generate_experiment_data(n_users=2000))
    assert report.treatment_conversion > 0
    assert {'metric', 'effect', 'adjusted_p_value', 'significant'} <= set(metrics.columns)
