---
name: fmp-chirp-check
description: "Diagnose a smeared, mirrored or discontinuous spectrogram ridge during a frequency sweep."
---

# Check a moving frequency ridge

Diagnose a smeared, mirrored or discontinuous spectrogram ridge during a frequency sweep.

1. Obtain a known frequency law or derive the expected instantaneous frequency from the derivative of continuous phase divided by 2π.
2. Evaluate the law at frame centers and fold predicted values at the sample rate for a real one-sided display. Mark windows crossing the folding point.
3. Compare measured peaks to predicted bins using a tolerance that accounts for frequency change within each window. Shorten the window and compare again.

## Check

A sweep from 100 to 500 Hz over 2 seconds reaches 300 Hz at 1 second. It traverses 20 Hz within a 100 ms window.

## Watch for

A mirrored ridge near half the sample rate may be an alias, not a descending source. Verify the rate first.

## Deliver

Return center times, predicted and observed peaks, residuals and fold locations.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §2.3.4.3 · PDF 110–111. The procedure and check are independent applications.

Keywords — chirp | instantaneous frequency | sweep | ridge tracking
