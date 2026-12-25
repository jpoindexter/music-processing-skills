---
name: fmp-diagonal-search
description: "Locate every low-cost occurrence of a query when query and reference advance at the same rate."
---

# Find repeated excerpts at a fixed tempo

Locate every low-cost occurrence of a query when query and reference advance at the same rate.

1. Build frame distances between query and reference features sampled at equal rates. Reject windows crossing a recording boundary.
2. At each candidate start average distances along the full query diagonal. Include the last legal start and skip references shorter than the query.
3. Select low local minima and suppress nearby detections of the same occurrence. Keep well separated repetitions and flag an exact self match separately.

## Check

For distance rows [4,0,3,0,6] and [8,4,0,7,0], starts 0 through 3 score 4, 0, 5 and 0. Retain both zero minima.

## Watch for

Steady tempo drift raises diagonal costs even for related material. Inspect tilted low-cost bands before rejecting correspondence.

## Deliver

Give start and end times, mean costs and the suppression radius.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.2.2 · PDF 399–401. The procedure and check are independent applications.

Keywords — diagonal cost scan | fixed tempo excerpt search | matching function minima
