---
name: fmp-onset-fusion
description: "Combine novelty curves for soft and percussive attacks while separating timing errors from changes in sensitivity."
---

# Combine complementary onset detectors

Combine novelty curves for soft and percussive attacks while separating timing errors from changes in sensitivity.

1. Select complementary cues such as spectral flux and phase deviation. Map each frame to the same time origin and compensate for measured detector delay using isolated calibration events. Keep a validity mask for unreliable phase.
2. Scale each curve using a fixed positive reference from development data and clip extreme values. Combine aligned samples by weighted mean over valid cues. Mark samples with no valid support as unknown.
3. Pick peaks once after fusion. Compare each detector and the combination on separate recordings, measuring missed and extra attacks plus signed delay for soft and sharp events separately.

## Check

With weights 3 and 1 and aligned normalized values 0.2 and 1, the combined strength is 0.4. If the second cue is invalid, the first alone gives 0.2.

## Watch for

Uncompensated latency can split a single onset into two. Renormalizing weights across missing cues changes score distributions, so inspect dropout regions separately.

## Deliver

Return offsets, scaling constants, weights, missing support and event-level differences relative to each individual detector.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.4.1 · PDF 367–367. The procedure and check are independent applications.

Keywords — onset detector fusion | soft attacks | novelty curve combination
