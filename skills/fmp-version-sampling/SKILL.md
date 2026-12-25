---
name: fmp-version-sampling
description: "Decide whether to search a representative passage or multiple shorter excerpts under a fixed comparison budget."
---

# Compare excerpt sampling for version retrieval

Decide whether to search a representative passage or multiple shorter excerpts under a fixed comparison budget.

1. Use the same labeled queries, database, alignment rule and total query duration per strategy. Include versions with changed intros and missing refrains.
2. Compare a selected contiguous excerpt with a seeded set of shorter passages. Normalize scores for excerpt duration, fix the aggregation rule, and calibrate each strategy on unrelated pairs at equal false alarm rates.
3. Measure held-out hit rate, comparisons and elapsed time. Repeat with different seeds. Inspect which sections contributed reliable matches and where full-length verification is still required.

## Check

With a 24-second budget, one 24-second passage and three 8-second passages both inspect 24 seconds. Testing each against 80 recordings requires 80 versus 240 alignment calls.

## Watch for

The largest of three unrelated scores gets more chances to exceed a threshold. Equal query duration alone does not control this bias.

## Deliver

Return the sampling policy, retained evidence, error rates, cost and sensitivity to seed choice.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.4.3 · PDF 427–427. Independent application and example.

Keywords — version sampling | excerpt budget | representative passage
