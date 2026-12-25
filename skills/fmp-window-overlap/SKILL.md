---
name: fmp-window-overlap
description: "Choose a synthesis gain or reject a window and hop combination that leaves gaps in reconstruction."
---

# Check overlap weights before inverse transforms

Choose a synthesis gain or reject a window and hop combination that leaves gaps in reconstruction.

1. Form a weight vector by multiplying analysis and synthesis windows sample by sample. Use ones for the synthesis window when frames are simply summed.
2. For hop H sum weights by index modulo H, including empty residue classes. Equal positive sums permit constant normalization in the interior. Unequal positive sums require position-dependent division. Reject zero or numerically unstable coverage.
3. For a finite clip recompute the actual weight sum from available frame starts and padding. Verify the first and last retained samples as well as an interior impulse.

## Check

With analysis [0,0.5,1,0.5], unit synthesis and hop 2, the two sums are 1 and 1. Reusing the analysis window for synthesis gives 1 and 0.5. Hop 4 leaves the first position uncovered.

## Watch for

A steady-state weight test can pass while the beginning of a file is lost. Zero coverage cannot be fixed by dividing by a small constant.

## Deliver

Return the per-hop sums, boundary failures, normalization choice and impulse reconstruction error.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.1.2.1 · PDF 447–449. Independent application and example.

Keywords — window overlap | constant overlap add | synthesis gain | COLA
