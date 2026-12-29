import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import run_part_a


def run_part_b():
    tier1_df, _, _, _ = run_part_a()

    # Cuisine table (sorted by total_orders descending)
    cuisine_table = pd.DataFrame({
        "restaurants": tier1_df.groupby("cuisine")["restaurant_id"].count(),
        "total_orders": tier1_df.groupby("cuisine")["monthly_orders"].sum(),
        "mean_orders": tier1_df.groupby("cuisine")["monthly_orders"].mean(),
        "mean_rating": tier1_df.groupby("cuisine")["rating"].mean(),
    }).sort_values(by="total_orders", ascending=False)

    # Price tier table (sorted by mean_orders descending)
    tier_table = pd.DataFrame({
        "restaurants": tier1_df.groupby("price_tier")["restaurant_id"].count(),
        "total_orders": tier1_df.groupby("price_tier")["monthly_orders"].sum(),
        "mean_orders": tier1_df.groupby("price_tier")["monthly_orders"].mean(),
    }).sort_values(by="mean_orders", ascending=False)

    # Cuisine x Price tier cell table (keep >= 10 restaurants, sorted by mean_orders desc)
    tier1_df["cell"] = tier1_df["cuisine"] + " | " + tier1_df["price_tier"]
    cell_all = pd.DataFrame({
        "restaurants": tier1_df.groupby("cell")["restaurant_id"].count(),
        "mean_orders": tier1_df.groupby("cell")["monthly_orders"].mean(),
    })
    cell_table = cell_all[cell_all["restaurants"] >= 10].sort_values(by="mean_orders", ascending=False)

    # Top items
    top_cuisine_by_total_orders = cuisine_table.index[0]
    top_cuisine_total_orders = int(cuisine_table.iloc[0]["total_orders"])

    cuisine_by_mean = cuisine_table.sort_values(by="mean_orders", ascending=False)
    top_cuisine_by_mean_orders = cuisine_by_mean.index[0]
    top_cuisine_mean_orders = float(cuisine_by_mean.iloc[0]["mean_orders"])

    top_price_tier_by_mean_orders = tier_table.index[0]
    cells_with_10_or_more = len(cell_table)
    best_cell = cell_table.index[0]
    best_cell_mean_orders = float(cell_table.iloc[0]["mean_orders"])

    # Hypothesis tests (alpha = 0.05, one-tailed H1: mean(a) < mean(b))
    alpha = 0.05
    t1_a = tier1_df.loc[tier1_df["price_tier"] == "Premium", "monthly_orders"]
    t1_b = tier1_df.loc[tier1_df["price_tier"] == "Mid", "monthly_orders"]
    t1_ma, t1_mb, t1_t, t1_df, t1_p = welch_test(t1_a, t1_b)

    t2_a = tier1_df.loc[tier1_df["cuisine"] == "Pizza", "monthly_orders"]
    t2_b = tier1_df.loc[tier1_df["cuisine"] == "Mughlai", "monthly_orders"]
    t2_ma, t2_mb, t2_t, t2_df, t2_p = welch_test(t2_a, t2_b)

    results = {
        "top_cuisine_by_total_orders": top_cuisine_by_total_orders,
        "top_cuisine_total_orders": top_cuisine_total_orders,
        "top_cuisine_by_mean_orders": top_cuisine_by_mean_orders,
        "top_cuisine_mean_orders": top_cuisine_mean_orders,
        "top_price_tier_by_mean_orders": top_price_tier_by_mean_orders,
        "mean_orders_Budget": float(tier_table.loc["Budget", "mean_orders"]),
        "mean_orders_Mid": float(tier_table.loc["Mid", "mean_orders"]),
        "mean_orders_Premium": float(tier_table.loc["Premium", "mean_orders"]),
        "mean_orders_Luxe": float(tier_table.loc["Luxe", "mean_orders"]),
        "cells_with_10_or_more": int(cells_with_10_or_more),
        "best_cell": best_cell,
        "best_cell_mean_orders": best_cell_mean_orders,
        "test1_mean_a": float(t1_ma),
        "test1_mean_b": float(t1_mb),
        "test1_t": float(t1_t),
        "test1_df": float(t1_df),
        "test1_p_one_tail": float(t1_p),
        "test1_reject_h0": bool(t1_p < alpha),
        "test2_mean_a": float(t2_ma),
        "test2_mean_b": float(t2_mb),
        "test2_t": float(t2_t),
        "test2_df": float(t2_df),
        "test2_p_one_tail": float(t2_p),
        "test2_reject_h0": bool(t2_p < alpha),
    }

    return cuisine_table, tier_table, cell_table, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    cuisine_table, tier_table, cell_table, results = run_part_b()

    cuisine_table.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier_table.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    with open("outputs/part_b_results.txt", "w", encoding="utf-8") as f:
        for k, v in results.items():
            f.write(f"{k} = {fmt(v)}\n")

    print("Part B complete.")