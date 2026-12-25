---
name: fmp-impulse-response
description: "Distinguish broadband transient energy from a sustained pitched peak in an analysis window."
---

# Check transient spectral coverage

Distinguish broadband transient energy from a sustained pitched peak in an analysis window.

1. Isolate an attack and a nearby quiet or steady window with the same length. Note whether the attack lies at the taper edge.
2. Use a unit impulse in a rectangular test frame to establish the expected scale. Then compare a narrow multi-sample pulse and inspect the resulting spectral envelope.
3. Check the measured event over neighboring frames. Follow persistent narrowband energy separately from isolated broadband activity.

## Check

A one-sample unit impulse in an eight-point unscaled DFT gives magnitude 1 in all bins. Two adjacent unit samples cancel at the Nyquist bin.

## Watch for

A tapered window can attenuate a boundary impulse. Compare a shifted window before blaming the input or classifier.

## Deliver

Report transient position, bandwidth evidence and any window-dependent changes.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.3.3.2 · PDF 103–105. The procedure and check are independent applications.

Keywords — impulse spectrum | transient bandwidth | short pulse | flat magnitude
