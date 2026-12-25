---
name: fmp-estimate-scape-work
description: "Use when deciding whether every candidate excerpt can be scored within a computation budget."
---

# Estimate the work of an exhaustive fitness scape plot

Use when deciding whether every candidate excerpt can be scored within a computation budget.

1. Count N frames and list allowed integer lengths from 1 through N. For length M, count N minus M plus one possible starts.
2. For a fresh repeat search per candidate, multiply its N by M grid size by the start count. Sum over lengths and track the largest single grid separately.
3. Time representative searches on the same machine. Use measured cells per second to estimate runtime and recalculate after restricting durations.

## Check

At N equal to 5, lengths 2 and 3 require four grids of 10 cells and three of 15, totaling 85. All lengths require 175 cells.

## Watch for

Total cell visits grow quartically for exhaustive searches. Sequential processing can reuse the workspace.

## Deliver

Report candidate count, total cell visits, largest grid, timing assumptions and excluded lengths.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4 · PDF 260–260. The procedure and check are independent applications.

Keywords — fitness scape complexity | thumbnail search budget | candidate grid workload
