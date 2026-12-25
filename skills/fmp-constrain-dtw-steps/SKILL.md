---
name: fmp-constrain-dtw-steps
description: "Use when long horizontal or vertical path runs collapse a passage onto one frame."
---

# Control local stretching in DTW

Use when long horizontal or vertical path runs collapse a passage onto one frame.

1. Translate plausible tempo changes into frame increments using both feature rates. For slopes between one half and two, test increments (1,1), (1,2) and (2,1).
2. Seed only the first matched cell. At each destination minimize predecessor cost plus the destination cost times the move weight. Exclude invalid predecessors and preserve unreachable cells as infinity.
3. Compare against ordinary unit moves. If skipping frames is unacceptable, test weighting the ordinary moves instead and measure residual run lengths.

## Check

With the three restricted moves and unit cell costs, a 3 by 5 grid costs 3 using two (1,2) moves. A 3 by 6 grid is unreachable.

## Watch for

Longer steps can omit events. Inspect skipped indices before transferring labels.

## Deliver

Document allowed moves, weights, endpoint reachability, longest repeated assignment and omitted frames.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.2.2.1 · PDF 166–168. The procedure and check are independent applications.

Keywords — DTW slope limits | weighted warping steps | unreachable DTW endpoint
