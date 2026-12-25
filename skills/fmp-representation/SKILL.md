---
name: fmp-representation
description: "Choose between score, event and sampled audio data for a music task."
---

# Choose a music representation

Choose between score, event and sampled audio data for a music task.

1. Write down the observation the result must preserve. Staff spelling, performed attack time and rendered timbre are different observations.
2. Choose a source that contains it. Attach stable IDs to related objects across representations. Store conversion provenance and the native unit rather than forcing every value onto a beat grid.
3. Round-trip a pair differing only in the observation. Compare that field after conversion before accepting a storage format.

## Check

Two performances start at 0 and 8 ms. Rounding both to a 20 ms cell destroys their distinction. A timing editor must retain the original times.

## Watch for

Score repeats can map one printed note to multiple performances. Include an occurrence ID in the join.

## Deliver

Name the chosen representation, what it discards and the round-trip evidence.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.4 · PDF 56–58. The procedure and check are independent applications.

Keywords — data model | notation | symbolic music | audio representation
