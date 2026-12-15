from pathlib import Path
import pandas as pd

# Project directories
PROJECT_DIR = Path(__file__).resolve().parent
RAW_DIR = PROJECT_DIR
CLEAN_DIR = PROJECT_DIR / "data" / "cleaned"

CLEAN_DIR.mkdir(parents=True, exist_ok=True)

DATASETS = [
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

cleaned_data = {}

print("=" * 60)
print("TOURISM DATA CLEANING")
print("=" * 60)

for name in DATASETS:
    file_path = RAW_DIR / f"{name}.xlsx"

    if not file_path.exists():
        print(f"WARNING: {name}.xlsx not found. Skipping.")
        continue

    df = pd.read_excel(file_path)

    original_rows = len(df)

    # Remove completely duplicated records
    df = df.drop_duplicates().copy()

    # Standardize text fields without changing ID columns
    for column in df.select_dtypes(include=["object"]).columns:
        df[column] = df[column].apply(
            lambda value: value.strip() if isinstance(value, str) else value
        )

    # Standardize known placeholder values as missing
    for column in df.select_dtypes(include=["object"]).columns:
        df[column] = df[column].replace(
            {"-": pd.NA, "": pd.NA}
        )

    # Dataset-specific validation
    if name == "City":
        # Confirmed unreferenced city records with invalid names
        invalid_city = (
            df["CityName"].isna()
            | df["CityName"].eq("-")
        )
        df = df.loc[~invalid_city].copy()

    elif name == "Transaction":
        # Ratings must be integers from 1 to 5
        valid_rating = df["Rating"].between(1, 5)
        valid_month = df["VisitMonth"].between(1, 12)
        valid_year = df["VisitYear"].between(2013, 2022)

        invalid_records = ~(valid_rating & valid_month & valid_year)

        print(
            f"Invalid transaction records found: "
            f"{invalid_records.sum()}"
        )

        # Remove only records that fail these checks
        df = df.loc[~invalid_records].copy()

    elif name == "User":
        # Keep users with missing CityId.
        # Store CityId as nullable integer when possible.
        df["CityId"] = df["CityId"].astype("Int64")

    # Store cleaned data in memory
    cleaned_data[name] = df

    # Save CSV and Excel copies
    df.to_csv(CLEAN_DIR / f"{name}_cleaned.csv", index=False)
    df.to_excel(CLEAN_DIR / f"{name}_cleaned.xlsx", index=False)

    print(f"\nDataset: {name}")
    print(f"Original rows: {original_rows}")
    print(f"Cleaned rows: {len(df)}")
    print(f"Duplicate rows remaining: {df.duplicated().sum()}")
    print(f"Missing values remaining: {df.isna().sum().sum()}")

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETE")
print(f"Cleaned files saved to: {CLEAN_DIR}")
print("=" * 60)