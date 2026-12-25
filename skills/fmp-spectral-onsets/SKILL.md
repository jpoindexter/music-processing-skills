---
name: fmp-spectral-onsets
description: "Find weak new components when a concurrent decay masks the change in broadband energy."
---

# Expose masked attacks with flux

Find weak new components when a concurrent decay masks the change in broadband energy.

1. Compute short time Fourier magnitudes on a fixed hop. Compare raw magnitudes with logarithmically compressed values to reveal weak upper bands.
2. Subtract each preceding spectrum and discard negative changes independently per bin. Sum within frequency bands and test explicit band weights before combining.
3. Subtract a moving local average from the combined curve and clip negative residuals. Preserve the original flux for inspecting attacks suppressed by this baseline.

## Check

For raw bins moving from [8, 1] to [5, 4], total magnitude stays at 9 but positive flux is 3. Doubling the second bin weight yields 6 before baseline removal.

## Watch for

Rectifying after summation loses the event. Inspect individual band contributions when flux appears flat.

## Deliver

Report band edges, weights and surviving onset peaks.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.1.2 · PDF 333–336. The procedure and check are independent applications.

Keywords — positive spectral flux | bandwise novelty weighting | masked onset recovery
