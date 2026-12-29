# Verification Log — Guided Run Audit

| Claim in Guided Reply | Checked File & Reference Value | Verdict |
|---|---|---|
| Recommended top three are Biryani (`0.8050`), South Indian (`0.3730`), and Mughlai (`0.2326`) | `outputs/part_c_results.txt` (`pick_1 = Biryani`, `0.8050`; `pick_2 = South Indian`, `0.3730`; `pick_3 = Mughlai`, `0.2326`) | supported |
| Biryani mean orders is `590.3534` | `outputs/part_b_results.txt` (`top_cuisine_mean_orders = 590.3534`) | supported |
| Only Biryani is in the top three across all four weight sets (`count_stable_in_all_four = 1`) | `outputs/part_c_results.txt` (`stable_in_all_four = Biryani`, `count_stable_in_all_four = 1`) | supported |
| 4th-place Desserts scores `0.2063`, a `0.0262` gap behind Mughlai | `outputs/part_c_scores.csv` (`Desserts = 0.2063`; `0.2326 - 0.2063 = 0.0262`) | supported |
| South Indian and Mughlai scores in the reply match `outputs/part_c_scores.csv` | `outputs/part_c_scores.csv` (`South Indian = 0.3730`, `Mughlai = 0.2326`) | supported |

## Defects Found Across the Two Replies
1. **Invented / ungrounded category claims in baseline run (`agent/baseline_run.md`):** The unguided reply named Chinese and Healthy Bowls and cited delivery fees and prep times that do not exist in the grounding pack or committed outputs.
2. **Missing quantitative context on `South Indian` and `Mughlai` ratings/counts in guided reply (`agent/run_1.md`):** The guided reply stated the scores for South Indian and Mughlai without repeating their exact listing counts or mean ratings from `outputs/part_b_cuisine_table.csv` in the same sentence.

## Baseline vs. Guided Comparison
The grounding pack shifted the answer from generic catalog guessing to the exact three Part C picks (`Biryani`, `South Indian`, `Mughlai`) and surfaced the stability and single-month limitations. It also enforced explicit uncertainty around `Mughlai`'s narrow lead over `Desserts`. However, it did not change the underlying observational limitation of the dataset or eliminate the need for human sign-off on onboarding pilots.