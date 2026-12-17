"""
Prepare clean, Power BI-ready tables from the raw Zomato-style restaurant dataset.

Run from the repository root:
    python scripts/prepare_powerbi_data.py

Outputs (in powerbi/data/):
    restaurants.csv          - one row per restaurant (fact table)
    restaurant_cuisines.csv  - one row per restaurant x cuisine (bridge table)
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "Dataset .csv"
OUT = ROOT / "powerbi" / "data"

# Country codes used by the Zomato dataset
COUNTRIES = {
    1: ("India", "INR"), 14: ("Australia", "AUD"), 30: ("Brazil", "BRL"),
    37: ("Canada", "CAD"), 94: ("Indonesia", "IDR"), 148: ("New Zealand", "NZD"),
    162: ("Philippines", "PHP"), 166: ("Qatar", "QAR"), 184: ("Singapore", "SGD"),
    189: ("South Africa", "ZAR"), 191: ("Sri Lanka", "LKR"), 208: ("Turkey", "TRY"),
    214: ("UAE", "AED"), 215: ("United Kingdom", "GBP"), 216: ("United States", "USD"),
}

# Approximate 2018 average exchange rates (local -> USD), matching the data's era.
# Used only to compare cost across countries; not exact.
USD_RATE = {
    "INR": 0.0146, "AUD": 0.75, "BRL": 0.27, "CAD": 0.77, "IDR": 0.00007,
    "NZD": 0.69, "PHP": 0.019, "QAR": 0.2747, "SGD": 0.74, "ZAR": 0.075,
    "LKR": 0.0062, "TRY": 0.21, "AED": 0.2723, "GBP": 1.33, "USD": 1.0,
}

PRICE_LABELS = {1: "1 - Budget", 2: "2 - Moderate", 3: "3 - Premium", 4: "4 - Luxury"}
RATING_ORDER = {"Not rated": 0, "Poor": 1, "Average": 2, "Good": 3, "Very Good": 4, "Excellent": 5}


def yes_no(s: pd.Series) -> pd.Series:
    """Normalise Yes/No text columns (Yes/No reads better than True/False on chart axes)."""
    return s.str.strip().eq("Yes").map({True: "Yes", False: "No"})


def main() -> None:
    df = pd.read_csv(RAW, encoding="utf-8", encoding_errors="replace")
    df = df.drop_duplicates(subset="Restaurant ID")

    country = df["Country Code"].map(lambda c: COUNTRIES.get(c, ("Unknown", None)))
    df["Country"] = country.str[0]
    # The raw file mislabels some currencies (e.g. Philippines shows "Botswana Pula"),
    # so the currency is derived from the country instead.
    df["Currency Code"] = country.str[1]

    df["Cuisines"] = df["Cuisines"].fillna("Unknown").str.strip()
    cuisine_lists = df["Cuisines"].str.split(",").apply(lambda xs: [x.strip() for x in xs if x.strip()])

    name_counts = df["Restaurant Name"].value_counts()

    out = pd.DataFrame({
        "Restaurant ID": df["Restaurant ID"],
        "Restaurant Name": df["Restaurant Name"].str.strip(),
        "Country": df["Country"],
        "City": df["City"].str.strip(),
        "Locality": df["Locality"].str.strip(),
        "Latitude": df["Latitude"].where(df["Latitude"] != 0),
        "Longitude": df["Longitude"].where(df["Longitude"] != 0),
        "Cuisines": df["Cuisines"],
        "Primary Cuisine": cuisine_lists.str[0],
        "Cuisine Count": cuisine_lists.str.len(),
        "Currency Code": df["Currency Code"],
        "Cost for Two (Local)": df["Average Cost for two"],
        "Cost for Two (USD)": (df["Average Cost for two"] * df["Currency Code"].map(USD_RATE)).round(2),
        "Price Range": df["Price range"],
        "Price Category": df["Price range"].map(PRICE_LABELS),
        "Has Table Booking": yes_no(df["Has Table booking"]),
        "Has Online Delivery": yes_no(df["Has Online delivery"]),
        "Is Delivering Now": yes_no(df["Is delivering now"]),
        "Rating": df["Aggregate rating"],
        "Is Rated": (df["Aggregate rating"] > 0).map({True: "Yes", False: "No"}),
        "Rating Text": df["Rating text"],
        "Rating Text Order": df["Rating text"].map(RATING_ORDER),
        "Votes": df["Votes"],
        "Is Chain": (df["Restaurant Name"].map(name_counts) > 1).map({True: "Yes", False: "No"}),
    })
    # Treat 0 as "not rated" so it doesn't drag averages down
    out.loc[out["Is Rated"] == "No", "Rating"] = np.nan
    out.loc[out["Cost for Two (Local)"] == 0, ["Cost for Two (Local)", "Cost for Two (USD)"]] = np.nan

    bridge = (
        pd.DataFrame({"Restaurant ID": df["Restaurant ID"], "Cuisine": cuisine_lists})
        .explode("Cuisine")
        .drop_duplicates()
    )

    OUT.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT / "restaurants.csv", index=False, encoding="utf-8")
    bridge.to_csv(OUT / "restaurant_cuisines.csv", index=False, encoding="utf-8")
    print(f"restaurants.csv: {len(out):,} rows | restaurant_cuisines.csv: {len(bridge):,} rows")


if __name__ == "__main__":
    main()
