---
name: fmp-stft-comparison
description: "Separate the visual effects of frame spacing, window duration and zero padding when two spectrograms disagree."
---

# Isolate the cause of a changed spectrogram

Separate the visual effects of frame spacing, window duration and zero padding when two spectrograms disagree.

1. Use the identical input slice and sample rate. Align physical frame centers. Fix the display floor, color mapping, window family and normalization. Record transform size, nonzero window length and hop separately.
2. Change only the transform size by padding. Then restore it and reduce only the hop. Finally vary the window length at fixed transform size and hop, applying the same amplitude calibration.
3. Compare a pair of nearby steady components and a short isolated event in the same physical bounds. Report bin spacing, column spacing and measured width of the event separately.

## Check

At 48 kHz a 960-sample window spans 20 ms. Padding its transform to 1920 halves bin spacing from 50 to 25 Hz. Reducing a 240-sample hop to 120 instead halves the column spacing from 5 to 2.5 ms.

## Watch for

More columns or finer bin spacing alone cannot establish that two sources became resolvable. Different interpolation modes can hide an unchanged underlying matrix.

## Deliver

Return the controlled comparison and the smallest parameter change that explains the observation.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.5.3.2 · PDF 129–130. Independent application and example.

Keywords — zero padding | spectrogram comparison | hop vs window | display interpolation
