---
name: fmp-spectral-fingerprints
description: "Build compact audio fingerprints that survive moderate level changes and local interference."
---

# Extract stable spectral landmarks

Build compact audio fingerprints that survive moderate level changes and local interference.

1. Fix sample rate, frame origin, hop and frequency grid for both reference and query. Compute spectral magnitudes and exclude the noise floor.
2. Keep local maxima within a rectangle spanning neighboring frames and frequency bins. Break equal plateaus deterministically and store only frame and bin coordinates.
3. Measure peaks per second across quiet and dense passages. Increase the neighborhood if landmarks cluster, then check how many survive a degraded copy.

## Check

In a three by three patch of ones with a center of 9, radius 1 selects only the center. Multiplying every value by 2 preserves that coordinate with a relative floor.

## Watch for

Flat silence can generate arbitrary ties. Skip zero energy regions before deciding which peak wins.

## Deliver

Return sorted unique coordinates, grid settings, density and survival fraction.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.1.2.1 · PDF 383–385. The procedure and check are independent applications.

Keywords — constellation map extraction | spectral landmark density | fingerprint peak picking
