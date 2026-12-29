import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt
from part_b import run_part_b


def score_df(z_df, w_orders, w_rating, w_restaurants):
    s = (
        w_orders * z_df["z_mean_orders"]
        + w_rating * z_df["z_mean_rating"]
        + w_restaurants * z_df["z_restaurants"]
    )
    return s.sort_values(ascending=False)


def run_part_c():
    cuisine_table, _, _, _ = run_part_b()

    # Work from full-precision cuisine_table in memory
    z_df = pd.DataFrame(index=cuisine_table.index)
    z_df["z_mean_orders"] = (cuisine_table["mean_orders"] - cuisine_table["mean_orders"].mean()) / cuisine_table["mean_orders"].std()
    z_df["z_mean_rating"] = (cuisine_table["mean_rating"] - cuisine_table["mean_rating"].mean()) / cuisine_table["mean_rating"].std()
    z_df["z_restaurants"] = (cuisine_table["restaurants"] - cuisine_table["restaurants"].mean()) / cuisine_table["restaurants"].std()

    # Base weights: 0.50, 0.30, -0.20
    z_df["score"] = score_df(z_df, 0.50, 0.30, -0.20)
    scores_table = z_df.sort_values(by="score", ascending=False)

    base_top3 = list(scores_table.index[:3])

    # Alternative weight sets
    top3_demand = list(score_df(z_df, 0.70, 0.20, -0.10).index[:3])
    top3_quality = list(score_df(z_df, 0.30, 0.50, -0.20).index[:3])
    top3_headroom = list(score_df(z_df, 0.40, 0.20, -0.40).index[:3])

    stable = [
        c for c in base_top3
        if c in top3_demand and c in top3_quality and c in top3_headroom
    ]

    results = {
        "pick_1": base_top3[0],
        "pick_2": base_top3[1],
        "pick_3": base_top3[2],
        "pick_1_score": float(scores_table.loc[base_top3[0], "score"]),
        "pick_2_score": float(scores_table.loc[base_top3[1], "score"]),
        "pick_3_score": float(scores_table.loc[base_top3[2], "score"]),
        "top3_demand": "; ".join(top3_demand),
        "top3_quality": "; ".join(top3_quality),
        "top3_headroom": "; ".join(top3_headroom),
        "stable_in_all_four": "; ".join(stable) if stable else "none",
        "count_stable_in_all_four": int(len(stable)),
    }

    return scores_table, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    scores_table, results = run_part_c()

    scores_table.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")

    with open("outputs/part_c_results.txt", "w", encoding="utf-8") as f:
        for k, v in results.items():
            f.write(f"{k} = {fmt(v)}\n")

    print("Part C complete.")