---
name: fmp-complex-phase
description: "Convert real and imaginary coefficients to amplitude and signed phase without quadrant errors."
---

# Interpret complex spectrum phase

Convert real and imaginary coefficients to amplitude and signed phase without quadrant errors.

1. Identify transform sign, frame origin and any scaling. Ensure both spectra use the same phase reference.
2. Use the Euclidean magnitude and the two-argument arctangent of imaginary and real parts. Suppress phase below a stated magnitude floor.
3. Compute phase differences on the circle, wrapping into one signed turn. Unwrap across time only if a physical continuity assumption is justified.

## Check

The coefficient −1 + i has magnitude √2 and angle 135 degrees. Going from 179 to −179 degrees is a +2 degree wrapped change.

## Watch for

A ratio of imaginary to real discards the quadrant. Zero magnitude has no meaningful phase.

## Deliver

Report magnitude, phase units, wrapping convention, floor and invalid bins.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.3.2.2 · PDF 98–100. The procedure and check are independent applications.

Keywords — polar form | phase wrap | atan2 | complex amplitude
