---
name: fmp-fft-workload
description: "Estimate FFT processing demand per second and distinguish per-window cost from hop-driven call frequency."
---

# Budget short-time transform calls

Estimate FFT processing demand per second and distinguish per-window cost from hop-driven call frequency.

1. Record sample rate, hop in samples, transform length, number of independently analyzed channels and active decks. Identify any transforms that share a cached result.
2. For a steady stream, multiply rate divided by hop by independent stream count. For radix-two transforms compare configurations with calls times N times log2(N) as a rough work proxy.
3. Measure actual per-call time separately including reordering and scratch buffers. Check bursts when multiple deck windows become ready together.

## Check

At 48 kHz with hop 480, two decks and two separate channels require 400 transforms per second. Halving the hop doubles that count even if N stays fixed.

## Watch for

The proxy is not a duration. A low average utilization can still miss the shortest callback deadline.

## Deliver

Return transform count, comparative work estimate, memory assumptions and the worst burst to profile.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2 · PDF 135–139. Chapter exercises inform this independent application.

Keywords — FFT cost | transform workload | performance budget | hop frequency
