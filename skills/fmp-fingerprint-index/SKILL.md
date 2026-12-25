---
name: fmp-fingerprint-index
description: "Speed up recording lookup when scanning every possible start position is too costly."
---

# Index fingerprints and accumulate offset votes

Speed up recording lookup when scanning every possible start position is too costly.

1. Build a posting list for each descriptor key containing distinct recording identifiers and reference frames. Keep timestamps local to each recording.
2. For each query key visit only its postings. Subtract the query frame from each reference frame and increment the counter for that recording and signed offset.
3. Compare the counters against exhaustive coordinate overlap on a tiny catalog. Measure postings visited and the longest lists on representative queries.

## Check

Query keys U at frame 2 and V at 7 match U at 12 and V at 17 in file A. Another U at 12 in file B gives A two votes and B one at offset 10.

## Watch for

Pooling by offset alone fabricates cross-file evidence. Partition counters before taking maxima.

## Deliver

Report top recording and offset pairs, vote counts and lookup volume.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.1.3 · PDF 387–390. The procedure and check are independent applications.

Keywords — inverted fingerprint lists | offset vote accumulator | landmark posting index
