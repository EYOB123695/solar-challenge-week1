# Solar Challenge Week 1 - Cross-Country Solar Farm Analysis

This repository scaffolds the Week 1 challenge for exploring, cleaning, analyzing, and comparing solar datasets from Benin, Sierra Leone, and Togo, with an optional Streamlit dashboard.

## Quick Start

1) Create and activate a virtual environment (Windows PowerShell):
```
python -m venv .venv
.venv\\Scripts\\Activate.ps1
```
2) Install dependencies:
```
pip install -r requirements.txt
```
3) Keep raw/cleaned data local:
- Place your files under `data/` (already ignored by Git).
- Do not commit CSVs or other data.

4) Notebooks:
- Country EDA: `notebooks/benin_eda.ipynb`, `notebooks/sierra_leone_eda.ipynb`, `notebooks/togo_eda.ipynb`
- Cross-country comparison: `notebooks/compare_countries.ipynb`

5) Streamlit app (optional bonus):
```
streamlit run app/main.py
```
The app expects cleaned CSVs like `data/benin_clean.csv`, `data/sierra_leone_clean.csv`, `data/togo_clean.csv`.

## Suggested Branch Workflow
- `setup-task`: initial scaffolding and CI
- `eda-benin`, `eda-sierra-leone`, `eda-togo`: per-country EDA
- `compare-countries`: cross-country comparison
- `dashboard-dev`: Streamlit dashboard

## GitHub Actions CI
Workflow file in `.github/workflows/ci.yml`:
- Checks out code
- Sets up Python 3.11
- Installs dependencies from `requirements.txt`
- Verifies environment

## Project Structure
```
├── .vscode/
│   └── settings.json
├── .github/
│   └── workflows/
│       └── ci.yml
├── .gitignore
├── requirements.txt
├── README.md
├── src/
├── notebooks/
│   ├── __init__.py
│   ├── README.md
│   ├── benin_eda.ipynb
│   ├── sierra_leone_eda.ipynb
│   ├── togo_eda.ipynb
│   └── compare_countries.ipynb
├── tests/
│   └── __init__.py
├── scripts/
│   ├── __init__.py
│   └── README.md
└── app/
    ├── __init__.py
    ├── main.py
    └── utils.py
```

## EDA Guidance
For each country:
- Summary stats and missing values
- Outliers via Z-score on GHI, DNI, DHI, ModA, ModB, WS, WSgust
- Clean missing values (e.g., median imputation) and export `data/<country>_clean.csv`
- Time series patterns vs `Timestamp`
- Cleaning impact (group by `Cleaning`)
- Correlations and relationships
- Wind and distribution analyses
- Temperature vs RH and radiation relationships
- Bubble chart: GHI vs Tamb; bubble = RH or BP

## Comparison Guidance
- Boxplots of GHI, DNI, DHI by country
- Summary table: mean/median/std across countries
- Optional: ANOVA/Kruskal-Wallis on GHI with p-values
- Visual summary ranking by average GHI

## Conventional Commits
Use messages like:
- `init: add .gitignore`
- `chore: venv setup`
- `ci: add GitHub Actions workflow`
- `feat: add benin EDA notebook`
- `feat: basic Streamlit UI`

## Reproduce Environment
```
python -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```

## Notes
- All data files remain local in `data/`
- Keep notebooks light; avoid committing large outputs


