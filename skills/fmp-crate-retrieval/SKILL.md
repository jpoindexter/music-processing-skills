---
name: fmp-crate-retrieval
description: "Build an explainable music recommendation shortlist from a seed set and user constraints."
---

# Rank candidates for a smart crate

Build an explainable music recommendation shortlist from a seed set and user constraints.

1. Define the purpose of the crate and supply a positive seed plus a counterexample. Apply hard availability, format and user exclusion rules before scoring.
2. Choose features appropriate to that purpose. Normalize distances on a calibration set. Separate tempo compatibility, tonal evidence and timbral similarity. Expose missing features and weights.
3. Rerank to avoid near duplicates and excessive artist repetition. Show suggestions and reasons before writing any crate. Evaluate against a withheld set of human choices.

## Check

With normalized distances 0.1 and 0.9 weighted 3 to 1, the score is 0.3. A second item with both distances 0.4 ranks behind it. A missing file is excluded first.

## Watch for

Similarity alone cannot certify a good transition. Check phrase and energy compatibility before proposing an order.

## Deliver

Return a ranked preview, reason codes, exclusions and uncertainty.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.4.5 · PDF 430–430. The procedure and check are independent applications.

Keywords — automatic playlist | smart crates | similar songs | music recommendation | DJ set order
