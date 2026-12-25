---
name: fmp-phase-onsets
description: "Test whether disruptions of stable phase advance reveal attacks with little magnitude change."
---

# Detect phase instability

Test whether disruptions of stable phase advance reveal attacks with little magnitude change.

1. Extract phase from successive complex spectra using a fixed hop and one phase convention. Convert radians to turns before using a unit wrap interval.
2. For each bin, subtract consecutive phase advances. Wrap the second difference into the interval from negative half a turn up to positive half a turn.
3. Sum absolute wrapped deviations over reliable bins. Compare with a magnitude gated version and mark the two startup frames that lack history.

## Check

Phases 0.85, 0.95 and 0.05 turns yield zero wrapped deviation. Replacing the last value with 0.25 gives a deviation of 0.2 turns.

## Watch for

Near zero magnitude, phase may fluctuate arbitrarily. Flag noisy bins and compare the curve before and after gating.

## Deliver

Return the phase convention, reliability rule and instability peaks.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.1.3 · PDF 337–339. The procedure and check are independent applications.

Keywords — phase deviation onset | wrapped second difference | phase acceleration novelty
