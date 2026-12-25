---
name: fmp-pitch-frequency
description: "Convert fundamental frequency to note number and signed cents with a specified tuning reference."
---

# Estimate pitch and tuning error

Convert fundamental frequency to note number and signed cents with a specified tuning reference.

1. Confirm equal temperament and a positive reference frequency for MIDI 69. Establish that the measured component is the intended fundamental.
2. For positive frequency f compute 69 + 12 log2(f/reference). Use the nearest integer for the note number. The fractional residual times 100 is signed cents.
3. Invert the continuous value with reference times 2 raised to ((note − 69)/12). Compare against the input before rounding for display.

## Check

With 440 Hz reference, 220 Hz maps to 57 and 880 Hz to 81, both with zero cents error. A zero-frequency estimate is unvoiced.

## Watch for

An overtone may be stronger than the fundamental. Check octave alternatives before applying a pitch correction.

## Deliver

Return reference, continuous note number, nearest note, signed residual and confidence.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.3.2 · PDF 47–50. The procedure and check are independent applications.

Keywords — A440 | cents error | frequency to MIDI | tuning offset
