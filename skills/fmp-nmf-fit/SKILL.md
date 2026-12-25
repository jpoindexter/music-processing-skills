---
name: fmp-nmf-fit
description: "Learn additive spectral templates and time activations from a nonnegative magnitude matrix."
---

# Fit a nonnegative spectrogram model

Learn additive spectral templates and time activations from a nonnegative magnitude matrix.

1. For frequency by time data V, initialize positive template columns W and activation rows H at the chosen rank. Track squared error between V and WH.
2. Multiply H elementwise by the ratio of W transpose times V to W transpose times WH. Then multiply W by the ratio of V times H transpose to WH times H transpose using updated H.
3. Floor tiny denominators. Compare loss across iterations, ranks and seeds, stopping at a declared improvement tolerance or iteration limit.

## Check

For V with rows [2,4] and [3,6], initialize rank one W as [2,3] vertically and H as [1,1]. The first activation update gives [1,2] and zero squared error.

## Watch for

Low error does not identify instruments. Compare normalized templates and activation stability before assigning labels.

## Deliver

Return rank, seed, loss history, factors and unstable components.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.3.1.4 · PDF 475–481. The procedure and check are independent applications.

Keywords — NMF multiplicative updates | spectrogram factorization | nonnegative template learning
