---
name: fmp-score-roundtrip
description: "Check MusicXML or another score conversion for lost musical semantics independently of typography."
---

# Check score interchange

Check MusicXML or another score conversion for lost musical semantics independently of typography.

1. Define the interchange contract. List pitch spelling, onset, duration, voice, staff, ties and repeats separately from visual placement.
2. Normalize duration divisions into exact fractions. Follow voice cursors through simultaneous events. Preserve tied segments and their sounding union as distinct views.
3. Export to a temporary destination, read it back and match by stable IDs or structural coordinates. Classify differences by timing, semantics and appearance.

## Check

Two tied quarters with a bar line between them should retain two printed segments and one sounding attack lasting two quarters.

## Watch for

A matching image can hide a changed voice assignment. A duration-only comparison can miss a missing tie.

## Deliver

Give the first differing event, affected field and whether playback, notation or both change.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.2.3 · PDF 41–43. The procedure and check are independent applications.

Keywords — MusicXML | score import | voice timing | ties | notation export
