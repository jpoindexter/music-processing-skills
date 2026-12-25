---
name: fmp-learn-chord-prototypes
description: "Estimate chord templates from labeled examples when some roots have little training material."
---

# Learn transposed chord prototypes

Estimate chord templates from labeled examples when some roots have little training material.

1. Split by recording or related work before fitting features or augmenting. Keep all transpositions of a recording on the same side of each split.
2. Rotate each training vector backward by its labeled root index. Average aligned vectors separately for major and minor, recording the support for each group.
3. Rotate the two means forward to all roots and normalize for cosine scoring. Compare with independently estimated and binary templates on unseen recordings.

## Check

Two examples with unit peaks at their own root indices 2 and 9 must average to a peak of 1 at index 0. Rotating to root 5 moves it to 5.

## Watch for

Unbalanced song lengths can skew means. Compare frame weighting with equal recording weights.

## Deliver

Return prototype support and held out scores by root and quality.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.2.4.2 · PDF 292–294. The procedure and check are independent applications.

Keywords — root aligned chroma pooling | supervised chord centroid | song disjoint validation
