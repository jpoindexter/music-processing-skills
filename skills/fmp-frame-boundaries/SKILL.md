---
name: fmp-frame-boundaries
description: "Choose edge padding for frame analysis and keep artificial samples out of measurements."
---

# Handle finite signal boundaries

Choose edge padding for frame analysis and keep artificial samples out of measurements.

1. Mark the valid range in absolute sample indices. Decide whether the tool requires fixed-size frames, strictly causal access or full coverage of the last event.
2. Compare dropping incomplete frames with zero extension and a defined reflection rule. Track the valid sample count separately for energy normalization.
3. Check a constant signal at both edges, then an isolated final impulse. Map output times back to the original signal after discarding padded support.

## Check

A six-sample constant unit signal with frame length four and hop four has two valid samples in the last frame. With two zeros its full-frame RMS is √0.5. The valid-only RMS is 1.

## Watch for

Periodic extension can wrap the final event onto the first frame. Check whether that is appropriate for an actual loop.

## Deliver

Report padding, event coverage, boundary bias and frame validity.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.4.1 · PDF 111–113. The procedure and check are independent applications.

Keywords — finite signal | edge padding | short track | tail frames
