from experiment_analysis.analysis import analyze_experiment, generate_experiment_data, save_outputs

def main() -> None:
    report, metrics = analyze_experiment(generate_experiment_data())
    output = save_outputs(metrics)
    print('Experiment Impact Report')
    print(f'Control conversion: {report.control_conversion:.3%}')
    print(f'Treatment conversion: {report.treatment_conversion:.3%}')
    print(f'Conversion lift: {report.conversion_lift_pct:.1f}%')
    print(f'Conversion p-value: {report.conversion_p_value:.4f}')
    print(f'Revenue lift per user: ${report.revenue_lift:.2f}')
    print(f'Revenue 95% CI: ${report.revenue_ci_low:.2f} to ${report.revenue_ci_high:.2f}')
    print(f'Saved metrics to {output}')

if __name__ == '__main__':
    main()
