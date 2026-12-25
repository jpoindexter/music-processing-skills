---
name: fmp-hmm-evidence
description: "Evaluate how much probability a discrete hidden Markov model assigns to observed features across all possible state paths."
---

# Compute observation likelihood

Evaluate how much probability a discrete hidden Markov model assigns to observed features across all possible state paths.

1. Verify the initial distribution, every outgoing transition row and every emission row sum to one. Fix the observation vocabulary across models.
2. Start each state with its initial mass times its first emission. For each later observation, sum incoming masses weighted by transitions and multiply by the destination emission.
3. Normalize at each step and accumulate logarithms of the normalization factors. Treat zero total mass as an impossible observation prefix.

## Check

Two equally probable starting states both emit the first symbol with probability 0.4. Total evidence is 0.4, while either individual path contributes only 0.2.

## Watch for

Maximizing over predecessors discards alternatives. Validate the sum against exhaustive enumeration for a short example.

## Deliver

Return log likelihood, sequence length and any first impossible frame.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.3.3.1 · PDF 301–306. The procedure and check are independent applications.

Keywords — forward probability recursion | hidden path marginalization | sequence evidence score
