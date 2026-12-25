---
name: fmp-hpss-medians
description: "Separate horizontal ridges from broadband attacks in a magnitude spectrogram using directional medians."
---

# Estimate sustained and transient energy

Separate horizontal ridges from broadband attacks in a magnitude spectrogram using directional medians.

1. Keep the complex transform for later synthesis. On its magnitude grid identify which axis advances time and which increases frequency.
2. Choose odd filter lengths using hop duration and bin spacing. At each frequency take a running median over time to estimate sustained content.
3. Independently take a median across neighboring frequencies at each instant to estimate broadband transients. Repeat near boundaries under an explicit padding rule.

## Check

At a crossing with horizontal values [4,4,12,4,4] and vertical values [8,8,12,8,8], expect sustained estimate 4 and transient estimate 8. Increasing the center to 90 changes neither.

## Watch for

Filtering the second axis on the first filtered result erases evidence. Start each median from the original magnitude.

## Deliver

Return both estimates, physical filter spans, axis convention and edge behavior.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.1.1.1 · PDF 442–444. The procedure and check are independent applications.

Keywords — harmonic percussive separation | HPSS median filters | horizontal vertical spectrogram
