---
name: fmp-count-dtw-ties
description: "Use when a single traceback hides alternative timing assignments with the same total cost."
---

# Count equally optimal DTW alignments

Use when a single traceback hides alternative timing assignments with the same total cost.

1. For a small global DTW grid, use exact integer costs and horizontal, vertical and diagonal unit moves. Give the starting cell its local cost and one route.
2. At each remaining cell find the minimum reachable predecessor cost. Add the local cost and sum route counts over every predecessor attaining that minimum. Unreachable cells count zero.
3. Trace tied predecessors backward from the endpoint. Mark where optimal routes diverge and rejoin before transferring a disputed timestamp.

## Check

A zero-filled 2 by 4 grid has seven optimal routes. Raising the cost at row one, column two to 1 leaves two routes at cost zero.

## Watch for

Counting all reachable predecessors overstates ambiguity. A local tie can also lie outside every optimal full route.

## Deliver

Give the minimum cost, number of optimal paths and affected frame pairs.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3 · PDF 189–190. The procedure and check are independent applications.

Keywords — DTW ties | count optimal warping paths | traceback ambiguity
