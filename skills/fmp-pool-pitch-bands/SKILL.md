---
name: fmp-pool-pitch-bands
description: "Use when a linear frequency spectrogram needs semitone bins and the lowest bands look empty."
---

# Pool spectral power into pitch bands

Use when a linear frequency spectrogram needs semitone bins and the lowest bands look empty.

1. Compute each bin center as bin index times sample rate divided by transform length. Keep positive frequencies and use squared magnitudes once.
2. For each desired center frequency multiply by 2 raised to plus and minus one twenty-fourth for the edges. Include the lower edge and exclude the upper. Sum power across eligible bins per frame.
3. Count bins per band independently of signal level. For empty bass bands try longer analysis windows or low-pass filtering and decimation, preserving common frame times.

## Check

On a 10 Hz grid the band centered at 440 Hz includes 430, 440 and 450 Hz. Powers 2, 5 and 1 give 8. The 55 Hz band contains no bin.

## Watch for

A denser zero-padded grid can still blur close components. Test separation with a longer observation.

## Deliver

Report power by frame and pitch, bin counts, unsupported bands and effective window durations.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.1.1 · PDF 143–147. The procedure and check are independent applications.

Keywords — log frequency spectrogram | empty pitch bins | semitone pooling
