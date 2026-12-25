---
name: fmp-propagation-delay
description: "Estimate the contribution of unequal speaker distances when comparing a microphone capture with direct digital timing."
---

# Separate acoustic delay from transport timing

Estimate the contribution of unequal speaker distances when comparing a microphone capture with direct digital timing.

1. Draw the actual sound paths to the listening or measurement position. Use a stated speed of sound estimate for the medium and conditions.
2. Subtract the reference path length from the comparison path. Divide by propagation speed and convert to milliseconds and fractional samples using the capture rate.
3. Compare that signed prediction with a simultaneous direct capture and a second microphone position. Keep device buffering, processing and room reflections as separate hypotheses.

## Check

At an assumed 343 m/s, a path 1.715 m longer adds 5 ms or 240 samples at 48 kHz. Two decks sharing one speaker path acquire the same acoustic delay.

## Watch for

A common latency cannot explain relative deck timing. Never shift the saved grid using a microphone distance estimate alone.

## Deliver

Return path assumptions, expected lag, measured residual and the next discriminating check.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1 · PDF 62–62. Chapter exercises inform this independent application.

Keywords — speaker distance | sound propagation | microphone latency | acoustic delay
