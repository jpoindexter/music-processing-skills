---
name: fmp-adaptive-windows
description: "Reduce feature contamination when fixed windows span adjacent events or include noisy attacks."
---

# Align features to event boundaries

Reduce feature contamination when fixed windows span adjacent events or include noisy attacks.

1. Choose onset anchors for individual events or beat anchors for rhythmic aggregation. Sort times, remove duplicate anchors and flag suspiciously short or long gaps.
2. For each consecutive pair, preserve the midpoint and retain a chosen fraction of the duration around it. Convert both bounds to the feature or sample clock.
3. Pool features within each retained interval and compare with full intervals. Mark empty windows explicitly and check sensitivity to small anchor shifts.

## Check

For anchors at 1.2 and 2.0 seconds, keeping half the span gives boundaries at 1.4 and 1.8 seconds. The center remains 1.6 seconds.

## Watch for

Poorly tracked beats can mix unrelated events. Use fixed windows in low confidence regions and mark the switch.

## Deliver

Report original bounds, retained bounds, pooled features and excluded windows.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.3.3 · PDF 362–365. The procedure and check are independent applications.

Keywords — beat synchronous chroma | transient exclusion window | adaptive feature pooling
