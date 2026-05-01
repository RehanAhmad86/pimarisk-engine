"""Data loading and cleaning module."""

import pandas as pd
import numpy as np


def clean_data():
    """Load diabetes.csv, clean invalid zeros, return cleaned DataFrame."""
    df = pd.read_csv("data/diabetes.csv")
    print("\n" + "=" * 50)
    print("   DATA LOADING & INSPECTION")
    print("=" * 50)
    print(f"Dataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"\nColumns: {list(df.columns)}")
    print(f"\nData Types:")
    print(df.dtypes)
    print(f"\nStatistical Summary:")
    print(df.describe())
    cols_with_invalid_zeros = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
    
    for col in cols_with_invalid_zeros:
        zero_count = (df[col] == 0).sum()
        df[col] = df[col].replace(0, np.nan)
        print(f"  → {col}: Replaced {zero_count} zeros with NaN")
    total_missing = df.isna().sum().sum()
    print(f"\nTotal missing values to fill: {total_missing}")
    for col in cols_with_invalid_zeros:
        median_val = df[col].median()
        df[col] = df[col].fillna(median_val)
        print(f"  → {col}: Filled with median = {median_val:.1f}")
    remaining_missing = df.isna().sum().sum()
    print(f"\n✓ Cleaning complete. Remaining missing values: {remaining_missing}")
    
    return df


if __name__ == "__main__":
    print("Running cleaner.py in standalone mode...")
    data = clean_data()
    print(f"\n✓ Successfully loaded data with type: {type(data)}")
