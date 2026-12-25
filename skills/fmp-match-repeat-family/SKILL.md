---
name: fmp-match-repeat-family
description: "Use when a candidate excerpt must be located repeatedly in one recording without counting overlapping matches twice."
---

# Recover nonoverlapping repeat occurrences

Use when a candidate excerpt must be located repeatedly in one recording without counting overlapping matches twice.

1. Restrict similarity columns to the candidate and keep all recording rows. Initialize unreachable states to negative infinity and a separate idle state to zero.
2. Before each row, carry forward the better of the preceding idle and completed scores. Start column one from idle. Extend partial matches by adding cell scores to the best predecessor using increments (1,1), (1,2) or (2,1).
3. Trace back from the better final idle or completed score. Split at idle transitions and verify each match reaches both candidate endpoints without sharing recording rows.

## Check

With five rows [1,−4], [−4,1], [−4,−4], [1,−4], [−4,1], expect score 4 and two disjoint matches skipping row three.

## Watch for

Restarting from an unfinished match credits partial fragments. Permit restarts only after completion.

## Deliver

Return the family score, occurrence intervals, paths and skipped regions.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.3.1.2 · PDF 223–225. The procedure and check are independent applications.

Keywords — optimal path family | disjoint excerpt matching | repeat family dynamic programming
