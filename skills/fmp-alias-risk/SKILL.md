---
name: fmp-alias-risk
description: "Check whether a peak can be a sampling alias before changing a frequency detector."
---

# Find spectral folding

Check whether a peak can be a sampling alias before changing a frequency detector.

1. List the sample rate before and after each conversion and any anti-alias filtering. Inspect the source bandwidth before each reduction.
2. For real signals fold a candidate frequency into the positive half-band. Reduce it modulo the new rate and take the smaller distance to either end of that interval.
3. Compare the folded location to the suspicious peak with bin uncertainty. Test an alternative rate or a properly filtered reference offline.

## Check

At 24 kHz, a 15 kHz component folds to 9 kHz. At 32 kHz it remains 15 kHz. A genuine 9 kHz component remains 9 kHz at both rates.

## Watch for

One sampled spectrum cannot distinguish all possible originals. Avoid claiming a cause from the matching location alone.

## Deliver

Return rates, predicted locations, filter assumptions and the discriminating observation.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.3.4.1 · PDF 107–110. The procedure and check are independent applications.

Keywords — aliasing | Nyquist | anti alias | downsampling | spectral folding
