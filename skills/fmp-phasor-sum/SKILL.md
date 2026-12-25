---
name: fmp-phasor-sum
description: "Estimate the combined amplitude of two steady components at the same frequency with a known relative phase."
---

# Predict cancellation between coherent components

Estimate the combined amplitude of two steady components at the same frequency with a known relative phase.

1. Measure peak amplitudes a and b at one shared frequency and origin. Include any channel gains first. Account for a negative gain by adding half a cycle to its phase and using the absolute gain.
2. Use the phasor-sum lab or take the first component as the real axis. For phase difference d in cycles the sum has coordinates a + b cos(2πd) and b sin(2πd). Use their Euclidean length. Bound it between |a − b| and a + b.
3. Check zero, quarter and half a cycle separately. Compare predicted and measured amplitudes across adjacent windows. If the phase walks, investigate frequency difference or unstable timing.

## Check

With amplitudes 0.4 and 0.3, the sums for those three phase differences have magnitudes 0.7, 0.5 and 0.1. Equal amplitudes at a half cycle cancel completely.

## Watch for

Broadband signals need separate frequency measurements. The phase of an exact zero sum is undefined.

## Deliver

Return the combined amplitude, possible range, stability and any unsupported assumption about coherence.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.3.3.1 · PDF 103–104. Independent application and example.

Keywords — coherent addition | destructive interference | phasor sum | bass cancellation
