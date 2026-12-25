---
name: fmp-shared-event-order
description: "Use when extra or missing event tokens would make forced one-to-one alignment misleading."
---

# Recover shared events with a longest common subsequence

Use when extra or missing event tokens would make forced one-to-one alignment misleading.

1. Define token equality before comparing ordered lists. Initialize the empty-prefix row and column to zero.
2. At equal tokens extend the diagonal prefix by one. Otherwise copy the larger prefix above or to the left. Keep ties if alternative assignments matter.
3. Trace back to obtain increasing index pairs. Report matched fractions separately for each input. Examine elapsed time across skipped tokens before using pairs as anchors.

## Check

Lists [7,2,4,6] and [7,8,4,6,3] share [7,4,6] in order. Their matched fractions are 3/4 and 3/5.

## Watch for

Repeated tokens can support different equally long solutions. Gaps may be arbitrarily long even with high coverage.

## Deliver

Return the matched indices, unmatched spans, fractions and ambiguous anchors.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.4.2 · PDF 181–181. Independent application and numerical check.

Keywords — longest common subsequence | LCS | ordered event matching
