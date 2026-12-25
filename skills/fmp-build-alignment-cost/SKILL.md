---
name: fmp-build-alignment-cost
description: "Use when choosing whether amplitude changes should count as mismatches before computing a time alignment."
---

# Select frame costs for synchronization

Use when choosing whether amplitude changes should count as mismatches before computing a time alignment.

1. Put source frames on rows and target frames on columns. Match feature dimensions and ordering, retaining the separate time grids for both streams.
2. For directional agreement use one minus the normalized dot product on nonzero vectors. For magnitude-sensitive matching use the Euclidean norm of their difference. Define an explicit cost for invalid pairs.
3. Inspect known matching, rescaled and unrelated frame pairs. Check that plausible correspondences form a low-cost corridor and that swapping inputs transposes the matrix for a symmetric cost.

## Check

Vectors (3,4) and (6,8) give cosine cost 0 and Euclidean cost 5. Orthogonal unit vectors give cosine cost 1.

## Watch for

Treating missing frames as perfect matches attracts the path to silence. Test the chosen missing-data cost on a silent span.

## Deliver

Provide the cost matrix, axis times, metric, invalid-pair policy and anchor costs.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.2.1 · PDF 156–159. The procedure and check are independent applications.

Keywords — cross feature cost matrix | cosine alignment distance | local frame cost
