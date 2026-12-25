---
name: fmp-markov-path
description: "Check the probability of a specified chord or section label path under a Markov model."
---

# Score a proposed state sequence

Check the probability of a specified chord or section label path under a Markov model.

1. Verify the state order and whether rows or columns contain outgoing probabilities. Validate nonnegative values and normalization, including the start distribution.
2. Start with the initial state probability. Add log transitions for each adjacent pair without crossing recording boundaries. Represent a forbidden edge by negative infinity.
3. Compare equal-length alternatives under the same model. For different lengths, disclose normalization. Distinguish scoring an observed state path from inferring a hidden one.

## Check

With initial probability 0.5 and successive transition probabilities 0.8 and 0.25, the path probability is 0.1. Reversing the edges requires different entries.

## Watch for

An unseen transition in sparse training data need not be impossible. Record whether zeros are structural or estimated.

## Deliver

Return the path score, minimum-support edge and normalization assumptions.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.3.1 · PDF 298–301. The procedure and check are independent applications.

Keywords — Markov chain | transition likelihood | path probability | state sequence
