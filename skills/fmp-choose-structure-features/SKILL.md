---
name: fmp-choose-structure-features
description: "Use when harmonic repetition, instrumentation changes and rhythmic shifts suggest different section boundaries."
---

# Choose evidence for structural segmentation

Use when harmonic repetition, instrumentation changes and rhythmic shifts suggest different section boundaries.

1. Define which changes matter and the shortest region worth preserving. Separate the need to locate cuts from the need to group recurring passages.
2. Run parallel comparisons on one time grid using chroma for harmony, spectral envelope features for timbre or tempo distributions for rhythmic changes. Keep feature scales comparable within each stream.
3. Mark examples where the intended property changes alone and where only a nuisance changes. Compare detections at two window sizes before selecting or combining evidence.

## Check

With constant harmonic vectors and a timbre vector switching between orthogonal unit directions at 8 seconds, adjacent cosine distances there should be 0 and 1 respectively.

## Watch for

Long windows can hide a brief transition. Recheck timing with a shorter window before rejecting the feature.

## Deliver

State the target property, temporal scale, chosen evidence and disagreements on control passages.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.1.3 · PDF 200–203. The procedure and check are independent applications.

Keywords — segmentation feature selection | structure granularity | timbre versus harmony
