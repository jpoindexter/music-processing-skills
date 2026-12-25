---
name: fmp-chord-ambiguity
description: "Trace a disputed chord label to missing tones, competing partials or the duration of the analysis window."
---

# Explain competing chord labels

Trace a disputed chord label to missing tones, competing partials or the duration of the analysis window.

1. Compare the two highest scoring templates and list shared bins separately from the bins that distinguish them. Inspect the latter in the original spectrum.
2. Test whether a partial of a strong lower component explains the disputed energy. Check its persistence when the lower component weakens.
3. Rescore a short interior window and a longer span bounded by harmonic changes. Look for staggered components completing a broken chord or spillover from adjacent events.

## Check

With only a unit root and unit fifth, normalized major and minor masks both score about 0.8165. Adding a unit minor third raises the minor score to 1.

## Watch for

A deterministic tie break can resemble strong evidence. Preserve the original score gap before smoothing.

## Deliver

Show the alternative labels and which intervention changed the ranking.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.2.3 · PDF 285–291. The procedure and check are independent applications.

Keywords — missing third diagnosis | chord tie investigation | broken chord segmentation
