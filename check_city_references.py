from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent

city = pd.read_excel(PROJECT_DIR / "City.xlsx")
user = pd.read_excel(PROJECT_DIR / "User.xlsx")
item = pd.read_excel(PROJECT_DIR / "Item.xlsx")

# Cities with missing names or placeholder names
problem_cities = city[
    city["CityName"].isna()
    | city["CityName"].astype(str).str.strip().eq("-")
]

print("=" * 60)
print("CITY REFERENCE INVESTIGATION")
print("=" * 60)

for _, row in problem_cities.iterrows():
    city_id = row["CityId"]

    user_count = (user["CityId"] == city_id).sum()
    attraction_count = (item["AttractionCityId"] == city_id).sum()

    print(f"\nCityId: {city_id}")
    print(f"CityName: {row['CityName']}")
    print(f"CountryId: {row['CountryId']}")
    print(f"Users referencing this city: {user_count}")
    print(f"Attractions referencing this city: {attraction_count}")

print("\n" + "=" * 60)
print("MISSING CITY ID REFERENCES")
print("=" * 60)

missing_city_users = user[user["CityId"].isna()]
print(f"Users with missing CityId: {len(missing_city_users)}")

print("\nInvestigation complete.")