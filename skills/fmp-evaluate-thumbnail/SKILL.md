---
name: fmp-evaluate-thumbnail
description: "Use when any one of several annotated occurrences is an acceptable thumbnail."
---

# Evaluate a representative excerpt against alternatives

Use when any one of several annotated occurrences is an acceptable thumbnail.

1. Express the proposed excerpt and every acceptable occurrence as nonempty half-open intervals in the same units. Keep alternatives separate even when they share a label.
2. For each reference compute the positive overlap length, using zero for disjoint intervals. Divide twice the overlap by the sum of the two durations and retain the highest score.
3. Inspect the winning pair for missing material, excess context or confusion with a different family. Record ties and distinguish a fragment from a larger enclosing section.

## Check

With references [0,8) and [20,28), proposal [22,26) scores 0 and 8/12 respectively. The best score is two thirds. Proposal [20,28) scores 1.

## Watch for

Pooling all acceptable occurrences penalizes a correct single excerpt. Compare individually before selecting the maximum.

## Deliver

Return every overlap score, the winning interval, endpoint offsets and likely error type.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.5.5 · PDF 246–249. The procedure and check are independent applications.

Keywords — thumbnail overlap F1 | best reference occurrence | excerpt oversegmentation
