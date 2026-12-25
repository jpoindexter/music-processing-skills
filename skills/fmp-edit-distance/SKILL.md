---
name: fmp-edit-distance
description: "Use when missing, extra or replaced event tokens should each count as one error regardless of timing."
---

# Measure edit distance between symbolic event lists

Use when missing, extra or replaced event tokens should each count as one error regardless of timing.

1. Specify how to tokenize both ordered lists and test equality. Put source prefixes on rows and target prefixes on columns, including both empty prefixes.
2. Initialize each border with its prefix length. Minimize the value above plus one for deletion, left plus one for insertion, or diagonal plus zero for equality and one otherwise.
3. Record a minimizing predecessor per cell. Trace from the last cell to the origin, reverse the operations and replay them against the source.

## Check

Transforming [7,7,9] into [7,4,9,2] costs two edits. Replace the second 7 and append 2. An empty source costs four insertions.

## Watch for

Repeated tokens can admit several scripts. State how ties were resolved.

## Deliver

Return the Levenshtein distance, operation list and replay result.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3 · PDF 191–191. The procedure and check are independent applications.

Keywords — edit distance | Levenshtein | symbolic sequence insertion deletion substitution
