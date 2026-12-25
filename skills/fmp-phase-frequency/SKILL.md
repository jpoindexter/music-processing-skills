---
name: fmp-phase-frequency
description: "Estimate a dominant partial between Fourier bins from the phase advance across adjacent frames."
---

# Refine bin frequencies from phase

Estimate a dominant partial between Fourier bins from the phase advance across adjacent frames.

1. Use a frame-local Fourier convention, express phase in cycles and compute the hop duration in seconds. Ignore unreliable coefficients near silence.
2. Predict phase by adding bin center frequency times hop duration to the previous phase. Subtract the prediction from the observed phase and wrap the difference into a half cycle on either side of zero.
3. Divide the wrapped residual by hop duration and add it to the bin center. Reject estimates outside the usable band.

## Check

At 200 Hz with a 0.01 second hop and phases 0.95 then 0.02 cycles, the residual is positive 0.07 cycles. Expect 207 Hz.

## Watch for

Offsets reaching half a cycle per hop are ambiguous. Shorten the hop or select a closer dominant bin.

## Deliver

Return refined frequencies, phase convention, reliability mask and unambiguous offset range.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.2.1 · PDF 456–461. The procedure and check are independent applications.

Keywords — instantaneous frequency estimation | phase prediction residual | sub bin frequency
