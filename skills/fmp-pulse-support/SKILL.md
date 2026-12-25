---
name: fmp-pulse-support
description: "Assess whether a low local pulse peak reflects disagreement between overlapping estimates or too few active windows."
---

# Separate weak pulse agreement from sparse coverage

Assess whether a low local pulse peak reflects disagreement between overlapping estimates or too few active windows.

1. At a candidate pulse time retain each signed unit-amplitude cosine value and its nonnegative taper weight. Exclude windows without usable periodic evidence and record how many remain.
2. Divide the positive part of the weighted cosine sum by the sum of active weights. Return unknown when that sum is zero. Compare support only near proposed peaks and state the minimum coverage required.
3. Repeat with the same timing and scaled onset strengths. With unchanged selected phases, frequencies and active windows, the normalized score should stay fixed. Compare alternative pulse levels separately.

## Check

Two aligned peaks with weights 0.5 each score 1. Replacing one peak with a trough gives 0. A single weight of 0.1 at its peak also scores 1 but lacks independent support.

## Watch for

This diagnostic is a normalized agreement measure, not a calibrated probability. A shared half-time error can score highly.

## Deliver

Report peak agreement, weight sum, active window count, competing levels and unsupported regions.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.3.1.2 · PDF 355–357. Independent application and example.

Keywords — pulse agreement | PLP confidence | sparse window support
