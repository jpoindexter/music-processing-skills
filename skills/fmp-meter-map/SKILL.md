---
name: fmp-meter-map
description: "Convert written durations, changing meter and pickup measures into beat and bar positions."
---

# Map meter and pickups

Convert written durations, changing meter and pickup measures into beat and bar positions.

1. Separate the notated beat unit from the pulse a listener counts. Record the first complete downbeat and any shortened pickup.
2. Use rational quarter-note units. A full measure occupies numerator times 4 divided by denominator. Expand dots and tuplets before accumulating each voice separately.
3. Build a piecewise bar map at signature changes. Check the last offset of each voice, including rests and tied durations, against its expected span.

## Check

In 6/8 a full bar spans 3 quarters. With a one-eighth pickup the first two full bars start at 0.5 and 3.5 quarters, even if counted as two pulses each.

## Watch for

A time signature alone does not locate the first downbeat. Preserve uncertainty instead of shifting the entire grid.

## Deliver

Return bar starts, meter changes, pulse assumptions and unmatched spans.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.1.2 · PDF 31–36. The procedure and check are independent applications.

Keywords — time signature | bar numbering | anacrusis | downbeat
