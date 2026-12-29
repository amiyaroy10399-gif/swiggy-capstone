# Part C Findings — Cuisine Investment Scoring and Recommendation

## (a) Recommended Top Three Cuisines
Based on the base formula (`0.50 * z_mean_orders + 0.30 * z_mean_rating - 0.20 * z_restaurants`), the three cuisines recommended for catalog investment are:

| Rank | Cuisine | `mean_orders` | `mean_rating` | `restaurants` | `score` |
|---:|---|---:|---:|---:|---:|
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

Sources: `outputs/part_b_cuisine_table.csv`, `outputs/part_c_scores.csv`, and `outputs/part_c_results.txt`.

## (b) Weight-Sensitivity Stability and Action Plan
* **Stable across all four weight sets (`count_stable_in_all_four = 1`):** **Biryani** is the only cuisine in the top three under the base weights and all three alternative sets (`top3_demand`: `Biryani; North Indian; South Indian`; `top3_quality`: `Desserts; Bakery; Biryani`; `top3_headroom`: `Biryani; Mughlai; Bakery`).
* **Not stable across all four weight sets:** **South Indian** (drops out of `quality` and `headroom` top threes) and **Mughlai** (appears only in the base top three and `headroom` top three).
* **How to treat unstable picks:** Commit onboarding capacity unconditionally to **Biryani**, while treating **South Indian** and **Mughlai** as conditional picks—approve **South Indian** where demand-led growth is prioritized and **Mughlai** only for targeted supply-gap pockets after validating unit economics.

## (c) Gap Between Rank 3 and Rank 4
The score gap between third-place **Mughlai** (**0.2326**) and fourth-place **Desserts** (**0.2063**) is only **0.0262** (`0.2326 - 0.2063 = 0.0262`, compared with `0.8050 - 0.3730 = 0.4320` between Ranks 1 and 2 and `0.3730 - 0.2326 = 0.1404` between Ranks 2 and 3), implying that third place is sensitive to minor weight or rating shifts.

## (d) Caveat and Data Limitation
* **Correlation vs. causation caveat:** Higher scores or ratings do not prove that onboarding more restaurants in a cuisine will cause higher order velocity per listing (cause unknown for unmeasured demand drivers such as promotions or city mix).
* **Data limitation:** The analysis relies on a single monthly snapshot of listings (`data/restaurants_raw.csv`), so seasonality, retention, and post-onboarding cannibalization are not observed.