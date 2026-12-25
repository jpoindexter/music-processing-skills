---
name: fmp-band-dtw
description: "Use when a predictable overall duration ratio permits skipping most frame pairs during alignment."
---

# Bound a global alignment corridor

Use when a predictable overall duration ratio permits skipping most frame pairs during alignment.

1. Draw a line between paired endpoints on the rectangular time grid. Convert tolerated drift in seconds to target frames and retain columns within that radius on each row.
2. Check that allowed moves connect the endpoints. Compute costs only inside the corridor and treat every exterior cell as unreachable. Handle a single-row input separately.
3. Compare the resulting path against a wider band or full search on a representative case. Record cost changes and boundary contacts away from the endpoints.

## Check

A 5 by 5 grid with radius 1 admits 13 cells. Radius 0 admits only 5 diagonal cells, excluding any one-frame detour.

## Watch for

A reachable terminal cell can still hide an excluded optimum. Widen the corridor when trusted anchors disagree.

## Deliver

Report band units, evaluated fraction, path cost, widening sensitivity and alignment error at anchors.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.2.2.3 · PDF 168–169. The procedure and check are independent applications.

Keywords — Sakoe Chiba band | Itakura parallelogram | global DTW constraint
