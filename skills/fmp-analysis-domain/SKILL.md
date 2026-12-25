---
name: fmp-analysis-domain
description: "Choose between a whole recording spectrum, sliding analysis and periodic modeling."
---

# Select a Fourier analysis domain

Choose between a whole recording spectrum, sliding analysis and periodic modeling.

1. Start from the desired output. For repeating steady cycles test a Fourier series model. For the overall content of a finite recording choose a whole-span spectrum. For changes over time retain window timestamps.
2. Check stationarity by comparing the first and last equal-length intervals. Use a common spectral scale and avoid changing the normalization between intervals.
3. Design a counterexample that preserves aggregate energy but moves an event. Verify the proposed output still carries the distinction needed by the downstream task.

## Check

A unit impulse at sample 10 and another experiment at sample 80 in a 128-sample record have identical unwindowed DFT magnitudes. Their 16-sample nonoverlapping block energies peak in different blocks.

## Watch for

An FFT is a way to compute a DFT. Using it inside a sliding transform is compatible with time-local analysis.

## Deliver

Return a choice, the intended observation, the lost information and a discriminating check.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.1.4 · PDF 73–82. The procedure and check are independent applications.

Keywords — global spectrum | local spectrum | STFT vs FFT | time localization
