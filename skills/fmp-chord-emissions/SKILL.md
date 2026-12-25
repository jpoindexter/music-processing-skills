---
name: fmp-chord-emissions
description: "Decide whether a chord sequence model should discretize chroma or score continuous observations directly."
---

# Choose chord emission models

Decide whether a chord sequence model should discretize chroma or score continuous observations directly.

1. Fit a codebook on training frames only. Assign each vector to its nearest representative and measure reconstruction distance for each chord class.
2. Estimate symbol frequencies conditional on each chord. In parallel, fit a continuous model using class means and regularized covariance matrices on the original features.
3. Hold priors and transitions fixed. Compare decoded agreement on the same unseen passages, stratified by quantization distance and class support.

## Check

For scalar representatives 0 and 1, observations 0.41 and 0.49 both map to 0 despite their difference. Their absolute reconstruction errors are 0.41 and 0.49.

## Watch for

Density values and discrete probabilities use different measures. Avoid ranking the models by their raw magnitudes.

## Deliver

Return class coverage, distortion and held out decoding differences.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.3.4.1 · PDF 312–313. The procedure and check are independent applications.

Keywords — chroma codebook quantization | Gaussian chord emissions | observation density calibration
