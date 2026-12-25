---
name: fmp-interval-complement
description: "Check whether paired interval ratios close an octave when converting a tuning table."
---

# Audit interval complements across tunings

Check whether paired interval ratios close an octave when converting a tuning table.

1. For each interval spanning zero through twelve semitones, subtract its width from twelve to locate the complementary row. Preserve both octave endpoints.
2. Divide two by the original ascending ratio to predict the complementary ratio. Compare it with the independently supplied row.
3. Convert each ratio to cents using 1200 times its base two logarithm. Subtract 100 cents per nominal semitone and sum both signed errors.

## Check

A 5/4 major third measures 386.314 cents. Its complement 8/5 measures 813.686 cents. Their equal temperament errors cancel. Substituting 5/3 for the complement leaves about +70.672 cents.

## Watch for

Six semitones complement themselves in equal temperament. A rational tritone approximation generally requires a distinct partner.

## Deliver

Report paired widths, predicted ratios and residual octave errors in cents.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5 · PDF 325–325. The procedure and check are independent applications.

Keywords — interval complements | octave closure | just intonation table
