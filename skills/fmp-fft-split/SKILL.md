---
name: fmp-fft-split
description: "Localize errors in a radix-two FFT against a small direct DFT reference."
---

# Check FFT stages

Localize errors in a radix-two FFT against a small direct DFT reference.

1. Check the length precondition for the chosen decomposition. Use an independent small direct transform with the same sign and normalization.
2. Separate even and odd sample indices recursively. Combine each pair using the length-specific complex phase multiplier and opposite sum and difference outputs.
3. Compare each branch before its merge. Track whether the implementation expects natural or permuted order and verify both output halves.

## Check

The unscaled negative-exponent DFT of [1,2,3,4] is [10,−2+2i,−2,−2−2i]. The two length-two branches begin with sums 4 and 6.

## Watch for

Repeated identical samples hide permutation errors. Test asymmetric values and handle non-power-of-two lengths explicitly.

## Deliver

Return the first mismatching stage, indices and reference coefficients.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.4.3 · PDF 114–117. The procedure and check are independent applications.

Keywords — radix two | FFT butterfly | twiddle factor | bit reversal
