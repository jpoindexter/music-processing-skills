---
name: fmp-landmark-survival
description: "Choose how many targets to store per anchor when degraded clips lose spectral landmarks."
---

# Budget fingerprint fan-out from peak survival

Choose how many targets to store per anchor when degraded clips lose spectral landmarks.

1. Estimate the probability a of retaining an anchor and the conditional survival probability p of a target given that anchor. Use matched peak coordinates under the actual tolerances.
2. For F distinct conditionally independent targets with equal p, compute usable anchor probability a × (1 − (1 − p)^F). Compare this with the posting cost F per anchor. The probability cannot exceed a.
3. Choose the smallest affordable F meeting the desired probability. If none qualifies, report the shortfall. Validate against measured usable anchors on held-out clips, especially under correlated losses.

## Check

With a = 0.8 and p = 0.5, two targets give 0.60 and three give 0.70. Three is the first count to reach 0.65.

## Watch for

A single dropout can remove a whole target neighborhood. Counting multiple surviving pairs as independent anchors exaggerates coverage.

## Deliver

Return the probability curve, posting budget, chosen fan-out and observed departure from the model.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7 · PDF 434–434. The workflow and example are independent applications.

Keywords — fingerprint reliability | landmark survival probability | fan out budget
