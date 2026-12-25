---
name: fmp-search-boundaries
description: "Detect impossible excerpt matches spanning adjacent recordings."
---

# Prevent matches across recording boundaries

Detect impossible excerpt matches spanning adjacent recordings.

1. Search tracks independently. Store local endpoints and costs. Map concatenated columns to track IDs.
2. Reject diagonal windows crossing tracks. For subsequence DTW restart at each track and forbid predecessor edges between tracks.
3. Compare endpoint scores against independent results. Verify each winning path visits only one track.

## Check

A forbidden column at 8 separates tracks ending at 7 and starting at 9. Reject a two-column jump from 7 to 9 even with zero endpoint costs.

## Watch for

One forbidden column suffices only for unit advances.

## Deliver

Return the widest allowed step and any differences from independent searches.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7 · PDF 434–435. Chapter exercises inform this independent application.

Keywords — concatenated audio search | subsequence DTW boundary | cross track matches
