---
name: fmp-pitch-bin-resolution
description: "Use when a pitch grid needs a minimum number of Fourier bins per band before analysis."
---

# Choose FFT length for pitch bin resolution

Use when a pitch grid needs a minimum number of Fourier bins per band before analysis.

1. Choose a positive reference frequency and B bands per octave. Multiply the reference by two raised to the band offset divided by B. Use offsets half a band below and above each center for edges.
2. Reject bands extending above Nyquist. For each allowed unpadded transform length in ascending order divide both edges by the bin spacing. Subtract the rounded-up lower index from the rounded-up upper index.
3. Stop when every band meets the minimum. Compare the resulting window duration with the timing requirement.

## Check

At 8000 Hz with 24 bands per octave, four consecutive bands starting at 400 Hz have counts [1,2,2,1] at length 1024 and [3,3,4,3] at 2048.

## Watch for

Padding can inflate counts without improving separation.

## Deliver

Return the first feasible length, limiting bands and window duration.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3 · PDF 189–189. The procedure and check are independent applications.

Keywords — pitch bin resolution | minimum FFT length | fractional semitone bands
