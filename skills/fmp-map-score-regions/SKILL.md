---
name: fmp-map-score-regions
description: "Use when page highlights and click-to-seek behavior must address the correct occurrence of a printed measure."
---

# Link score regions to performance time

Use when page highlights and click-to-seek behavior must address the correct occurrence of a printed measure.

1. Associate each recognized score region with page coordinates and a symbolic measure identifier. Check reading order and preserve distinct performance occurrences of repeated material.
2. Project aligned measure boundaries onto the performance timeline. Index half-open intervals by occurrence and build a reverse lookup from each page region to its possible starts.
3. Test both navigation directions immediately before and at page transitions. Use playback context to resolve a repeated region or present all occurrences if the context is insufficient.

## Check

If one rectangle maps to [4,7) and [15,18) seconds, time 16 selects its second occurrence. Time 18 selects neither. A context-free click has two possible starts.

## Watch for

A recognition error can shift every later region. Recheck the first inconsistent measure before correcting timestamps.

## Deliver

Provide region-to-time mappings, occurrence IDs, ambiguous clicks and failed transition checks.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.3.1.2 · PDF 174–176. The procedure and check are independent applications.

Keywords — score viewer navigation | measure bounding boxes | repeated measure mapping
