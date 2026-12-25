---
name: fmp-validate-dtw-path
description: "Use when an exported alignment may have dropped pairs, reversed axes or mixed index conventions."
---

# Validate an imported DTW path

Use when an exported alignment may have dropped pairs, reversed axes or mixed index conventions.

1. Confirm standard global DTW with unit moves. Record both positive sequence lengths N and M, axis order and index origin. Convert to one-based pairs without sorting.
2. Require integer coordinates within bounds, starting at (1,1) and ending at (N,M). Expect between the larger length and N plus M minus one pairs.
3. Subtract each previous pair from its successor. Accept only (1,0), (0,1) and (1,1). Stop at the first violation and retain both original pairs.

## Check

On a 3 by 3 grid, (1,1), (1,2), (3,3) passes the length and endpoint checks but fails on (2,1). Inserting (2,2) before the end repairs continuity.

## Watch for

Repeated row indices are legal. Removing them can create jumps.

## Deliver

Report the conventions, length bounds, first failing transition and whether the path is admissible.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.2.1.1 · PDF 159–160. The procedure and check are independent applications.

Keywords — validate DTW path | imported warping pairs | alignment continuity
