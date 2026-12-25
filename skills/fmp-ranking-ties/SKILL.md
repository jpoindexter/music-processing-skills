---
name: fmp-ranking-ties
description: "Audit music retrieval when equal scores straddle a cutoff."
---

# Measure retrieval sensitivity to ties

Audit music retrieval when equal scores straddle a cutoff.

1. Sort by descending unrounded similarity then ascending permanent recording ID. Shuffle rows and verify identical order.
2. Count slots available within the tied group, positives inside it and positives above it.
3. Bound precision by placing positives first then last within that group. Preserve the actual result separately.

## Check

IDs 1 through 4 score 9, 7, 7 and 7. Only 1 and 4 qualify. Precision at two equals 0.5 by ID and can reach 1 under another tie order.

## Watch for

Sorting by relevance leaks judgments into the reported ranking.

## Deliver

Report tie size, cutoff, production order and precision bounds.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.3.3 · PDF 418–419. The procedure and check are independent applications.

Keywords — ranked retrieval ties | stable recording order | precision cutoff sensitivity
