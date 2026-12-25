---
name: fmp-gain-residual
description: "Fit a signed gain between aligned sample windows and measure the unexplained remainder before blaming the volume control."
---

# Check whether two signals differ only by gain

Fit a signed gain between aligned sample windows and measure the unexplained remainder before blaming the volume control.

1. Match sample rate, latency, polarity convention, channel and excerpt. Exclude other sources. If the reference has zero energy, stop. Keep both arrays in the same linear units.
2. Divide the dot product of reference and output by reference energy. Multiply the reference by this fitted scalar and subtract it from the output. Use the gain-residual lab to compute the residual norm divided by the output norm.
3. Compare with the known rounding or noise floor across several windows. A negative fit indicates inversion. A large residual warrants checking delay, filtering or distortion before measuring simple attenuation. A silent output has undefined relative error.

## Check

Reference [1, −1] and output [−0.5, 0.5] fit −0.5 exactly. Output [0.5, 0.5] has the same RMS but the fit is zero and the relative residual is one.

## Watch for

A short pure tone can fit an inverted copy after a time shift. Never infer a wiring fault from one window.

## Deliver

Return the signed gain, residual fraction, alignment assumptions and whether a gain-only model is plausible.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.2.3.3 · PDF 89–90. Independent application and example.

Keywords — null test | gain matching | signed scale | polarity inversion | residual
