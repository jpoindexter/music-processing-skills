---
name: fmp-landmark-pairs
description: "Reduce crowded fingerprint buckets while retaining matches after some peaks disappear."
---

# Pair spectral landmarks for selective lookup

Reduce crowded fingerprint buckets while retaining matches after some peaks disappear.

1. For each anchor search a bounded future time interval and frequency neighborhood. Cap target count with a stable selection order shared by query and index.
2. Encode anchor bin, target bin and elapsed frames together as the lookup key. Store the absolute anchor frame separately for offset voting.
3. Sweep target count on degraded clips. Track posting volume, surviving distinct anchors and identification rate alongside index size.

## Check

An anchor at frame 4 in bin 17 paired with frame 10 in bin 25 gives key (17,25,6). Moving both forward 80 frames preserves the key. Moving only the target changes it.

## Watch for

Several pairs can fail together when their shared anchor disappears. Count independent anchors before interpreting a burst of votes.

## Deliver

Return pairing bounds, fan out, index growth and survival results.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.1.4 · PDF 390–393. The procedure and check are independent applications.

Keywords — anchor target pairing | fingerprint fan out | peak pair hash
