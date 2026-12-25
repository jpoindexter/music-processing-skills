---
name: fmp-beat-grid-audit
description: "Explain why a plausible pulse or correct BPM still produces a beat grid that misses reference taps."
---

# Diagnose beat grid errors

Explain why a plausible pulse or correct BPM still produces a beat grid that misses reference taps.

1. Align clocks and select a target metrical level. Compare intervals and signed timing residuals to distinguish constant phase offset, accumulating drift and doubled or missing beats.
2. Match estimated beats to reference times one to one in chronological order within a declared tolerance. Compute precision and recall using estimated and reference counts respectively.
3. Mark runs where both matched indices advance by one. Recompute scores counting only matches belonging to runs at least as long as a chosen minimum.

## Check

With six reference beats 500 ms apart and only the third estimate missing, a 30 ms tolerance gives five exact matches. Requiring runs of three retains only the final three.

## Watch for

Keep uncorrected scores. Without reference taps, compare trackers and flag disagreements for review without treating consensus as truth.

## Deliver

Report timing residuals, match counts and continuity by region.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.4.2 · PDF 368–369. The procedure and check are independent applications.

Keywords — beat grid phase drift | beat tracking continuity | one to one beat evaluation
