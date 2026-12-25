---
name: fmp-melody-mask
description: "Estimate melody and accompaniment components from an existing voiced fundamental frequency contour."
---

# Separate a tracked melodic voice

Estimate melody and accompaniment components from an existing voiced fundamental frequency contour.

1. Align the contour to spectral frame centers. For each voiced frame project integer multiples of the estimated fundamental up to the highest represented frequency.
2. Mark bins within a chosen tolerance of each multiple. Combine overlapping regions by union and keep the melody mask empty on unvoiced frames.
3. Apply this mask and its complement to the complex mixture. Invert both on identical grids and inspect accompaniment leakage at crossing partials.

## Check

At 200 Hz fundamental and 10 Hz bin spacing, a tolerance of one bin includes bins 39 through 41 around the second harmonic. Bin 42 stays in the accompaniment. An unvoiced frame sends all bins there.

## Watch for

Unpitched consonants fall outside harmonic bands. Label the output as an estimate and inspect these residuals separately.

## Deliver

Report contour coverage, tolerance, leakage examples and summed reconstruction error.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.2.3.3 · PDF 470–471. The procedure and check are independent applications.

Keywords — F0 harmonic mask | melody accompaniment separation | lead voice isolation
