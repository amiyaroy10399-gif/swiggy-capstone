# Swiggy Tier-1 Restaurant Catalog — KPI Tree

## North Star Metric
* **Monthly Orders Across Tier-1 Listings (`total_monthly_orders`):** **480255** (source: `outputs/part_a_results.txt`)
  * **Factor decomposition:** `tier1_rows × mean_monthly_orders` = `1257 × 382.0644` = `480255.0000` (the two printed factors are rounded to 4 decimal places, so any tiny difference from `total_monthly_orders` is purely rounding).
  * **Owning team:** Category Growth Lead

## Influencing Metrics (Drivers)
* **Active Tier-1 Restaurant Supply (`tier1_rows`):** **1257** (source: `outputs/part_a_results.txt`)
  * *How it moves the North Star:* Onboarding more eligible Tier-1 restaurants expands total order capacity directly when demand holds steady.
  * *Owning team:* Supply & Onboarding Manager
* **Average Monthly Orders per Listing (`mean_monthly_orders`):** **382.0644** (source: `outputs/part_a_results.txt`)
  * *How it moves the North Star:* Higher per-restaurant order velocity multiplies the existing catalog without requiring proportional new listings.
  * *Owning team:* Merchandising & Promotions Lead
* **Mid-Tier Catalog Depth (`tier_Mid`):** **582** (source: `outputs/part_a_results.txt`)
  * *How it moves the North Star:* Because `Mid` (INR 300–599) has the highest mean order volume (`433.1409` orders/month in `outputs/part_b_results.txt`), growing supply in this band lifts aggregate orders.
  * *Owning team:* Pricing & Tier Strategy Analyst
* **Cuisine Mix Coverage (`distinct_cuisine_after`):** **12** (source: `outputs/part_a_results.txt`)
  * *How it moves the North Star:* Maintaining balanced coverage across all twelve standardized cuisines captures cross-occasion demand across lunch, snacks, and dinner.
  * *Owning team:* Cuisine Category Manager

## Guardrail Metrics
* **Cleaned Mean Rating (`mean_rating_clean`):** **4.0872** (source: `outputs/part_a_results.txt`)
  * *Risk from pushing the North Star:* Rushing low-quality or under-vetted restaurants onto the catalog to chase order volume can pull average customer ratings down.
  * *Owning team:* Quality & CX Assurance Lead
* **Chain Share (`chain_restaurants / tier1_rows`):** **0.1949** (`245 / 1257`, source: `outputs/part_a_results.txt`)
  * *Risk from pushing the North Star:* Over-indexing acquisition on large chains can crowd out differentiated independent kitchens and narrow catalog variety.
  * *Owning team:* Partnerships & Key Accounts Lead
* **Blank-Rating Share (`blank_rating / rows_after_dedupe`):** **0.0673** (`109 / 1620`, source: `outputs/part_a_results.txt`)
  * *Risk from pushing the North Star:* Faster onboarding workflows without mandatory rating ingestion can increase missing-metadata defects in catalog extracts.
  * *Owning team:* Catalog Data Engineering Lead

## Summary Table

| Role in Tree | Metric | Formula / Source | Current Value | Owning Team |
|---|---|---|---|---|
| North Star | `total_monthly_orders` | `outputs/part_a_results.txt` | 480255 | Category Growth Lead |
| Driver | `tier1_rows` | `outputs/part_a_results.txt` | 1257 | Supply & Onboarding Manager |
| Driver | `mean_monthly_orders` | `outputs/part_a_results.txt` | 382.0644 | Merchandising & Promotions Lead |
| Driver | `tier_Mid` | `outputs/part_a_results.txt` | 582 | Pricing & Tier Strategy Analyst |
| Driver | `distinct_cuisine_after` | `outputs/part_a_results.txt` | 12 | Cuisine Category Manager |
| Guardrail | `mean_rating_clean` | `outputs/part_a_results.txt` | 4.0872 | Quality & CX Assurance Lead |
| Guardrail | Chain share | `chain_restaurants / tier1_rows` (`245 / 1257`) | 0.1949 | Partnerships & Key Accounts Lead |
| Guardrail | Blank-rating share | `blank_rating / rows_after_dedupe` (`109 / 1620`) | 0.0673 | Catalog Data Engineering Lead |

This KPI tree is descriptive of what happened in the cleaned Tier-1 extract, and Part C adds a prescriptive layer by combining demand, rating, and headroom z-scores to rank which three cuisines deserve catalog investment next.