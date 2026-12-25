---
name: fmp-harmonic-series
description: "Estimate Fourier series contributions for a periodic signal and compare real versus complex coefficients."
---

# Inspect periodic components

Estimate Fourier series contributions for a periodic signal and compare real versus complex coefficients.

1. Choose a period in seconds and verify repeatability across adjacent cycles. Check for an equally plausible shorter period.
2. Project onto integer multiples of the reciprocal period. Use one consistent period normalization and preserve the constant coefficient.
3. Pair positive and negative harmonics for real signals. Combine their amplitudes once. Compare a truncated reconstruction against samples from a later cycle.

## Check

For a unit cosine plus offset 2, the mean is 2 and the normalized coefficients at ±1 are each 0.5. Keeping only the mean loses unit peak deviation.

## Watch for

A missing first harmonic does not establish that a signal has no periodicity. Check spacing across several components.

## Deliver

Return period evidence, mean, dominant harmonics and residual after truncation.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.3.2.4 · PDF 99–101. The procedure and check are independent applications.

Keywords — Fourier series | harmonic coefficients | fundamental period | DC offset
