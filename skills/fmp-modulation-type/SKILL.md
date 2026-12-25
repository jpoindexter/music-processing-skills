---
name: fmp-modulation-type
description: "Decide whether a wavering sustained event changes in level, pitch or both."
---

# Separate tremolo from vibrato

Decide whether a wavering sustained event changes in level, pitch or both.

1. Choose a stable voiced interval with several cycles of the suspected variation. Exclude attacks, dropouts and unvoiced frames. Retain both a broadband amplitude envelope and a pitch trace on the same clock.
2. Express level relative to the median in dB and pitch relative to its median in cents. Mark peaks and troughs in each trace above its measurement noise. Estimate cycles per second from intervals between like extrema.
3. Compare the two rates and half the peak-to-peak excursions. Vary the pitch window and inspect adjacent harmonics. If pitch is stable but level oscillates, rule out close-tone interference before attributing it to a performance gesture.

## Check

A steady pitch with envelope maxima every 0.2 s gives 5 Hz level modulation. A pitch excursion from −20 to +20 cents at that rate adds 20 cents of pitch depth.

## Watch for

A narrow filter converts frequency excursions into apparent level changes. A repeated pattern alone does not identify its cause.

## Deliver

Report separate rates and depths, measurement floors, uncertain frames and which explanation survives the bandwidth check.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.3.4 · PDF 54–55. Independent application and example.

Keywords — tremolo | vibrato | modulation depth | wavering pitch
