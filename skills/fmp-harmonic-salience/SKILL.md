---
name: fmp-harmonic-salience
description: "Rank fundamental frequency candidates when a stronger upper partial obscures the fundamental."
---

# Accumulate harmonic evidence on a pitch grid

Rank fundamental frequency candidates when a stronger upper partial obscures the fundamental.

1. Choose a positive reference frequency and cents per bin. Map reliable positive frequency estimates to the nearest bin using 1200 times the base two logarithm of their ratio to the reference, divided by bin width.
2. Accumulate spectral energy in those bins per frame. For each candidate look upward by the rounded log frequency offsets for integer harmonic multiples.
3. Apply decreasing weights and sum valid contributions. Track available harmonics near the upper band edge and compare competing octave hypotheses.

## Check

With weights 1, 0.5 and 0.25, energies 0, 8 and 4 at a candidate and its next two harmonics give salience 5. The absent first component alone cannot disqualify it.

## Watch for

Shared partials favor subharmonic errors. Check supporting bins and continuity before accepting the strongest peak.

## Deliver

List grid settings, harmonic weights and leading candidate contributions.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.2.2.3 · PDF 461–466. The procedure and check are independent applications.

Keywords — harmonic summation salience | reassigned log frequency | missing fundamental candidates
