---
name: fmp-spectral-leakage
description: "Explain sidelobes or unstable peak heights caused by truncating a finite analysis frame."
---

# Diagnose spectral leakage

Explain sidelobes or unstable peak heights caused by truncating a finite analysis frame.

1. Compare the expected frequency with the actual bin grid and express the offset in fractions of a bin.
2. Hold the sample span and frequency fixed. Compare rectangular and tapered windows after accounting for their different coherent gains.
3. Inspect both main-lobe width and leakage outside it. Repeat with a longer span if two nearby components remain unresolved.

## Check

At 8000 Hz with 800 samples, 400 Hz fits 40 cycles. At 405 Hz the frame holds 40.5 cycles. Rectangular analysis spreads the latter across bins.

## Watch for

Padding inserts more frequency samples without adding observed cycles. Do not treat a denser plot as new resolving power.

## Deliver

Report span, fractional offset, window normalization and peak-versus-leakage tradeoff.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.5.1.2 · PDF 122–125. The procedure and check are independent applications.

Keywords — spectral leakage | sidelobes | scalloping | Hann | window choice
