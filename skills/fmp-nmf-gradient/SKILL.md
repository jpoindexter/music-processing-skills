---
name: fmp-nmf-gradient
description: "Diagnose transposes, signs and scale factors in squared-error nonnegative matrix factorization."
---

# Check NMF gradients before tuning the solver

Diagnose transposes, signs and scale factors in squared-error nonnegative matrix factorization.

1. Use a small positive rectangular example. Freeze each factor in turn. For V ≈ WH form E = WH − V and use the sum of squared entries of E with no averaging.
2. The derivative for W is 2 E Hᵀ and for H is 2 Wᵀ E. Check dimensions and select individual positive entries away from constraints.
3. Perturb one entry by ±ε, restoring the seed between evaluations. Compare the difference of the two losses divided by 2ε with the analytic entry. Repeat with a smaller ε to distinguish numerical noise from a persistent error.

## Check

For one template W = [2,3]ᵀ, scalar H = 2 and target [5,4]ᵀ, residuals are [−1,2]ᵀ. The H derivative is 8 and the W derivatives are −4 and 8.

## Watch for

Projection, renormalization and simultaneous updates change the measured derivative. Disable those operations during the comparison and match the objective scaling.

## Deliver

Return the tested entries, loss convention, perturbations, derivative discrepancies and any axis mismatch.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.3.1.3 · PDF 477–479. The workflow and example are independent applications.

Keywords — NMF gradient check | squared loss derivatives | finite differences
