# Grounding Pack — Swiggy Tier-1 Catalog Investment

## Grounding Data (Sourced Facts)
1. Cleaned Tier-1 listings (`tier1_rows`): **1257** across 8 Tier-1 cities after dropping **45** exact duplicates and excluding **363** Tier-2 rows (`outputs/part_a_results.txt`).
2. Total Tier-1 monthly orders (`total_monthly_orders`): **480255**, with mean **382.0644** orders per listing and cleaned mean rating **4.0872** (`outputs/part_a_results.txt`).
3. Top cuisine by total orders: **North Indian** (**97609** orders across **192** listings); top cuisine by mean orders: **Biryani** (**590.3534** orders across **116** listings) (`outputs/part_b_results.txt`, `outputs/part_b_cuisine_table.csv`).
4. Leading price tier by mean orders: **Mid** (**433.1409**), ahead of **Budget** (**361.4941**), **Premium** (**325.3695**), and **Luxe** (**172.4222**); best cell with at least 10 restaurants: **Biryani | Mid** (**627.2469**) (`outputs/part_b_results.txt`).
5. Hypothesis Test 1 (Premium vs. Mid, one-tailed `H1: mean(a) < mean(b)`): `test1_p_one_tail = 0.0000`, `test1_reject_h0 = yes` (`outputs/part_b_results.txt`).
6. Hypothesis Test 2 (Pizza vs. Mughlai, one-tailed `H1: mean(a) < mean(b)`): `test2_mean_a = 332.1134`, `test2_mean_b = 332.2267`, `test2_p_one_tail = 0.4979`, `test2_reject_h0 = no` (`outputs/part_b_results.txt`).
7. Base top three picks (`outputs/part_c_results.txt`): **Biryani** (`0.8050`), **South Indian** (`0.3730`), and **Mughlai** (`0.2326`); 4th-place **Desserts** scores **0.2063** (`outputs/part_c_scores.csv`).
8. Weight stability (`outputs/part_c_results.txt`): `top3_demand = Biryani; North Indian; South Indian`, `top3_quality = Desserts; Bakery; Biryani`, `top3_headroom = Biryani; Mughlai; Bakery`, `stable_in_all_four = Biryani`, `count_stable_in_all_four = 1`.

## Decision Guidelines
* Read rankings using per-restaurant velocity, rating, and headroom together—never total orders alone.
* Treat a difference as statistically supported at `alpha = 0.05` only when the test rejects `H0`; failing to reject `H0` does not prove equality.
* Never commit unconditional investment to a pick that is unstable across alternative weight sets or separated from rank 4 by a narrow margin.
* Treat single-month observational findings as conditional until validated against retention, cannibalization, and margin checks.

## Guardrails
* **PII protection:** Do not paste, infer, or echo personal identifiers, customer records, or account credentials.
* **Source fidelity:** Cite only values present in this pack; abstain if a requested figure is missing.
* **Causal restraint:** Do not claim onboarding causes order lift where only snapshot correlation exists.