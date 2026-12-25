---
name: fmp-midi-clock
description: "Convert PPQN MIDI timestamps with tempo changes to seconds or audio sample indices."
---

# Convert MIDI ticks to elapsed time

Convert PPQN MIDI timestamps with tempo changes to seconds or audio sample indices.

1. Read the file division mode. This calculation needs ticks per quarter note. Use the declared frame clock separately for timecode-based divisions.
2. Order the effective tempo changes. Accumulate elapsed time up to each change using the preceding tempo. For a span add ticks times microseconds per quarter divided by PPQN and one million.
3. Map a query using the last anchor at or before the requested tick. Round to the output sample only at the end. Test continuity across each change.

## Check

At 480 PPQN, 480 ticks at 500000 microseconds per quarter and 480 at 400000 last 0.9 seconds, or 43200 samples at 48 kHz.

## Watch for

A time signature change alone does not change the duration of one quarter note. Flag conflicting tempo events at the same tick.

## Deliver

Return clock mode, tempo anchors, elapsed times and rounding error.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.2.2 · PDF 39–41. The procedure and check are independent applications.

Keywords — PPQN | tempo map | ticks to seconds | MIDI clock
