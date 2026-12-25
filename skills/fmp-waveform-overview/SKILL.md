---
name: fmp-waveform-overview
description: "Create readable whole-track previews while preserving transients and quiet breaks."
---

# Reduce a waveform to preview columns

Create readable whole-track previews while preserving transients and quiet breaks.

1. Work in source-frame coordinates. Divide the visible span into disjoint buckets whose edges use floor(column times frames divided by width). Interpolate when zoomed beyond one column per sample.
2. Retain both signed extrema per bucket. Draw a separate energy envelope to show contrast in limited material. Preserve channel peaks before any visual downmix.
3. Use one documented gain reference across the row. Test a short spike near each boundary, silence and a low-level break. Keep the live scrolling display independent.

## Check

For [0,0,1,0,0,0,0,0] at two columns the first peak is 1 and RMS 0.5. The second column is silent. Taking every fourth sample misses the peak.

## Watch for

Independent column normalization turns a breakdown into a solid bar. Energy shading should retain a lower level in quieter regions.

## Deliver

Return bucket boundaries, peak and energy rules, scaling policy and source-to-column checks.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.3.1 · PDF 45–47. The procedure and check are independent applications.

Keywords — waveform preview | playlist waveform | waveform overview | solid bar | peak envelope
