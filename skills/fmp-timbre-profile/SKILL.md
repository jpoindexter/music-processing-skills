---
name: fmp-timbre-profile
description: "Compare attack, sustain and spectral character while controlling pitch and level."
---

# Compare timbre over time

Compare attack, sustain and spectral character while controlling pitch and level.

1. Select comparable events with similar pitch and an equivalent gain reference. Separate the onset, steady region and release with recorded boundaries.
2. Measure envelope rise time from consistent relative thresholds. Compare normalized partial energy within the same bandwidth using matched windows.
3. Repeat on another event. Report changes in envelope separately from harmonic distribution. Check whether the difference survives slight boundary shifts.

## Check

Two envelopes reach the same maximum after 5 ms and 40 ms. Peak normalization preserves their 35 ms rise-time difference if they share the same onset.

## Watch for

An analysis window longer than the attack can erase the timing distinction. Treat clipped or overlapping events as uncertain.

## Deliver

Return a per-region comparison with units, pitch control, repeatability and confounds.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.3.4 · PDF 52–55. The procedure and check are independent applications.

Keywords — timbre | ADSR | spectral envelope | attack decay
