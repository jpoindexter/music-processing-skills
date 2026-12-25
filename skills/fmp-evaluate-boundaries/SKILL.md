---
name: fmp-evaluate-boundaries
description: "Use when estimated section changes can fall near reference times and multiple predictions compete for one match."
---

# Score boundaries without duplicate credit

Use when estimated section changes can fall near reference times and multiple predictions compete for one match.

1. Sort both lists in the same units. Decide whether forced start and end markers count. Fix an inclusive timing tolerance before looking at scores.
2. Apply a one-to-one scoring convention. Pair the earliest remaining times if within tolerance, consuming both. Otherwise discard the earlier time as unmatched. Count leftovers after either list ends.
3. Compute precision and recall from matched counts over predictions and references respectively. Compare exact and tolerant F1 and flag crowded neighborhoods.

## Check

References at 5 and 10 seconds with predictions at 4.9, 5.1 and 10.2 and tolerance 0.25 yield two matches, one extra, precision two thirds, recall 1 and F1 of 0.8.

## Watch for

Maximizing match count need not minimize total timing error. Use a separate tie-breaking objective when reporting localization quality.

## Deliver

Publish matches, misses, extras, tolerance, endpoint convention and both scores.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.5.4 · PDF 245–246. The procedure and check are independent applications.

Keywords — boundary F1 tolerance | one to one boundary matching | duplicate cut detection
