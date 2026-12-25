---
name: fmp-calibrate-tuning
description: "Use when stable spectral peaks consistently straddle neighboring pitch bands across a recording."
---

# Correct fractional tuning offsets

Use when stable spectral peaks consistently straddle neighboring pitch bands across a recording.

1. Select well-resolved stable peaks from several regions. Convert each positive frequency to cents relative to the nominal reference using 1200 times the base-two logarithm of their ratio.
2. Wrap residuals modulo 100 cents into a centered interval. Estimate a dominant circular offset, checking agreement across regions before accepting one correction.
3. Multiply the nominal reference by 2 raised to the offset divided by 1200. Rebuild the frequency band edges and check residuals on held-out peaks.

## Check

A 445 Hz calibration peak against 440 Hz implies about +19.56 cents. Its 890 Hz octave gives the same residual. Both should approach zero against the corrected grid.

## Watch for

Mixed tunings can cancel in a pooled estimate. Inspect the distribution and split stable regions or mark uncertainty.

## Deliver

Report offset in cents, updated reference frequency, disagreement between regions and held-out residuals.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.1.2.1 · PDF 152–153. The procedure and check are independent applications.

Keywords — tuning deviation | fractional semitone offset | detuned chromagram
