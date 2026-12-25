---
name: fmp-chord-smoothing-interaction
description: "Decide whether to combine chroma prefiltering and sequence postfiltering or keep just one."
---

# Measure whether two smoothing stages compete

Decide whether to combine chroma prefiltering and sequence postfiltering or keep just one.

1. Freeze recordings, labels, frame clock, training split and scoring mask. Evaluate four variants with neither stage, each stage alone and both. Keep each enabled stage configured identically across its two runs.
2. For a higher-is-better score subtract both single-stage scores from the combined score and add the baseline. Compare the incremental effect of postfiltering with and without prefiltering.
3. Repeat per recording. Inspect delay at changes and recall of brief events. Select on validation data and confirm once on held-out recordings.

## Check

With baseline 70%, prefilter 77%, postfilter 78% and combined 76%, adding postfiltering changes the score by +8 points alone and −1 after prefiltering. The interaction is −9 points.

## Watch for

A negative interaction can coexist with a winning combined score. Rank the actual variants with the latency and short-event constraints.

## Deliver

Show four paired scores, interaction in percentage points, boundary impact and selected variant.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.3.4.3 · PDF 315–318. Independent application and example.

Keywords — smoothing interaction | prefilter and postfilter | double smoothing | ablation
