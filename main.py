"""Entry point - orchestrates the pipeline: clean → score → report → export."""

from cleaner import clean_data
from scorer import score_and_classify
from reporter import generate_report, export_csv_files


def run_pipeline():
    """Execute the complete analysis pipeline."""
    print("\n" + "=" * 50)
    print("   PimaRisk Engine")
    print("   Starting pipeline...")
    print("=" * 50)
    
    print("\n▶ Phase 1: Loading and cleaning data...")
    cleaned_df = clean_data()
    
    print("\n▶ Phase 2: Computing risk scores...")
    scored_df = score_and_classify(cleaned_df)
    
    print("\n▶ Phase 3: Generating report...")
    final_df = generate_report(scored_df)
    
    print("\n▶ Phase 4: Exporting CSV files...")
    export_csv_files(cleaned_df, final_df)
    
    print("\n" + "=" * 50)
    print("   ✓ PIPELINE COMPLETE")
    print("=" * 50)
    
    return True


if __name__ == "__main__":
    try:
        run_pipeline()
    except FileNotFoundError as e:
        print(f"\n✗ Error: Could not find data file - {e}")
        print("Please ensure 'data/diabetes.csv' exists.")
    except Exception as e:
        print(f"\n✗ Error: Pipeline failed - {e}")
    else:
        print("\nAll outputs saved to the 'output/' folder.")
        print("You can now open:")
        print("  - output/cleaned_patients.csv")
        print("  - output/risk_report.csv")
