---
name: fmp-fingerprint-calibration
description: "Decide when a degraded excerpt carries enough evidence to name a recording."
---

# Calibrate recording identification

Decide when a degraded excerpt carries enough evidence to name a recording.

1. Group excerpts by recording before splitting development and test data. Include unfamiliar recordings and similar alternate performances among the negatives.
2. Vary query duration, start offset, codec degradation and background interference independently. Keep a clean query for every source.
3. On development data choose minimum support and a lead over the runner up to meet a false acceptance budget. Freeze both before testing.

## Check

With support at least 8 and lead at least 3, scores of 10 and 8 must abstain. Scores of 8 and 5 must identify the leader.

## Watch for

A closed catalog test can conceal forced guesses. Count unknown queries accepted separately from known queries missed.

## Deliver

Report error counts by condition, query duration, latency and decision thresholds.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.1.1 · PDF 381–382. The procedure and check are independent applications.

Keywords — fingerprint rejection threshold | noisy clip benchmark | recording false accepts
