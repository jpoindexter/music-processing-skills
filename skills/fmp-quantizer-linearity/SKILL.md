---
name: fmp-quantizer-linearity
description: "Check whether quantization or saturation invalidates moving gain or summation across a processing boundary."
---

# Detect nonlinear gain staging

Check whether quantization or saturation invalidates moving gain or summation across a processing boundary.

1. Fix initialization, sample format, rounding, full scale and any random seed. Use identical short numeric inputs for both processing orders.
2. Test additivity by comparing the converted sum with the sum of converted inputs. Separately test scaling before and after the same conversion.
3. Repeat below full scale and near an endpoint. Attribute failures to the first differing stage and keep float intermediates available for comparison.

## Check

For nearest rounding on a 0.1 grid, two values of 0.04 individually round to zero. Their sum rounds to 0.1. No overload is necessary for the mismatch.

## Watch for

Noise shaping and dither introduce state or randomness. A sample difference without state control cannot identify the cause.

## Deliver

Return a minimal counterexample, rounding policy and the earliest operation whose order matters.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2 · PDF 136–136. Chapter exercises inform this independent application.

Keywords — additivity | nonlinear quantization | mixer rounding | gain order
