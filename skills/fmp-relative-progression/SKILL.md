---
name: fmp-relative-progression
description: "Compare ordered chord labels relative to local tonics when absolute roots disagree between passages."
---

# Compare harmonic motion across transpositions

Compare ordered chord labels relative to local tonics when absolute roots disagree between passages.

1. Use two already annotated spans and their independently estimated tonics and modes. Preserve unknown labels as breaks and avoid comparisons across unresolved modulations.
2. Subtract each local tonic from the chord root modulo twelve. Preserve chord quality and order. Compare the resulting ordered pairs at corresponding events.
3. Report exact matches and quality mismatches separately. If functions are requested, apply an explicit mode-specific degree dictionary and flag borrowed or ambiguous chords.

## Check

A root of 1 above tonic 6 and a root of 4 above tonic 9 both reduce to 7. Opposite qualities leave a root match but a label mismatch.

## Watch for

Identical root offsets under different modes need not imply the same harmonic role. A common set of unordered roots loses motion.

## Deliver

Return comparable event counts, mismatches by type, key assumptions and excluded intervals.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.1.2.6 · PDF 277–278. Independent application and example.

Keywords — relative progression | harmonic motion | tonic relative roots
