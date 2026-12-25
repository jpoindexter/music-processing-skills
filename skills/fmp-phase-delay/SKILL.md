---
name: fmp-phase-delay
description: "Explain why two aligned beat grids can have a phase difference at a particular frequency and enumerate compatible delays."
---

# Find the possible delays behind one phase reading

Explain why two aligned beat grids can have a phase difference at a particular frequency and enumerate compatible delays.

1. Use the same stable component, analysis clock and frame origin on both sides. Define a positive delay as the second signal arriving later. Measure its phase minus the reference phase, in cycles, with the negative-exponent forward transform.
2. Convert radians to cycles by dividing by 2π. At frequency f in hertz the candidate delays in seconds are (k − phase difference) / f for integer k. Keep only those in an independently justified latency range.
3. Wrap phase to a single turn and use the phase-delay lab for a bounded search. Check the survivors against another frequency and an independently observed attack. Keep the result ambiguous when several delays remain.

## Check

At 100 Hz a difference of −0.25 cycles admits both 2.5 ms and 12.5 ms between 0 and 15 ms. A 50 Hz reading of −0.125 cycles supports only 2.5 ms in that interval.

## Watch for

Different tracks can have unrelated phases even at identical BPM. A single frequency cannot establish an audible flam, a beat error or a correction to apply.

## Deliver

Report sign convention, phase units, candidate delays, discarded alternatives and the independent evidence needed to choose.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.1.1.1 · PDF 67–68. Independent application and example.

Keywords — phase delay | phase to milliseconds | cycle ambiguity | timing offset
