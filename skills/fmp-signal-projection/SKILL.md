---
name: fmp-signal-projection
description: "Choose a projection or normalized comparison for equal-length sampled vectors."
---

# Measure signal similarity

Choose a projection or normalized comparison for equal-length sampled vectors.

1. Match sample indices and choose whether mean removal is justified. If timing is unknown, align first or state the lag assumption.
2. For real vectors compute the dot product and both norms. Divide by their product for a scale-independent signed score. Preserve the raw projection for level-sensitive tasks.
3. For complex values state which argument is conjugated. Reject zero norms or treat silence as a separate class. Test sign reversal and orthogonality.

## Check

Vectors [1,−1] and [2,−2] have dot product 4 and normalized score 1. Reversing the second sign gives −1. A constant vector is orthogonal to the first.

## Watch for

A magnitude-only similarity can hide opposite polarity. Choose it only when phase invariance is intentional.

## Deliver

Return alignment, normalization, signed score and low-energy policy.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.2.3.3 · PDF 89–93. The procedure and check are independent applications.

Keywords — inner product | cosine similarity | normalized correlation | orthogonality
