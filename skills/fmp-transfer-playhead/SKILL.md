---
name: fmp-transfer-playhead
description: "Use when switching recordings should preserve the current musical position across different timelines."
---

# Transfer a playhead between performances

Use when switching recordings should preserve the current musical position across different timelines.

1. Convert aligned frame pairs to seconds using each recording's own hop and origin. Sort by source time and group duplicate source positions.
2. Keep the target interval at each duplicate and choose a documented representative such as its midpoint. Interpolate between reliable neighboring correspondences only within the same continuous passage.
3. Construct the reverse map from the original pairs. Test forward and reverse transfers at independent landmarks, recording uncertainty where many positions correspond.

## Check

For source anchors 2 and 6 seconds linked to target 5 and 11 seconds, seeking from 4 seconds should return 8 seconds. The reverse should return 4.

## Watch for

Scaling by total duration ignores local tempo changes. Flag unsupported gaps and seek to a trusted landmark only with an explicit fallback.

## Deliver

Return target position, bracketing matches, ambiguity range and round-trip error.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.3.1.1 · PDF 172–173. The procedure and check are independent applications.

Keywords — interpretation switcher | cross recording seek | playhead mapping
