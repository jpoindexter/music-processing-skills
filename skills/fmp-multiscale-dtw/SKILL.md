---
name: fmp-multiscale-dtw
description: "Use when a full cost matrix is too large and the alignment can drift far from a straight diagonal."
---

# Refine coarse alignments at full resolution

Use when a full cost matrix is too large and the alignment can drift far from a straight diagonal.

1. Smooth then decimate both feature streams. Retain a mapping from each coarse frame to its contributing fine interval, including any partial final block.
2. Solve the coarsest alignment globally. Replace each matched pair with the Cartesian product of the two fine intervals. Expand this region by a safety margin, clip it and verify endpoint connectivity.
3. Recompute the alignment inside the expanded region at each finer level. Check sensitivity to margin size using reference anchors and a small unconstrained comparison.

## Check

With factor 2 and zero-based nonoverlapping blocks, coarse pair (1,2) covers rows 2–3 and columns 4–5. A one-cell square margin gives 16 cells away from edges.

## Watch for

Smoothing can erase a short distinguishing event. Reduce decimation or widen around ambiguous matches.

## Deliver

Return the finest path, scale factors, margins, cell counts and anchor errors.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.2.2.4 · PDF 169–170. The procedure and check are independent applications.

Keywords — multiscale DTW | coarse to fine alignment | projected path corridor
