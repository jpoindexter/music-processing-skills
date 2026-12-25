---
name: fmp-fourier-tempogram
description: "Estimate changing periodicity while retaining the phase needed to reconstruct local pulses."
---

# Measure periodicity with Fourier analysis

Estimate changing periodicity while retaining the phase needed to reconstruct local pulses.

1. Use the novelty sampling rate and select a centered analysis window covering several periods of the slowest candidate. Record window length, hop and phase origin.
2. Convert each candidate BPM to hertz by dividing by 60. Sum windowed novelty against a negative rotating complex exponential at that frequency.
3. Store complex coefficients alongside their magnitudes. Compare several window durations to distinguish stable harmonic peaks from brief rate changes.

## Check

In a rectangular window of 400 frames at 100 Hz, unit impulses every 50 frames from frame 0 give unscaled magnitudes 8 at 120 and 240 BPM and 0 at 60 BPM.

## Watch for

A denser frequency grid cannot replace a longer observation. Mark uncertain intervals near abrupt changes.

## Deliver

Report magnitude ridges, phase convention and competing harmonics.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.2.2 · PDF 343–345. The procedure and check are independent applications.

Keywords — local Fourier tempogram | complex tempo coefficients | tempo harmonic peaks
