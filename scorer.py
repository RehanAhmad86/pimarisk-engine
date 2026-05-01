"""Risk score computation and classification module."""

import numpy as np


def score_and_classify(df):
    """Compute risk scores, normalize to 0–100, classify patients."""
    glucose = df['Glucose'].values
    bmi = df['BMI'].values
    age = df['Age'].values
    dpf = df['DiabetesPedigreeFunction'].values
    pregnancies = df['Pregnancies'].values
    
    print(f"\nExtracted {len(glucose)} patient records for scoring")
    raw_score = (glucose * 0.35) + \
                (bmi * 0.25) + \
                (age * 0.15) + \
                (dpf * 0.15) + \
                (pregnancies * 0.10)
    min_score = raw_score.min()
    max_score = raw_score.max()
    normalized_score = (raw_score - min_score) / (max_score - min_score) * 100
    
    df['RiskScore'] = normalized_score
    
    print(f"✓ Normalized scores to 0–100 range")
    print(f"   Lowest: {min_score:.1f} → 0")
    print(f"   Highest: {max_score:.1f} → 100")
    import pandas as pd
    
    df['RiskCategory'] = pd.cut(
        normalized_score,
        bins=[0, 40, 70, 100],
        labels=['Low', 'Medium', 'High'],
        include_lowest=True
    )
    
    category_counts = df['RiskCategory'].value_counts().sort_index()
    print(f"\nRisk Distribution:")
    for cat, count in category_counts.items():
        print(f"   {cat}: {count} patients")
    return df


if __name__ == "__main__":
    print("Testing scorer.py in standalone mode...")
    print("(This requires cleaner.py to run first)")
    
    from cleaner import clean_data
    test_df = clean_data()
    scored_df = score_and_classify(test_df)
    
    print(f"\n✓ Scoring complete!")
    print(f"Sample output:")
    print(scored_df[['Glucose', 'BMI', 'Age', 'RiskScore', 'RiskCategory']].head())
