from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
CLEAN_DIR = PROJECT_DIR / "data" / "cleaned"

def load_dataset(name):
    path = CLEAN_DIR / f"{name}_cleaned.csv"

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    return pd.read_csv(path)

# Load cleaned datasets
transaction = load_dataset("Transaction")
user = load_dataset("User")
city = load_dataset("City")
country = load_dataset("Country")
region = load_dataset("Region")
continent = load_dataset("Continent")
item = load_dataset("Item")
attraction_type = load_dataset("Type")
mode = load_dataset("Mode")

# Rename columns to make joins clear
city = city.rename(columns={"CountryId": "CityCountryId"})
country = country.rename(columns={"RegionId": "CountryRegionId"})
region = region.rename(columns={"ContinentId": "RegionContinentId"})

print("Joining transaction and user datasets...")

# Transaction -> User
merged = transaction.merge(
    user,
    on="UserId",
    how="left",
    validate="many_to_one"
)

# User -> City
merged = merged.merge(
    city,
    on="CityId",
    how="left",
    validate="many_to_one"
)

# User -> Country
merged = merged.merge(
    country,
    on="CountryId",
    how="left",
    validate="many_to_one"
)

# Country -> Region
merged = merged.merge(
    region,
    left_on="CountryRegionId",
    right_on="RegionId",
    how="left",
    validate="many_to_one"
)

# Region -> Continent
merged = merged.merge(
    continent,
    left_on="RegionContinentId",
    right_on="ContinentId",
    how="left",
    validate="many_to_one"
)

# Transaction -> Attraction
merged = merged.merge(
    item,
    on="AttractionId",
    how="left",
    validate="many_to_one"
)

# Attraction -> Attraction Type
merged = merged.merge(
    attraction_type,
    on="AttractionTypeId",
    how="left",
    validate="many_to_one"
)

# Transaction -> Visit Mode
merged = merged.merge(
    mode,
    left_on="VisitMode",
    right_on="VisitModeId",
    how="left",
    validate="many_to_one"
)

print("\nMerged dataset information")
print("=" * 60)
print(f"Rows: {len(merged)}")
print(f"Columns: {len(merged.columns)}")

print("\nMissing values in important columns:")
important_columns = [
    "UserId",
    "CityName",
    "Country",
    "Continent",
    "Attraction",
    "AttractionType",
    "VisitMode_y",
    "Rating"
]

for column in important_columns:
    if column in merged.columns:
        print(f"{column}: {merged[column].isna().sum()}")

# Save consolidated dataset
output_path = CLEAN_DIR / "tourism_merged.csv"
merged.to_csv(output_path, index=False)

print(f"\nMerged dataset saved to: {output_path}")
print("\nFirst five rows:")
print(merged.head().to_string(index=False))