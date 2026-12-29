# Chart Specification — Swiggy Tier-1 Restaurant Catalog Decision Pack

## Chart 1: Total Monthly Orders vs. Mean Orders per Restaurant by Cuisine
* **Question answered:** Which cuisines drive total Tier-1 order volume versus per-restaurant order velocity?
* **Chart type and justification:** Grouped horizontal bar chart (comparison rule across 12 discrete cuisines).
* **Axes and units:** X-axis: orders (count of monthly orders for total; orders per restaurant per month for mean); Y-axis: standardized `cuisine` (12 categories).
* **Baseline:** Zero baseline on the X-axis so bar lengths are proportional and avoid a lie factor above 1.
* **Colour encoding:** Colour-blind-friendly Okabe-Ito pairing (hue for the two series: blue for `total_orders`, teal/amber accent for `mean_orders`; no rainbow palette).
* **Data table (from `outputs/part_b_cuisine_table.csv`):**

| cuisine | restaurants | total_orders | mean_orders | mean_rating |
|---|---:|---:|---:|---:|
| North Indian | 192 | 97609 | 508.3802 | 4.0635 |
| Fast Food | 155 | 72194 | 465.7677 | 3.8124 |
| Biryani | 116 | 68481 | 590.3534 | 4.1004 |
| South Indian | 122 | 53990 | 442.5410 | 4.1838 |
| Chinese | 141 | 53622 | 380.2979 | 3.8902 |
| Pizza | 97 | 32215 | 332.1134 | 4.0125 |
| Mughlai | 75 | 24917 | 332.2267 | 4.2032 |
| Desserts | 96 | 21060 | 219.3750 | 4.5202 |
| Street Food | 72 | 20337 | 282.4583 | 3.9636 |
| Bakery | 70 | 16951 | 242.1571 | 4.3551 |
| Continental | 65 | 10464 | 160.9846 | 4.0751 |
| Healthy Bowls | 56 | 8415 | 150.2679 | 4.2581 |

## Chart 2: Mean Monthly Orders by Price Tier
* **Question answered:** Do Premium and Luxe listings outperform Mid and Budget tiers on average orders per restaurant?
* **Chart type and justification:** Vertical bar chart (comparison rule across the four ordered price tiers).
* **Axes and units:** X-axis: `price_tier` (`Mid`, `Budget`, `Premium`, `Luxe`); Y-axis: `mean_orders` (monthly orders per restaurant).
* **Baseline:** Zero baseline on the Y-axis so the drop from `Mid` (`433.1409`) to `Luxe` (`172.4222`) is not exaggerated.
* **Colour encoding:** Single-hue sequential blue scale (saturation encodes ordered `mean_orders` magnitude from darkest for `Mid` to lightest for `Luxe`; no rainbow palette).
* **Data table (from `outputs/part_b_tier_table.csv`):**

| price_tier | restaurants | total_orders | mean_orders |
|---|---:|---:|---:|
| Mid | 582 | 252088 | 433.1409 |
| Budget | 427 | 154358 | 361.4941 |
| Premium | 203 | 66050 | 325.3695 |
| Luxe | 45 | 7759 | 172.4222 |

## Chart 3: Investment Score and Z-Score Components by Cuisine
* **Question answered:** Which three cuisines earn the highest base investment score after balancing demand, rating, and supply headroom?
* **Chart type and justification:** Ranked horizontal bar chart with component markers (comparison rule across all 12 cuisines, ordered by `score`).
* **Axes and units:** X-axis: standardized `score` and z-scores (dimensionless standard deviations); Y-axis: `cuisine` (sorted descending by `score`).
* **Baseline:** Zero baseline on the X-axis (the neutral average across cuisines) so positive and negative scores are directly comparable.
* **Colour encoding:** Colour-blind-friendly categorical highlight (hue marks the recommended top three picks—`Biryani`, `South Indian`, `Mughlai`—in deep teal against muted slate for the remaining cuisines; no rainbow palette).
* **Data table (from `outputs/part_c_scores.csv`):**

| cuisine | z_mean_orders | z_mean_rating | z_restaurants | score |
|---|---:|---:|---:|---:|
| Biryani | 1.7766 | -0.0978 | 0.2697 | 0.8050 |
| South Indian | 0.7182 | 0.3220 | 0.4136 | 0.3730 |
| Mughlai | -0.0717 | 0.4192 | -0.7133 | 0.2326 |
| Desserts | -0.8798 | 2.0143 | -0.2098 | 0.2063 |
| Bakery | -0.7167 | 1.1836 | -0.8332 | 0.1634 |
| North Indian | 1.1897 | -0.2835 | 2.0920 | 0.0914 |
| Pizza | -0.0725 | -0.5402 | -0.1858 | -0.1612 |
| Healthy Bowls | -1.3747 | 0.6958 | -1.1689 | -0.2448 |
| Fast Food | 0.8845 | -1.5470 | 1.2048 | -0.2628 |
| Street Food | -0.4281 | -0.7859 | -0.7852 | -0.2928 |
| Chinese | 0.2725 | -1.1554 | 0.8692 | -0.3842 |
| Continental | -1.2979 | -0.2251 | -0.9531 | -0.5259 |

## Dashboard Layout
A tiled three-panel layout places Chart 1 on the left, Chart 2 in the upper-right, and Chart 3 in the lower-right so no panel overlaps or clips labels. Chart 3 acts as the primary cross-filter for the other two panels when a reader clicks a cuisine, while the reader gets a single global `price_tier` filter (`All`, `Budget`, `Mid`, `Premium`, `Luxe`) in the header to inspect tier-specific volume without altering the pinned Part C base ranking.