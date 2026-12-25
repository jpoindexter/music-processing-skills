---
name: fmp-rotate-chroma
description: "Use when two versions appear to differ by one consistent whole-semitone shift and corresponding windows are available."
---

# Align a global transposition

Use when two versions appear to differ by one consistent whole-semitone shift and corresponding windows are available.

1. Choose a reference and a moving chromagram with the same class order. Pair windows using trusted timing anchors and omit silent pairs.
2. Move each class of the moving version forward by a candidate offset modulo twelve. Score normalized dot products across pairs for each of the twelve offsets.
3. Choose a single offset using the aggregate score. Compare its margin over the runner-up and test on withheld windows before applying the same rotation to every frame.

## Check

For a synthetic one-hot moving vector at index 11 and reference at index 1, forward rotation by 2 scores 1. Rotation by 10 scores 0.

## Watch for

Uniform vectors make all shifts tie. Report the ambiguity and defer selection until distinctive evidence appears.

## Deliver

Give the moving-to-reference shift, score margin, anchor coverage and validation result.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.1.2.2 · PDF 153–154. The procedure and check are independent applications.

Keywords — global key shift | cyclic chroma rotation | transposition sign
