---
name: fmp-tuning-division
description: "Evaluate a pitch mapping outside twelve-tone equal temperament or check a microtonal tuning table."
---

# Compare equal octave divisions

Evaluate a pitch mapping outside twelve-tone equal temperament or check a microtonal tuning table.

1. Record the positive octave division count, reference frequency, reference index and whether step labels repeat each octave.
2. For a displacement of k steps out of N per octave, multiply the reference by 2 raised to k/N. For a target frequency, convert its ratio to the reference into log-base-two units and multiply by N.
3. Choose the nearest integer step with a stated tie rule. Convert the leftover fractional steps to cents using 1200/N. Check monotonicity across octave boundaries.

## Check

In 24 divisions, a step spans 50 cents. With a 300 Hz reference, 12 steps give about 424.264 Hz and 24 give 600 Hz.

## Watch for

Do not round to a MIDI note before comparison. That can erase the entire deviation being measured.

## Deliver

Report the reference, octave size, candidate step, frequency and signed cents residual.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1 · PDF 62–63. Chapter exercises inform this independent application.

Keywords — microtonal tuning | equal divisions | EDO | scale mapping
