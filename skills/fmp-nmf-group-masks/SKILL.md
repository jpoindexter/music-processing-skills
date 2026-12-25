---
name: fmp-nmf-group-masks
description: "Turn labeled factor activations into separate component estimates while preserving details of the original mixture."
---

# Reconstruct groups from fitted factors

Turn labeled factor activations into separate component estimates while preserving details of the original mixture.

1. Assign each fitted contribution to a source group using event labels. Split shared activation rows by event timing before grouping and prevent double counting.
2. Sum template and activation outer products within each group. Normalize estimates by the total modeled magnitude per bin and reserve unsupported bins for a remainder.
3. Multiply the complex mixture by each weight and invert with identical parameters. Check the sum including the remainder against the mixture.

## Check

For modeled group magnitudes 2 and 3 with observed coefficient 10i, expect estimates 4i and 6i. If both predictions vanish, assign all 10i to the remainder.

## Watch for

Normalization can hide poor fit by distributing unmodeled energy. Inspect the magnitude residual separately from the waveform sum.

## Deliver

Report group membership, shared events, unsupported bins, model error and reconstruction error.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.3.3.1 · PDF 487–488. The procedure and check are independent applications.

Keywords — NMF group separation | component ratio masks | factor stem reconstruction
