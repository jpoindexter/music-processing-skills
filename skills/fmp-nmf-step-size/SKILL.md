---
name: fmp-nmf-step-size
description: "Investigate unstable additive gradient steps when a factor must remain nonnegative."
---

# Backtrack a projected factor update

Investigate unstable additive gradient steps when a factor must remain nonnegative.

1. Hold the other factor fixed. Save the starting iterate and objective value. Compute a verified gradient at the saved point and select a positive trial step.
2. Subtract the scaled gradient from the saved point, then clamp negative trial entries to zero and preserve any fixed entries. Recompute the same objective. Reject nonfinite or increasing loss and halve the step from the same starting point.
3. Stop at a meaningful decrease, an unchanged projected iterate or a preset retry limit. Report a stall separately from convergence and check the objective again after updating the other factor.

## Check

For loss (x − 2)² at x = 1, the gradient is −2. Step 1.5 gives x = 4 and loss 4, above the initial 1. Step 0.75 gives x = 2.5 and loss 0.25.

## Watch for

This check concerns additive projected descent. Multiplicative updates have a different rule for zero entries.

## Deliver

Return the accepted step or stop reason, loss trace, clipped entries and number of retries.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.3.1.2 · PDF 476–477. Independent application and example.

Keywords — projected descent | backtracking step size | nonnegative optimization
