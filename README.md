# PimaRisk Engine

A Python-based clinical data analysis tool that processes the Pima Indians Diabetes Dataset, computes weighted risk scores per patient, classifies risk categories, and generates formatted reports with CSV exports.

## Overview

This project demonstrates professional Python data analysis practices using Pandas and NumPy. It processes 768 patient records, handles missing data (invalid zeros), applies a weighted risk scoring formula, and produces both console reports and CSV outputs.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the complete pipeline
python main.py
```

## Project Structure

```
pimarisk-engine/
├── main.py              # Entry point - orchestrates the pipeline
├── cleaner.py           # Data loading and cleaning module
├── scorer.py            # Risk score computation and classification
├── reporter.py          # Report generation and CSV export
├── data/
│   └── diabetes.csv     # Raw dataset (768 patients, 9 columns)
├── output/              # Generated files
│   ├── cleaned_patients.csv
│   └── risk_report.csv
├── requirements.txt     # Dependencies
└── .gitignore          # Git exclusions
```

## Architecture

The project follows a **modular pipeline architecture**:

```
main.py (orchestrator)
    │
    ├──→ cleaner.py → cleaned DataFrame
    │
    ├──→ scorer.py → scored DataFrame (with RiskScore, RiskCategory)
    │
    └──→ reporter.py → console report + CSV exports
```
## Dataset

**Pima Indians Diabetes Dataset**
- **Source:** UCI Machine Learning Repository / Kaggle
- **Records:** 768 female patients
- **Columns:** 9 (8 features + 1 outcome)

## Risk Scoring Formula

```
Raw Score = (Glucose × 0.35) + (BMI × 0.25) + (Age × 0.15)
          + (DiabetesPedigreeFunction × 0.15) + (Pregnancies × 0.10)
```

**Weights:**
- Glucose: 35% (primary diabetes indicator)
- BMI: 25% (obesity correlation)
- Age: 15% (age-related risk)
- DiabetesPedigreeFunction: 15% (genetic factor)
- Pregnancies: 10% (gestational diabetes history)

**Normalization:** Min-max scaling to 0–100 range

**Risk Categories:**
- **Low:** 0–40
- **Medium:** 41–70
- **High:** 71–100


## Dependencies

```
pandas>=2.0.0
numpy>=1.24.0
```

See `requirements.txt` for specific versions.