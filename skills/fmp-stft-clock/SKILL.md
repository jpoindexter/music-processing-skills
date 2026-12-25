---
name: fmp-stft-clock
description: "Map spectrogram frame indices to source and playback timestamps with explicit padding."
---

# Align STFT frames to playback

Map spectrogram frame indices to source and playback timestamps with explicit padding.

1. Record source rate, frame length, hop, leading padding and whether the display timestamps the start, midpoint or end.
2. For zero-based frame m compute start = m times hop minus left padding. Add the selected reference offset in samples. Divide by source rate for source seconds.
3. Apply the playback mapping once. Compare an isolated event near the first and last full frames to catch padding and end truncation errors.

## Check

For a 1024-sample frame with center offset 512, hop 240 and no padding, frame 2 centers at sample 992, or about 20.667 ms at 48 kHz.

## Watch for

Some libraries use the geometric midpoint (N−1)/2. A constant half-window shift can masquerade as a Sync issue.

## Deliver

Return the sample formula, offset, frame spacing and edge policy.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.5.3.1 · PDF 127–129. The procedure and check are independent applications.

Keywords — STFT timestamp | frame center | hop size | spectrogram lag | frame origin
