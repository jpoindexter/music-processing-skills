---
name: fmp-spectrum-energy
description: "Audit spectral power when DC, Nyquist or the final bin of an odd-length transform may be weighted incorrectly."
---

# Recover time-domain energy from a real half spectrum

Audit spectral power when DC, Nyquist or the final bin of an odd-length transform may be weighted incorrectly.

1. Obtain the transform length N and the raw nonnegative-frequency coefficients of a real frame with unscaled forward DFT. Require floor(N/2)+1 bins. Undo any display scaling before taking squared magnitudes.
2. Count DC once and the last bin once only for even N. Count each other bin twice because its negative partner has equal power. Divide this weighted sum by N for total energy.
3. Compare with the sum of squares of the exact windowed input. For mean square divide by the number of samples being averaged, explicitly stating whether zero padding belongs in that count.

## Check

For N=4 the input [1,0,1,0] has magnitudes [2,0,2]. The energy is (4+4)/4 = 2. A length-three unit impulse gives [1,1] and energy (1+2)/3 = 1.

## Watch for

Doubling amplitude before squaring quadruples power. The number of returned bins alone cannot identify odd versus even N.

## Deliver

Report normalization, bin weights, recovered energy and residual against the actual analysis frame.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.4.4 · PDF 117–118. Independent application and example.

Keywords — Parseval | spectral power | real FFT | Nyquist weights | energy conservation
