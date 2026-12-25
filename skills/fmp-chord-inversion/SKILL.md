---
name: fmp-chord-inversion
description: "Recover bass position when different voicings produce the same chord label."
---

# Identify a triad inversion

Recover bass position when different voicings produce the same chord label.

1. Take simultaneous sounding pitches in semitones. Save the lowest pitch before collapsing octave doubles into distinct pitch classes.
2. Try each class as root. Subtract it modulo twelve and match the sorted offsets against [0, 4, 7] or [0, 3, 7].
3. Locate the saved bass in the matched offsets. A root gives root position, a third gives first inversion and a fifth gives second inversion.

## Check

MIDI pitches [54, 57, 62, 69] share a D major mask with [50, 54, 57]. Their bass offsets are 4 and 0 respectively, so only the first voicing is inverted.

## Watch for

If only folded chroma survives, leave the inversion unresolved. Flag extra tones before assuming a triad.

## Deliver

Return the root, quality, bass and inversion with any unsupported tones.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.1.2.2 · PDF 270–271. The procedure and check are independent applications.

Keywords — chord inversion detection | triad bass note | doubled voicing
