---
name: fmp-chord-tuning
description: "Check whether a consistent pitch offset across a recording is degrading chord classification."
---

# Correct a chord tuning offset

Check whether a consistent pitch offset across a recording is degrading chord classification.

1. Collect prominent stable peaks from several voiced regions before folding octaves. Compute cent deviations from the nearest grid center and wrap them modulo 100.
2. Estimate a common deviation by a circular mean, treating 100 cents as one turn. Inspect concentration and compare the estimate across regions.
3. Shift the analysis grid by the estimated amount and regenerate chroma from the original spectral measurements. Compare label margins and reference agreement on unchanged frames.

## Check

Equal votes at positive 49 and negative 49 cents should center at the half semitone boundary, equivalent to positive or negative 50 cents, far from zero.

## Watch for

A dispersed or drifting distribution undermines a single offset. Retain the uncorrected baseline and test local estimates.

## Deliver

Report offsets, stability and the measured effect of rebinning.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.2.3.3 · PDF 287–289. The procedure and check are independent applications.

Keywords — detuned chord chroma | semitone bin offset | tuning drift audit
