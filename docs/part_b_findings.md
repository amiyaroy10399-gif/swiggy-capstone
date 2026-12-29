# Part B Findings — Tier-1 Order Volume Diagnosis and Hypothesis Tests

## (a) Total Orders vs. Mean Orders per Restaurant
**North Indian** ranks first by total monthly orders (**97609** across **192** restaurants, `outputs/part_b_results.txt` and `outputs/part_b_cuisine_table.csv`), whereas **Biryani** ranks first by mean monthly orders per restaurant (**590.3534** across **116** restaurants, `outputs/part_b_results.txt` and `outputs/part_b_cuisine_table.csv`). The two rankings differ because total orders multiply listing count by per-restaurant demand, so North Indian's larger supply base (`97609 / 68481 = 1.4253` times Biryani's total orders) outweighs Biryani's higher per-restaurant average (`590.3534 - 508.3802 = 81.9732` orders/month).

## (b) Leading Price Tier and Best Cell
**Mid** (INR 300–599) leads all price tiers on average monthly orders at **433.1409** (compared with **361.4941** for Budget, **325.3695** for Premium, and **172.4222** for Luxe, `outputs/part_b_results.txt`). Among cuisine-and-price cells with at least 10 restaurants (**26** cells), **Biryani | Mid** is best with a mean of **627.2469** monthly orders (`outputs/part_b_results.txt`).

## (c) Test 1 — Premium vs. Mid-Tier Order Volume
* **Hypotheses:** `H0: mean(Premium) >= mean(Mid)` vs. `H1: mean(Premium) < mean(Mid)`, one-tailed at significance level `alpha = 0.05`.
* **Result:** `test1_mean_a = 325.3695`, `test1_mean_b = 433.1409` (difference `433.1409 - 325.3695 = 107.7714`), `test1_t = -6.6342`, `test1_df = 414.6393`, `test1_p_one_tail = 0.0000`, `test1_reject_h0 = yes` (`outputs/part_b_results.txt`). We reject `H0` and do not support the claim that Premium restaurants are where the volume is.
* **Type I error in business terms:** Conclude that Premium restaurants average fewer orders than Mid-tier restaurants when in reality Premium averages at least as many or more, risking under-investment in higher-priced listings.

## (d) Test 2 — Pizza vs. Mughlai Order Volume
* **Hypotheses:** `H0: mean(Pizza) >= mean(Mughlai)` vs. `H1: mean(Pizza) < mean(Mughlai)`, one-tailed at significance level `alpha = 0.05`.
* **Result:** `test2_mean_a = 332.1134`, `test2_mean_b = 332.2267` (difference `332.2267 - 332.1134 = 0.1133`), `test2_t = -0.0053`, `test2_df = 159.8311`, `test2_p_one_tail = 0.4979`, `test2_reject_h0 = no` (`outputs/part_b_results.txt`).
* **Why failing to reject `H0` is not proof of equality or superiority:** Failing to reject `H0` means the sample does not provide enough evidence against `mean(Pizza) >= mean(Mughlai)` at `alpha = 0.05`; it neither proves that Pizza does at least as well as Mughlai nor proves that the two cuisines have identical true mean order volumes.
* **Type II error in business terms:** Fail to detect that Pizza actually averages fewer orders than Mughlai when it does, leading the category team to treat Pizza's demand risk as less severe than it is.

## (e) Lurking Variable
City size and local dining-occasion mix (for example, higher concentrations of listings in larger Tier-1 markets or price sweet-spot alignment) can explain differences across price tiers without price itself causing the order gap.