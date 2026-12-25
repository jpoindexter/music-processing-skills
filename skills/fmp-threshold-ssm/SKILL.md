---
name: fmp-threshold-ssm
description: "Use when dense background similarity overwhelms repeat detection or weak links let paths cross unrelated regions."
---

# Suppress weak similarity links

Use when dense background similarity overwhelms repeat detection or weak links let paths cross unrelated regions.

1. Decide whether to retain calibrated scores above a fixed cutoff, a global fraction of cells or links strong in both their own row and column. Specify tie handling and whether the diagonal participates.
2. Store a separate keep mask. For path scoring, rescale retained scores over a declared range and assign rejected cells a negative penalty. For binary analysis emit the mask itself.
3. Compare retained density by section, check symmetry and inspect known weak repetitions before increasing the penalty.

## Check

Using an inclusive cutoff of 0.6 on scores 0.2, 0.6, 0.8 and 1 retains three. Mapping [0.6,1] to [0,1] with rejection penalty −1 gives −1, 0, 0.5 and 1.

## Watch for

A retained minimum may map to zero. Use the saved mask to distinguish it from rejection.

## Deliver

Record cutoff, rescaling, penalties, retained fractions and any lost reference paths.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.2.2.4 · PDF 217–219. The procedure and check are independent applications.

Keywords — SSM relative threshold | mutual row column threshold | similarity penalty
