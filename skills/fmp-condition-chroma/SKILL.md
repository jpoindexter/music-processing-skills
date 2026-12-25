---
name: fmp-condition-chroma
description: "Use when loud partials dominate chroma similarity or quiet frames generate unstable matches."
---

# Control chroma dynamic range

Use when loud partials dominate chroma similarity or quiet frames generate unstable matches.

1. Estimate a floor from quiet input frames. Retain an explicit validity mask so downstream comparisons can distinguish unreliable observations.
2. Apply log1p of gain times each nonnegative entry. Compare several gains on both noisy frames and known matches, measuring how much weaker components gain relative weight.
3. Divide each valid vector by its Euclidean norm after compression. If a norm vanishes, invalidate that frame and store zeros. Pass the mask along with the vectors.

## Check

With gain 1, entries 1 and 3 compress to log 2 and log 4. Their normalized values are approximately 0.447 and 0.894. An empty frame stays invalid.

## Watch for

Nonlinear compression before normalization changes sensitivity to overall gain. Retest after scaling input energy.

## Deliver

Record gain, floor units, masked fraction and similarity changes against the uncompressed baseline.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.1.2.1 · PDF 150–152. The procedure and check are independent applications.

Keywords — chroma log compression | silent frame normalization | chroma noise floor
