---
name: fmp-nmf-score-support
description: "Use aligned score events to keep factorization components associated with pitches and attacks."
---

# Guide templates and activation windows

Use aligned score events to keep factorization components associated with pitches and attacks.

1. Initialize each pitched template with positive entries near predicted harmonics and zeros elsewhere. Allow measured detuning and limit support to represented frequencies.
2. Initialize its activation row only within aligned event windows plus timing tolerance. Add a separate broadband template with a short activation window for attacks.
3. Fit using multiplicative updates. Check forbidden entries remain zero and inspect residual energy just beyond permitted windows for evidence of timing errors.

## Check

For inclusive sustain frames 20 through 30 with a two-frame margin, permit 18 through 32. An attack centered at 20 with radius 1 permits only 19 through 21. Frame 25 must have zero attack activation.

## Watch for

Multiplicative fitting cannot revive forbidden entries. Correct misplaced support and reinitialize affected entries before another fit.

## Deliver

Return support maps, timing margins, attack assignments and unexplained energy.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.3.2.2 · PDF 482–486. The procedure and check are independent applications.

Keywords — score constrained NMF | harmonic template support | NMF onset dictionary
