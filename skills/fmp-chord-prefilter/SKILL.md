---
name: fmp-chord-prefilter
description: "Separate the effects of spectral compression and temporal averaging when frame labels flicker."
---

# Tune chord feature smoothing

Separate the effects of spectral compression and temporal averaging when frame labels flicker.

1. Freeze the frame rate, evaluation mask and classifier configuration. Keep a baseline without compression or temporal averaging.
2. Apply log of one plus scaled spectral magnitude before octave pooling. Sweep the scale independently of the smoothing width and refit any learned prototypes on matching training features.
3. Average each chroma channel over centered windows measured in seconds, then renormalize. Compare interior agreement, change timing and preservation of short chords.

## Check

At 10 frames per second, a five frame box spans 0.5 seconds. An isolated unit activation surrounded by zeros contributes 0.2 to each of five interior outputs before normalization.

## Watch for

A longer window can erase a brief genuine change. Inspect losses by reference duration.

## Deliver

Report the parameter grid, winning validation setting and boundary tradeoffs.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.2.4.4 · PDF 289–297. The procedure and check are independent applications.

Keywords — chroma prefilter length | log compression sweep | harmonic boundary smearing
