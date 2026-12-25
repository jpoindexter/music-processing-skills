---
name: fmp-energy-duration
description: "Distinguish a change in duration from a change in average signal strength when comparing analysis windows."
---

# Compare energy across unequal excerpts

Distinguish a change in duration from a change in average signal strength when comparing analysis windows.

1. Choose equal physical units and channel conventions. For finite discrete input sum squared magnitudes to obtain energy and divide by the sample count for mean square. Record the sample rate before comparing durations.
2. Compare total energy, duration and RMS separately. If comparing physical time integrals across sample rates, multiply each discrete sum by its own sample interval. Exclude any artificial padding from the duration of the observed excerpt.
3. Append a copy of a window, then append equally long silence instead. Check which quantity changes in each case. For indefinitely repeating nonzero input, report a cycle average rather than extrapolating a finite energy.

## Check

The samples [1,−1] have energy 2 and RMS 1. Repeating them gives energy 4 and RMS 1. Appending two zeros instead gives energy 2 and RMS about 0.707.

## Watch for

RMS over a padded FFT frame can appear lower even when every original sample is identical. RMS alone is not perceived loudness.

## Deliver

Report valid length, rate, duration, energy, RMS and which quantity the downstream comparison needs.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.2.3.4 · PDF 90–92. Independent application and example.

Keywords — energy versus power | unequal durations | RMS normalization | padding bias
