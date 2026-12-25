---
name: fmp-event-edit-residual
description: "Change one authorized recording event without replacing other material reconstructed imperfectly by the model."
---

# Edit an isolated event with a preserved remainder

Change one authorized recording event without replacing other material reconstructed imperfectly by the model.

1. Use the aligned event identifier and its activation interval to isolate the selected contribution, including its attack. Check neighboring repeated events for accidental inclusion.
2. Subtract the isolated waveform from the original to retain a sample-aligned remainder. Inspect it for missed target energy and inspect the isolated event for unrelated attacks.
3. Apply the requested gain or duration-preserving transformation only to the selected contribution. Recombine with the untouched remainder and verify length, latency and headroom.

## Check

At a sample where mixture is 0.7 and event estimate is 0.2, the remainder must be 0.5. Half gain yields 0.6 and unity gain must restore 0.7 within rounding tolerance.

## Watch for

Leakage transfers the edit to other sounds. Narrow or realign the event before attempting a stronger change.

## Deliver

Document the selected interval, edit settings, unity test and leakage concerns.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.3.3.3 · PDF 488–490. The procedure and check are independent applications.

Keywords — notewise audio editing | event residual preservation | isolated note gain
