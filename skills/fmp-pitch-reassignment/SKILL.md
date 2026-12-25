---
name: fmp-pitch-reassignment
description: "Audit a refined log-frequency grid when several phase estimates land in one pitch bin or cross the frequency limits."
---

# Check pitch reassignment for lost energy

Audit a refined log-frequency grid when several phase estimates land in one pitch bin or cross the frequency limits.

1. Freeze source powers and the destination grid. For each frame read the instantaneous frequency estimates and mark unreliable phases, nonpositive frequencies and invalid destinations.
2. Assign each accepted coefficient once using its estimated frequency. Add powers when destinations coincide. Track rejected power separately, without forcing it to an edge bin.
3. Compare total input power against deposited plus rejected power for each frame. Contrast the result with center-frequency assignment and inspect unstable jumps near note boundaries.

## Check

Three bins carry powers 4, 9 and 2. If the first two converge and the third is outside the grid, expect 13 deposited and 2 rejected. Last-write replacement loses 4.

## Watch for

Conserved power cannot establish pitch accuracy. Verify the winning frequency separately on a known fixture.

## Deliver

Return deposited power, rejected power by reason, collisions, conservation error and changed pitch peaks.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.2.2.2 · PDF 463–464. Independent application and example.

Keywords — pitch reassignment | energy collisions | instantaneous frequency pooling
