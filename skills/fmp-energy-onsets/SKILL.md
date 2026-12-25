---
name: fmp-energy-onsets
description: "Locate abrupt attacks in a sparse signal where most events increase total energy."
---

# Detect attacks from energy

Locate abrupt attacks in a sparse signal where most events increase total energy.

1. Choose a short window and hop in samples. Record whether each timestamp refers to the start or center of the window and sum squared windowed samples.
2. Optionally compress each energy value with the logarithm of one plus a scaled energy. Difference consecutive frames and keep positive changes only.
3. Attach differences to the later frame and inspect whether a short attack produces a single maximum. Compare linear and compressed curves on both loud and quiet regions.

## Check

With uncompressed frame energies 1, 4, 2 and 2, expect successive novelty values 3, 0 and 0. A release alone should contribute nothing.

## Watch for

Sustained tremolo may create many peaks. Inspect separate frequency bands before raising the global threshold.

## Deliver

Return the energy trace, novelty timestamps and measured attack delay.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.1.1 · PDF 329–333. The procedure and check are independent applications.

Keywords — energy onset envelope | log energy novelty | attack slope detection
