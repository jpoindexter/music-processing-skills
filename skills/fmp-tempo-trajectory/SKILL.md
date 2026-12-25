---
name: fmp-tempo-trajectory
description: "Choose between a single recording tempo and a changing trajectory when periodicity measures disagree."
---

# Reconcile competing tempo estimates

Choose between a single recording tempo and a changing trajectory when periodicity measures disagree.

1. Align Fourier and autocorrelation estimates to common times and BPM bins. Normalize each supported column separately and flag windows without meaningful evidence.
2. Inspect agreements by multiplying matched normalized scores. Check whether a Fourier harmonic or a longer autocorrelation lag explains competing maxima.
3. For stable passages summarize supported rates with a weighted histogram. For varying passages accumulate local scores along paths penalized for abrupt changes in log tempo and backtrack the best path.

## Check

At candidate rates 90 and 180, Fourier scores [0.8, 1] and lag scores [1, 0.2] yield products [0.8, 0.2], favoring 90.

## Watch for

Strong continuity can hide a genuine tempo switch. Compare the path against independent maxima around transitions.

## Deliver

Report the chosen representation, disagreements and low support intervals.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.2.3 · PDF 347–349. The procedure and check are independent applications.

Keywords — Fourier autocorrelation fusion | tempo ridge continuity | global versus local BPM
