---
name: fmp-signal-clock
description: "Reconcile duration, sample count and frame indices before comparing digital audio."
---

# Define a signal clock

Reconcile duration, sample count and frame indices before comparing digital audio.

1. Identify whether each count is per-channel frames or scalar values. Recover the source rate and the initial frame time. Use a separate clock after any rate conversion.
2. Represent each slice by start-inclusive and end-exclusive frame numbers. Compute elapsed time from index differences divided by sample rate.
3. Convert both endpoints under one rounding policy before subtracting. Check adjacent slices share an endpoint and that their counts sum to the original length.

## Check

Two seconds of stereo at 48 kHz have 96000 frames and 192000 scalar values. The last frame is at 95999/48000 seconds.

## Watch for

Container duration may include priming or padding. Confirm decoded frame counts before attributing a mismatch to clock drift.

## Deliver

Report units, endpoint policy, measured frame count, duration and any offset.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.2.2.1 · PDF 85–86. The procedure and check are independent applications.

Keywords — sample rate | duration mismatch | sample index | off by one
