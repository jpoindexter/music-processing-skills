---
name: fmp-repeat-navigation
description: "Align passages when an arrangement skips, inserts or revisits sections."
---

# Resolve jumps in score alignment

Align passages when an arrangement skips, inserts or revisits sections.

1. Compare structural anchors before enforcing a global time order. Mark plausible repeats and skip destinations with distinct occurrence IDs.
2. Expand known repeats into a candidate order or use a graph with explicit, penalized jumps. Limit visits and require evidence on both sides of a jump.
3. Compare local alignment errors with and without the jump. Withhold automatic marker transfer where different occurrence paths score similarly.

## Check

For section IDs 1,2,3,4 versus 1,2,3,2,4 the second encounter with 2 cannot map to a later distinct location in the first list. Preserve the revisit as a separate occurrence.

## Watch for

A forced monotone match can stretch unrelated audio over a missing passage. Reject unsupported spans.

## Deliver

Return the occurrence map, jump evidence and intervals excluded from marker transfer.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.4.3 · PDF 182–183. The procedure and check are independent applications.

Keywords — skip repeat | jump alignment | structural mismatch | alternate ending
