---
name: fmp-autocorrelation-tempogram
description: "Recover recurring event spacings when a tempo estimate needs direct evidence from repeated delays."
---

# Estimate periodicity from lags

Recover recurring event spacings when a tempo estimate needs direct evidence from repeated delays.

1. Window the novelty sequence locally. Multiply overlapping pairs at each positive lag and sum them, avoiding wraparound at the window boundaries.
2. For rectangular windows, compare raw sums with sums divided by the overlap length. Exclude very short overlaps and the zero lag energy peak.
3. Map lag in frames to BPM as sixty times the novelty rate divided by lag. Interpolate onto an increasing tempo axis and retain longer lag multiples for inspection.

## Check

At 100 Hz, four unit impulses at frames 0, 50, 100 and 150 yield raw sums 3 at lag 50 and 2 at lag 100, corresponding to 120 and 60 BPM.

## Watch for

Uniform lag steps produce unequal BPM steps. Inspect interpolation at the fastest rates.

## Deliver

Return lag support, normalization and alternative tempo ridges.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.2.3 · PDF 345–348. The procedure and check are independent applications.

Keywords — lag to BPM conversion | local autocorrelation tempogram | tempo subharmonics
