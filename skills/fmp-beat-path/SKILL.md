---
name: fmp-beat-path
description: "Extract an ordered beat sequence from noisy onset evidence when a target period is available."
---

# Track beats by dynamic programming

Extract an ordered beat sequence from noisy onset evidence when a target period is available.

1. Convert target BPM into a period in novelty frames. Divide each candidate spacing by the target period, take the base two logarithm, square it and negate the result.
2. At each frame add novelty to the best preceding score plus weighted interval score, allowing a fresh start worth zero. Store the chosen predecessor.
3. Trace back from the highest cumulative score anywhere in the recording. Compare a restricted predecessor range with full search on a short excerpt.

## Check

For target 40 frames and unit penalty weight, spacings 20 and 80 both cost 1. Spacing 40 costs zero.

## Watch for

A hard spacing limit may prevent recovery across gaps. Record restarts and compare alternative penalty weights.

## Deliver

Return beat times, path score and interval deviations.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.3.2 · PDF 357–362. The procedure and check are independent applications.

Keywords — dynamic programming beat tracker | beat interval penalty | optimal beat traceback
