---
name: fmp-global-dtw
description: "Use when two complete sequences share event order and both endpoints must correspond despite timing differences."
---

# Recover a full dynamic time warping path

Use when two complete sequences share event order and both endpoints must correspond despite timing differences.

1. Reject empty inputs. Add an unreachable top border and left border to the accumulated cost array, setting only their shared corner to zero.
2. Visit cells in row order. Add the local cost to the smallest accumulated value immediately above, left or diagonally behind. Save the predecessor, preferring diagonal moves on ties.
3. Backtrack from the final cell and reverse the visited pairs. Verify both endpoints, legal moves and agreement between the sum of visited costs and the terminal value.

## Check

For rows [1,0,9] and [9,8,2], expect total 3 through the first two cells of row one and the last cell of row two.

## Watch for

Following the cheapest next local cell can miss the optimum. Resolve decisions from accumulated values.

## Deliver

Return the ordered index pairs, total cost, path length and tie rule.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.2.1.3 · PDF 162–165. The procedure and check are independent applications.

Keywords — full sequence DTW | warping path backtracking | dynamic time warping distance
