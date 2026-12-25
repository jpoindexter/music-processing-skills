---
name: fmp-read-self-similarity
description: "Use when inspecting whether a self-similarity matrix supports repeated sequences or sustained uniform regions."
---

# Distinguish repetition paths from uniform blocks

Use when inspecting whether a self-similarity matrix supports repeated sequences or sustained uniform regions.

1. Normalize valid feature vectors and compute pairwise dot products in time order. Verify symmetry and a unit diagonal on valid frames. Mark missing comparisons separately.
2. Look for dense squares near the diagonal indicating within-region similarity. Search away from the diagonal for sustained stripes, projecting both ends onto the time axes to recover related intervals.
3. Check each proposed group against all its members. Count mirrored stripes only once and compare the evidence against shuffled frame order.

## Check

Repeat a block of three mutually orthogonal unit vectors twice for six frames total. Expect three ones at offset 3 and only three ones inside the first 3 by 3 block.

## Watch for

A constant vector creates a solid square with many incidental diagonals. Check contrast to neighboring offsets.

## Deliver

Return candidate interval pairs, block densities, stripe contrasts and weak links in each group.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.2.1 · PDF 203–208. The procedure and check are independent applications.

Keywords — self similarity matrix | SSM block interpretation | repetition stripes
