---
name: fmp-smooth-ssm-paths
description: "Use when repeated sections form broken or slanted stripes because their tempos differ."
---

# Connect fragmented repetition paths

Use when repeated sections form broken or slanted stripes because their tempos differ.

1. Choose a support length in frames smaller than the shortest intended repeat. Sample plausible positive tempo ratios on a logarithmic grid, including unity and reciprocal slopes.
2. At each starting cell advance one row per step and round the cumulative column offset for each slope. Average over equal support, testing forward and backward directions separately.
3. Keep the largest valid average and its slope. Compare the result against a unity-only filter, inspecting both ends of each recovered path and checking reflected paths.

## Check

In a zero matrix put ones at (0,0), (1,2) and (2,4). From the origin, a three-cell forward average gives 1 at slope 2 and one third at slope 1.

## Watch for

Short edge fragments can win by accident. Require full support or report reduced support separately.

## Deliver

Return enhanced similarities, winning directions, tempo ratios and support lengths.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.2.2.2 · PDF 211–215. The procedure and check are independent applications.

Keywords — tempo adaptive path smoothing | diagonal SSM filter | relative tempo slopes
