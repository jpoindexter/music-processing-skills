---
name: fmp-tempo-profile
description: "Distinguish a global speed difference from local pacing changes in two aligned performances."
---

# Compare expressive timing after removing overall speed

Distinguish a global speed difference from local pacing changes in two aligned performances.

1. Select corresponding ordered landmarks covering the same musical span. Omit jumps and unmatched passages. Keep positive durations in seconds between consecutive shared landmarks.
2. Divide total elapsed time in B by total elapsed time in A on the selected intervals. For each interval divide its B to A duration ratio by this global scale. Values above one indicate a relatively longer duration in B.
3. Shift uncertain interior landmarks within their timing error and repeat. Compare neighboring intervals together before interpreting isolated excursions.

## Check

Durations [2,2] and [3,3] give scale 1.5 and normalized ratios [1,1]. With [2,4] in B the scale remains 1.5, but the ratios become 2/3 and 4/3.

## Watch for

A late interior timestamp stretches one interval and compresses the next. This alone cannot identify a performer or establish intent.

## Deliver

Return the shared span, time scale, local ratios, uncertainty and changes robust to regrouping.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.4.4 · PDF 183–184. Independent application and example.

Keywords — expressive timing | performance comparison | normalized duration | global speed ratio
