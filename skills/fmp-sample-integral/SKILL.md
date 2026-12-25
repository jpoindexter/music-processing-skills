---
name: fmp-sample-integral
description: "Decide how to scale a sampled sum when feature values depend on the measurement rate."
---

# Compare integrated evidence across sample rates

Decide how to scale a sampled sum when feature values depend on the measurement rate.

1. State whether the target is an integral, an average or a discrete count. For the integral of a product, sample both factors on one time grid over identical physical bounds.
2. Multiply a uniform rectangular sum by the sample interval in seconds. For a mean divide the integral by elapsed time. For uneven grids weight each sample by the duration represented, including any partial final interval.
3. Repeat at twice the sample rate using the same physical window and a band-limited input. Check convergence. If an FFT library already scales coefficients, remove that normalization before applying interval weights.

## Check

Over half a second a constant product of 2 sums to 100 at 100 Hz and 200 at 200 Hz. The weighted areas are both 1, and both means are 2.

## Watch for

An unscaled sum can be correct for a discrete objective. Interval weighting cannot undo aliasing or mismatched support.

## Deliver

Report the target quantity, physical units, interval, any transform normalization and cross-rate error.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.3.4.2 · PDF 108–110. Independent application and example.

Keywords — Riemann sum | sample interval | integrated energy | rate invariance
