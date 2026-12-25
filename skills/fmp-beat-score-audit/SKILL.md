---
name: fmp-beat-score-audit
description: "Test a beat tracker against every possible path on a tiny novelty sequence."
---

# Verify beat scores by exhaustive search

Test a beat tracker against every possible path on a tiny novelty sequence.

1. Enumerate each subset of frame indices in increasing order, including the empty subset. Expect two raised to the frame count distinct paths.
2. Sum selected novelty values. For each adjacent gap subtract the penalty weight times the squared base two logarithm of gap divided by target period. A singleton pays nothing.
3. Compare the largest score and every tied optimum with the returned traceback. Multiply novelty and weight by the same positive factor and repeat.

## Check

For novelty [2, 1, 2], period two and weight one, eight paths compete. Frames 1 and 3 score 4, while all three score 3. Doubling both inputs preserves the winner and doubles its score.

## Watch for

Scaling novelty alone changes the relative penalty. An empty path scores zero even with a positive weight.

## Deliver

Return score differences, tied paths and the scaling test result.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6 · PDF 376–377. The procedure and check are independent applications.

Keywords — beat score invariants | exhaustive beat path search | penalty weight scaling
