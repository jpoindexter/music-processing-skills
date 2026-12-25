---
name: fmp-hpss-feature-test
description: "Decide whether suppressing attacks improves harmonic analysis or suppressing sustained sounds improves onset detection."
---

# Test separation before feature extraction

Decide whether suppressing attacks improves harmonic analysis or suppressing sustained sounds improves onset detection.

1. Choose a labeled downstream task and freeze frame timing, thresholds and scoring tolerance. Establish a baseline using the full mixture.
2. Compute chroma from sustained magnitudes or spectral novelty from transient magnitudes. When the feature accepts spectral input directly, reuse the masked grid.
3. Compare both branches on identical excerpts and inspect new failures near pitched attacks, soft entrances and percussion breaks. Repeat with other smoothing disabled to isolate interactions.

## Check

With 10 annotated attacks and 10 detections per branch, increasing unique correct detections from 7 to 9 raises both precision and recall from 0.7 to 0.9.

## Watch for

A cleaner spectrogram can remove useful cues. Keep the original branch if held-out results deteriorate.

## Deliver

Give paired metrics, affected examples, timing offsets and the recommended preprocessing choice.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §8.1.3 · PDF 451–453. The procedure and check are independent applications.

Keywords — HPSS feature ablation | percussive onset preprocessing | harmonic chroma preprocessing
