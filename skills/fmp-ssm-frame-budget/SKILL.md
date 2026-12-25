---
name: fmp-ssm-frame-budget
description: "Use when reducing a large similarity matrix while retaining short section changes."
---

# Set a frame budget for self-similarity analysis

Use when reducing a large similarity matrix while retaining short section changes.

1. Compute the dense matrix cost as frame count squared times bytes per cell. Reserve memory separately for work arrays, feature vectors and alternative scales.
2. Choose a smoothing support in seconds that retains the shortest relevant passage. Smooth before decimation and keep the actual time center of each retained vector.
3. For a stride d retaining indices 0, d, 2d and so on, use the ceiling of frame count divided by d. Compare boundary offsets on brief known transitions against the original resolution.

## Check

At 10 feature frames per second, 300 seconds yields 3,000 frames and 36,000,000 bytes for a four-byte dense matrix. Stride 5 leaves 600 frames and 1,440,000 bytes with 0.5 s spacing.

## Watch for

Changing smoothing width and stride simultaneously obscures whether detail was lost to averaging or sampling. Vary one at a time.

## Deliver

Return memory estimates, support, stride, frame origin and observed timing errors.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.2.2.1 · PDF 209–210. Independent application and numerical check.

Keywords — SSM memory | feature downsampling | similarity matrix size
