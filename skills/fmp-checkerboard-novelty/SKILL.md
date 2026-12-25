---
name: fmp-checkerboard-novelty
description: "Use when coherent regions contrast with their neighbors and a boundary time is needed."
---

# Detect transitions between uniform sections

Use when coherent regions contrast with their neighbors and a boundary time is needed.

1. Select a half-window in frames and construct an odd square kernel. Assign positive weights to the two same-side quadrants and negative weights across sides. Zero the central row and column.
2. Optionally taper weights symmetrically toward the edges. Divide by the sum of absolute weights and correlate each fully supported diagonal patch of the self-similarity matrix with the kernel.
3. Select prominent local maxima with a minimum separation in seconds. Compare a second window scale to identify changes visible only at fine resolution.

## Check

With radius 1 and no taper, two same-side corner values of 1 and two cross-side values of 0 produce 0.5. Four identical corner values produce zero.

## Watch for

Padding can invent strong endpoint peaks. Exclude incomplete windows or mark them explicitly.

## Deliver

Return the novelty curve, peak times, support duration and scale-dependent detections.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.4.1 · PDF 233–237. The procedure and check are independent applications.

Keywords — checkerboard novelty | Foote kernel | homogeneous section boundary
