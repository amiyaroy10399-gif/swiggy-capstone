# Executive Memo — Swiggy Tier-1 Catalog Investment

**To:** Category Lead, Swiggy Restaurant Catalog  
**From:** Junior Analyst, Category Analytics  
**Date:** 2026-12-29  

## Problem
The category team must decide which three cuisines merit additional catalog investment across Tier-1 cities without relying on raw listing counts or unverified assumptions about premium demand.

## Challenge
The raw extract arrived with 45 exact duplicates, 109 blank ratings, 14 impossible ratings, 13 prices above INR 3000, 13 negative order counts, 24 city spellings, and 363 out-of-scope Tier-2 rows. Statistically, higher total volume does not equal higher per-restaurant velocity or causal lift: Mid-tier restaurants average 433.1409 monthly orders versus 325.3695 for Premium (p = 0.0000, rejecting H0), whereas Pizza (332.1134) and Mughlai (332.2267) show no statistically significant difference (p = 0.4979). For unmeasured drivers, cause unknown.

## Resolution
Prioritize **Biryani** (score 0.8050, 590.3534 mean orders), **South Indian** (score 0.3730, 442.5410 mean orders), and **Mughlai** (score 0.2326, 332.2267 mean orders) across the 480255 monthly Tier-1 orders. Only Biryani stays in the top three across all four weight sets, and the gap over 4th-place Desserts (0.2063) is 0.0262, so Mughlai remains conditional on a single monthly snapshot. Caveat that could change the call: post-onboarding cannibalization or city-level margin shifts (cause unknown). Next step: Category Growth Lead to run a 30-day Tier-1 onboarding pilot review by 2027-01-31.