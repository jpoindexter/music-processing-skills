---
name: fmp-frame-coverage
description: "Check a short-time analysis buffer for uncovered samples and unintended trailing padding."
---

# Count analysis frames and expose missing tails

Check a short-time analysis buffer for uncovered samples and unintended trailing padding.

1. Record clip length L, physical window length W, positive hop H and left and right padding in samples. Keep FFT zero extension out of the physical window length.
2. For full frames only, count zero if padded length P is shorter than W. Otherwise count 1 + floor((P − W)/H). Convert each start back to the original clock by subtracting left padding.
3. Intersect frame spans with [0,L), then take their union. Compare uncovered samples with the intended tail policy. Inspect gaps between frames when H exceeds W, and check window weights if the first or last sample must be detectable.

## Check

With L=11, W=4 and H=3, full frames start at 0, 3 and 6. Index 10 is missed. Two trailing zeros admit a fourth frame starting at 9.

## Watch for

Coverage alone does not guarantee reconstruction. A window may give zero weight to a geometrically covered sample.

## Deliver

Return frame count, source ranges, uncovered intervals and the minimum padding needed for the proposed final start.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.5.3.1 · PDF 128–129. Independent application and example.

Keywords — STFT frame count | hop length | missing tail | window coverage
