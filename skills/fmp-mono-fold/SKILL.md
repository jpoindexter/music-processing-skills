---
name: fmp-mono-fold
description: "Predict whether stereo-to-mono folding hides energy during feature extraction."
---

# Diagnose cancellation in a downmix

Predict whether stereo-to-mono folding hides energy during feature extraction.

1. Verify channels have matching timing and units. State the mixing coefficients. Record per-channel energy before any averaging.
2. Compare the energy of their sum with the sum of their energies. Preserve the cross term when signals are correlated. Check several short windows instead of a track-wide average alone.
3. If an event disappears only on the mono branch, compare per-channel features or aggregate nonnegative magnitudes. Keep analysis changes separate from the audible mix.

## Check

Use channels [1,−1] and [−1,1]. Each has RMS 1 but the equal-weight average has RMS 0. Identical channels keep RMS 1.

## Watch for

Opposite polarity in one window does not justify reversing a full channel. Check latency and frequency dependence.

## Deliver

Return channels, coefficients, cancellation windows and an analysis fallback.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.2.1 · PDF 83–85. The procedure and check are independent applications.

Keywords — phase cancellation | mono fold down | channel averaging | polarity
