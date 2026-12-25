---
name: fmp-hpss-residual
description: "Separate ambiguous bins from harmonic and percussive outputs."
---

# Reserve ambiguous spectral bins for a residual

Separate ambiguous bins from harmonic and percussive outputs.

1. Choose a factor of at least one. Assign harmonic when horizontal evidence reaches or exceeds scaled vertical evidence.
2. Assign percussive when vertical evidence strictly exceeds scaled horizontal evidence. Reserve remaining bins for residual.
3. Apply all masks to the original complex transform. Compare summed outputs against unmasked reconstruction.

## Check

At factor 2, horizontal and vertical pairs (8,4), (4,8) and (4,9) yield harmonic, residual and percussive respectively. Factor 1 leaves no residual.

## Watch for

Larger factors can divert genuine attacks into the residual.

## Deliver

Return the factor, component energies and peak reconstruction error.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8 · PDF 501–501. Chapter exercises inform this independent application.

Keywords — three way HPSS | residual mask | separation factor
