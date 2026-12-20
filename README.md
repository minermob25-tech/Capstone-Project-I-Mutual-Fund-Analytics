# Capstone Project I - Mutual Fund Analytics

Day 1: data ingestion and NAV collection.

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run
From the repository root:
```powershell
python scripts/data_ingestion.py
python scripts/live_nav_fetch.py
```

The ingestion script prints `.shape`, `.dtypes`, `.head()`, missing-value counts, and duplicate-row counts for each CSV in `data/raw/`. It writes `data/processed/dataset_profile.csv`.

The NAV script calls MFAPI for codes 125497, 119551, 120503, 118632, 119092, and 120841 and saves one raw CSV per scheme under `data/raw/`. It requires an internet connection.

## Source datasets
Ten user-provided CSV files are included under `data/raw/`.

## GitHub
Repository name: `Capstone Project I - Mutual-Fund-Analytics`
GitHub username: `minermob25-tech`

GitHub repository names cannot contain spaces. Suggested repository slug:
`Capstone-Project-I-Mutual-Fund-Analytics`

After creating the empty repository on GitHub:
```bash
git init
git add .
git commit -m "Day 1: Data ingestion complete"
git branch -M main
git remote add origin https://github.com/minermob25-tech/Capstone-Project-I-Mutual-Fund-Analytics.git
git push -u origin main
```
