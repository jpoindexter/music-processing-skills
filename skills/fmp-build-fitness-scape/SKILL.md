---
name: fmp-build-fitness-scape
description: "Use when a single winning thumbnail conceals competing shorter patterns or longer repeated sections."
---

# Inspect repetition across excerpt lengths

Use when a single winning thumbnail conceals competing shorter patterns or longer repeated sections.

1. Enumerate half-open frame intervals within the allowed length range. Estimate the search size first and disclose any restricted grid used for a long input.
2. Index each interval by its length and the midpoint of its two boundaries. Keep half-frame centers exact. Store the repetition fitness and a pointer back to the underlying matched intervals.
3. Compare local maxima across length bands. Group candidates supported by the same occurrences and inspect nested alternatives before applying a duration preference.

## Check

Four frames yield ten nonempty intervals. Lengths 2 and 3 alone yield five. Interval [1,4) maps to center 2.5 and length 3, reconstructing the same boundaries.

## Watch for

Rounding centers can move a recovered excerpt. Store doubled centers as integers when needed.

## Deliver

Return the scored grid, tested lengths, local maxima and corresponding occurrence families.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.3.2 · PDF 227–228. The procedure and check are independent applications.

Keywords — fitness scape plot | excerpt length sweep | thumbnail duration constraints
