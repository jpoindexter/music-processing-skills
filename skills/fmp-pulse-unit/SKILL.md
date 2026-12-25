---
name: fmp-pulse-unit
description: "Convert a score tempo with an explicit beat unit into seconds for a cue or phrase, including compound meter."
---

# Translate a tempo marking into elapsed time

Convert a score tempo with an explicit beat unit into seconds for a cue or phrase, including compound meter.

1. Identify the pulse named by the tempo marking. Write its length in quarters, multiplying dotted values by 1.5 for a single dot. If the unit is missing, keep alternate interpretations.
2. Measure the score span in quarter notes, counting rests, partial bars and repeat visits once per actual traversal. Divide by the pulse length, then multiply by 60 divided by pulses per minute.
3. Split at every tempo or unit change and accumulate in seconds. Require an explicit curve for ramps and measured durations for free pauses. Round only final sample positions.

## Check

At dotted-quarter = 80, two full 6/8 bars cover six quarters or four pulses, lasting 3 s. At quarter = 80 the same bars last 4.5 s.

## Watch for

A MIDI tempo expressed per quarter may differ from the printed beat rate. A performed fermata has no fixed duration here.

## Deliver

Return a span table with pulse units, cumulative seconds and unresolved timing decisions.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.1.2 · PDF 32–35. Independent application and example.

Keywords — dotted quarter | tempo marking | beat unit | score duration | compound meter
