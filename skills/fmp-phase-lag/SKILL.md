---
name: fmp-phase-lag
description: "Resolve phase ambiguity with paired transforms at long hops."
---

# Decouple phase measurement from frame spacing

Resolve phase ambiguity with paired transforms at long hops.

1. Duplicate each reporting frame one sample later using identical windows and frame-local phase conventions.
2. Subtract expected bin advance from observed phase change in cycles. Wrap within half a cycle of zero. Multiply by sample rate for offset in hertz.
3. Compare reliable bins with densely sampled estimates. Exclude incomplete pairs.

## Check

At 48000 Hz a 480-sample lag wraps a 75 Hz offset to −25 Hz. One sample yields 0.0015625 cycles and recovers 75 Hz.

## Watch for

Short lags amplify phase measurement noise. Reject weak coefficients.

## Deliver

Report lag, transforms per frame and frequency error.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8 · PDF 502–502. Chapter exercises inform this independent application.

Keywords — paired STFT | instantaneous frequency lag | phase ambiguity
