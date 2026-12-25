---
name: fmp-hmm-reestimate
description: "Fit a discrete sequence model from unlabelled observations when direct transition counts are unavailable."
---

# Reestimate hidden state parameters

Fit a discrete sequence model from unlabelled observations when direct transition counts are unavailable.

1. Initialize several normalized models with positive mass on allowed events. Keep sequence boundaries explicit and reserve independent validation sequences.
2. Run forward and backward recursions with compatible scaling. Derive posterior state occupancies and adjacent state pair probabilities conditioned on the entire observation sequence.
3. Average initial occupancies, normalize outgoing expected counts by source occupancy excluding final frames, and normalize symbol counts by all state occupancies. Recompute training likelihood after each iteration.

## Check

A state with expected outgoing counts 6 and 2 must yield probabilities 0.75 and 0.25 without smoothing. An exact update should preserve or increase training likelihood within numerical tolerance.

## Watch for

Unused states have undefined ratios. Retain their previous rows or restart explicitly.

## Deliver

Report convergence, held out evidence and how latent states were mapped to labels.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.3.3.3 · PDF 310–312. The procedure and check are independent applications.

Keywords — Baum Welch expected counts | HMM initialization sensitivity | latent chord state training
