---
name: fmp-period-from-wave
description: "Check a local pitch estimate by measuring repeated waveform landmarks in samples."
---

# Estimate pitch from cycle spacing

Check a local pitch estimate by measuring repeated waveform landmarks in samples.

1. Select a stable interval and mark several occurrences of the same phase landmark. Verify the intervening waveform shapes agree, including slope and polarity.
2. Divide the elapsed sample count between the first and last mark by the number of intervals. Divide the sample rate by this period to estimate frequency.
3. Compare periods estimated separately from the early and late marks. Repeat with twice the spacing to test for alternating cycles.

## Check

Four equivalent crossings at samples 40, 280, 520 and 760 span three cycles. At 48 kHz the estimate is 200 Hz. Counting four intervals would give the wrong pitch.

## Watch for

Zero crossings from different partials can inflate the count. Decline to assign a single fundamental to a mixture without consistent cycle evidence.

## Deliver

Return marked positions, interval count, period, frequency and unresolved octave alternatives.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1 · PDF 62–63. Chapter exercises inform this independent application.

Keywords — cycle spacing | zero crossings | fundamental period | waveform pitch
