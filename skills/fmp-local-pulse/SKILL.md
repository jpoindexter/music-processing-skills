---
name: fmp-local-pulse
description: "Recover a pulse curve through weak or missing attacks while allowing the local rate to change."
---

# Recover a predominant local pulse

Recover a pulse curve through weak or missing attacks while allowing the local rate to change.

1. Within a chosen tempo band select the strongest local Fourier coefficient at each window center. Skip windows without periodic evidence and retain each coefficient's phase.
2. For a negative exponential analysis, evaluate a cosine at the winning frequency with the coefficient angle added, using the same time origin. Taper each cosine with the analysis window.
3. Overlap and add the kernels before clipping negative values. Inspect edge coverage and compare pulse peaks with the original novelty curve.

## Check

Two coincident unit weight kernels aligned at a peak sum to 2. Shifting one by half a cycle gives 0 at that point.

## Watch for

Clipping before summing prevents cancellation and can fabricate confidence. Retain the signed sum for diagnosis.

## Deliver

Report pulse peaks, tempo band and intervals of phase disagreement.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.3.1.1 · PDF 353–357. The procedure and check are independent applications.

Keywords — PLP overlap add | phase aligned pulse kernels | weak beat reinforcement
