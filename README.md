# Swiggy Restaurant Catalog Decision Pack


## Clear View of the Project Question
This repository answers three linked decisions for Swiggy's Tier-1 restaurant catalog (`Mumbai`, `Delhi`, `Bengaluru`, `Hyderabad`, `Chennai`, `Kolkata`, `Pune`, `Ahmedabad`) using reproducible Python scripts, committed outputs, and governed AI documentation:

1. **Can the extract be trusted? (Part A):** Clean `data/restaurants_raw.csv` using pinned rules, verify the dataset fingerprint, and document the KPI tree (`docs/kpi_tree.md`) and data dictionary (`docs/data_dictionary.md`).
2. **Which cuisines and price tiers drive order volume? (Part B):** Compare monthly orders by cuisine, price tier, and cuisine-and-price cell (`>= 10` listings), and test two claims with one-tailed Welch tests at `alpha = 0.05` (`Premium` vs. `Mid`, and `Pizza` vs. `Mughlai`).
3. **Which three cuisines deserve more catalog investment? (Parts C & D):** Rank all 12 cuisines with a z-score formula (`0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants`), check top-three stability under three alternative weight sets, audit unguided vs. grounded chat runs, and close with a chart specification and a ≤ 300-word executive memo.

## Fingerprint
```text
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

## Run Order (From Repository Root)
Do not commit the generated `data/` folder. Run these commands in order from the repository root:

```bash
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

## Cleaning Rules Rationale (Part A)
1. **Duplicates:** Exact duplicate rows are dropped (keeping the first) so repeated extracts cannot double-count listings.
2. **Defect counts:** Defects are counted on the de-duplicated table before any replacement so raw data quality remains auditable.
3. **Text standardization:** City, cuisine, and `is_chain` strings are normalized so spelling variants do not fragment groupings.
4. **Impossible values:** Out-of-range ratings (`> 5`), prices (`> 3000`), and negative orders (`< 0`) are replaced with each column's valid median, computed before replacement, so entry errors do not skew aggregates.
5. **Blank ratings:** Missing ratings are filled with the post-step-4 observed mean, computed before filling, to retain rows without distorting the rating average.
6. **Scope filter:** Non-Tier-1 rows are excluded after cleaning so analysis reflects only the eight in-scope cities.
7. **Price tiers:** Cleaned `price_for_two` values are mapped to `Budget` (`< 300`), `Mid` (`300–599`), `Premium` (`600–999`), and `Luxe` (`>= 1000`) for consistent tier comparison.

## AI Assistance Note
An AI assistant helped draft and structure the Python scripts (`code/part_a.py`, `code/part_b.py`, `code/part_c.py`), Markdown documents, and this `README.md`. All numbers reported in the repository were executed and verified against `data/restaurants_raw.csv`, and I remain accountable for every line submitted.

## Repository Files
* `README.md` — Project question, fingerprint, run order, cleaning rationale, AI-help note, and file index.
* `requirements.txt` — Pinned `pandas`, `numpy`, and `scipy` versions.
* `generate_data.py` — Verbatim synthetic data generator writing `data/restaurants_raw.csv`.
* `helpers.py` — Verbatim CSV loading, deduplication, distinct-count, formatter, Welch test, and OLS helpers.
* `code/part_a.py` — Cleaning pipeline writing `outputs/fingerprint.txt` and `outputs/part_a_results.txt`.
* `code/part_b.py` — Aggregations and Welch tests writing Part B tables and results.
* `code/part_c.py` — Z-score investment scoring and weight-sensitivity checks writing Part C outputs.
* `outputs/fingerprint.txt` — Raw dataset fingerprint lines.
* `outputs/part_a_results.txt` — Part A key-value metrics.
* `outputs/part_b_results.txt` — Part B summary keys and hypothesis-test results.
* `outputs/part_b_cuisine_table.csv` — Cuisine metrics sorted by `total_orders` descending.
* `outputs/part_b_tier_table.csv` — Price-tier metrics sorted by `mean_orders` descending.
* `outputs/part_b_cell_table.csv` — Cuisine-by-tier cells (`>= 10` restaurants) sorted by `mean_orders` descending.
* `outputs/part_c_results.txt` — Top three picks, scores, stability lists, and stable count.
* `outputs/part_c_scores.csv` — Z-scores and base investment scores for all 12 cuisines.
* `docs/kpi_tree.md` — North Star, influencing drivers, guardrails, owners, and scope note.
* `docs/data_dictionary.md` — 9-column raw schema with defect counts and risks.
* `docs/part_b_findings.md` — Written answers for Part B (a)–(e).
* `docs/part_c_findings.md` — Written recommendation, stability summary, and caveats for Part C (a)–(d).
* `docs/chart_spec.md` — Three chart specifications, exact data tables, and dashboard layout.
* `docs/executive_memo.md` — Executive memo (≤ 300 words) for the Category Lead.
* `agent/agent_spec.md` — Assistant specification, autonomy level, and guardrails.
* `agent/grounding_pack.md` — Sourced facts, decision guidelines, and boundaries.
* `agent/baseline_run.md` — Verbatim unguided free-chat prompt and reply.
* `agent/run_1.md` — Verbatim guided free-chat prompts and reply.
* `agent/verification_log.md` — Claim verification table, defects log, and baseline-vs-guided comparison.

