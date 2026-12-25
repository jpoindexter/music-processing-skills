---
name: fmp-dtw-lower-bound
description: "Use for exact top-k retrieval with nonnegative, additive, full-coverage DTW costs."
---

# Prune DTW candidates using a lower bound

Use for exact top-k retrieval with nonnegative, additive, full-coverage DTW costs.

1. For each source frame take the smallest possible local cost over allowed target frames. Sum the minima. Every valid unit-step path must pay at least that much because it visits every row.
2. Repeat down columns. Take the larger total. Adding the totals would charge the same matches twice.
3. Skip a candidate only when the bound exceeds the current kth exact cost. Preserve ties. Test retained results against exhaustive scoring and include bound computation in runtime.

## Check

For cost rows [2,7] and [3,6], row minima sum to 5 and column minima sum to 8. The diagonal costs 8. Prune at cutoff 7 and retain at 8.

## Watch for

Skipped rows, free endpoints, negative costs or path-length normalization can break this argument. Verify the bound again after changing the distance.

## Deliver

Report the distance contract, bound, cutoff, skipped count and any missed neighbors.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.4.2 · PDF 181–181. Independent application and numerical check.

Keywords — DTW lower bound | exact retrieval | prune candidate alignments
