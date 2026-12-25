---
name: fmp-pitch-spelling
description: "Resolve octave labels, accidentals and enharmonic pitch names across symbolic formats."
---

# Preserve pitch spelling

Resolve octave labels, accidentals and enharmonic pitch names across symbolic formats.

1. Confirm the middle-C convention and whether written or sounding pitch is required. Keep the original letter, accidental and octave intact.
2. For the C4 = MIDI 60 convention, add the natural letter offset from C and the signed accidental to 12 times (octave + 1). Apply instrument transposition separately.
3. Compare modulo 12 only if the task ignores register. Convert back using the saved spelling when exporting a score.

## Check

B sharp 3 and C4 both produce 60. A pitch-class lookup should group them, while a spelling round trip should distinguish them.

## Watch for

Reducing the accidental modulo 12 before the octave calculation hides octave crossings. Unknown conventions require an anchor.

## Deliver

Report the anchor, spelling, absolute semitone number and any unresolved transposition.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.1.1 · PDF 29–32. The procedure and check are independent applications.

Keywords — pitch class | octave numbering | enharmonic | MIDI note name
