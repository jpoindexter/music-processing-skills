---
name: fmp-quantize
description: "Analyze level rounding, saturation and resolution in sample format conversion."
---

# Check amplitude quantization

Analyze level rounding, saturation and resolution in sample format conversion.

1. Write the representable codes, step size, endpoint policy and rounding rule. Distinguish overs from in-range samples before conversion.
2. Quantize representative values, decode them into the same amplitude units and subtract the original. Count clipped samples separately.
3. For uniform nearest rounding without dither, check that in-range absolute error stays within half a step. Test both signs and the upper endpoint.

## Check

With step 0.125 and a legal output of 0.375, input 0.34 rounds to 0.375. The error is +0.035, below the 0.0625 bound.

## Watch for

Clipped samples and added dither fall outside this deterministic check. Report them separately.

## Deliver

Provide resolution, signed error examples, peak absolute in-range error and clipping count.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.2.2.2 · PDF 86–87. The procedure and check are independent applications.

Keywords — PCM bit depth | quantizer | rounding error | clipping | quantization noise
