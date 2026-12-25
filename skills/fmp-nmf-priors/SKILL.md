---
name: fmp-nmf-priors
description: "Choose constraints for factorization when components bleed or split across sources."
---

# Test source separation priors

Choose constraints for factorization when components bleed or split across sources.

1. Inspect the unconstrained component spectra and time activations first. Define a concrete failure such as a sustained tone spread over alternating factors.
2. Change one assumption at a time. Compare temporal continuity for sustained sources, sparse activations for isolated attacks or restricted template support for known ranges.
3. Normalize factors consistently before comparing penalties. Use a held-out example with both overlapping and isolated events. Evaluate source leakage independently from total reconstruction error.

## Check

Activations [0,1,0,1] and [0,0,1,1] have equal total mass. Their sums of absolute first differences are 3 and 1. A continuity penalty prefers the second.

## Watch for

Excessive smoothing can erase genuine repeated attacks. Inspect onsets and residuals alongside the fit.

## Deliver

Return the prior, baseline comparison, affected events and failure tradeoff.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.4.3 · PDF 494–495. The procedure and check are independent applications.

Keywords — NMF regularization | template leakage | sparsity | activation continuity
