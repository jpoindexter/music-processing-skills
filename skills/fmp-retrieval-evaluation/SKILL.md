---
name: fmp-retrieval-evaluation
description: "Measure how early a search system returns relevant recordings across many labeled queries."
---

# Evaluate ranked music retrieval

Measure how early a search system returns relevant recordings across many labeled queries.

1. Freeze relevance sets, self-match exclusions, tie handling and the candidate pool. Report queries without any known positives separately.
2. For each rank count relevant items seen. Divide by rank for precision and by total relevant items for recall. Compare fixed cutoffs and the best observed F1 separately.
3. Sum precision only at relevant ranks and divide by all relevant items, including misses. Average these per-query scores with equal query weight.

## Check

With two positives at ranks 2 and 4, average precision is 0.5. At rank 2 both precision and recall equal 0.5. A second query scoring 1 brings mean average precision to 0.75.

## Watch for

Optimizing a cutoff on test labels overstates deployed performance. Select it on a separate development split.

## Deliver

Report query counts, cutoff metrics, average precision distribution and mean.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.3.3 · PDF 417–422. The procedure and check are independent applications.

Keywords — music retrieval MAP | version precision recall | ranked recording evaluation
