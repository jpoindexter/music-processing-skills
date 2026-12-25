---
name: fmp-harmonic-chord-model
description: "Test whether recurring major and minor confusions come from harmonics absent in a binary template."
---

# Model overtones in chord masks

Test whether recurring major and minor confusions come from harmonics absent in a binary template.

1. For each chord component, generate partial indices from one through a chosen cutoff. Round twelve times the base two logarithm of each index to a semitone offset.
2. Fold offsets modulo twelve, adding coincident contributions with a stated decay per partial. Apply individual component weights before summing and normalizing the chord mask.
3. Compare with binary masks using the same chroma and decoder. Sweep decay and third strength on validation data and inspect newly introduced confusions.

## Check

With one component, three partials and reciprocal index weights, the original bin receives 1.5 and the bin seven steps higher receives 1/3 before normalization.

## Watch for

Duplicated octave energy can dominate results. Inspect contributions before scaling.

## Deliver

Report the decay rule, component weights and per quality error changes.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.2.4.1 · PDF 286–291. The procedure and check are independent applications.

Keywords — overtone weighted template | harmonic chroma leakage | partial decay ablation
