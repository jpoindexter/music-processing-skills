---
name: fmp-masked-reconstruction
description: "Diagnose inverse transform artifacts or unexpected spectral energy appearing after a masked signal is resynthesized."
---

# Audit masked spectral reconstruction

Diagnose inverse transform artifacts or unexpected spectral energy appearing after a masked signal is resynthesized.

1. Inverse transform each frame and overlap at the original hop. Divide by the sum of shifted analysis and synthesis window products. Verify positive coverage over the retained interval.
2. Test an unmodified transform first, including edge impulses. Match padding, length, transform scaling and real signal symmetry before applying edits.
3. Resynthesize complementary masked transforms and compare their sum to the input. Separately reanalyze individual outputs and measure deviations from requested coefficients.

## Check

Two overlapping rectangular frames of length 2 at hop 1 with inverse frame values [2,2] and [0,0] must yield [2,1,0]. Reanalysis gives [2,1] and [1,0], exposing inconsistent overlap.

## Watch for

An edited transform may describe contradictory samples. Inspect the overlap discrepancy before changing an otherwise accurate inverse.

## Deliver

Report coverage minimum, waveform errors, reanalysis discrepancy and edge policy.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.1.2.2 · PDF 447–451. The procedure and check are independent applications.

Keywords — modified STFT consistency | overlap add denominator | mask round trip
