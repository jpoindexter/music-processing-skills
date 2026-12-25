---
name: fmp-tempo-slope-grid
description: "Use when repetition matching misses speed changes between tested path slopes."
---

# Choose a logarithmic grid of tempo ratios

Use when repetition matching misses speed changes between tested path slopes.

1. Express slope as column frames per row frame and convert relative speeds using the feature rates. Require positive ordered bounds a and b and at least two grid points for a nonzero span.
2. For K points compute the multiplier (b/a) raised to 1/(K−1). Start at a and multiply until the last point b. If equal-tempo matches are required include their exact slope.
3. Compare adjacent slopes over the longest filter support. Check whether rounding gives duplicate paths or whether gaps exceed the allowed column error. For symmetric comparisons include inverse slopes.

## Check

Bounds 0.64 and 1.5625 with five points yield 0.64, 0.8, 1, 1.25 and 1.5625. Opposite pairs multiply to one.

## Watch for

Swapping axes inverts a slope. A uniform spacing in ordinary ratio units overrepresents one direction on a logarithmic scale.

## Deliver

Return the grid, axis convention, inverse coverage and worst observed path gap.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4 · PDF 259–259. Independent application and numerical check.

Keywords — logarithmic tempo ratios | slope grid | tempo sampling
