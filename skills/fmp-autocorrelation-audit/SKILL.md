---
name: fmp-autocorrelation-audit
description: "Check a raw linear autocorrelation implementation for wraparound, normalization and lag indexing mistakes."
---

# Verify lag calculations before tempo tracking

Check a raw linear autocorrelation implementation for wraparound, normalization and lag indexing mistakes.

1. Supply a finite real vector with unequal endpoint samples. Disable tapering, centering, overlap correction and normalization for the reference calculation. Extend outside samples by zero.
2. Compute each lag by summing products of actual overlapping pairs. Compare lag zero with the sum of squares, positive and negative lags with each other and all absolute values against lag zero.
3. Check that lags at or beyond the vector length vanish. For an FFT implementation use a transform length of at least twice the vector length minus one and map wrapped array indices to signed lags explicitly.

## Check

For [2, 0, 1, 3], raw correlations at lags zero through four are [14, 3, 2, 6, 0]. A circular implementation adds the endpoint product at lag one and returns 9 instead of 3.

## Watch for

Even a circular result can pass symmetry and energy tests. Test the endpoint pair directly. A per-lag overlap adjustment changes the energy bound.

## Deliver

Return the first divergent lag, expected value, actual value and the boundary convention under test.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6 · PDF 376–376. The procedure and check are independent applications.

Keywords — linear autocorrelation audit | circular wraparound | zero lag energy
