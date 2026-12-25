---
name: fmp-spectral-shifts
description: "Predict how delay or modulation changes a Fourier comparison."
---

# Separate delay from frequency translation

Predict how delay or modulation changes a Fourier comparison.

1. State the transform convention. For a negative-exponent forward transform, delaying by t seconds adds a phase of −2πft at frequency f.
2. Compare magnitudes and reliable-bin phase differences. For finite frames, separate a circular shift from a crop with changed boundary samples.
3. Contrast with multiplication by a complex exponential, which translates spectral support. Real cosine modulation produces two shifted copies with half weights.

## Check

A circular delay of 1 ms produces a −90 degree change at 250 Hz with unchanged magnitude. A +100 Hz complex modulation instead relocates that component to 350 Hz.

## Watch for

Wrapped phases alone admit multiple delays. Use timing anchors or a justified unwrap and inspect residuals.

## Deliver

Report the supported transformation, sign convention and boundary effects.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.3.3.3 · PDF 105–107. The procedure and check are independent applications.

Keywords — time shift | phase slope | modulation | frequency shift | translation
