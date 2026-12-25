---
name: fmp-chord-templates
description: "Build an interpretable frame classifier for major and minor labels from twelve channel chroma."
---

# Score triads from chroma

Build an interpretable frame classifier for major and minor labels from twelve channel chroma.

1. Verify the channel origin and increasing pitch direction. Separate silent frames before normalizing each active column to unit Euclidean length.
2. Make two binary masks with a root, perfect fifth and either a major or minor third. Rotate both masks through twelve roots and normalize them identically.
3. Take the dot product with every mask. Retain the winning score, runner up and all exact ties before merging adjacent identical labels.

## Check

An exact unit template scores 1 against itself and 2/3 against a template sharing two active bins. A zero column must produce no confident label.

## Watch for

Octave folding removes bass position. Preserve separate low frequency evidence if the output must distinguish inversions.

## Deliver

Return timed label candidates, score margins and a mask of unsupported frames.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.2.1 · PDF 268–282. The procedure and check are independent applications.

Keywords — binary triad classifier | chroma cosine baseline | chord inversion invariance
