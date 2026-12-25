---
name: fmp-dft-roundtrip
description: "Check transform sign, conjugate symmetry, scaling and inverse DFT reconstruction."
---

# Verify a DFT implementation

Check transform sign, conjugate symmetry, scaling and inverse DFT reconstruction.

1. Record the forward exponent sign and the scale factors on both passes. Confirm their product times N equals one.
2. Test DC, an impulse displaced by one sample and a small nonsymmetric real vector. Compare complex coefficients and inspect symmetry across wrapped negative bins.
3. Reconstruct and measure maximum absolute error against the input with a tolerance chosen for the numeric precision. Compare energy under the chosen scaling.

## Check

With four samples and an unscaled negative-exponent transform, [0,1,0,0] maps to [1,−i,−1,i]. The inverse needs a factor 1/4.

## Watch for

Matching forward and inverse mistakes can cancel. A round trip alone cannot establish correct bin order.

## Deliver

Return sign, scale, maximum residual and first coefficient mismatch.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.4.2 · PDF 111–114. The procedure and check are independent applications.

Keywords — inverse DFT | round trip | Hermitian symmetry | Parseval | FFT scaling
