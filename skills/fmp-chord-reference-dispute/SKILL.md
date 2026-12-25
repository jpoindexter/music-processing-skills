---
name: fmp-chord-reference-dispute
description: "Audit two human chord references before treating a label disagreement as a recognition error."
---

# Locate disagreements between chord annotators

Audit two human chord references before treating a label disagreement as a recognition error.

1. Synchronize both annotations to the same performance. Preserve each original vocabulary, declared time resolution, no-chord intervals and gaps.
2. Partition the common timeline at the union of change times. On intervals covered by both, compare exact labels and separately compare a declared reduced vocabulary. Weight by interval duration.
3. Inspect the remaining disagreements. For corresponding changes between the same two labels, measure the signed boundary displacement. Keep unmatched changes separate and record any agreed corrections in a new annotation version.

## Check

Two annotators cover ten seconds. One changes from label X to Y at 4.0 s, the other at 4.5 s. Agreement is 9.5/10 and the second boundary is 500 ms later.

## Watch for

Coarser labels can hide a genuine disagreement. Repeated sections can also cause a systematic shift if the wrong occurrence is aligned.

## Deliver

Report shared duration, exact and reduced agreement, displaced changes and unresolved conflicts for review.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.2.2.1 · PDF 283–284. The procedure and check are independent applications.

Keywords — chord annotator disagreement | reference timing conflict | manual annotation granularity
