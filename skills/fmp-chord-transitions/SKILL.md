---
name: fmp-chord-transitions
description: "Determine whether a smoother chord path benefits from learned harmonic relationships or simply favors staying put."
---

# Isolate chord persistence

Determine whether a smoother chord path benefits from learned harmonic relationships or simply favors staying put.

1. Count adjacent frame labels within each training recording. Break at annotation gaps and normalize outgoing counts per source state, specifying a fallback for empty rows.
2. Pool evidence across keys by rotating source and destination roots together while preserving both qualities. Normalize the pooled counts again.
3. Compare against a control retaining each diagonal entry and sharing remaining mass equally among other destinations. Keep emissions, frame rate and priors fixed.

## Check

With four states and a diagonal probability of 0.85, each other destination gets 0.05. The implied mean run is about 6.67 frames.

## Watch for

Changing the hop changes duration in seconds. Reestimate persistence when the feature rate changes.

## Deliver

Report validation agreement, change counts and duration errors for all three matrices.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.3.4.2 · PDF 313–318. The procedure and check are independent applications.

Keywords — transposition invariant transitions | self transition baseline | chord duration bias
