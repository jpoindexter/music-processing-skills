---
name: fmp-score-f0-regions
description: "Keep a melody tracker on the intended voice when a louder accompaniment attracts the unconstrained path."
---

# Constrain melody tracking with aligned events

Keep a melody tracker on the intended voice when a louder accompaniment attracts the unconstrained path.

1. Map authorized score events onto recording time using the actual alignment. Expand time and pitch bounds according to measured timing uncertainty and tuning variation.
2. Restrict pitch candidates to the allowed regions and preserve gaps as unvoiced. Resolve overlaps explicitly using the designated voice or flag the ambiguity.
3. Compare constrained paths with unconstrained salience peaks. Inspect sustained edge contacts and missing energy before widening individual regions.

## Check

For an allowed interval of frames 10 through 14 and bins 30 through 34, reject a stronger peak at bin 40 on frame 12. With no other region, frame 15 remains unvoiced.

## Watch for

A wrong event or alignment can force a plausible but false trajectory. Flag unsupported regions and retain the raw evidence.

## Deliver

Return region bounds, voiced path, rejected peaks and suggested alignment corrections.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.2.3.2 · PDF 468–470. The procedure and check are independent applications.

Keywords — score informed F0 | melody constraint regions | singer tracking bounds
