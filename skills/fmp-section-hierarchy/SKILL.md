---
name: fmp-section-hierarchy
description: "Organize structural boundaries into multiple time scales for phrase navigation."
---

# Separate phrases from larger sections

Organize structural boundaries into multiple time scales for phrase navigation.

1. Define each requested scale in musical terms. Mark candidate transitions separately from labels for repeated material. Preserve unclassified sections.
2. Map candidate times to a common clock. Retain fine boundaries under their coarse parents and record exceptions when a boundary spans both.
3. Compare each scale to annotations at that scale. Offer high-confidence phrase starts as suggestions, leaving existing user cues untouched.

## Check

Fine cuts at 0,8,16,24,32 seconds and coarse cuts at 0,16,32 yield four nonoverlapping phrases in two sections. The 8 second point is not a coarse error.

## Watch for

An intro or changing meter can break a fixed bar-count assumption. Do not snap every cut to the nearest multiple of eight.

## Deliver

Return nested intervals, confidence, repeated labels and exceptions.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.1.1 · PDF 195–200. The procedure and check are independent applications.

Keywords — phrase detection | hierarchical segmentation | cue suggestions | section hierarchy
