---
name: fmp-score-thumbnail
description: "Use when selecting a representative excerpt from candidates with different lengths and known repeat families."
---

# Rank excerpts by repetition and coverage

Use when selecting a representative excerpt from candidates with different lengths and known repeat families.

1. Require unit self-similarity, scores bounded above by one and disjoint repeat intervals. Count matched path cells separately from frames covered by the intervals.
2. Subtract the candidate length from the total family score and divide by total matched cells. Subtract the same length from covered frames and divide by the recording length.
3. Combine these two quantities by their harmonic mean, assigning zero when both vanish. Compare rankings after applying the requested duration bounds.

## Check

For 20 frames, a four-frame candidate with three perfect four-cell matches including itself scores 8/12 for similarity and 8/20 for coverage. Fitness is 0.5. A self-only candidate scores zero.

## Watch for

A warped path can skip frames. Counting path cells as coverage distorts ranking, so measure interval lengths independently.

## Deliver

List candidate intervals, both normalized terms, fitness and supporting repeat locations.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.3.1.3 · PDF 225–227. The procedure and check are independent applications.

Keywords — audio thumbnail fitness | normalized repetition coverage | self match correction
