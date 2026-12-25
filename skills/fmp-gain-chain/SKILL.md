---
name: fmp-gain-chain
description: "Trace unexpected attenuation or lost headroom from a deck through the master using paired digital peak measurements."
---

# Locate a level drop in a mixer

Trace unexpected attenuation or lost headroom from a deck through the master using paired digital peak measurements.

1. Use one isolated signal and one channel. Measure the same aligned interval at the decoder, trim, channel, crossfader and master taps. Record sample peaks in dBFS before rounding, fixed fader positions and any nonlinear processing.
2. For each adjacent pair subtract the earlier reading and the signed intended gain from the later reading. Compare this residual against a declared tolerance. Start at the first discrepancy even if a later stage compensates. Use the gain-chain lab with readings in signal order and one fewer intended gains.
3. Repeat on a quieter passage. A changed residual can indicate dynamics or time-varying gain. Check for limiting or clipping before proposing any increase. Stop at digital silence and inspect routing there.

## Check

Peaks of −3, −9 and −9 dBFS with expected changes of 0 and 0 dB put a 6 dB loss at the first stage. With expected changes of −6 and 0 there is no unexplained loss.

## Watch for

Adding another deck or changing the time window invalidates the comparison. Sample headroom excludes intersample peaks. Matching digital taps cannot prove acoustic loudness.

## Deliver

Report the first unexplained step, signed differences, total loss or boost, final sample headroom and unmeasured output stages.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.3.3 · PDF 50–52. Independent application and example.

Keywords — quiet output | low volume | headroom | attenuation | trim | master gain
