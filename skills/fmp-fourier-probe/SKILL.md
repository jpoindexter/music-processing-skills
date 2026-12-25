---
name: fmp-fourier-probe
description: "Test whether a candidate frequency is present despite an unknown initial phase."
---

# Check a single frequency

Test whether a candidate frequency is present despite an unknown initial phase.

1. Fix the candidate frequency, rate, start time and observation span. Compare it with neighboring candidates on exactly the same samples.
2. Compute dot products against cosine and sine references at that frequency. Combine them as a complex coefficient using the documented transform sign. Inspect magnitude rather than the cosine score alone.
3. For a rectangular whole-cycle frame away from DC and Nyquist, divide twice the magnitude by the sample count for a real sinusoid. State when leakage invalidates that estimate.

## Check

For [0,1,0,−1] at one cycle in four samples, the cosine projection vanishes while the sine projection is 2. Combined amplitude is 1.

## Watch for

Two close frequencies can both fit a short window. Compare a longer observation before declaring a unique component.

## Deliver

Give the frequency, projections, scale, nearest alternative and remaining uncertainty.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.1.1 · PDF 67–73. The procedure and check are independent applications.

Keywords — quadrature pair | sinusoidal projection | single frequency | phase independent detection
