---
name: fmp-dtw-metric-audit
description: "Use before applying metric-tree pruning or duplicate removal to a time-warping distance."
---

# Audit metric assumptions in DTW search

Use before applying metric-tree pruning or duplicate removal to a time-warping distance.

1. Pin the distance definition, step set, endpoint rule and any normalization. Try runs of repeated frames at different lengths.
2. Compute all pair costs in a small triplet. Check whether distinct inputs have distance zero and whether the direct distance ever exceeds the sum through a third input.
3. A single violation invalidates the affected guarantee. Compare filtered neighbors with exhaustive results and replace unsafe filters with a bound justified for this exact distance.

## Check

With unit DTW moves, summed absolute differences and fixed endpoints, compare [0], [2] and [2,2,2]. Their successive distances are 2 and 0. The direct distance is 6, exceeding 2.

## Watch for

Passing a handful of triplets cannot prove a metric. A zero distance can also hide an extra sustained region.

## Deliver

Supply the counterexample, index assumption at risk and comparison against exhaustive results.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3 · PDF 190–190. Independent application and numerical check.

Keywords — DTW triangle inequality | metric pruning | false duplicates
