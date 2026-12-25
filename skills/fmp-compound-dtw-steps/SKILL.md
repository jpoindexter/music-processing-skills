---
name: fmp-compound-dtw-steps
description: "Use when slope limits must preserve a match for every frame and long DTW moves skip expensive events."
---

# Charge intermediate cells in compound DTW steps

Use when slope limits must preserve a match for every frame and long DTW moves skip expensive events.

1. Seed the first pair with its cost. Make outside predecessors unreachable. Allow a diagonal move followed by zero, one or two extra unit steps along a single axis.
2. For each destination, compare the predecessor totals plus every cell cost visited after that predecessor. Save the winning move including its intermediate cells.
3. Backtrack whole moves, expand them in chronological order and sum the expanded path independently. Check that every row and column occurs.

## Check

For rows [1,8,8] and [8,7,2], the only admissible route pays 1, then 7, then 2. A total of 3 reveals an omitted intermediate cell.

## Watch for

Moving along an axis before the diagonal visits different cells. Specify the order in both directions.

## Deliver

Return the move pattern, expanded alignment, coverage and recomputed cost.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.2.2.1 · PDF 166–167. The procedure and check are independent applications.

Keywords — compound DTW steps | intermediate cell costs | slope constrained frame coverage
