---
name: fmp-dtw-weight-bias
description: "Use when tuning direction weights changes which events align even though all legal moves stay the same."
---

# Calibrate diagonal bias in weighted DTW

Use when tuning direction weights changes which events align even though all legal moves stay the same.

1. Name the three incoming unit moves by their index increments. Charge the first cell once. For every subsequent cell, multiply its cost by each incoming move's weight before adding the corresponding predecessor total.
2. Measure the cost of crossing a uniform patch by a diagonal versus two axial moves. To balance that patch, set the diagonal weight equal to the sum of both axial weights.
3. Trace both configurations on known anchors. Record tied choices as well as changes in error. Apply the same move convention along the borders.

## Check

On a two by two grid of threes, unit weights give a diagonal total of 6 versus 9 via a border. Doubling only the diagonal weight yields 9 for all three paths.

## Watch for

Multiplying the accumulated prefix reweights earlier events. Check each move against the cost of its destination alone.

## Deliver

Return the weights, initialization, tie policy and anchor changes.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.2.2.2 · PDF 167–168. Independent application and numerical check.

Keywords — weighted DTW | diagonal bias | move penalties
