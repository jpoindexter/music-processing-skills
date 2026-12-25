---
name: fmp-spectrogram-scale
description: "Balance transient localization, tonal separation and display contrast in a spectrogram."
---

# Choose spectrogram resolution

Balance transient localization, tonal separation and display contrast in a spectrogram.

1. Define the shortest event and closest frequencies that must be distinguished. Choose two candidate window durations and a common time grid.
2. Compare event smearing and frequency separation using the same reference level. Distinguish magnitude from squared magnitude before converting to a logarithmic scale.
3. Fix a finite floor and color range across views. Check whether boundaries or quiet components disappear under a plausible gain change.

## Check

At 48 kHz a 960-sample unpadded window samples frequency every 50 Hz. A 4800-sample window samples every 10 Hz but spans five times as much time.

## Watch for

A smaller hop makes a denser time grid without shortening the analysis window. Do not claim resolution from pixel count.

## Deliver

Return the selected window, hop, scale, floor and one sacrificed detail.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.5.2 · PDF 123–127. The procedure and check are independent applications.

Keywords — time frequency resolution | log compression | spectrogram settings | window length
