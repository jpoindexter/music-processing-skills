---
name: fmp-complex-onsets
description: "Distinguish rising attacks from decays and phase changes using complex spectral prediction."
---

# Separate attacks from spectral changes

Distinguish rising attacks from decays and phase changes using complex spectral prediction.

1. Predict each new coefficient by advancing the previous phase by its last observed increment and retaining the previous magnitude. Require two valid history frames.
2. Take the absolute value of the complex difference between prediction and observation. Keep the full residual to identify general changes.
3. Accumulate residuals separately for increasing and nonincreasing magnitudes. Inspect the latter for phase changes at constant level before interpreting peaks as releases.

## Check

A predicted coefficient of 2 on the real axis and an observation of negative 2 give residual 4 and rising score 0. An observation of 3 gives rising score 1.

## Watch for

Subtracting magnitudes first discards phase information. Verify with the equal magnitude reversal case.

## Deliver

Show full and rising curves with the events excluded by the gate.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.1.4 · PDF 339–340. The procedure and check are independent applications.

Keywords — complex domain prediction error | offset novelty separation | phasor residual
