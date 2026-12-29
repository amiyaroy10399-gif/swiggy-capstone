import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1_CITIES = [
    "Mumbai", "Delhi", "Bengaluru", "Hyderabad",
    "Chennai", "Kolkata", "Pune", "Ahmedabad"
]

CITY_SYNONYMS = {
    "bangalore": "Bengaluru",
    "new delhi": "Delhi",
    "bombay": "Mumbai",
    "calcutta": "Kolkata",
    "madras": "Chennai",
}


def clean_city(val):
    s = str(val).strip().lower()
    if s in CITY_SYNONYMS:
        return CITY_SYNONYMS[s]
    return s.title()


def clean_cuisine(val):
    s = str(val).strip().lower().replace("-", " ")
    if s == "fastfood":
        s = "fast food"
    return s.title()


def clean_is_chain(val):
    s = str(val).strip().lower()
    return 1 if s in ("yes", "y") else 0


def assign_price_tier(price):
    if price < 300:
        return "Budget"
    elif price < 600:
        return "Mid"
    elif price < 1000:
        return "Premium"
    else:
        return "Luxe"


def run_part_a(raw_path="data/restaurants_raw.csv"):
    df_raw = load_csv(raw_path)
    raw_rows = len(df_raw)
    sum_orders_raw = int(df_raw["monthly_orders"].sum())
    sum_price_raw = int(df_raw["price_for_two"].sum())

    # 1. Drop exact duplicates (keep first, preserve order)
    df = drop_exact_duplicates(df_raw).copy()
    rows_after_dedupe = len(df)
    duplicate_rows = raw_rows - rows_after_dedupe

    # 2. Count defects on de-duplicated table before any replacement
    blank_rating = int(df["rating"].isna().sum())
    impossible_rating = int((df["rating"] > 5).sum())
    impossible_price = int((df["price_for_two"] > 3000).sum())
    negative_orders = int((df["monthly_orders"] < 0).sum())
    distinct_city_spellings_before = count_distinct(df["city"])
    distinct_cuisine_spellings_before = count_distinct(df["cuisine"])
    # Useful for docs/data_dictionary.md (non-standard is_chain values)
    is_chain_non_std = int((~df["is_chain"].isin(["Yes", "No"])).sum())

    # 3. Standardise text
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_is_chain)
    distinct_city_after = count_distinct(df["city"])
    distinct_cuisine_after = count_distinct(df["cuisine"])

    # 4. Compute valid medians BEFORE replacing impossible values
    median_valid_rating = float(df.loc[df["rating"] <= 5, "rating"].dropna().median())
    median_valid_price = float(df.loc[df["price_for_two"] <= 3000, "price_for_two"].dropna().median())
    median_valid_orders = float(df.loc[df["monthly_orders"] >= 0, "monthly_orders"].dropna().median())

    df.loc[df["rating"] > 5, "rating"] = median_valid_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_valid_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

    # 5. Fill blank ratings with mean of non-blank ratings after step 4
    mean_rating_observed = float(df["rating"].dropna().mean())
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    # 6. Scope to Tier-1 cities only
    tier1_df = df[df["city"].isin(TIER1_CITIES)].copy()
    tier1_rows = len(tier1_df)
    tier2_rows_excluded = rows_after_dedupe - tier1_rows

    # 7. Price tier
    tier1_df["price_tier"] = tier1_df["price_for_two"].map(assign_price_tier)

    chain_restaurants = int((tier1_df["is_chain"] == 1).sum())
    tier_counts = tier1_df["price_tier"].value_counts()

    results = {
        "raw_rows": int(raw_rows),
        "duplicate_rows": int(duplicate_rows),
        "rows_after_dedupe": int(rows_after_dedupe),
        "blank_rating": int(blank_rating),
        "impossible_rating": int(impossible_rating),
        "impossible_price": int(impossible_price),
        "negative_orders": int(negative_orders),
        "distinct_city_spellings_before": int(distinct_city_spellings_before),
        "distinct_cuisine_spellings_before": int(distinct_cuisine_spellings_before),
        "distinct_city_after": int(distinct_city_after),
        "distinct_cuisine_after": int(distinct_cuisine_after),
        "median_valid_rating": median_valid_rating,
        "median_valid_price": median_valid_price,
        "median_valid_orders": median_valid_orders,
        "mean_rating_observed": mean_rating_observed,
        "tier1_rows": int(tier1_rows),
        "tier2_rows_excluded": int(tier2_rows_excluded),
        "chain_restaurants": int(chain_restaurants),
        "tier_Budget": int(tier_counts.get("Budget", 0)),
        "tier_Mid": int(tier_counts.get("Mid", 0)),
        "tier_Premium": int(tier_counts.get("Premium", 0)),
        "tier_Luxe": int(tier_counts.get("Luxe", 0)),
        "total_monthly_orders": int(tier1_df["monthly_orders"].sum()),
        "mean_monthly_orders": float(tier1_df["monthly_orders"].mean()),
        "mean_rating_clean": float(tier1_df["rating"].mean()),
    }

    fingerprint = {
        "restaurants_raw.csv rows": raw_rows,
        "sum of monthly_orders": sum_orders_raw,
        "sum of price_for_two": sum_price_raw,
    }
    return tier1_df, results, fingerprint, is_chain_non_std


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    tier1_df, results, fingerprint, is_chain_non_std = run_part_a()

    with open("outputs/fingerprint.txt", "w", encoding="utf-8") as f:
        for k, v in fingerprint.items():
            f.write(f"{k} = {v}\n")

    with open("outputs/part_a_results.txt", "w", encoding="utf-8") as f:
        for k, v in results.items():
            f.write(f"{k} = {fmt(v)}\n")

    print("Part A complete. Non-standard is_chain rows (for data_dictionary.md):", is_chain_non_std)