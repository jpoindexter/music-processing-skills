---
name: fmp-chord-compression-sweep
description: "Test whether the optimal chroma compression changes when swapping chord recognizers."
---

# Select compression for a chord recognizer

Test whether the optimal chroma compression changes when swapping chord recognizers.

1. Group related recordings before assigning train, validation and final holdout sets. Freeze annotation masks, time grid, gain convention and vocabulary.
2. Cross each decoder with a linear baseline and several log compression strengths. Rebuild features and refit learned components for every setting using training material only. Keep all other choices fixed.
3. Compare paired per-recording validation scores, checking quiet and dense regions separately. Pick a setting per model before evaluating the chosen configurations once on held-out material.

## Check

With validation scores 0.62 and 0.71 for a fixed template and 0.76 and 0.73 for a learned model, compression changes their scores by +0.09 and −0.03. One shared setting sacrifices performance for one of them.

## Watch for

Changing both gain handling and compression obscures the attribution. Selecting the best held-out result would bias the estimate.

## Deliver

Return a decoder by compression score table, per-track differences, selected settings and final evaluation coverage.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.2.4.3 · PDF 294–296. The procedure and check are independent applications.

Keywords — chroma compression sweep | decoder comparison | chord model selection
