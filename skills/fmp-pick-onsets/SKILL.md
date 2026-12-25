---
name: fmp-pick-onsets
description: "Turn a continuous novelty curve into discrete attack times when peaks vary in height and width."
---

# Convert novelty into event times

Turn a continuous novelty curve into discrete attack times when peaks vary in height and width.

1. Record the feature rate, alignment offset and desired minimum spacing in seconds. Convert the spacing to frames using a ceiling so the limit survives rounding.
2. Find local maxima above a neighborhood baseline plus a declared margin. Represent a flat maximum by one chosen frame and exclude unsupported edge neighborhoods.
3. Consider stronger candidates first and suppress weaker ones strictly inside the minimum separation. Sort survivors chronologically and restore the time offset.

## Check

At 100 Hz with 50 ms separation, candidates at frames 20, 23 and 28 with strengths 2, 5 and 3 retain frames 23 and 28.

## Watch for

Crowded soft events can disappear during suppression. Keep the dense curve for periodicity analysis.

## Deliver

Return onset times, rejected neighbors and the threshold and spacing rules.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.4.1 · PDF 367–367. The procedure and check are independent applications.

Keywords — adaptive onset peak picking | onset refractory period | duplicate transient rejection
