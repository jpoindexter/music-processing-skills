---
name: fmp-fingerprint-offset
description: "Recover a recording offset from sparse peak maps when the excerpt start is unknown."
---

# Locate an excerpt by peak overlap

Recover a recording offset from sparse peak maps when the excerpt start is unknown.

1. Express both maps on the same grid, preserving the excerpt origin even if its first landmark occurs later.
2. For each feasible integer shift add that shift to every query frame. Count distinct shifted coordinates present in the reference, keeping frequency bins unchanged.
3. Rank shifts by overlap and inspect competing maxima. Convert the winning shift to seconds using the hop and sample rate.

## Check

Query coordinates (1,7) and (5,9) against (2,7), (12,7) and (16,9) give two hits at shift 11 and one at shift 1. At 20 ms per hop the winner is 220 ms.

## Watch for

A repeated passage can tie the best offset. Retain both locations pending independent evidence.

## Deliver

Give best offsets, hit fractions and separation from the next peak.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.1.2.2 · PDF 385–386. The procedure and check are independent applications.

Keywords — constellation shift search | clip offset overlap | peak alignment baseline
