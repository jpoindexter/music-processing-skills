---
name: fmp-reverse-dtw
description: "Compute the best subsequence match beginning at each reference frame when the search returns only end costs."
---

# Recover start costs by reversing subsequence DTW

Compute the best subsequence match beginning at each reference frame when the search returns only end costs.

1. Keep the same per-cell distances and use additive, direction-independent costs with unit horizontal, vertical and diagonal steps. Reverse both feature sequences, or flip both axes of the cost matrix.
2. Run full-query subsequence DTW with free reference starts on the reversed data. For each reversed end column j, assign its terminal cost to original start M − 1 − j, for M reference frames indexed from zero.
3. Backtrack from a selected reversed end to its reversed start k. The original inclusive interval ends at M − 1 − k. Preserve ties or state how they are broken.

## Check

With absolute differences, query [2,5] and reference [8,2,2,5,9], reversed columns 2 and 3 both allow zero cost. Original starts 2 and 1 both lead to end 3.

## Watch for

Pairing independent forward and reverse minima can combine unrelated repeats. Recover both endpoints from one path. Directional penalties need a matching reversal rule.

## Deliver

Return a start-indexed cost curve, recovered intervals, frame convention and ties.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7 · PDF 435–435. The workflow and example are independent applications.

Keywords — reversed DTW | subsequence start costs | backward alignment
