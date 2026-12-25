---
name: fmp-triad-quality
description: "Identify diminished and augmented candidates that a major or minor vocabulary would mislabel."
---

# Test altered triads for root ambiguity

Identify diminished and augmented candidates that a major or minor vocabulary would mislabel.

1. Use three distinct, reliable simultaneous pitch classes. Keep spelling and bass evidence separately. Flag incomplete or extended sets for another model.
2. Try each member as root. Reduce the other offsets modulo twelve and sort. A pair of 3 and 6 supports diminished, 4 and 8 augmented, 3 and 7 minor, 4 and 7 major.
3. Keep every matching root. If the destination vocabulary excludes this quality, return an unsupported label before evaluating any approximation.

## Check

The set {1,4,7} matches a single diminished root at 1. The set {1,5,9} matches augmented roots at all three positions.

## Watch for

The lowest note alone cannot resolve a symmetric set. Harmonic context or reliable spelling can add evidence.

## Deliver

List supported root and quality pairs, unresolved ties and any vocabulary loss.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.1.2.1 · PDF 268–270. Independent application and example.

Keywords — diminished triad | augmented triad | symmetric pitch set
