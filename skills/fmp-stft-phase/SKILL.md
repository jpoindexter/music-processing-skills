---
name: fmp-stft-phase
description: "Explain divergent complex STFT phase despite matching spectrogram magnitudes."
---

# Reconcile STFT phase origins

Explain divergent complex STFT phase despite matching spectrogram magnitudes.

1. Check that both transforms use identical samples, taper, padding, FFT size, exponent and normalization.
2. For a negative-exponent local DFT indexed from frame start s, multiply bin k by exp(−i 2πks/N) to express it with absolute sample indices.
3. Compare complex residuals on strong bins across multiple frame starts. Verify magnitudes are invariant under the rotation.

## Check

With N = 8, k = 1 and s = 2, multiplying the local coefficient by −i should recover the global coefficient.

## Watch for

If one implementation also shifts the window within the FFT buffer, account for that origin separately. Never rotate magnitudes as a substitute.

## Deliver

Return both origin conventions, the correction and the residual.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.5.1.1 · PDF 120–122. The procedure and check are independent applications.

Keywords — local phase | global phase | STFT convention | frame rotation
