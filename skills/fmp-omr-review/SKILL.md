---
name: fmp-omr-review
description: "Evaluate optical music recognition errors after scanning an authorized score."
---

# Audit optical score recognition

Evaluate optical music recognition errors after scanning an authorized score.

1. Retain image coordinates and model confidence for each detected object. Check deskew and staff assignment on a small annotated region.
2. Separate glyph recognition from relationships. Examine accidentals, beams, stems and noteheads against the correct voice and staff.
3. Validate summed durations per voice, allowing pickups. Prioritize corrections with downstream timing or pitch consequences. Keep uncertain marks for review.

## Check

One expected 4/4 voice totals 3.5 quarter units. Flag a half-quarter discrepancy. Do not insert a rest automatically.

## Watch for

Text OCR alone cannot infer musical relationships. A balanced measure can still have the wrong pitches.

## Deliver

Return region IDs, suspected relationships, consistency failures and unresolved human checks.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.2.4 · PDF 43–44. The procedure and check are independent applications.

Keywords — OMR | staff detection | score OCR | sheet music scan
