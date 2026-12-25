---
name: fmp-cens-features
description: "Compare performances when short differences in articulation obscure otherwise corresponding passages."
---

# Smooth chroma for performance search

Compare performances when short differences in articulation obscure otherwise corresponding passages.

1. Start with nonnegative chroma on a regular time grid. Divide each active frame by its component sum and mark silent frames separately.
2. Quantize component shares into ordered levels using fixed cutoffs. Smooth each chroma channel over time with the same normalized window before decimating.
3. Normalize retained nonzero vectors to unit Euclidean length. Track the window center and frame spacing for converting retrieval hits back to seconds.

## Check

At 20 frames per second, retaining every fifth frame gives 4 vectors per second. Constant frames with shares 0.75 and 0.25 must yield identical interior vectors after any positive global gain.

## Watch for

Long windows blur short distinctive events. Compare retrieval on short phrases before increasing the smoothing span.

## Deliver

Record cutoffs, smoothing duration, stride, silence policy and resulting feature rate.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.2.1 · PDF 394–399. The procedure and check are independent applications.

Keywords — CENS chroma statistics | performance invariant features | chroma quantization
