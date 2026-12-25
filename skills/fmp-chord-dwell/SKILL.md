---
name: fmp-chord-dwell
description: "Translate a desired mean chord duration into a Markov self transition at a specified feature rate."
---

# Calibrate chord dwell time

Translate a desired mean chord duration into a Markov self transition at a specified feature rate.

1. Count a state entry as frame one. For constant stay probability p, a run ending after d frames has probability p raised to d minus one, multiplied by one minus p.
2. Multiply target seconds by frames per second. Require a mean of at least one frame. Set p to one minus the reciprocal of that mean.
3. Allocate the remaining probability among exits in their original proportions. Check row sums and compare predicted run lengths with held out annotations.

## Check

A 400 ms mean at 10 Hz implies p = 0.75. Exactly two frames have probability 0.1875. At 20 Hz the same mean needs p = 0.875.

## Watch for

A fully absorbing row has infinite mean and supplies no exit proportions. Decoded durations also depend on emissions.

## Deliver

Return stay probability, exit distribution and expected seconds per state.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5 · PDF 326–326. The procedure and check are independent applications.

Keywords — Markov dwell time | geometric run length | chord persistence calibration
