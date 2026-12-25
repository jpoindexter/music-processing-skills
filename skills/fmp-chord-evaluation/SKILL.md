---
name: fmp-chord-evaluation
description: "Measure label agreement when reference chords use different time units, detail or coverage from predictions."
---

# Grade chord annotations

Measure label agreement when reference chords use different time units, detail or coverage from predictions.

1. Align score annotations to recording seconds using verified anchors. Assign each frame center to a half open reference interval and inspect boundary rounding.
2. Map both vocabularies to a documented common set. Distinguish unannotated regions from an explicit no chord label and preserve the unreduced labels.
3. Exclude unknown reference frames. Count each wrong prediction as both an extra and a miss, and each abstention against a known label as a miss only.

## Check

Of 10 frames, exclude 2 unknowns. With 6 correct, 1 wrong and 1 abstention, precision is 6/7, recall is 6/8 and F1 is 0.8.

## Watch for

An easier vocabulary can inflate agreement. Score fine and coarse labels separately where comparable.

## Deliver

Report coverage, counts, metrics, mapping losses and boundary disagreements.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.2.2.2 · PDF 282–285. The procedure and check are independent applications.

Keywords — framewise chord scoring | unannotated chord mask | chord vocabulary reduction
