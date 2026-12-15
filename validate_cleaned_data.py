from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
CLEAN_DIR = PROJECT_DIR / "data" / "cleaned"

datasets = [
    "City",
    "Continent",
    "Country",
    "Item",
    "Mode",
    "Region",
    "Transaction",
    "Type",
    "User",
]

report = []

for name in datasets:
    file_path = CLEAN_DIR / f"{name}_cleaned.csv"

    if not file_path.exists():
        print(f"Missing file: {file_path}")
        continue

    df = pd.read_csv(file_path)

    report.append({
        "Dataset": name,
        "Rows": len(df),
        "Columns": len(df.columns),
        "Missing_Cells": int(df.isna().sum().sum()),
        "Duplicate_Rows": int(df.duplicated().sum()),
    })

report_df = pd.DataFrame(report)

print("\nTOURISM DATA QUALITY REPORT")
print("=" * 70)
print(report_df.to_string(index=False))

report_path = CLEAN_DIR / "data_quality_report.csv"
report_df.to_csv(report_path, index=False)

print(f"\nReport saved to: {report_path}")