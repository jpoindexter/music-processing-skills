---
name: fmp-midi-events
description: "Diagnose missing releases, overlapping notes or sustain errors when parsing MIDI event streams."
---

# Pair MIDI events

Diagnose missing releases, overlapping notes or sustain errors when parsing MIDI event streams.

1. Accumulate deltas per track before merging by tick. Retain source order for same-tick events. Identify channel and port before matching note numbers.
2. Handle zero-velocity note-on as release. Keep a queue for each active key and state how repeated strikes pair. Separate key release from termination under pedal.
3. Flag unmatched events and unclosed voices at end of input. Expose any repair as a proposed transformation instead of overwriting original events.

## Check

At tick 0 two channels press key 60. A zero-velocity strike at tick 40 on channel 2 leaves channel 1 active.

## Watch for

Track number is not a reliable substitute for MIDI channel. Preserve ambiguous pairing evidence when streams share a channel.

## Deliver

Return normalized intervals with release type, unmatched IDs and any ambiguity.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.2.2 · PDF 39–41. The procedure and check are independent applications.

Keywords — note on | note off | stuck notes | sustain pedal | MIDI velocity
