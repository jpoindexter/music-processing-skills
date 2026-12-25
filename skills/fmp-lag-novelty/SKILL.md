---
name: fmp-lag-novelty
description: "Use when sections differ in where they recur while local timbre and harmony provide weak boundary cues."
---

# Detect changes in repeat relationships

Use when sections differ in where they recur while local timbre and harmony provide weak boundary cues.

1. Start with a repetition-enhanced similarity matrix of size N. For each zero-based column t, place its row r value at lag (r minus t) modulo N.
2. Check that a diagonal stripe at constant offset becomes a horizontal run. Compute the Euclidean distance between successive lag columns and associate it with the intervening boundary.
3. Pick separated peaks and trace the changed lag bins back to original frame pairs. Inspect whether several repeat relationships begin or end together.

## Check

For N equal to 8, cells (5,2) and (6,3) occupy lag 3 in adjacent columns. Identical lag profiles give zero distance. Losing one unit entry gives distance 1.

## Watch for

Wrapped negative offsets can resemble future matches. Recover the original row before interpreting direction.

## Deliver

List change times, peak magnitudes, contributing offsets and supporting recurrence intervals.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.4.2 · PDF 237–240. The procedure and check are independent applications.

Keywords — circular time lag matrix | structure feature novelty | recurrence boundary
