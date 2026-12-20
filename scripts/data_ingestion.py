"""Inspect all source CSVs and write a compact data-quality profile."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
REPORT_DIR = ROOT / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

csv_files = sorted(RAW_DIR.glob("*.csv"))
print(f"CSV files found: {len(csv_files)} (expected 10)")
profiles = []

for path in csv_files:
    print("\n" + "=" * 88)
    print(f"FILE: {path.name}")
    try:
        df = pd.read_csv(path)
        print("\n.shape:", df.shape)
        print("\n.dtypes:\n", df.dtypes.to_string())
        print("\n.head():\n", df.head().to_string(index=False))
        print("\nMissing values:\n", df.isna().sum().to_string())
        print("\nDuplicate rows:", int(df.duplicated().sum()))
        profiles.append({
            "file": path.name, "rows": len(df), "columns": len(df.columns),
            "missing_cells": int(df.isna().sum().sum()),
            "duplicate_rows": int(df.duplicated().sum())
        })
    except Exception as exc:
        print(f"READ ERROR: {exc}")
        profiles.append({"file": path.name, "error": str(exc)})

profile_df = pd.DataFrame(profiles)
profile_df.to_csv(ROOT / "data" / "processed" / "dataset_profile.csv", index=False)
print("\nProfile saved to data/processed/dataset_profile.csv")
