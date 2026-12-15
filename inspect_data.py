from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent

dataset_names = [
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

print("=" * 60)
print("TOURISM DATASET INSPECTION REPORT")
print("=" * 60)

for name in dataset_names:
    file_path = PROJECT_DIR / f"{name}.xlsx"

    print(f"\n{'=' * 60}")
    print(f"DATASET: {name}")
    print("=" * 60)

    if not file_path.exists():
        print(f"File not found: {file_path}")
        continue

    try:
        df = pd.read_excel(file_path)

        print(f"Rows: {df.shape[0]}")
        print(f"Columns: {df.shape[1]}")
        print("\nColumn names:")
        print(df.columns.tolist())

        print("\nData types:")
        print(df.dtypes.to_string())

        print("\nMissing values:")
        print(df.isnull().sum().to_string())

        print(f"\nDuplicate rows: {df.duplicated().sum()}")

        if "Rating" in df.columns:
            print("\nRating summary:")
            print(df["Rating"].describe().to_string())

            print("\nRating values:")
            print(
                df["Rating"]
                .value_counts(dropna=False)
                .sort_index()
                .to_string()
            )

        print("\nFirst 5 rows:")
        print(df.head().to_string(index=False))

    except Exception as error:
        print(f"Error reading dataset: {error}")

print("\nINSPECTION COMPLETE")