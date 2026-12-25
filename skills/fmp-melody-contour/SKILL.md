---
name: fmp-melody-contour
description: "Reduce isolated octave jumps in framewise melody estimates while allowing genuine sustained changes."
---

# Track a continuous predominant frequency

Reduce isolated octave jumps in framewise melody estimates while allowing genuine sustained changes.

1. Identify voiced regions separately or include a calibrated unvoiced state. Convert positive salience to log scores and mark forbidden states unreachable.
2. For each candidate add its frame score to the best previous cumulative score minus a penalty for pitch distance. Store the maximizing predecessor.
3. Backtrack from the best terminal state. Compare against independent frame maxima and examine jumps near transitions before increasing the penalty.

## Check

For three frames with state A scores [5,4,5] and B scores [0,6,0], charging 2 per switch gives 14 for staying in A versus 12 for a middle excursion. The continuous path must win.

## Watch for

Excessive continuity can flatten a genuine leap. Test a persistent change as well as a one-frame outlier.

## Deliver

Return timed estimates, voicing flags, transition settings and changed frames.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.2.3.1 · PDF 466–468. The procedure and check are independent applications.

Keywords — melody Viterbi path | F0 continuity penalty | unvoiced melody frames
