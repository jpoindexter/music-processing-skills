---
name: fmp-metric-audit
description: "Assess precision, recall and F1 under missed detections, false positives and empty references."
---

# Select detection metrics

Assess precision, recall and F1 under missed detections, false positives and empty references.

1. Define the evaluation unit, label equivalences and matching rule before counting. For timed detections prevent reuse of one reference by multiple predictions.
2. Compute precision as matches over predictions and recall as matches over references. Record undefined denominators. Compute F1 as twice matches over the sum of both counts when defined.
3. Report per-item metrics and aggregate raw counts separately. Sweep thresholds on held-out examples and document which cost matters most.

## Check

Three matches from five predictions against four references give precision 0.6, recall 0.75 and F1 2/3. Two empty lists carry no positive evidence.

## Watch for

One long track can dominate pooled counts. Include an equal-weight per-track summary with a stated empty-case policy.

## Deliver

Return denominators, threshold, match policy and both summaries.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.5.1 · PDF 241–242. The procedure and check are independent applications.

Keywords — F1 score | precision recall | false positives | micro macro
