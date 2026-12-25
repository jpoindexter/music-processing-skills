---
name: fmp-tempo-resolution
description: "Detect tempo bins that reuse the same measured lag before comparing cyclic tempograms."
---

# Measure lag collisions on a tempo grid

Detect tempo bins that reuse the same measured lag before comparing cyclic tempograms.

1. Choose a positive starting BPM and bin count per octave. Multiply the start by two raised to each bin index divided by that count. Exclude the octave endpoint.
2. Divide sixty times the novelty rate by each BPM. Record the fractional lag, nearest valid integer lag and its implied BPM.
3. Group bins sharing a rounded lag. Compare a coarser grid with a higher feature rate and inspect available overlap at the longest lag.

## Check

At 10 Hz, 120 BPM and its next neighbor on a twelve bin octave give lags 5 and about 4.719. Both round to 5. At 40 Hz they round to 20 and 19.

## Watch for

Interpolation smooths the display while leaving the underlying number of measured delays unchanged.

## Deliver

Return collision groups, unsupported lags and the worst rounding error in BPM.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6 · PDF 376–376. The procedure and check are independent applications.

Keywords — tempo grid resolution | lag quantization collisions | cyclic tempogram sampling
