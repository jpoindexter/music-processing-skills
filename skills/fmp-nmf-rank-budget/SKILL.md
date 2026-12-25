---
name: fmp-nmf-rank-budget
description: "Determine whether storing nonnegative factors can actually reduce a spectrogram’s memory footprint."
---

# Budget dense factor storage before choosing rank

Determine whether storing nonnegative factors can actually reduce a spectrogram’s memory footprint.

1. Record frequency count K, frame count N, positive integer rank R and bytes per stored value. Compare KN input values with R(K + N) factor values using their actual precisions.
2. At identical precision strict savings require R below KN/(K + N). Use the ceiling of this bound minus one as the highest qualifying integer. Report an empty range when necessary.
3. Compute peak working memory separately for the original data, factors and update buffers. Evaluate candidate ranks on retained detail and leakage before choosing one.

## Check

A 12 by 20 matrix uses 240 values. Rank 7 needs 224. Rank 8 needs 256 even though 8 is smaller than both input dimensions.

## Watch for

Keeping the original matrix alongside the factors increases resident memory. Sparse layouts and index arrays need a separate accounting.

## Deliver

Return break-even rank, factor bytes, peak working estimate and the quality check for the selected rank.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.3.1.1 · PDF 475–476. Independent application and example.

Keywords — NMF rank budget | factor storage | spectrogram compression
