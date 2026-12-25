---
name: fmp-find-transposed-repeats
description: "Use when separate returns of a section may each use a different transposition."
---

# Find repeats across local key changes

Use when separate returns of a section may each use a different transposition.

1. For each of twelve rotations, compare the original row-frame chroma to the rotated column-frame chroma. Keep the rotation convention fixed and mask uncertain frames.
2. Average each shift's scores along candidate paths before maximizing over shifts. Retain both the maximum score and winning rotation, marking ties explicitly.
3. Check that each candidate stripe sustains a coherent shift and exceeds its unshifted baseline. In symmetric comparisons, inspect reflected cells for the inverse rotation where the winner is unique.

## Check

Three consecutive cells score 1 under three different shifts and 0 otherwise. The best single shift averages one third. Maximizing first would incorrectly give 1.

## Watch for

A single-frame match can be manufactured by rotation. Require consistent evidence over neighboring frames.

## Deliver

Report paired intervals, rotation direction, winning offset, margin and unshifted score.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.2.2.3 · PDF 215–217. The procedure and check are independent applications.

Keywords — transposition invariant SSM | section key change | transposition index matrix
