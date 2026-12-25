---
name: fmp-median-span
description: "Convert required physical spans to odd HPSS kernel lengths."
---

# Size directional median filters in physical units

Convert required physical spans to odd HPSS kernel lengths.

1. Measure between outer centers. Frame spacing equals hop samples divided by sample rate. Bin spacing equals sample rate divided by FFT length.
2. Divide span by spacing, round up, add one center and advance to odd if even.
3. Verify the next smaller odd length falls short. Test the median with two intensity levels.

## Check

At 10 ms spacing, 35 ms needs five centers. At 25 Hz spacing, 120 Hz needs seven bins. Three bright cells dominate five but lose among seven.

## Watch for

Zero padding changes spacing without improving resolving power.

## Deliver

Give both lengths, realized spans and padding policy.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8 · PDF 501–501. Chapter exercises inform this independent application.

Keywords — median filter duration | HPSS kernel width Hz | median majority
