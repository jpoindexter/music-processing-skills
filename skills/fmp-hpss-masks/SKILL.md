---
name: fmp-hpss-masks
description: "Turn directional spectral estimates into complementary masks while deciding how to handle ambiguous bins."
---

# Partition harmonic and percussive bins

Turn directional spectral estimates into complementary masks while deciding how to handle ambiguous bins.

1. Choose hard assignment for exclusive bins or proportional weighting for mixtures. For hard decisions give exact ties a single explicit owner.
2. For soft decisions divide sustained evidence by total sustained and transient evidence. Split zero evidence equally or reserve unsupported bins for an explicit residual.
3. Compute remaining weight by subtraction from one. Apply weights to the original complex coefficients and verify their sum before inverse transformation.

## Check

For evidence 6 and 2, proportional weights are 0.75 and 0.25. A complex coefficient 8 + 4i must split into 6 + 3i and 2 + i. Zero evidence must never produce a nonfinite value.

## Watch for

Complementary masks guarantee a sum, while coincident sounds may still leak into both outputs. Inspect isolated attacks and held tones separately.

## Deliver

State mask policy, ambiguous fraction and largest coefficient reconstruction error.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.1.1.2 · PDF 445–447. The procedure and check are independent applications.

Keywords — HPSS soft mask | binary spectral split | percussive residual margin
