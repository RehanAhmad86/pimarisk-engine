"""Report generation and CSV export module."""


def generate_report(df):
    """Generate formatted console report with grouped statistics."""
    total_patients = len(df)
    risk_counts = df['RiskCategory'].value_counts()
    
    high_count = risk_counts.get('High', 0)
    medium_count = risk_counts.get('Medium', 0)
    low_count = risk_counts.get('Low', 0)
    
    high_pct = (high_count / total_patients) * 100
    medium_pct = (medium_count / total_patients) * 100
    low_pct = (low_count / total_patients) * 100
    import pandas as pd
    
    df['AgeGroup'] = pd.cut(
        df['Age'],
        bins=[20, 30, 45, 100],
        labels=['20-30', '31-45', '45+'],
        right=True
    )
    age_risk_breakdown = {}
    for age_group in ['20-30', '31-45', '45+']:
        group_df = df[df['AgeGroup'] == age_group]
        group_counts = group_df['RiskCategory'].value_counts()
        group_total = len(group_df)
        
        high_pct_group = (group_counts.get('High', 0) / group_total) * 100
        medium_pct_group = (group_counts.get('Medium', 0) / group_total) * 100
        low_pct_group = (group_counts.get('Low', 0) / group_total) * 100
        
        age_risk_breakdown[age_group] = {
            'High': high_pct_group,
            'Medium': medium_pct_group,
            'Low': low_pct_group
        }
    high_risk_patients = df[df['RiskCategory'] == 'High']
    avg_glucose_high = high_risk_patients['Glucose'].mean()
    avg_bmi_high = high_risk_patients['BMI'].mean()
    print("\n" + "=" * 50)
    print("   PimaRisk Engine Report")
    print("=" * 50)
    
    print(f"\nTotal Patients Analyzed  :  {total_patients}")
    print(f"Patients - High Risk     :  {high_count:>3}  ({high_pct:>5.1f}%)")
    print(f"Patients - Medium Risk   :  {medium_count:>3}  ({medium_pct:>5.1f}%)")
    print(f"Patients - Low Risk      :  {low_count:>3}  ({low_pct:>5.1f}%)")
    
    print(f"\nRisk by Age Group:")
    for age_group in ['20-30', '31-45', '45+']:
        breakdown = age_risk_breakdown[age_group]
        print(f"  {age_group:<7} →  High: {breakdown['High']:>4.0f}%   "
              f"Medium: {breakdown['Medium']:>4.0f}%   "
              f"Low: {breakdown['Low']:>4.0f}%")
    
    print(f"\nAvg Glucose  (High Risk patients)  :  {avg_glucose_high:>6.1f}")
    print(f"Avg BMI      (High Risk patients)  :  {avg_bmi_high:>6.1f}")
    print("=" * 50)
    df.drop(columns=['AgeGroup'], inplace=True)
    return df


def export_csv_files(cleaned_df, scored_df):
    """Save cleaned and scored data to CSV files in output/ folder."""
    from pathlib import Path
    
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    
    cleaned_path = output_dir / "cleaned_patients.csv"
    report_path = output_dir / "risk_report.csv"
    cleaned_df.to_csv(cleaned_path, index=False)
    print(f"\nSaved: {cleaned_path}")
    
    scored_df.to_csv(report_path, index=False)
    print(f"Saved: {report_path}")


if __name__ == "__main__":
    print("Testing reporter.py in standalone mode...")
    print("(This requires cleaner.py and scorer.py to run first)")
    
    from cleaner import clean_data
    from scorer import score_and_classify
    
    test_df = clean_data()
    scored_df = score_and_classify(test_df)
    final_df = generate_report(scored_df)
    export_csv_files(test_df, final_df)
    
    print("\n✓ Report generation and export complete!")
