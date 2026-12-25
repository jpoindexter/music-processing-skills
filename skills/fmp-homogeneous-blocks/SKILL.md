---
name: fmp-homogeneous-blocks
description: "Partition a sequence of feature frames into coherent blocks while charging a cost for each additional cut."
---

# Select boundaries by within-section consistency

Partition a sequence of feature frames into coherent blocks while charging a cost for each additional cut.

1. Choose a common feature scale, minimum block length and nonnegative cut penalty. For a candidate block use the sum of squared distances from its mean. Reject missing values or split the timeline at gaps.
2. Set the empty prefix cost to zero. For each prefix end, try all feasible last block starts. Add the best previous prefix cost, block cost and a penalty only if the start is positive. Save the minimizing start. Mark unreachable ends explicitly.
3. Backtrack from the full length. Prefer fewer cuts on exact ties. Compare results across nearby penalties and validate boundary timing independently.

## Check

For [0,0,3,3] with minimum length two, one block costs 9. Two blocks have zero internal error. A cut penalty of 2 favors the split at index 2. A penalty of 10 favors the single block.

## Watch for

Rescaling every feature by two multiplies squared errors by four. Rescale the penalty accordingly. Coherence alone cannot label a returning section.

## Deliver

Return the cut indices, within-block costs, penalty contribution and boundaries that persist across settings.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.6.3 · PDF 252–253. Independent application and example.

Keywords — homogeneous blocks | penalized segmentation | within block variance | change points
