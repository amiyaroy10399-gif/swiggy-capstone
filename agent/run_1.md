# Guided Run (Spec + Grounding Pack)

> Note: Replace the reply below with a verbatim copy from a fresh free-tier browser chat session where `agent/agent_spec.md` and `agent/grounding_pack.md` are pasted first, keeping the text free of external links.

## First Message Sent
[Pasted contents of agent/agent_spec.md and agent/grounding_pack.md]

## Second Message Sent
Which three cuisines should Swiggy's category team invest in next, and how sure are we?

## Verbatim Reply
Based on the grounding pack, the three cuisines to prioritize for Tier-1 catalog investment are **Biryani** (score `0.8050`, mean `590.3534` orders), **South Indian** (score `0.3730`), and **Mughlai** (score `0.2326`). Confidence is **high for Biryani only** and **conditional for South Indian and Mughlai**: Biryani is the only cuisine in the top three across all four weight sets (`count_stable_in_all_four = 1`), whereas Mughlai leads 4th-place Desserts (`0.2063`) by only `0.0262` and the data is a single-month observational snapshot with no causal proof of onboarding lift.