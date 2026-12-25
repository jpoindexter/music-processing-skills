---
name: fmp-harmonic-rounding
description: "Diagnose one-bin shifts when a salience implementation adds rounded harmonic offsets to quantized pitch bins."
---

# Audit harmonic rounding on a log pitch grid

Diagnose one-bin shifts when a salience implementation adds rounded harmonic offsets to quantized pitch bins.

1. For a positive frequency f, reference r and bin width w cents, retain the unrounded coordinate x = 1200 × log2(f/r) / w. Use a zero-based grid with ties rounded upward.
2. For positive integer harmonic h compute d = 1200 × log2(h) / w. Compare floor(x + d + 0.5) with floor(x + 0.5) + floor(d + 0.5). Check bounds before looking up either index.
3. When the original frequency is available, map the harmonic directly. If only a quantized center is available, record the uncertainty and evaluate sensitivity to adjacent bins.

## Check

For w = 100, x = 3.49 and h = 3, the offset is about 19.01955. The true sum rounds to 23 while separate rounding gives 22. An octave has an exact offset of 12.

## Watch for

Clamping out-of-band partials into the last bin creates false support. Track those omissions separately from rounding differences.

## Deliver

Return discrepant indices, affected harmonic weights and any change in the winning fundamental.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8 · PDF 502–502. The workflow and example are independent applications.

Keywords — harmonic bin error | cents rounding | log frequency trajectory
