---
name: fmp-bass-tracking
description: "Estimate a bass line in a dense mix while flagging moments where a kick could dominate the low end."
---

# Separate bass pitch evidence from kick attacks

Estimate a bass line in a dense mix while flagging moments where a kick could dominate the low end.

1. Set a plausible fundamental band for the source. Retain higher partials outside that band as evidence for in-band candidates. Record time resolution and the low-frequency limit of the analysis.
2. Score candidate fundamentals on both the original and a sustained-component representation. Mark transient-dominated frames and inspect candidate persistence on either side of each attack.
3. Require sustained support before declaring a new bass pitch. Keep uncertain frames unvoiced or flagged. Compare against independent annotations of short notes and real changes before setting a persistence rule.

## Check

At 20 ms hops, an illustrative three-frame persistence rule rejects one frame at 80 Hz between stable 55 Hz runs but admits a supported four-frame run at 80 Hz. The minimum span in frame durations is 60 ms.

## Watch for

Short plucked notes can be suppressed with the drums. A low percussive event alone does not establish the harmonic root.

## Deliver

Return the bass contour, uncertain frames, evidence on both representations and short-note misses.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.4.2 · PDF 493–493. The workflow and example are independent applications.

Keywords — bass line tracking | kick contamination | low frequency F0
