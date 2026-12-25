---
name: fmp-viterbi-chords
description: "Recover the most probable joint chord sequence when individual frame winners make unlikely transitions."
---

# Decode a chord path

Recover the most probable joint chord sequence when individual frame winners make unlikely transitions.

1. Initialize each state with its log prior plus the first log emission. Treat zero probabilities as negative infinity and define a reproducible tie policy.
2. At every frame, maximize the previous path score plus the log transition into each destination. Record the maximizing predecessor and add the new emission score.
3. Start at the best reachable final state and follow stored predecessors backward. Recompute the selected path score independently from its factors.

## Check

Start in state 1 with certainty and first emission 1. With stay probability 0.9 and next emissions 0.3 and 0.7, staying scores 0.27 against switching at 0.07.

## Watch for

An unreachable final column has no valid traceback. Return the first failure instead of arbitrary labels.

## Deliver

Report the path, score and changes from independent frame decisions.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.3.3.2 · PDF 305–309. The procedure and check are independent applications.

Keywords — Viterbi chord decoding | log domain backtracking | impossible state path
