---
name: fmp-cyclic-tempogram
description: "Compare rhythmic sections when repeated shifts between half and double tempo obscure a common trend."
---

# Fold tempo octaves

Compare rhythmic sections when repeated shifts between half and double tempo obscure a common trend.

1. Choose a positive reference BPM and resample tempo evidence onto a logarithmic grid with equal bin counts per doubling.
2. Divide each tempo by the reference, take the base two logarithm and subtract its floor. Pool evidence by that circular coordinate.
3. Normalize for unequal coverage across classes and compare sections using circular distances. Keep the unfolded rates for later synchronization.

## Check

With a reference of 80 BPM, rates 40, 80 and 160 all map to class 0. A rate of 120 maps near 0.585 and remains distinct.

## Watch for

A ridge crossing the last bin can reappear in the first without a tempo jump. Inspect both sides of the seam.

## Deliver

Report the folded representation, pooling rule and lost absolute rate information.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.2.4 · PDF 349–352. The procedure and check are independent applications.

Keywords — cyclic tempogram folding | log tempo classes | octave invariant rhythm
