---
name: fmp-scape-region-mask
description: "Use when a proposed representative excerpt must include a cue or avoid a spoken or silent region."
---

# Filter excerpt candidates by anchor and exclusion regions

Use when a proposed representative excerpt must include a cue or avoid a spoken or silent region.

1. Convert annotation times and candidates to one frame grid. Use half-open intervals. If given twice the center and the duration, recover boundaries by subtracting or adding the duration and dividing by two. Reject fractional frame boundaries.
2. To contain [a,b), require start ≤ a and end ≥ b. To avoid [u,v), require end ≤ u or start ≥ v. Apply duration and file limits.
3. Rank only eligible intervals. If none survive, identify the conflicting constraints instead of shifting the cue silently.

## Check

Within [0,6), length-three excerpts containing [2,3) start at 0, 1 or 2. Excluding [4,5) removes only start 2. The interval ending at 4 remains valid.

## Watch for

A high score at a permitted center may belong to an excerpt extending into the excluded region. Check both endpoints.

## Deliver

Return eligible intervals, scores and exclusion reasons for higher-ranked alternatives.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4 · PDF 260–260. Independent application and numerical check.

Keywords — scape plot mask | excerpt anchors | interval exclusion
