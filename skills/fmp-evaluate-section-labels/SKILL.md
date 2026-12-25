---
name: fmp-evaluate-section-labels
description: "Use when two segmentations partition the same timeline but use different names for repeated sections."
---

# Compare section groups despite renamed labels

Use when two segmentations partition the same timeline but use different names for repeated sections.

1. Convert both annotations to one label per frame on the same grid and at the same hierarchy level. Resolve gaps and overlaps explicitly before scoring.
2. Count frames by reference label, predicted label and joint label pair. For each count n compute n times (n minus one) divided by two. Sum these values separately for each grouping.
3. Divide the joint sum by the prediction sum for precision and by the reference sum for recall. Report their harmonic mean and state how empty denominators were handled.

## Check

Reference groups of sizes 3 and 1 versus predicted groups splitting the first into 2 and 1 while keeping the singleton yield precision 1, recall one third and F1 of 0.5.

## Watch for

Comparing label strings penalizes renaming. Permute all predicted names and verify unchanged scores.

## Deliver

Report frame coverage, three pair counts, precision, recall and F1.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.5.3 · PDF 243–245. The procedure and check are independent applications.

Keywords — pairwise labeling F1 | frame coassignment | permutation independent segmentation
