---
name: fmp-octave-clock
description: "Plan a multirate constant-Q analysis so downsampled octaves still describe the same source instants."
---

# Keep octave bands on a shared time grid

Plan a multirate constant-Q analysis so downsampled octaves still describe the same source instants.

1. For octave index j starting at zero, divide source rate by 2 raised to j. For successive lower octaves scale target centers by the same factor. Decimation itself preserves the physical frequency of an in-band component. Check the top band edge and filter transition against the local Nyquist frequency. Low-pass before each decimation.
2. Express the desired hop in source samples. Divide by the same factor to get each local hop. When the quotient is fractional, map absolute frame positions by rounding individually or resample features to a shared time base.
3. Map each local window center to the source grid. Account for decimator phase, cumulative filter delay and padding exactly once. Verify with a broadband impulse at a known source index.

## Check

At 48 kHz a hop of 480 source samples gives 10 ms. After two halvings, a 120-sample hop at 12 kHz preserves that interval. Keeping 480 samples would give 40 ms.

## Watch for

Equal frame spacing does not ensure equal origins. Delays from successive filters must be converted to a shared unit before addition.

## Deliver

Return per-octave rates, passbands, hops, delay corrections and measured alignment errors.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.4.1 · PDF 179–180. Independent application and example.

Keywords — octave decimation | constant Q transform | multirate alignment | filter bank timing
