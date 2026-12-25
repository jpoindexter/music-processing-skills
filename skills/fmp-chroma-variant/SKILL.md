---
name: fmp-chroma-variant
description: "Choose between chroma representations when robustness to instrumentation may hide genuine harmonic differences."
---

# Select chroma features across recording conditions

Choose between chroma representations when robustness to instrumentation may hide genuine harmonic differences.

1. Collect aligned frame pairs from different performances with known correspondence. Pair each anchor with a nearby wrong position that differs harmonically but shares instrumentation. Resolve tuning and global transposition consistently.
2. Compute correct minus incorrect cosine similarity per anchor for each variant. Use the same time grid and compare common valid frames. Report excluded fractions by variant, including failures on quiet frames.
3. Keep candidates above a declared coverage floor. Compare margins by condition and verify the strongest candidate on held-out recordings with the actual alignment objective.

## Check

Variant A scores 0.97 on the correct position and 0.94 on the distractor. B scores 0.84 and 0.51. B has the larger separation, 0.33 versus 0.03, despite a lower positive score.

## Watch for

A different occurrence of the same passage can be a valid match. Exclude disputed negatives or score them separately.

## Deliver

Report per-condition margins, usable coverage, downstream alignment error and the resulting choice.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.1.2.3 · PDF 154–156. Independent application and example.

Keywords — chroma variant | timbre invariance | distractor margin | feature benchmark
