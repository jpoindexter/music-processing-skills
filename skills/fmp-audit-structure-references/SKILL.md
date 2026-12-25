---
name: fmp-audit-structure-references
description: "Use when a system appears inaccurate against one expert but several competing human segmentations exist."
---

# Measure disagreement among structure annotations

Use when a system appears inaccurate against one expert but several competing human segmentations exist.

1. Separate annotations by intended hierarchy and musical property. Align coverage and time units, then choose a common comparison measure such as one-to-one boundary F1 with fixed tolerance.
2. Compute scores for every human pair and for the system against each human on the same recordings. Keep individual results before summarizing per recording.
3. Inspect regions where humans agree and the system deviates separately from regions where humans disagree. Recheck the conclusion under a second stated tolerance.

## Check

With exact matching, human cut sets {2,5} and {2,6} have F1 of 0.5. A system returning {2,5} scores 1 and 0.5, averaging 0.75.

## Watch for

Taking only the best reference hides disagreement. Show the full range and distinguish inconsistent task definitions.

## Deliver

Provide pairwise results, per-recording summaries, disputed regions and consistent system misses.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.6.4 · PDF 253–254. The procedure and check are independent applications.

Keywords — inter annotator structure agreement | multiple segmentation references | human boundary baseline
