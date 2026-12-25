---
name: fmp-bin-map
description: "Map FFT indices to hertz, resolve negative bins and normalize a one-sided magnitude spectrum."
---

# Calibrate FFT bins

Map FFT indices to hertz, resolve negative bins and normalize a one-sided magnitude spectrum.

1. Record actual input rate, window length, FFT length and any zero padding. The frequency sampling interval is rate divided by FFT length.
2. Map above-half indices to signed frequencies by subtracting the FFT length before scaling. For real input keep DC through floor(N/2).
3. For bin-centered amplitude on an unscaled DFT, divide by the sum of the analysis window and double paired positive bins. Exclude DC and the even-length Nyquist bin from doubling.

## Check

At 48000 Hz with 2048 bins, bin 32 is 750 Hz and bin 2016 is −750 Hz. The real one-sided array has 1025 entries.

## Watch for

Odd lengths have no distinct Nyquist bin. A power display requires its own normalization.

## Deliver

Return units, bin spacing, frequency mapping and amplitude convention.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.4.4 · PDF 117–119. The procedure and check are independent applications.

Keywords — frequency bins | Nyquist bin | bin resolution | one sided spectrum | FFT size
