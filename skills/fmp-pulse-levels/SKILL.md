---
name: fmp-pulse-levels
description: "Investigate competing tempo peaks when a detector alternates between subdivisions, perceived beats and longer accent groups."
---

# Disambiguate tempo levels

Investigate competing tempo peaks when a detector alternates between subdivisions, perceived beats and longer accent groups.

1. Convert each candidate rate to seconds per pulse by dividing 60 by BPM. Compare ratios over stable windows and group rates related by small integers.
2. Overlay candidate pulse positions on the novelty curve using independent phase estimates. Compare support from strong accents, weaker intervening events and repeated groups.
3. Use the requested tapping or synchronization level to choose a candidate. Retain alternatives if no accent pattern distinguishes them.

## Check

An event every 250 ms gives 240 events per minute. Strong accents every second event support 120 BPM, while groups of four events recur at 60 per minute.

## Watch for

The highest peak alone can favor a subdivision. Document the evidence for the chosen level.

## Deliver

Return candidate periods, accent alignment and unresolved metrical choices.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.2.1 · PDF 340–343. The procedure and check are independent applications.

Keywords — tactus versus tatum | metrical tempo ambiguity | half time tempo diagnosis
