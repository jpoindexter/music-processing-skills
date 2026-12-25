---
name: fmp-stft-edge-artifacts
description: "Determine whether a start or end transient is introduced by finite window boundaries."
---

# Investigate spectrogram edge stripes

Determine whether a start or end transient is introduced by finite window boundaries.

1. Find the first and last frames whose windows reach outside the signal. Record padding convention, hop, alignment and the number of valid samples in each window.
2. Compare the original result with an otherwise identical analysis using a different boundary extension. Also examine a constant-valued control and one fully interior frame.
3. If the broadband response moves with the boundary, mark affected events as low confidence. Verify any genuine onset against the original samples before discarding it.

## Check

A rectangular four-sample view of [0,0,1,1] after zero padding has Nyquist magnitude 0 but a nonzero first AC bin. The extended constant frame [1,1,1,1] has only DC.

## Watch for

Padding may conceal a genuine abrupt start. Preserve the observed duration and do not silently trim the track.

## Deliver

Report suspect frame indices, alternate-padding results and any onset decisions that change.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2 · PDF 139–139. Chapter exercises inform this independent application.

Keywords — spectrogram stripes | false onset | padding discontinuity | boundary artifact
