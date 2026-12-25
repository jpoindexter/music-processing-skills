---
name: fmp-partial-match
description: "Match ordered landmarks across edits while permitting omissions on either side and forbidding reuse."
---

# Pair sparse events with a monotone partial match

Match ordered landmarks across edits while permitting omissions on either side and forbidding reuse.

1. Supply scores for pairing event i with event j. Exclude inadmissible pairs and choose zero reward for omissions. Set an empty prefix on either axis to score zero.
2. At each prefix take the largest of skipping the latest event on either side or extending the diagonal predecessor with the pair score. Omit the diagonal option for a forbidden pair. Prefer skips on zero-gain ties.
3. Trace backward from the full prefixes and collect only diagonal decisions. Reverse the pairs, verify strict increase along both axes and recompute their score.

## Check

For rows [4,8,0] and [0,3,5], pairing the first event to column two and the second to column three gives 13. An all-negative matrix yields no pairs.

## Watch for

Free skips can span long unrelated stretches. Reject implausible correspondences before scoring and report unsupported gaps.

## Deliver

Return the one-to-one event pairs, total score, skipped positions and longest gap.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7 · PDF 435–436. The workflow and example are independent applications.

Keywords — strict partial matching | ordered landmark correspondence | skip events
