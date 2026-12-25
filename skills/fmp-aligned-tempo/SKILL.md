---
name: fmp-aligned-tempo
description: "Use when a known beat grid has been mapped to performance times and local tempo variation needs measurement."
---

# Derive tempo from aligned beat positions

Use when a known beat grid has been mapped to performance times and local tempo variation needs measurement.

1. Declare the beat unit and project reference beat positions into performance seconds. Check order, missing anchors and repeated timestamps before dividing time intervals.
2. For each analysis window divide sixty times its beat span by the elapsed performance seconds. Locate the estimate at the window midpoint and leave invalid windows unscored.
3. Repeat over longer windows. Compare abrupt changes against nearby alignment residuals and distinguish stable slowdowns from sensitivity to one misplaced anchor.

## Check

Four beats spanning 2.5 seconds give 96 BPM. Moving the end 0.5 seconds later gives 80 BPM. Coincident endpoints must produce an invalid estimate.

## Watch for

Counting both endpoint markers adds one beat. Use the difference between their beat positions.

## Deliver

Report the timed BPM series, beat unit, window span, missing estimates and unstable regions.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.3.2 · PDF 176–178. The procedure and check are independent applications.

Keywords — performance tempo curve | score aligned BPM | beat window slope
