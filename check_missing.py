from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent

# Load datasets
city = pd.read_excel(PROJECT_DIR / "City.xlsx")
user = pd.read_excel(PROJECT_DIR / "User.xlsx")
transaction = pd.read_excel(PROJECT_DIR / "Transaction.xlsx")

print("=" * 60)
print("1. MISSING CITY NAME")
print("=" * 60)

print(city[city["CityName"].isna()].to_string(index=False))

print("\nCity records using '-' as the city name:")
print(city[city["CityName"].astype(str).str.strip().eq("-")].to_string(index=False))

print("\n" + "=" * 60)
print("2. USERS WITH MISSING CITY IDs")
print("=" * 60)

missing_users = user[user["CityId"].isna()]
print(missing_users.to_string(index=False))

print("\n" + "=" * 60)
print("3. CHECK INVALID CITY REFERENCES")
print("=" * 60)

valid_city_ids = set(city["CityId"].dropna())
invalid_city_users = user[
    user["CityId"].notna()
    & ~user["CityId"].isin(valid_city_ids)
]

print("Users with CityIds not found in City.xlsx:")
print(f"Count: {len(invalid_city_users)}")
print(invalid_city_users.head(10).to_string(index=False))

print("\n" + "=" * 60)
print("4. TRANSACTION VALUE VALIDATION")
print("=" * 60)

print("VisitYear values:")
print(sorted(transaction["VisitYear"].unique()))

print("\nVisitMonth values:")
print(sorted(transaction["VisitMonth"].unique()))

print("\nRating values:")
print(sorted(transaction["Rating"].unique()))

print("\nInvestigation complete.")