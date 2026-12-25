---
name: fmp-nmf-ambiguity
description: "Test source identity when multiple nonnegative factorizations fit exactly."
---

# Test whether an exact factorization identifies sources

Test source identity when multiple nonnegative factorizations fit exactly.

1. Fix input and component count. Verify nonnegativity and recompute both products.
2. Normalize nonzero template columns to unit sum. Multiply corresponding activation rows by removed scales. Flag unused components.
3. Match templates across permutations. Compare individual outer products to locate disputed bins.

## Check

Use identity templates and activation rows [2,1] and [1,2]. Swap factors. Both products match, yet component one contributes 1 versus 0 at row 1, column 2. No permutation aligns the template shapes.

## Watch for

Repeated convergence to one solution cannot establish uniqueness.

## Deliver

Return normalized templates, reconstruction errors and disputed assignments.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8 · PDF 502–502. Chapter exercises inform this independent application.

Keywords — NMF nonuniqueness | factor permutation | decomposition ambiguity
