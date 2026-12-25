---
name: fmp-section-label-gaps
description: "Use when incomplete structure annotations leave frames unlabeled and pairwise scores depend on the gap policy."
---

# Handle gaps in section labels before scoring

Use when incomplete structure annotations leave frames unlabeled and pairwise scores depend on the gap policy.

1. Align reference and prediction on one frame grid. Identify each uncovered run separately on both sides. Resolve overlaps before assigning any new labels.
2. If missing means unknown, evaluate jointly labeled frames and report excluded coverage. If full coverage is required, give each uncovered run its own fresh label and document that assumption.
3. Count same-label frame pairs under both policies. Inspect pairs introduced within gaps and avoid linking unrelated runs by accident.

## Check

For [A,blank,blank,A,blank], masking leaves one positive pair. Separate gap labels yield two. A shared blank label yields four by linking distant missing frames.

## Watch for

Masking missing predictions can inflate performance. Record prediction coverage against all annotated reference frames.

## Deliver

Return the gap intervals, policy, evaluated fraction and change in positive pairs.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4 · PDF 261–261. The procedure and check are independent applications.

Keywords — section label gaps | unlabeled frames | missing structure annotations
