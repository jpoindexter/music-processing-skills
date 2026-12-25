---
name: fmp-hmm-state-confidence
description: "Measure posterior support for each chord on an optimal HMM path and locate uncertain transitions."
---

# Check local confidence in decoded chords

Measure posterior support for each chord on an optimal HMM path and locate uncertain transitions.

1. Use the fitted model and identical observation sequence for the path and posterior calculation. Reject a sequence with zero evidence. At each frame multiply forward masses through that frame by backward likelihoods of the remaining observations. Normalize over states, using log arithmetic or compatible scaling.
2. Compare the posterior of the chosen path state with the frame maximum and runner-up. Flag intervals where alternatives retain substantial mass. Inspect model constraints before changing a path label.
3. For a short example, enumerate paths and sum their normalized weights by frame and state. Check both marginal sums and agreement with the forward and backward calculation.

## Check

If two-frame paths AA, AB, BA and BB have posterior masses 0.34, 0.09, 0.30 and 0.27, AA is the best individual path. At the first frame its state A holds only 0.43. At the second it holds 0.64.

## Watch for

Independent marginal winners can cross a forbidden transition. Model-conditioned probabilities also need calibration before being displayed as expected accuracy.

## Deliver

Return path labels, posterior support, competing labels and uncertain spans without rewriting the joint path.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.3.3.3 · PDF 310–311. The procedure and check are independent applications.

Keywords — HMM posterior confidence | chord state marginal | forward backward confidence
