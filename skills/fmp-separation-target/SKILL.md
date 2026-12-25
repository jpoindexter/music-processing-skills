---
name: fmp-separation-target
description: "Choose an audio decomposition method for drum cues, melody, instrumental parts or requested stems."
---

# Choose a separation objective

Choose an audio decomposition method for drum cues, melody, instrumental parts or requested stems.

1. Specify the target, what counts as leakage and what side information exists. Separate a transient or sustained component request from a named instrument request.
2. For horizontal and vertical spectral structure consider harmonic-percussive separation. For a single prominent pitched source consider a frequency contour. For known templates consider constrained factorization.
3. Define an evaluation with overlapping and isolated sources. Track both target loss and contamination. Include a consistency check when components should sum to the input.

## Check

A mixture bin of 5 split into 2 and 3 has zero sum error. The wrong split of 4 and 1 also passes that check. Independent target evidence is necessary.

## Watch for

A pitched drum may enter a sustained component and a vocal consonant may enter a transient component. Avoid instrument labels without evidence.

## Deliver

Return a method, required inputs, label limits and independent quality check.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.1 · PDF 437–442. The procedure and check are independent applications.

Keywords — stems | drum isolation | vocal isolation | source target | separation method
